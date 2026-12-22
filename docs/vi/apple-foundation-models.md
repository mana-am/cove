# Gói Python của Apple (apple_fm_sdk)

`apple_fm_sdk` là gói Python chính thức của Apple cho mô hình trên thiết bị, mô hình đứng sau Apple Intelligence. Trên Mac, bạn cài đặt bằng `pip install apple-fm-sdk`. Cove là nơi duy nhất chạy được gói này trên iPhone và iPad. Gói đã được tích hợp sẵn, nên `import apple_fm_sdk` hoạt động mà không cần cài đặt gì, và script bạn viết trên Mac chạy nguyên vẹn trong Cove.

Gói này dùng chung mô hình với [`cove.ai.local`](reference/ai.md#ai.local.generate). Với một câu hỏi nhanh, `cove.ai.local.generate` ngắn gọn hơn và chạy được trong Python, Node và terminal. Hãy dùng `apple_fm_sdk` cho các cuộc hội thoại, câu trả lời hiển thị dần khi viết, công cụ mô hình có thể gọi, câu trả lời có kiểu dữ liệu, và mã nguồn bạn chia sẻ với Mac.

## Những gì bạn cần

- iOS 26 trở lên, trên iPhone hoặc iPad hỗ trợ Apple Intelligence.
- Đã bật Apple Intelligence trong Cài đặt › Apple Intelligence & Siri và mô hình đã tải xong. Quá trình tải bắt đầu khi bạn bật tính năng này.
- Thiết bị thật. Trình mô phỏng không có mô hình.
- `token_count` cần iOS 26.4 trở lên.

Không cần cấp quyền. Mọi thứ chạy ngay trên thiết bị, ngoại tuyến và miễn phí.

Cove có hai bản Python và cả hai đều có gói này. Mã của bạn giống hệt nhau trên cả hai:

- `python3` trong terminal và nút Run của trình soạn thảo dùng Cove Python (CPython 3.14 bên trong ứng dụng). Bản này có gói chính thức của Apple, nguyên vẹn.
- `python3-linux` là Python của Debian trong Linux của Cove. Bản này có bản sao của Cove với cùng tên, tham số, kết quả và lỗi. Một vài điểm khác biệt: xem [Khác biệt so với Mac](#differences-from-the-mac).

## Một câu hỏi và một câu trả lời

```python
import asyncio
import apple_fm_sdk as fm


async def main():
    model = fm.SystemLanguageModel()
    available, reason = model.is_available()
    if not available:
        print("The on-device model is not available here:", reason)
        return

    session = fm.LanguageModelSession(instructions="Answer in one or two short sentences.")
    print(await session.respond("What is a haiku?"))


asyncio.run(main())
```

`respond`, `stream_response` và `call` của công cụ đều là `async`, giống như trong gói của Apple. Chạy chúng bằng `asyncio.run`.

Để thay đổi cách mô hình viết, hãy truyền các tùy chọn:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` chọn mục đích sử dụng (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) hoặc hàng rào kiểm soát nới lỏng hơn (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Gắn mô hình vào phiên bằng `fm.LanguageModelSession(model=model)`.

## Hiển thị câu trả lời khi đang viết

`stream_response` trả về câu trả lời trong khi mô hình đang viết. Mỗi giá trị là toàn bộ câu trả lời tính đến lúc đó, không chỉ phần mới:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Truyền phát chỉ trả về văn bản. Nhấn Ctrl+C để dừng: mô hình cũng sẽ dừng trong ứng dụng.

## Câu trả lời có kiểu dữ liệu với @generable

Mô tả câu trả lời dưới dạng một lớp, và mô hình sẽ điền vào đó. `fm.guide` cho biết từng trường là gì và giới hạn giá trị của nó:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` cũng nhận `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` và `regex`. Nếu không dùng lớp, hãy truyền `schema=` (một `fm.GenerationSchema`) hoặc `json_schema=` (một dict). Khi đó bạn nhận được `fm.GeneratedContent`; đọc một trường bằng `content.value(str, for_property="name")`.

## Công cụ mô hình có thể gọi

Công cụ là một hàm trong script của bạn mà mô hình gọi trong khi trả lời, cho những thông tin mà nó không thể biết:

```python
@fm.generable("Which city")
class CityArguments:
    city: str = fm.guide("The city's name")


class LocalTime(fm.Tool):
    name = "local_time"
    description = "The current time in a city"

    @property
    def arguments_schema(self) -> fm.GenerationSchema:
        return CityArguments.generation_schema()

    async def call(self, args: fm.GeneratedContent) -> str:
        city = args.value(str, for_property="city")
        times = {"tokyo": "21:30", "paris": "13:30"}
        return f"It is {times.get(city.lower(), '12:00')} in {city}."


session = fm.LanguageModelSession(tools=[LocalTime()])
print(await session.respond("What time is it in Tokyo right now?"))
```

Nếu `call` ném ra ngoại lệ, mô hình nhận được "Tool error: " kèm thông báo lỗi rồi tiếp tục.

## Một cuộc hội thoại

Một phiên sẽ ghi nhớ những gì đã nói, vì vậy câu hỏi tiếp theo có thể tiếp nối câu trước:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Một phiên xử lý từng yêu cầu một. Yêu cầu thứ hai sẽ đợi cho đến khi yêu cầu đầu tiên xong. Hãy dùng một phiên cho mỗi cuộc hội thoại.

## Lưu cuộc hội thoại và tiếp tục sau

`session.transcript` lưu toàn bộ cuộc hội thoại. Lưu nó dưới dạng JSON và mở lại một phiên mới từ đó sau:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Bản ghi lưu trên Mac cũng dùng được, và ngược lại.

## Toàn bộ ví dụ

Cove đi kèm ví dụ này dưới dạng script chạy được ngay: chọn **File › Open Examples**, mở thư mục `cove-sdk` rồi chọn `apple_foundation_models.py`. Script này hỏi một câu, truyền phát câu trả lời, tạo câu trả lời có kiểu dữ liệu, gọi một công cụ và lưu cuộc hội thoại. Xem [Ví dụ](examples.md).

## Khác biệt so với Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Cài đặt | Tích hợp sẵn | Tích hợp sẵn. `pip install apple-fm-sdk` báo đã cài đặt | `pip install apple-fm-sdk`, biên dịch thư viện Swift của Apple |
| Hình ảnh (`fm.ImageAttachment`) | Hoạt động trên iOS 27 | Ném `fm.ImagePromptError` (cũng là `NotImplementedError`) nhắc dùng `python3` | Hoạt động trên macOS 27 |
| `model.variant` | Trên iOS 27 | Luôn là `None` | Như tài liệu của Apple |
| `token_count` | iOS 26.4 trở lên | iOS 26.4 trở lên | Như tài liệu của Apple |
| Mọi thứ khác | Hoạt động | Hoạt động | Hoạt động |

"Mọi thứ khác" nghĩa là: `SystemLanguageModel` với `is_available`, `context_size` và `token_count`; `LanguageModelSession` với `respond` (văn bản, `generating=`, `schema=`, `json_schema=`, `options=`) và `stream_response`; bản ghi hội thoại; công cụ; `@fm.generable` và `fm.guide`; cùng mọi lớp lỗi. Điều gì Cove không làm được sẽ ném lỗi báo rõ. Nó không bao giờ giả vờ chạy được.

Trong `python3-linux`, ứng dụng sẽ đóng phiên nếu không ai dùng trong 10 phút, và tối đa 16 phiên được mở cùng lúc. Import bản sao của Cove bên ngoài Cove sẽ ném `ImportError` và nhắc chạy `pip install apple-fm-sdk` trên Mac.

## Lỗi

Các lỗi đều là của Apple, trên cả hai bản Python. Tất cả đều là `fm.FoundationModelsError`; lỗi xảy ra khi mô hình đang trả lời cũng là `fm.GenerationError`:

```python
try:
    print(await session.respond("Summarize this chapter: ..."))
except fm.ExceededContextWindowSizeError:
    print("The conversation is too long. Start a new session.")
except fm.GuardrailViolationError:
    print("The model will not answer this.")
except fm.FoundationModelsError as error:
    print("The model failed:", error)
```

Các lỗi khác: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` và `fm.InvalidGenerationSchemaError`.

Một phiên chứa được `model.context_size` token. `await model.token_count(prompt)` cho biết một prompt tốn bao nhiêu token. Nó cũng đếm `instructions=`, schema, danh sách công cụ hoặc bản ghi hội thoại.

## Từ Node và terminal

`apple_fm_sdk` chỉ dành cho Python. Node và `cove call` có cùng các tính năng thông qua các phương thức phiên mà bản sao của Cove xây dựng trên đó: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) và [close](reference/ai.md#ai.local.session.close), cùng [ai.local.countTokens](reference/ai.md#ai.local.countTokens) để đếm token. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) cũng trả về `contextSize`.

```js
import { ai } from 'cove';

const { id } = await ai.local.session.create({ instructions: 'Answer in one sentence.' });
const { requestId } = await ai.local.session.respond({ id, prompt: 'What is a haiku?' });
let event;
do {
  event = await ai.local.session.next({ id, requestId });
} while (event?.type !== 'done');
console.log(event.content);
await ai.local.session.close({ id });
```

Với một câu hỏi đơn lẻ, [ai.local.generate](reference/ai.md#ai.local.generate) đơn giản hơn.

## Khi có sự cố

- **`is_available()` trả về `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: bật Apple Intelligence trong Cài đặt › Apple Intelligence & Siri. `MODEL_NOT_READY`: mô hình vẫn đang tải; giữ thiết bị kết nối Wi-Fi và nguồn điện, rồi thử lại sau. `DEVICE_NOT_ELIGIBLE`: thiết bị này không chạy được mô hình, hoặc iOS cũ hơn bản 26.
- **Trên trình mô phỏng.** Trình mô phỏng không có mô hình. Hãy dùng iPhone hoặc iPad thật.
- **`token_count` bị lỗi.** Cần iOS 26.4 trở lên. Hãy cập nhật iOS.
- **`ImagePromptError` trong `python3-linux`.** Chạy script bằng `python3`, hỗ trợ hình ảnh trên iOS 27.
- **`ImportError` trên Mac.** Bản sao của Cove chỉ chạy trong Cove. Trên Mac, chạy `pip install apple-fm-sdk` để cài gói của Apple.

Xem thêm các lỗi bằng ngôn ngữ dễ hiểu: [Khi có sự cố](troubleshooting.md).

# بسته Python اپل (apple_fm_sdk)

`apple_fm_sdk` بسته رسمی Python اپل برای مدل درون‌دستگاهی آن است؛ همان مدلی که پشت Apple Intelligence قرار دارد. روی Mac آن را با `pip install apple-fm-sdk` نصب می‌کنید. Cove تنها جایی است که این بسته روی iPhone و iPad اجرا می‌شود. این بسته به‌صورت داخلی در برنامه وجود دارد، بنابراین `import apple_fm_sdk` بدون نیاز به هیچ نصبی کار می‌کند و اسکریپتی که روی Mac نوشته‌اید بدون تغییر در Cove اجرا می‌شود.

این بسته از همان مدل [`cove.ai.local`](reference/ai.md#ai.local.generate) استفاده می‌کند. برای یک پرسش سریع، `cove.ai.local.generate` کوتاه‌تر است و در Python، Node و ترمینال کار می‌کند. از `apple_fm_sdk` برای مکالمه‌ها، پاسخ‌هایی که هم‌زمان با نوشته شدن نمایش داده می‌شوند، ابزارهایی که مدل می‌تواند فراخوانی کند، پاسخ‌های تایپ‌شده و کدی که با Mac به اشتراک می‌گذارید استفاده کنید.

## آنچه نیاز دارید

- سیستم‌عامل iOS 26 یا جدیدتر، روی iPhone یا iPad که از Apple Intelligence پشتیبانی می‌کند.
- روشن بودن Apple Intelligence در Settings › Apple Intelligence & Siri و دانلود شدن مدل. دانلود هنگام روشن کردن آن آغاز می‌شود.
- یک دستگاه واقعی. شبیه‌ساز این مدل را ندارد.
- `token_count` به iOS 26.4 یا جدیدتر نیاز دارد.

هیچ مجوزی درخواست نمی‌شود. همه‌چیز به‌صورت آفلاین، رایگان و روی خود دستگاه اجرا می‌شود.

Cove دو نسخه Python دارد و هر دو این بسته را دارند. کد شما در هر دو یکسان است:

- `python3` در ترمینال و دکمه Run در ویرایشگر، از Cove Python (CPython 3.14 داخل برنامه) استفاده می‌کنند. این نسخه بسته خود اپل را بدون تغییر دارد.
- `python3-linux` نسخه Python دبیان (Debian) در Linux داخل Cove است. این نسخه کپی Cove از بسته را با همان نام‌ها، آرگومان‌ها، نتایج و خطاها دارد. چند مورد تفاوت دارد: به [تفاوت‌ها با Mac](#differences-from-the-mac) مراجعه کنید.

## یک پرسش و یک پاسخ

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

`respond`، `stream_response` و متد `call` یک ابزار، مانند بسته اپل `async` هستند. آن‌ها را با `asyncio.run` اجرا کنید.

برای تغییر نحوه نوشتن مدل، گزینه‌ها را ارسال کنید:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` یک مورد استفاده (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) یا محدودیت‌های آزادتر (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) را انتخاب می‌کند. مدل را با `fm.LanguageModelSession(model=model)` به نشست بدهید.

## نمایش پاسخ هم‌زمان با نوشته شدن

`stream_response` پاسخ را هم‌زمان با نوشتن مدل برمی‌گرداند. هر مقدار کل پاسخ تا آن لحظه است، نه فقط بخش جدید:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

استریم فقط متن می‌دهد. برای توقف Ctrl+C را بزنید: مدل در برنامه نیز متوقف می‌شود.

## پاسخ‌های تایپ‌شده با @generable

پاسخ را به‌عنوان یک کلاس توصیف کنید تا مدل آن را پر کند. `fm.guide` مشخص می‌کند هر فیلد چیست و مقادیر آن را محدود می‌کند:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` همچنین `anyOf`، `constant`، `count`، `element`، `max_items`، `maximum`، `min_items`، `minimum` و `regex` را می‌پذیرد. بدون کلاس، `schema=` (یک `fm.GenerationSchema`) یا `json_schema=` (یک dict) ارسال کنید. در این صورت یک `fm.GeneratedContent` دریافت می‌کنید؛ یک فیلد را با `content.value(str, for_property="name")` بخوانید.

## ابزارهایی که مدل می‌تواند فراخوانی کند

ابزار، تابعی در اسکریپت شماست که مدل هنگام پاسخ دادن برای چیزهایی که نمی‌تواند بداند فراخوانی می‌کند:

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

اگر `call` استثنا بدهد، مدل پیام "Tool error: " و متن خطا را دریافت می‌کند و ادامه می‌دهد.

## یک مکالمه

یک نشست آنچه گفته شده را به خاطر می‌سپارد، بنابراین پرسش بعدی می‌تواند بر پایه پرسش قبلی باشد:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

یک نشست در هر لحظه به یک درخواست پاسخ می‌دهد. درخواست دوم تا پایان درخواست اول منتظر می‌ماند. برای هر مکالمه از یک نشست جداگانه استفاده کنید.

## ذخیره مکالمه و ادامه آن در زمان دیگر

`session.transcript` کل مکالمه را نگه می‌دارد. آن را به‌صورت JSON ذخیره کنید و بعداً نشست جدیدی از روی آن شروع کنید:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

رونوشت ذخیره‌شده روی Mac نیز کار می‌کند و برعکس آن هم همین‌طور است.

## مثال کامل

Cove همراه با این کد به‌صورت یک اسکریپت قابل اجرا ارائه می‌شود: **File › Open Examples** را انتخاب کنید، پوشه `cove-sdk` و سپس `apple_foundation_models.py` را باز کنید. این اسکریپت یک پرسش می‌پرسد، پاسخ را استریم می‌کند، یک پاسخ تایپ‌شده می‌سازد، یک ابزار را فراخوانی می‌کند و مکالمه را ذخیره می‌کند. به [مثال‌ها](examples.md) مراجعه کنید.

## تفاوت‌ها با Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| نصب | داخلی | داخلی. `pip install apple-fm-sdk` می‌گوید قبلاً نصب شده است | `pip install apple-fm-sdk` که کتابخانه Swift اپل را می‌سازد |
| تصاویر (`fm.ImageAttachment`) | در iOS 27 کار می‌کنند | خطای `fm.ImagePromptError` (که یک `NotImplementedError` نیز هست) می‌دهد و می‌گوید از `python3` استفاده کنید | در macOS 27 کار می‌کنند |
| `model.variant` | در iOS 27 | همیشه `None` | مطابق مستندات اپل |
| `token_count` | iOS 26.4 یا جدیدتر | iOS 26.4 یا جدیدتر | مطابق مستندات اپل |
| بقیه موارد | کار می‌کند | کار می‌کند | کار می‌کند |

منظور از «بقیه موارد» این‌هاست: `SystemLanguageModel` با `is_available`، `context_size` و `token_count`؛ `LanguageModelSession` با `respond` (متن، `generating=`، `schema=`، `json_schema=`، `options=`) و `stream_response`؛ رونوشت‌ها؛ ابزارها؛ `@fm.generable` و `fm.guide`؛ و تمام کلاس‌های خطا. کاری که Cove نتواند انجام دهد، خطایی می‌دهد که این موضوع را اعلام می‌کند و هرگز وانمود به کار کردن نمی‌کند.

در `python3-linux`، برنامه نشستی را که ۱۰ دقیقه کسی از آن استفاده نکرده باشد می‌بندد و حداکثر ۱۶ نشست هم‌زمان باز هستند. وارد کردن کپی Cove در خارج از Cove خطای `ImportError` می‌دهد و می‌گوید روی Mac دستور `pip install apple-fm-sdk` را اجرا کنید.

## خطاها

خطاها در هر دو نسخه Python همان خطاهای اپل هستند. همه آن‌ها `fm.FoundationModelsError` هستند؛ خطاهایی که هنگام پاسخ دادن مدل رخ می‌دهند `fm.GenerationError` نیز هستند:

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

سایر خطاها: `fm.AssetsUnavailableError`، `fm.RateLimitedError`، `fm.ConcurrentRequestsError`، `fm.RefusalError`، `fm.UnsupportedLanguageOrLocaleError`، `fm.UnsupportedGuideError`، `fm.DecodingFailureError` و `fm.InvalidGenerationSchemaError`.

یک نشست `model.context_size` توکن را نگه می‌دارد. `await model.token_count(prompt)` تعداد توکن‌های مصرفی یک پرامپت را می‌گوید. همچنین `instructions=`، یک schema، فهرستی از ابزارها یا یک رونوشت را نیز شمارش می‌کند.

## از Node و ترمینال

`apple_fm_sdk` فقط برای Python است. Node و `cove call` همین امکانات را از متدهای نشستی که کپی Cove بر پایه آن‌ها ساخته شده دریافت می‌کنند: [ai.local.session.create](reference/ai.md#ai.local.session.create)، [respond](reference/ai.md#ai.local.session.respond)، [next](reference/ai.md#ai.local.session.next)، [toolResult](reference/ai.md#ai.local.session.toolResult)، [cancel](reference/ai.md#ai.local.session.cancel)، [getTranscript](reference/ai.md#ai.local.session.getTranscript) و [close](reference/ai.md#ai.local.session.close)، همراه با [ai.local.countTokens](reference/ai.md#ai.local.countTokens) برای شمارش توکن‌ها. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) نیز `contextSize` را برمی‌گرداند.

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

برای یک پرسش تکی، [ai.local.generate](reference/ai.md#ai.local.generate) ساده‌تر است.

## وقتی مشکلی پیش می‌آید

- **`is_available()` مقدار `(False, reason)` برمی‌گرداند.** `APPLE_INTELLIGENCE_NOT_ENABLED`: Apple Intelligence را در Settings › Apple Intelligence & Siri روشن کنید. `MODEL_NOT_READY`: مدل هنوز در حال دانلود است؛ دستگاه را به وای‌فای و برق متصل نگه دارید و بعداً دوباره امتحان کنید. `DEVICE_NOT_ELIGIBLE`: این دستگاه نمی‌تواند مدل را اجرا کند یا iOS قدیمی‌تر از ۲۶ است.
- **در شبیه‌ساز.** شبیه‌ساز این مدل را ندارد. از یک iPhone یا iPad واقعی استفاده کنید.
- **`token_count` با خطا مواجه می‌شود.** به iOS 26.4 یا جدیدتر نیاز دارد. iOS را به‌روزرسانی کنید.
- **`ImagePromptError` در `python3-linux`.** اسکریپت را با `python3` اجرا کنید که در iOS 27 تصاویر را می‌پذیرد.
- **`ImportError` روی Mac.** کپی Cove فقط در Cove کار می‌کند. روی Mac دستور `pip install apple-fm-sdk` را اجرا کنید تا بسته اپل را دریافت کنید.

خطاهای بیشتر به زبان ساده: [وقتی مشکلی پیش می‌آید](troubleshooting.md).

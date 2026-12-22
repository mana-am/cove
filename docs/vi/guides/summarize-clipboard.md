# Tóm tắt nội dung bảng nhớ tạm bằng mô hình trên thiết bị

`ai.local.generate` dùng mô hình của Apple trên thiết bị để trả lời yêu cầu. Script có thể đọc nội dung bạn đã sao chép, tóm tắt rồi đưa bản tóm tắt vào bảng nhớ tạm. Mọi bước đều chạy ngay trên thiết bị và không cần mạng.

## Bạn sẽ tạo gì

Sao chép một bài viết hoặc tin nhắn dài rồi chạy script. Hộp thoại hiện bản tóm tắt gồm ba câu. Chạm vào Sao chép để thay nội dung bảng nhớ tạm bằng bản tóm tắt.

## Bạn cần gì

- Thiết bị hỗ trợ Apple Intelligence, chạy iOS hoặc iPadOS 26 trở lên và đã bật Apple Intelligence trong Cài đặt.
- Cove hiển thị trên màn hình để đọc bảng nhớ tạm và mở hộp thoại.
- Script chạy không cần mạng hay khóa API. Dữ liệu luôn ở trên thiết bị.

Mô hình có kích thước nhỏ, phù hợp để tóm tắt, viết lại và trích xuất chi tiết. Các câu hỏi đòi hỏi kiến thức ngoài văn bản có thể vượt quá khả năng của mô hình.

## Kiểm tra xem mô hình có sẵn không

```python
import cove

print(cove.ai.local.get_status())
```

`available` có giá trị true khi dùng được mô hình. Nếu chưa dùng được, `reason` cho biết nguyên nhân, chẳng hạn `os` (hệ điều hành cũ hơn phiên bản 26) hoặc `device`. `detail` cung cấp thông tin cụ thể hơn, như `appleIntelligenceNotEnabled` hoặc `modelNotReady` (mô hình vẫn đang tải). Bạn có thể hiển thị câu thông báo trong `message`.

<a id="in-python"></a>

## Script bằng Python

Lưu script thành `Scripts/summarize.py`.

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` và `cove.copy()` là cách gọi ngắn gọn của `cove.data.clipboard.read()` và `cove.data.clipboard.write()`.
- `ui.alert` trả về chỉ số của nút được chạm, trong đó 0 là nút Sao chép. Nếu bạn đóng hộp thoại mà chưa chọn nút, phương thức trả về `None`.
- Script chỉ giữ 12.000 ký tự đầu. Mô hình chỉ đọc được một lượng văn bản nhất định mỗi lần và sẽ báo lỗi nếu văn bản quá dài.

<a id="in-node"></a>

## Script bằng Node

Lưu script thành `Scripts/summarize.mjs`.

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## Chạy script

Sao chép văn bản, chuyển sang Cove rồi chạm vào Chạy hoặc nhập lệnh sau trong terminal.

```sh
python3 Scripts/summarize.py
```

Hệ thống có thể hỏi bạn có cho phép Cove dán nội dung từ một ứng dụng khác hay không. Chạm vào Cho phép dán.

## Câu trả lời có cấu trúc

`ai.local.generate_object` (trong Node là `ai.local.generateObject`) trả về dữ liệu theo JSON Schema. Ví dụ sau trích xuất danh sách việc cần làm từ một tin nhắn.

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

Câu trả lời luôn tuân theo cấu trúc đã cho. `description` của từng thuộc tính hướng dẫn mô hình điền nội dung.

## Lỗi thường gặp

- `capability-unavailable` cho biết mô hình hiện không dùng được. Gọi `ai.local.getStatus()` để xem lý do.
- `needs-foreground` xuất hiện vì bảng nhớ tạm và hộp thoại cần Cove trên màn hình. Nếu chạy từ nút tiện ích hoặc phím tắt chạy nền, hãy truyền văn bản qua đầu vào của phím tắt và gửi bản tóm tắt bằng thông báo.
- `invalid-input` xuất hiện khi yêu cầu và câu trả lời quá dài so với giới hạn của mô hình, hoặc văn bản dùng ngôn ngữ chưa được hỗ trợ (`status["languages"]` liệt kê các ngôn ngữ được hỗ trợ).

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Bước tiếp theo

- Chạy thử các ví dụ trong thư mục `cove-sdk` ở mục Ví dụ của Cove. `web_summary.mjs` tóm tắt trang web hoặc giải thích vì sao mô hình chưa dùng được. `clipboard.mjs` chỉnh lại văn bản đã sao chép.
- Dịch bản tóm tắt ngoại tuyến bằng [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Đọc to bản tóm tắt bằng `cove.speak(text=summary)`.
- Để tóm tắt trang web, xem [Lưu trang web dưới dạng Markdown](save-web-page.md).

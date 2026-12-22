# Chạy script từ Phím tắt và liên kết

Các tác vụ của Cove trong Phím tắt chạy script Python, Node hoặc shell mà không cần mở Cove. `shortcuts.getInput` và `shortcuts.setOutput` nhận và trả văn bản. `shortcuts.run` gọi phím tắt từ script, còn liên kết `cove://run` khởi chạy script từ bất kỳ đâu.

## Các tác vụ của Cove trong Phím tắt

| Tác vụ | Công dụng |
| --- | --- |
| **Chạy mã Python** | Chạy mã bạn nhập bằng Cove Python mà không mở Cove. Đối số được đưa vào `sys.argv[1:]`. Trả về nội dung mã đã in. |
| **Chạy script Python** | Chạy tệp `.py` trong thư mục Cove, chẳng hạn `Scripts/report.py`, mà không mở Cove. Đối số được đưa vào `sys.argv[1:]`. |
| **Chạy lệnh shell** | Chạy lệnh trong môi trường Linux của Cove, tại thư mục Cove, mà không mở ứng dụng. Dữ liệu được chuyển vào đầu vào chuẩn. Dùng cho Node (`node Scripts/tool.mjs`), Bash và các ngôn ngữ khác. |
| **Chạy lệnh trong Cove** | Mở Cove và chạy lệnh trong một terminal mới để bạn xem đầu ra. |

Tất cả các tác vụ đều dùng được trong tự động hóa cá nhân và với Siri. Với ba tác vụ đầu, bạn có thể bật Dừng nếu thất bại để phím tắt dừng khi script thoát do lỗi.

## Đầu vào và đầu ra

`shortcuts.getInput()` trả về văn bản phím tắt truyền vào lần chạy này qua mục Đầu vào của **Chạy lệnh shell**. Nếu lần chạy không bắt đầu từ Phím tắt, phương thức trả về `None` (Node trả về `null`). Với các tác vụ Python, hãy truyền văn bản qua mục Đối số và đọc `sys.argv`.

`shortcuts.setOutput` đặt kết quả mà tác vụ trả về. Khi dùng phương thức này, kết quả lấy từ giá trị bạn đặt. Văn bản được giữ nguyên, còn danh sách và đối tượng được chuyển thành văn bản JSON. Phương thức trả về false nếu lần chạy không bắt đầu từ Phím tắt.

Ví dụ dưới đây dùng **Chạy lệnh shell** với lệnh `python3 Scripts/words.py` và văn bản trong mục Đầu vào.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Phím tắt nhận `{"words": 12, "characters": 64}`. Dùng tác vụ Lấy từ điển từ đầu vào để đọc các giá trị.

Đây là phiên bản Node, chạy bằng lệnh `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bạn cũng có thể dùng lệnh Bash trong terminal.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Những gì chạy được khi không có cửa sổ

Các tác vụ chạy nền ở trên, nút trên tiện ích và liên kết x-callback-url đều chạy script khi Cove đóng.

- Các phương thức không cần giao diện vẫn hoạt động, gồm thông báo, lịch, lời nhắc, danh bạ, tệp, Chuỗi khóa, iCloud, `web.evaluate`, mô hình trên thiết bị và tiện ích.
- Các phương thức cần hiển thị giao diện hoặc cần Cove trên màn hình sẽ báo `needs-foreground`. Các phương thức này gồm `ui.*`, trình chọn, camera, bảng chia sẻ, đọc bảng nhớ tạm, lấy vị trí hiện tại, phản hồi xúc giác và `shortcuts.run`.
- Cove chỉ xin quyền khi đang mở. Hãy chạy script một lần trong Cove và trả lời các yêu cầu cấp quyền trước khi tự động hóa.
- Ứng dụng chạy nền có ít bộ nhớ hơn. Hệ thống có thể dừng script cần nhiều bộ nhớ, chẳng hạn script dùng mảng NumPy lớn hoặc bảng Pandas lớn. Hãy dùng **Chạy lệnh trong Cove** cho các script này.

Bạn có thể kiểm tra trước khi chạy. `cove.app.capabilities.get()["methods"]["ui.alert"]` trả về `{"available": false, "reason": "needs-foreground"}` khi không có cửa sổ.

## Chạy phím tắt từ script

`shortcuts.run` mở ứng dụng Phím tắt, chạy phím tắt có tên khớp chính xác, rồi quay lại Cove và trả kết quả của phím tắt dưới dạng văn bản. Cove phải đang hiển thị trên màn hình.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Phương thức trả về `None` (`null`) nếu phím tắt không trả kết quả hoặc bạn dừng nó. Nếu Phím tắt không quay lại Cove sau `timeout` giây (mặc định là 300), phương thức báo lỗi `timeout`. `shortcuts.open(name="Log Water")` chỉ hiển thị phím tắt.

## Khởi chạy script bằng liên kết

Bất kỳ ứng dụng, trang web hoặc phím tắt nào (qua tác vụ Mở URL) đều có thể chạy script trong thư mục Cove bằng liên kết sau.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` là đường dẫn tuyệt đối hoặc tương đối tính từ thư mục Cove. Hỗ trợ Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby và script shell.
- Mỗi `arg` tương ứng với một đối số (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` truyền văn bản vào `cove.context["input"]`.
- Cove mở ứng dụng và chạy script trong một terminal mới. Lần đầu, Cove cho bạn chọn Chạy, Luôn cho phép hoặc Hủy. Trang web nào cũng có thể mở liên kết kiểu này, nên chỉ cấp quyền cho script bạn tin tưởng.

Để chạy script và nhận lại kết quả mà không cần mở terminal, hãy dùng dạng x-callback-url.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Nếu script kết thúc với mã 0, Cove mở `x-success` kèm `result=<what it printed>`. Với mã khác, Cove mở `x-error` kèm `errorMessage` và `errorCode`.

## Nguồn khởi chạy

`cove.context` (Python) và `context` (Node) cho script biết nó được khởi chạy bằng cách nào. Giá trị là `{}` khi bạn tự chạy hoặc chạy qua tác vụ Phím tắt (khi đó hãy dùng `shortcuts.getInput()`).

| `source` | Nguồn khởi chạy | Dữ liệu khác trong ngữ cảnh |
| --- | --- | --- |
| `link` | Liên kết `cove://run` | `url`, `input` |
| `x-callback-url` | Liên kết `cove://x-callback-url/run` | `url`, `input` |
| `notification` | Chạm vào thông báo gửi bằng `run` | `notification` chứa `{id, action}` (`open` hoặc ID của nút) |
| `widget` | Nút hoặc script làm mới của tiện ích | `widget` (ID tiện ích), `action` (`button` hoặc `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

Ngữ cảnh cũng có dưới dạng JSON trong biến môi trường `COVE_CONTEXT`, để script shell và các ngôn ngữ khác đọc được.

## Lỗi thường gặp

- Nếu tác vụ không trả kết quả, có thể script không in gì và chưa gọi `setOutput`. Xem mục Lần chạy gần đây trong Cove hoặc tiện ích tương ứng để biết chuyện gì đã xảy ra.
- `needs-foreground` xuất hiện khi script gọi một phương thức cần Cove trên màn hình. Xem danh sách ở trên.
- `permission-denied` cho biết một quyền đã bị từ chối. Bật quyền trong Cài đặt › Ứng dụng › Cove.
- Nếu liên kết không có tác dụng, có thể đường dẫn `script` không tồn tại trong thư mục Cove hoặc bạn đã chạm vào Hủy.

## Bước tiếp theo

- Chạy thử các ví dụ trong thư mục `cove-sdk` ở mục Ví dụ của Cove. `shortcuts_io.sh` minh họa đầu vào và đầu ra của tác vụ Chạy lệnh shell. `run_from_link.py` minh họa cách khởi chạy bằng liên kết `cove://run` và mục Spotlight, cùng dữ liệu trong `cove.context`.
- [Lịch trong ngày gói gọn trong một thông báo buổi sáng](morning-agenda.md) dùng tự động hóa để chạy mỗi sáng.
- [Lưu trang web dưới dạng Markdown](save-web-page.md) dùng phím tắt để chạy từ menu chia sẻ của Safari.
- Xem [Khái niệm](../concepts.md) để tìm hiểu thêm về quyền, chạy nền và lỗi.

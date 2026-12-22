# Cove SDK

Điều khiển iPhone hoặc iPad làm mọi thứ chỉ với vài dòng mã: một lời nhắc mỗi sáng, một tiện ích có nút bấm, hay lấy chữ từ ảnh. Cove SDK được tích hợp sẵn trong Cove. Không cần cài đặt gì thêm, hoạt động ngoại tuyến và dùng giống hệt nhau trên Python, Node cũng như terminal.

## Bạn có thể làm gì

Mỗi mục dưới đây là một hướng dẫn ngắn kèm toàn bộ script, sẵn sàng để sao chép.

- **[Tiện ích có nút bấm](guides/water-widget.md)**: Đếm số ly nước ngay từ Màn hình chính mà không cần mở Cove.
- **[Lịch trình trong ngày qua một thông báo](guides/morning-agenda.md)**: Các sự kiện hôm nay từ lịch của bạn, gửi mỗi sáng.
- **[Lấy chữ từ ảnh](guides/photo-ocr.md)**: Chọn một bức ảnh và sao chép đoạn văn bản bên trong.
- **[Tóm tắt nội dung đã sao chép](guides/summarize-clipboard.md)**: AI trên thiết bị của Apple, miễn phí và riêng tư.
- **[Lưu trang web](guides/save-web-page.md)**: Lưu bất kỳ bài viết nào dưới dạng Markdown gọn gàng.
- **[Safari và Bảng chia sẻ](guides/safari-and-share.md)**: Chạy script người dùng trong Safari và gửi trang web, văn bản hoặc ảnh sang Cove.
- **[Chạy từ Phím tắt hoặc Siri](guides/shortcuts.md)**: Truyền dữ liệu đầu vào và nhận kết quả trả về.
- **[Tôi đang ở đâu, và thời tiết thế nào](guides/location-weather.md)**: Địa chỉ của bạn, dự báo thời tiết và quán cà phê gần đây.
- **[Các ví dụ có sẵn](examples.md)**: Đã có sẵn trên thiết bị của bạn. Mở một ví dụ và nhấn Chạy.

## Script đầu tiên của bạn

Chỉ mất chưa đầy một phút. Mở Cove, tạo một tệp mới tên là `hello.py` (hoặc `hello.mjs` cho Node), rồi dán đoạn mã này vào:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

Nhấn ▶ (Chạy) ở góc trên bên phải trình soạn thảo. Lần đầu tiên, iOS sẽ hỏi Cove có được phép gửi thông báo hay không: chạm vào Cho phép. Một thông báo sẽ xuất hiện và thiết bị của bạn sẽ nói lời chào.

Một lệnh gọi SDK chỉ đơn giản vậy thôi: một tên gọi, như `notify`, và vài giá trị, như tiêu đề. [Bắt đầu](getting-started.md) sẽ đi xa hơn một bước, với một câu hỏi và một câu trả lời.

## Những gì SDK làm được

- Thông báo, tiện ích Màn hình chính, Hoạt động trực tiếp và tìm kiếm Spotlight.
- Lịch, lời nhắc và danh bạ của bạn, vị trí, bản đồ, báo thức và hẹn giờ, thời tiết và Sức khỏe.
- Ảnh và camera, đọc chữ và mã QR, đọc văn bản thành tiếng và nghe, phát và ghi âm thanh.
- Bảng nhớ tạm, Chuỗi khóa cho mật khẩu và khóa, trình chọn tệp và iCloud Drive.
- Cảnh báo, danh sách, trình chọn ngày, xem trước tệp và trang web ngay trên màn hình.
- Phím tắt và Siri, các liên kết chạy script của bạn, cùng AI và dịch thuật trên thiết bị của Apple.

Mọi thứ đều chạy trên thiết bị của bạn. Cove không có máy chủ trung gian: lịch, ảnh và vị trí của bạn không bao giờ rời khỏi iPhone hay iPad trừ khi chính script của bạn gửi chúng đi đâu đó.

## Các thuật ngữ bạn sẽ gặp

- **Phương thức**: một việc mà SDK có thể làm, chẳng hạn `pim.calendar.getEvents` (đọc sự kiện lịch). Phần trước dấu chấm cuối cùng là nhóm của nó: `pim` cho dữ liệu cá nhân, `media` cho ảnh và âm thanh, v.v.
- **Tham số**: giá trị bạn truyền cho một phương thức, chẳng hạn `title` của một thông báo.
- **Quyền**: iOS sẽ hỏi bạn một lần trước khi Cove có thể dùng lịch, ảnh, vị trí và các dữ liệu riêng tư khác. Bạn có thể thay đổi lựa chọn sau trong Cài đặt › Ứng dụng › Cove.
- **JSON**: cách đơn giản để viết dữ liệu dưới dạng văn bản, chẳng hạn `{"title": "Hi"}`. Terminal dùng định dạng này cho tham số và kết quả.
- **Promise và await**: trong Node, một lệnh gọi trả về một Promise, nghĩa là "câu trả lời sẽ có sau một chút". Viết `await` trước lệnh gọi để chờ kết quả.

## Bước tiếp theo

- [Bắt đầu](getting-started.md): những script đầu tiên của bạn bằng Python, Node và terminal, từng bước một.
- [Ví dụ](examples.md): các script có sẵn, công dụng của từng script và cách mở chúng.
- [Khi có sự cố](troubleshooting.md): mọi lỗi được giải thích bằng ngôn ngữ dễ hiểu và cách xử lý.
- [Dùng với trợ lý AI](ai-assistants.md): để ChatGPT, Claude, Codex hoặc Cursor viết script Cove giúp bạn.
- [Khái niệm](concepts.md): cách hoạt động của lệnh gọi, quyền, chạy nền và tệp.
- [Chuyển từ Scriptable](from-scriptable.md): mọi API của Scriptable và cách thay thế tương ứng trong Cove.
- [Chuyển từ Pythonista](from-pythonista.md): các mô-đun của Pythonista trong Cove, những gì hoạt động và những gì không.
- [Gói Python của Apple (apple_fm_sdk)](apple-foundation-models.md): gói chính thức của Apple cho mô hình trên thiết bị, tích hợp sẵn trong Cove: hội thoại, truyền phát trực tiếp và công cụ, dùng chung mã nguồn như trên Mac.
- [Tham chiếu](reference/index.md): mọi phương thức, kèm cách dùng trên Python, Node, terminal và ví dụ.

Để mở tài liệu này từ Cove, hãy chạy **Cove SDK: Open Documentation** từ menu Trợ giúp, hoặc từ Bảng lệnh (danh sách có thể tìm kiếm gồm mọi lệnh của Cove; nhấn ⇧⌘P trên bàn phím). Lệnh này sẽ mở tài liệu trên trang web theo ngôn ngữ của bạn. Một bản tiếng Anh cũng được tích hợp sẵn trong Cove để dùng khi bạn ngoại tuyến.

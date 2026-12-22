# Khi có sự cố xảy ra

Hãy tìm thông báo bạn thấy bên dưới. Mỗi phần giải thích ý nghĩa bằng ngôn từ đơn giản và cách xử lý.

## Tổng quan về các lỗi

Khi một lệnh gọi không hoạt động, tập lệnh của bạn sẽ dừng lại với một lỗi có mã ngắn. Python và Node hiển thị `CoveError`, còn thiết bị đầu cuối in ra `cove: <code>: <message>`.

| Mã | Ý nghĩa | Cách xử lý |
| --- | --- | --- |
| `permission-denied` | Bạn (hoặc người dùng tập lệnh) đã từ chối một quyền. | Bật quyền đó trong Cài đặt › Ứng dụng › Cove. [Xem thêm](#permission-denied) |
| `needs-foreground` | Phương thức cần hiển thị nội dung trên màn hình, nhưng Cove chưa mở. | Mở Cove và chạy tập lệnh tại đó. [Xem thêm](#needs-foreground) |
| `capability-unavailable` | Thiết bị hoặc phiên bản iOS này không hỗ trợ. | Kiểm tra bằng `cove methods`. [Xem thêm](#capability-unavailable) |
| `timeout` | Quá thời gian chờ nên Cove đã dừng lại. | Thử lại hoặc tăng thời gian chờ. [Xem thêm](#timeout) |
| `invalid-input` | Giá trị bạn truyền vào bị thiếu, sai chính tả hoặc sai kiểu dữ liệu. | Đối chiếu với trang của phương thức trong tài liệu tham khảo. [Xem thêm](#invalid-input) |
| `busy` | Một tác vụ khác đang sử dụng tính năng này. | Đợi một chút rồi thử lại. |
| `cancelled` | Chương trình đã dừng lệnh gọi: do Ctrl+C hoặc đã kết thúc trước. | Trong Node, hãy `await` mọi lệnh gọi. |
| `unknown-method` | Phiên bản Cove này không có phương thức đó. | Kiểm tra lại chính tả hoặc cập nhật Cove. |
| `native-error` | iOS báo cáo một sự cố. | Đọc thông báo: nó cho biết iOS đã báo gì. |
| `needs-app` | Tập lệnh đang chạy bên ngoài Cove. | Chạy tập lệnh trong Cove. [Xem thêm](#needs-app) |

Việc chạm vào Hủy trong hộp thoại hoặc bộ chọn không phải là lỗi. Lệnh gọi sẽ trả về `None` trong Python và `null` trong Node, vì vậy hãy kiểm tra giá trị này.

<a id="permission-denied"></a>

## `permission-denied`: bạn đã từ chối quyền

iOS sẽ hỏi một lần trước khi Cove có thể dùng các dữ liệu riêng tư như lịch, lời nhắc, danh bạ, ảnh, vị trí, camera, micro, v.v. Nếu bạn chạm vào Không cho phép, mọi lệnh gọi sau đó đều thất bại với lỗi `permission-denied` và iOS sẽ không hỏi lại nữa.

Để khắc phục, hãy mở ứng dụng Cài đặt, vào **Ứng dụng › Cove** và bật quyền tương ứng lên. Sau đó chạy lại tập lệnh.

> Quyền chỉ được hỏi khi Cove đang mở trên màn hình. Hãy chạy thử tập lệnh mới một lần trong Cove và trả lời các câu hỏi cấp quyền trước khi chạy từ tiện ích hoặc phím tắt.

<a id="terminal-approval"></a>

## Thiết bị đầu cuối hỏi "Allow terminal programs to use …?"

Mọi chương trình Linux đều có thể chạy trong thiết bị đầu cuối của Cove, bao gồm cả các chương trình bạn tự cài đặt. Vì vậy, lần đầu tiên một chương trình đầu cuối đọc một loại dữ liệu riêng tư bằng `cove call` (như lịch của bạn), Cove sẽ hỏi bạn một lần. Câu trả lời của bạn sẽ được lưu lại cho loại dữ liệu đó.

- Tập lệnh Python và Node trong Cove (`python3`, `node`, nút Chạy) không hỏi. Chỉ các chương trình đầu cuối khác mới hỏi.
- Xem các câu trả lời của bạn: `cove call app.terminalAccess.list`.
- Thay đổi quyết định: `cove call app.terminalAccess.reset` sẽ xóa mọi câu trả lời để hỏi lại bạn vào lần sau. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` chỉ xóa một loại.

Nếu bạn chọn không, lệnh gọi sẽ thất bại với lỗi `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove không ở trên màn hình

Một số phương thức hiển thị giao diện: cảnh báo, danh sách, bộ chọn, camera, bảng chia sẻ. Một số phương thức khác cần Cove mở trên màn hình vì lý do khác, chẳng hạn như lấy vị trí hiện tại hoặc đọc bảng nhớ tạm. Chúng chỉ hoạt động khi Cove đang mở.

Các tập lệnh được chạy từ nút tiện ích, tập lệnh làm mới của tiện ích hoặc một tác vụ Phím tắt không mở Cove sẽ chạy mà không có cửa sổ. Khi đó, các phương thức này sẽ thất bại với lỗi `needs-foreground`.

- Thay vào đó, hãy chạy tập lệnh trong Cove bằng nút ▶ hoặc trong thiết bị đầu cuối.
- Trong Phím tắt, hãy dùng **Run Command in Cove**: tác vụ này sẽ mở Cove trước.
- Hoặc kiểm tra trước và thực hiện một thao tác âm thầm hơn, chẳng hạn như gửi thông báo. `app.capabilities.get` cho bạn biết những gì hoạt động được ngay lúc này. Xem [Nền trước và nền sau](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: thiết bị này không thể thực hiện

Phương thức có tồn tại, nhưng thiết bị hoặc phiên bản iOS này không thể thực hiện. Các lý do phổ biến:

- Thiết bị thiếu phần cứng: iPad không thể đọc thẻ NFC hoặc phát rung phản hồi xúc giác, và trình mô phỏng không có camera.
- Phiên bản iOS quá cũ: AI trên thiết bị (`ai.local`), dịch thuật (`ai.translate`) và báo thức (`pim.alarm`) yêu cầu iOS 26 trở lên.
- Một cài đặt đang tắt: AI trên thiết bị cần bật Apple Intelligence trong Cài đặt.
- Không có kết nối mạng: thời tiết và bản đồ cần có internet.

Gõ `cove methods` trong thiết bị đầu cuối để xem mọi phương thức và liệu chúng có hoạt động trên thiết bị này ngay lúc này không. Trong tập lệnh, `app.capabilities.get` trả về danh sách tương tự kèm theo lý do. Các [ví dụ](examples.md) bỏ qua tính năng bị thiếu bằng một thông báo ngắn, bạn có thể tham khảo cách làm đó.

<a id="timeout"></a>

## `timeout`: quá thời gian chờ

Mỗi phương thức đều có giới hạn thời gian để tập lệnh không bao giờ phải đợi mãi mãi. Cảnh báo và bộ chọn đợi bạn tối đa mười phút; hầu hết các lệnh gọi khác là 30 giây. Trang của từng phương thức trong tài liệu tham khảo có ghi rõ giới hạn này.

- Thử lại: mạng chậm hoặc thiết bị đang bận thường là nguyên nhân.
- Trang web (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` và tải xuống iCloud có tham số `timeout`: hãy tăng số giây cho chúng.

<a id="invalid-input"></a>

## `invalid-input`: giá trị không hợp lệ

Một tham số bị thiếu, sai chính tả hoặc sai kiểu dữ liệu (truyền chữ vào nơi cần số). Hãy kiểm tra những điểm sau trước:

- Tên tham số: Python dùng dấu gạch dưới (`start_date`), Node dùng camelCase trong một đối tượng (`{ startDate }`), còn thiết bị đầu cuối dùng tên giống Node, ở dạng JSON.
- Ngày tháng là chuỗi văn bản như `2026-12-15` hoặc `2026-12-15T09:30`.
- Trong thiết bị đầu cuối, hãy đặt JSON trong dấu nháy đơn: `cove call ui.toast '{"text":"Hi"}'`.

Thông báo lỗi sẽ nêu rõ tên tham số. Trang của từng phương thức trong [tài liệu tham khảo](reference/index.md) liệt kê đầy đủ các tham số của nó.

## Thông báo không hiển thị

- Thông báo có thể đang bị tắt đối với Cove. Kiểm tra Cài đặt › Ứng dụng › Cove › Thông báo, hoặc chạy `cove call extension.notification.getStatus`.
- Một chế độ Tập trung, như Không làm phiền hoặc Ngủ, có thể đang ẩn thông báo.
- Thông báo có `delay` hoặc `date` sẽ hiển thị sau. `extension.notification.getPending` liệt kê các thông báo vẫn đang chờ.
- Gửi lại với cùng `id` sẽ thay thế thông báo trước đó thay vì thêm một thông báo mới.

<a id="files"></a>

## Tệp của tôi ở đâu?

Các tệp mà SDK tạo cho bạn, như ảnh bạn đã chọn, bản quét, bản ghi âm và ảnh chụp màn hình trang web, được lưu vào thư mục tên là `Cove SDK` trong thư mục chính của thiết bị đầu cuối: `~/Cove SDK/Photos`, `~/Cove SDK/Scans`, v.v. Các phương thức trả về đường dẫn đầy đủ của từng tệp, và đường dẫn đó dùng được trong Python, Node và thiết bị đầu cuối.

Ứng dụng Tệp không hiển thị thư mục này. Để giữ lại tệp, hãy di chuyển nó vào thư mục của Cove hoặc một dự án, hoặc cho phép người dùng lưu bằng `data.fileExport.save`. Hãy xóa các tệp bạn không còn cần nữa.

Khi truyền đường dẫn tệp cho một phương thức, đường dẫn đầy đủ là an toàn nhất. Đường dẫn tương đối được giải thích trong [Tệp và đường dẫn](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, hoặc "No module named cove"

Mô-đun `cove` chỉ hoạt động bên trong Cove trên iPhone và iPad.

- Trên máy tính, nó không thể hoạt động vì không có thiết bị để giao tiếp. Hãy viết tập lệnh trên máy tính, sau đó chạy trong Cove.
- Đừng chạy `pip install cove` hay `npm install cove`. Đó là các gói trùng tên của người khác. Mô-đun của chính Cove đã có sẵn rồi.
- Trong thiết bị đầu cuối của Cove, `node-linux` của Linux không có mô-đun này (`python3-linux` thì có). Hãy dùng `python3` hoặc `node` của Cove, hoặc dùng `cove call` từ bất kỳ chương trình Linux nào khác.

## Vẫn gặp sự cố?

- Chạy `cove methods` và `cove call app.capabilities.get` rồi xem thông tin về phương thức đó.
- Thử chạy [ví dụ](examples.md) tương ứng. Nếu nó hoạt động, hãy so sánh với tập lệnh của bạn.
- Hỏi chúng tôi: [Hỗ trợ](https://coveide.app/support/).

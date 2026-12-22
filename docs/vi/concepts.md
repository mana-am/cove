# Khái niệm

Trang này giải thích cách Cove SDK hoạt động: một lệnh gọi đi qua đâu, những gì có thể gặp sự cố, cần quyền nào, những gì chạy được ở chế độ nền và tệp được lưu ở đâu. Hãy đọc một lần; các hướng dẫn và tài liệu tham chiếu đều dựa trên nội dung này.

## Cách một lệnh gọi hoạt động

Mỗi phương thức đều có một tên đầy đủ, chẳng hạn như `pim.calendar.getEvents`. Cove lưu giữ một bảng duy nhất gồm các phương thức này. Python, Node và terminal đều gọi đến cùng một bảng đó, nên cùng một phương thức sẽ hoạt động giống nhau ở mọi nơi.

- **Python** (Cove Python: `python3` trong terminal của Cove, nút Chạy, notebook, các tác vụ Phím tắt): `import cove`. Lệnh gọi sẽ đợi cho đến khi hoàn tất rồi trả về kết quả. Tên dùng dấu gạch dưới (`cove.pim.calendar.get_events`) và mọi tham số đều có tên (`start_date="2026-12-15"`). Trong lúc một lệnh gọi đang đợi, các luồng Python khác vẫn tiếp tục chạy.
- **Node** (Cove Node: `node` trong terminal của Cove và nút Chạy): `import { pim } from 'cove'` hoặc `const { pim } = require('cove')`. Lệnh gọi trả về một Promise. Tên dùng kiểu camelCase và các tham số nằm trong một đối tượng duy nhất (`{ startDate: '2026-12-15' }`).
- **Terminal**: `cove call <method> '<json>'` in kết quả dưới dạng JSON, sẵn sàng cho `jq`; khi kết quả là null (do Hủy hoặc không tìm thấy gì), lệnh không in gì cả, nên `[ -z "$answer" ]` sẽ cho bạn biết. Lệnh này hoạt động từ bất kỳ ngôn ngữ nào và bất kỳ chương trình Linux nào. Lệnh thoát với mã 0 khi thành công, 1 khi thất bại, 2 khi sai tên phương thức hoặc tham số, và 130 sau khi nhấn Ctrl+C. Hai lệnh ngắn gọn: `cove notify "Title" "Text"` và `cove methods`.

Tham số và kết quả đều là JSON, một cách đơn giản để viết dữ liệu dưới dạng văn bản: chuỗi, số, true và false, danh sách và đối tượng. Ngày tháng là văn bản ISO 8601, chẳng hạn `2026-12-15` hoặc `2026-12-15T09:30` (giờ địa phương không kèm múi giờ).

Các phương thức được dùng nhiều nhất có tên rút gọn trong Python và Node: `cove.notify`, `cove.speak`, `cove.copy` và `cove.paste`.

Mô-đun `cove` đi kèm sẵn với Cove và luôn khớp với phiên bản ứng dụng. Đừng chạy `pip install` hay `npm install` cho gói có tên `cove`; dù sao thì bản của chính Cove cũng được tìm thấy trước. Nếu Cove của bạn mới hơn một phương thức bạn cần trong mô-đun, hãy gọi bằng tên: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` trong Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` trong Node.

Mô-đun này chỉ hoạt động bên trong Cove trên iPhone và iPad (`python3`, `python3-linux` và `node` của Cove). Trên máy tính, hoặc trong `node-linux` của Linux, nó sẽ báo lỗi `needs-app`. Các chương trình Linux khác có thể dùng `cove call`.

<a id="errors"></a>

## Lỗi

Một lệnh gọi không thành công sẽ ném ra `cove.CoveError` trong Python và `CoveError` trong Node. Trong terminal, `cove call` in ra `cove: <code>: <message>`. Lỗi có `code`, thông báo và `retryable`, cho biết việc thử lại sau đó có thể thành công hay không.

| Mã | Điều gì đã xảy ra | Có thể thử lại |
| --- | --- | --- |
| `permission-denied` | Người dùng không cho phép (quyền hệ thống hoặc quyền truy cập terminal). | không |
| `needs-foreground` | Cần Cove mở trên màn hình, nhưng Cove đang không mở (nút tiện ích, Phím tắt chạy ở chế độ nền). | có |
| `capability-unavailable` | Thiết bị hoặc hệ thống này không thể thực hiện: không có camera, iOS cũ hơn, Apple Intelligence đang tắt, không có mạng. | không |
| `invalid-input` | Thiếu tham số, sai kiểu dữ liệu hoặc giá trị không hợp lệ. | không |
| `busy` | Một thứ khác đang sử dụng tính năng đó ngay lúc này. | có |
| `timeout` | Mất nhiều thời gian hơn mức phương thức cho phép. Cove đã dừng lệnh gọi. | có |
| `cancelled` | Chương trình đã dừng lệnh gọi: nhấn Ctrl+C hoặc chương trình kết thúc trước. | không |
| `unknown-method` | Không có phương thức này trong phiên bản Cove hiện tại. Hãy cập nhật Cove hoặc kiểm tra lại tên. | không |
| `native-error` | iOS đã báo lỗi. Thông báo cho biết lỗi đó là gì. | không |
| `needs-app` | Mô-đun đang chạy bên ngoài Cove. | không |

Cách xử lý từng lỗi bằng lời dễ hiểu: [Khi có sự cố xảy ra](troubleshooting.md).

Việc người dùng hủy không phải là lỗi. Khi ai đó chạm vào Hủy trong hộp thoại, đóng trình chọn hoặc bảng chia sẻ, lệnh gọi trả về `None` trong Python và `null` trong Node. Hãy luôn kiểm tra giá trị này.

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## Hủy bằng Ctrl+C

Nhấn Ctrl+C trong terminal khi một lệnh gọi đang đợi thì lệnh gọi đó cũng bị hủy: hộp thoại đang mở sẽ đóng, giọng đọc dừng lại, trang web ngừng tải. Trong Python, bạn nhận được `KeyboardInterrupt` như bình thường. `cove call` thoát với mã 130. Khi một chương trình Node kết thúc, các lệnh gọi chưa hoàn tất của nó sẽ bị hủy.

Mỗi phương thức cũng có giới hạn thời gian. Khi hết giờ, Cove hủy lệnh gọi và lệnh thất bại với lỗi `timeout`. Hộp thoại và trình chọn đợi tối đa mười phút; hầu hết các lệnh gọi khác là 30 giây. Tài liệu tham chiếu liệt kê giới hạn của từng phương thức.

## Quyền

Các phương thức đọc dữ liệu cá nhân hoặc sử dụng phần cứng cần quyền hệ thống trong lần đầu tiên: Lịch, Lời nhắc, Danh bạ, Vị trí, Ảnh, Camera, Micrô, Nhận dạng giọng nói, Thông báo, Chuyển động & Thể chất, Bluetooth, Sức khỏe và Báo thức. Tài liệu tham chiếu cho biết mỗi phương thức cần quyền nào.

- Lần gọi đầu tiên sẽ hiển thị lời nhắc hệ thống. Hãy thực hiện lần gọi đầu tiên đó khi Cove đang mở trên màn hình, chẳng hạn bằng cách chạy tập lệnh một lần từ trình soạn thảo.
- Nếu người dùng từ chối, các lệnh gọi sẽ thất bại với lỗi `permission-denied`. Người dùng có thể thay đổi trong Cài đặt › Ứng dụng › Cove.
- Một số nhóm có phương thức chỉ dùng để xin quyền, chẳng hạn `pim.calendar.requestAccess`. Bạn không cần dùng nó: bất kỳ lệnh gọi nào cũng sẽ tự hỏi khi cần.

Các tập lệnh trong Cove là của bạn, nên Cove không hỏi lại cho từng tập lệnh. iOS quyết định một lần cho toàn bộ Cove.

### Phê duyệt một lần của terminal

Bất kỳ chương trình Linux nào cũng có thể chạy trong terminal của Cove, bao gồm cả các gói bạn đã cài đặt. Vì vậy, lần đầu tiên một chương trình terminal (`cove call` hoặc chương trình gọi nó) đọc một loại dữ liệu cá nhân, chẳng hạn như lịch hoặc vị trí của bạn, Cove sẽ hỏi: "Allow terminal programs to use calendar?". Câu trả lời của bạn được lưu cho loại dữ liệu đó.

- Chương trình trong Cove Python và Cove Node (`python3`, `node`, nút Chạy) không cần bước này; chỉ các chương trình terminal khác mới cần.
- Xem các câu trả lời của bạn bằng `cove call app.terminalAccess.list`. Xóa chúng bằng `cove call app.terminalAccess.reset` để được hỏi lại.
- Nếu bạn đã từ chối, lệnh gọi thất bại với `permission-denied`. Câu hỏi cần Cove hiển thị trên màn hình; nếu không, lệnh gọi thất bại với `needs-foreground`.

<a id="foreground-and-background"></a>

## Tiền cảnh và nền

Một số phương thức hiển thị nội dung trên màn hình: hộp thoại, danh sách, trình chọn, bảng chia sẻ, camera, xem trước tệp. Một số phương thức khác cần Cove trên màn hình vì lý do khác, chẳng hạn như lấy vị trí hiện tại. Chúng chỉ hoạt động khi Cove đang mở trên màn hình.

Tập lệnh cũng có thể chạy không cần cửa sổ: từ một tác vụ Phím tắt không mở Cove, từ một nút trên tiện ích màn hình chính, hoặc từ tập lệnh làm mới của tiện ích. Ở đó, các phương thức trên sẽ thất bại với lỗi `needs-foreground`. Mọi thứ khác vẫn hoạt động: thông báo, lịch (sau khi đã cấp quyền), ghi vào bảng nhớ tạm, Chuỗi khóa, tệp, trang web chạy ẩn, tiện ích.

Hãy kiểm tra trước khi gọi. `app.capabilities.get` trả về cho mọi phương thức thông tin liệu nó có thể dùng được ngay lúc này ở đây hay không, và nếu không thì vì sao:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Lý do có thể là `device` (thiết bị này không có tính năng đó), `os` (cần iOS mới hơn), `needs-foreground` (Cove không ở trên màn hình) hoặc `entry` (cách chạy này không thể dùng phương thức đó). Từ terminal, `cove methods` hiển thị cùng danh sách đó.

<a id="files-and-paths"></a>

## Tệp và đường dẫn

Các tệp mà SDK tạo cho bạn sẽ đi vào `~/Cove SDK/<kind>`: thư mục Cove SDK trong thư mục chính của terminal (`~`), nơi mà Linux luôn có bất kể trình soạn thảo đang mở thư mục nào. Thư mục này nằm bên trong ứng dụng nên ứng dụng Tệp không hiển thị nó: để giữ một tệp, hãy chuyển nó vào thư mục của Cove hoặc một dự án, hoặc để người dùng lưu bằng `data.fileExport.save`. Ví dụ:

- `Photos`: ảnh bạn đã chọn, hoặc những ảnh mới nhất từ thư viện của bạn.
- `Camera`: ảnh và video bạn đã chụp/quay.
- `Scans`: các trang tài liệu đã quét.
- `Imports`: các tệp bạn đã chọn bằng trình chọn tệp hệ thống.
- `Clipboard`: hình ảnh từ bảng nhớ tạm.
- `Recordings`: âm thanh bạn đã ghi âm.

Ảnh chụp màn hình trang web (`web.screenshot`) cũng có một thư mục ở đó. Các phương thức trả về đường dẫn đầy đủ của từng tệp. Cùng một đường dẫn đó hoạt động trong Cove Python, Cove Node và terminal, bất kể bạn đang mở thư mục nào. Hãy di chuyển hoặc xóa các tệp này khi không còn cần đến nữa.

Khi bạn truyền một đường dẫn tệp cho phương thức:

- Đường dẫn đầy đủ là an toàn nhất: `os.path.abspath("notes.txt")` trong Python, `path.resolve('notes.txt')` trong Node.
- Các tham số có kiểu `path` trong tài liệu tham chiếu coi đường dẫn tương đối là tính từ thư mục hiện tại của chương trình (thư mục hiện tại của terminal đối với `cove call`).
- Các tham số tệp khác đọc đường dẫn tương đối tính từ thư mục của Cove (Documents), chẳng hạn `Scripts/water.py`. Tập lệnh được gọi từ nút tiện ích, thông báo hoặc liên kết `cove://run` cũng hoạt động theo cách tương tự.
- Từ terminal, tệp phải nằm trong một thư mục mà Cove đã mở (như thư mục riêng của Cove hoặc một dự án bạn đã mở), chứ không chỉ nằm bên trong Linux (như `/tmp`). Thư mục chính `~` cũng dùng được, đó là nơi chứa các tệp nêu trên.

## Nơi một lần chạy bắt nguồn

Tập lệnh của bạn có thể được khởi chạy từ bên ngoài trình soạn thảo: một liên kết, một nút trên tiện ích màn hình chính, một thông báo được chạm vào, hoặc Phím tắt. Tập lệnh biết được mình bắt đầu từ đâu qua `cove.context` (Python) hoặc `context` (Node). Thông tin này được đọc từ biến môi trường `COVE_CONTEXT`, nên các chương trình viết bằng ngôn ngữ khác cũng đọc được. Khi bạn tự chạy tập lệnh thủ công, giá trị này trống.

| `source` | Được khởi chạy bởi | Các trường khác |
| --- | --- | --- |
| `link` | một liên kết `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | một liên kết `cove://x-callback-url/run?script=...` từ ứng dụng khác | `url`, `input` |
| `notification` | chạm vào một thông báo được gửi kèm `run` | `notification`: `{ id, action }` |
| `widget` | nút của một tiện ích, hoặc tập lệnh làm mới của nó | `widget`, `action` (`button` hoặc `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Liên kết:

- `cove://run?script=Scripts/report.py&arg=today` chạy tập lệnh trong một terminal mới để bạn xem được kết quả đầu ra. Lặp lại `arg` cho các đối số tiếp theo; chúng được truyền vào dưới dạng `sys.argv[1:]` hoặc `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` chạy tập lệnh không cần cửa sổ và mở `x-success` kèm `result=<output>` (`x-error` kèm `errorMessage=` khi thất bại). Các ứng dụng hỗ trợ x-callback-url đều có thể dùng.
- Lần đầu tiên một liên kết trỏ tới một tập lệnh, Cove sẽ hỏi có muốn chạy hay không. Chọn "Always Allow" để ghi nhớ tập lệnh đó.

Từ Phím tắt, các tác vụ của Cove gồm Run Shell Command, Run Python Code và Run Python Script sẽ khởi chạy tập lệnh của bạn mà không cần mở Cove. Tập lệnh đọc dữ liệu đầu vào của phím tắt bằng `shortcuts.getInput` và đặt kết quả cho tác vụ bằng `shortcuts.setOutput`. Xem thêm [hướng dẫn Phím tắt](guides/shortcuts.md).

## Kiểm tra những gì hoạt động

- `cove methods` trong terminal liệt kê mọi phương thức và cho biết hiện có dùng được hay không.
- `app.capabilities.get` cung cấp thông tin tương tự trong tập lệnh, kèm phiên bản SDK và phiên bản hệ thống.
- Mỗi mục trong tài liệu tham chiếu phương thức đều ghi rõ nơi hoạt động, quyền cần thiết, giới hạn thời gian và phiên bản Cove đã bổ sung phương thức đó.

Dành cho những người trực tiếp phát triển Cove: SDK có bộ tự kiểm tra tại `sdk/tests` trong mã nguồn của Cove. Bộ này chạy mọi phương thức có thể trong Python, Node và terminal trên trình mô phỏng, đồng thời liệt kê các kiểm tra chỉ con người mới thực hiện được.

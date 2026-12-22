# Bắt đầu

Tập lệnh Cove SDK đầu tiên của bạn chỉ mất vài phút: gửi một thông báo và đọc lời chào thành tiếng. Bạn chỉ cần Cove và không cần cài đặt thêm gì khác: mô-đun `cove` (phần của Cove mà tập lệnh giao tiếp) đã được tích hợp sẵn.

## Python

Tạo một tệp có tên `hello.py` trong bất kỳ thư mục nào bạn đang mở trong Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Nhấn ▶ (Chạy) ở góc trên bên phải trình soạn thảo, hoặc gõ `python3 hello.py` trong terminal của Cove. Lần đầu tiên, iOS sẽ hỏi xem Cove có được phép gửi thông báo hay không: chạm vào Cho phép. Sau đó thông báo sẽ xuất hiện và thiết bị của bạn sẽ đọc "Hello from Cove".

Trong Python, mọi lệnh gọi đều chờ cho đến khi hoàn thành rồi mới trả về kết quả. Tên gọi sử dụng dấu gạch dưới và mọi tham số (giá trị bạn truyền vào lệnh gọi) đều được đặt tên: `title="..."`.

### Cove Python và Linux Python

Cove bao gồm hai môi trường Python và mô-đun `cove` hoạt động trong cả hai:

- **Cove Python (`python3`, `pip`, nút ▶ Chạy, notebook và Phím tắt)**: Python 3.14 chạy trực tiếp bên trong ứng dụng. Nó khởi động chỉ trong vài mili giây, hoạt động ngoại tuyến với NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` và `apple_fm_sdk` được tích hợp sẵn, đồng thời cho phép bạn cài đặt các gói thuần Python bằng `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` hoặc `COVE_PYTHON_DISABLE=1`)**: phiên bản Linux Python đầy đủ bên trong môi trường terminal của Cove. Hãy dùng nó khi một gói cần biên dịch C/Rust gốc hoặc các thư viện hệ thống Linux, hoặc khi làm việc với các tệp bên ngoài thư mục của Cove.

## JavaScript và TypeScript

Tạo một tệp có tên `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Nhấn ▶ (Chạy), hoặc gõ `node hello.mjs` trong terminal. Trong Node, mọi lệnh gọi đều trả về một Promise: cách JavaScript báo rằng "kết quả sẽ có sau một chút". Viết `await` trước lệnh gọi để chờ kết quả. Các tham số là một đối tượng duy nhất, `{ title: '...' }`. Phần mở rộng `.mjs` cho phép bạn dùng `await` ở cấp cao nhất của tệp. Trong tệp `.js`, hãy dùng `const { notify } = require('cove')` bên trong một hàm `async`. Bạn thích TypeScript hơn? Hãy đặt tên tệp là `hello.ts`: Cove sẽ chạy trực tiếp tệp đó và trình soạn thảo biết rõ kiểu dữ liệu của mọi phương thức.

## Terminal

Bất kỳ chương trình nào trong terminal của Cove đều có thể dùng SDK với `cove call`, vì vậy nó cũng hoạt động từ Bash, PHP, Ruby và các chương trình Linux:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` nhận tên đầy đủ của phương thức cùng các tham số ở dạng JSON (dữ liệu viết dưới dạng văn bản, chẳng hạn như `{"text":"Hi"}`) và in kết quả ra dạng JSON. Khi không có kết quả (`null`, ví dụ sau khi nhấn Hủy), lệnh sẽ không in gì cả. `cove methods` liệt kê mọi phương thức và cho biết phương thức đó có thể dùng ngay lúc này hay không.

## Hỏi đáp

Các hộp thoại cũng hoạt động theo cách tương tự. Tập lệnh này sẽ hỏi tên bạn và chào bạn:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

Khi bạn chạm vào Hủy, lệnh gọi trả về `None` trong Python và `null` trong Node. Đó không phải là lỗi.

## Khi có sự cố xảy ra

Một lệnh gọi không hoạt động sẽ báo lỗi kèm theo mã lỗi giải thích lý do:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

Các mã phổ biến nhất: `permission-denied` (bạn đã từ chối một quyền; hãy thay đổi trong Cài đặt › Ứng dụng › Cove) và `needs-foreground` (phương thức cần hiển thị nội dung trên màn hình, vì vậy Cove phải đang mở). Xem mọi mã lỗi, được giải thích dễ hiểu kèm cách khắc phục tại: [Khi có sự cố xảy ra](troubleshooting.md).

## Các ví dụ chạy ngay

Cove đi kèm các tập lệnh ví dụ ngắn cho mọi phần của SDK. Chọn **File › Open Examples** trong Cove (hoặc chạm và giữ biểu tượng Cove rồi chọn **Examples & Courses**), mở thư mục `cove-sdk`, mở một tệp và nhấn ▶. Trang [Ví dụ](examples.md) liệt kê tất cả chúng, kèm theo chức năng của từng ví dụ và quyền mà nó có thể yêu cầu.

- `hello_device.py`: gộp các tập lệnh trên vào một tệp: thông tin thiết bị, một lần chạm có phản hồi rung, đọc một câu thành tiếng.
- `dialogs.py`: trường văn bản, danh sách, ngày tháng, cảnh báo và biểu ngữ.
- `notifications.py`: thông báo có các nút để chạy lại tập lệnh khi bạn chạm vào.
- `device_status.sh`: tương tự như trên từ bash, sử dụng `cove call` và `jq`.

Mỗi ví dụ đều xử lý trường hợp thiết bị không có tính năng đó (trình mô phỏng không có camera) bằng một thông báo ngắn, vì vậy bạn có thể chạy tất cả chúng.

## Các bước tiếp theo

- Tạo tiện ích màn hình chính: [Tiện ích uống nước](guides/water-widget.md).
- Nhận lịch trình hôm nay vào mỗi buổi sáng: [Lịch trình buổi sáng](guides/morning-agenda.md).
- Chạy tập lệnh từ Phím tắt hoặc Siri: [Phím tắt](guides/shortcuts.md).
- Giao tiếp với mô hình trên thiết bị của Apple bằng gói Python riêng của Apple, dùng chung mã nguồn như trên máy Mac: [Gói Python của Apple (apple_fm_sdk)](apple-foundation-models.md).
- Để trợ lý AI viết tập lệnh cho bạn: chạy **Cove SDK: Add Instructions for AI to This Project** từ Bảng lệnh, hoặc xem [Sử dụng với trợ lý AI](ai-assistants.md).
- Mở tài liệu này từ Cove: chạy **Cove SDK: Open Documentation** từ Bảng lệnh hoặc menu Trợ giúp. Lệnh này sẽ mở tài liệu trên trang web bằng ngôn ngữ của bạn, hoặc bản sao tiếng Anh tích hợp sẵn trong Cove khi bạn ngoại tuyến.
- Xem mọi phương thức: [Tham chiếu](reference/index.md).

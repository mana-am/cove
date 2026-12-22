# Chuyển từ Scriptable sang

Hầu như mọi API của Scriptable đều có một phương thức tương ứng trong Cove SDK với cùng chức năng, nên phần lớn script có thể chuyển sang chỉ bằng cách đổi tên lệnh gọi; bạn có thể tiếp tục dùng JavaScript (Cove Node) hoặc chuyển sang Python, đồng thời có thêm terminal đầy đủ, npm và pip.

## Những điểm khác biệt chính

- **Hai ngôn ngữ.** Lệnh gọi Python chờ kết quả trả về: `events = cove.pim.calendar.get_events()`. Lệnh gọi Node trả về Promise, giống như trong Scriptable: `await pim.calendar.getEvents()`.
- **Hàm thuần túy, không phải đối tượng.** Thay vì `let a = new Alert(); a.title = ...; await a.presentAlert()`, bạn gọi một phương thức duy nhất với tất cả giá trị của nó: `cove.ui.alert(title=..., actions=[...])`.
- **Hủy không phải là lỗi.** Hộp thoại hoặc bộ chọn bị đóng sẽ trả về `None` (Python) hoặc `null` (Node). Cảnh báo của Scriptable trả về -1.
- **Tiện ích là bố cục.** Scriptable chạy script của bạn để vẽ tiện ích. Trong Cove, script gửi bố cục một lần bằng `extension.widget.set`, và tiện ích hiển thị bố cục đó cho đến lần `set` tiếp theo. Script làm mới hoặc script của nút sẽ gửi bố cục mới. Không có `DrawContext`; hãy tạo hình ảnh bằng Pillow hoặc Matplotlib và đưa vào bố cục dưới dạng tệp ảnh.
- **Tệp là tệp thông thường.** Không có `FileManager`: dùng `open()`, `pathlib`, `fs`. Thư mục của Cove là Trên iPhone của tôi › Cove trong ứng dụng Tệp; iCloud Drive › Cove cũng hoạt động.
- **Lỗi có mã.** Lệnh gọi thất bại sẽ báo `cove.CoveError` (Node: `CoveError`) kèm `code`, chẳng hạn như `permission-denied` hoặc `needs-foreground`. Xem [Khái niệm](concepts.md).

## Mọi API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (các nút, trang hành động) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` có trường văn bản, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (các chế độ `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) để chọn hàng; [ui.showWebPage](reference/ui.md#ui.showWebPage) cho giao diện phong phú hơn |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (được hiển thị) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (tải ẩn, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; viết tắt `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); tệp: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), viết tắt `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | giá trị `recurrence` của `createEvent` và `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), và `group` trong `getContacts` |
| `ContactsContainer` | không khả dụng: danh bạ được lấy từ tất cả tài khoản |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): các nút `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; màu sắc và phông chữ là các giá trị trong bố cục |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | liên kết `cove://run?script=...` và `cove.context` (xem [Chạy script từ Phím tắt và liên kết](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) và `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` hoặc `widget`; `{}` khi bạn tự chạy |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | script chỉ cần kết thúc; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | tệp thông thường trong iCloud Drive › Cove, cùng với [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Không cần thiết trong Cove vì Python và Node đã có sẵn: `Request` (Requests, `fetch`), `FileManager` (tệp), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` và `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` và `Size`: vẽ bằng Pillow hoặc Matplotlib trong Python.

## Cảnh báo

Scriptable:

```js
const alert = new Alert();
alert.title = 'Delete the file?';
alert.addDestructiveAction('Delete');
alert.addCancelAction('Cancel');
const index = await alert.presentAlert();
if (index === 0) console.log('deleted');
```

Cove, Python:

```python
import cove

index = cove.ui.alert(title="Delete the file?", actions=[{"title": "Delete", "style": "destructive"}, {"title": "Cancel", "style": "cancel"}])
if index == 0:
    print("deleted")
```

Cove, Node:

```js
import { ui } from 'cove';

const index = await ui.alert({ title: 'Delete the file?', actions: [{ title: 'Delete', style: 'destructive' }, { title: 'Cancel', style: 'cancel' }] });
if (index === 0) console.log('deleted');
```

Trường văn bản: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` trả về văn bản, hoặc `None` khi Hủy.

## Lịch và lời nhắc

Scriptable:

```js
const events = await CalendarEvent.today([]);
for (const e of events) console.log(e.title);
const r = new Reminder();
r.title = 'Buy milk';
r.dueDate = new Date(2026, 11, 16, 18, 0);
r.save();
```

Cove, Python:

```python
import cove

for e in cove.pim.calendar.get_events():
    print(e["startDate"], e["title"])
cove.pim.reminders.create_reminder(title="Buy milk", due_date="2026-12-16T18:00")
```

Cove, Node:

```js
import { pim } from 'cove';

for (const e of await pim.calendar.getEvents()) console.log(e.startDate, e.title);
await pim.reminders.createReminder({ title: 'Buy milk', dueDate: '2026-12-16T18:00' });
```

`getEvents` không có ngày sẽ trả về bảy ngày tiếp theo tính từ đầu ngày hôm nay. Ngày tháng đều ở dạng văn bản ISO 8601 ở cả hai chiều. Chưa thể tạo lời nhắc lặp lại; sự kiện lặp lại thì có thể (`recurrence`).

## Thông báo

Scriptable:

```js
const n = new Notification();
n.title = 'Stand up';
n.body = 'Time for a walk';
n.setDailyTrigger(15, 0, true);
await n.schedule();
```

Cove, Python:

```python
import cove

cove.notify(title="Stand up", body="Time for a walk", date="2026-12-16T15:00", repeat="daily")
```

Cove, Node:

```js
import { extension } from 'cove';

await extension.notification.send({ title: 'Stand up', body: 'Time for a walk', date: '2026-12-16T15:00', repeat: 'daily' });
```

`actions` thêm tối đa bốn nút; `run` chỉ định một script để chạy khi chạm vào thông báo, và script đó sẽ thấy `{"source": "notification", "notification": {"id", "action"}}` trong `cove.context`. `url` mở một liên kết thay thế.

## Tiện ích

Scriptable:

```js
const w = new ListWidget();
w.backgroundColor = new Color('#E8F4FF');
const t = w.addText('5 of 8 glasses');
t.font = Font.boldSystemFont(18);
w.addSpacer(4);
const d = w.addDate(new Date(Date.now() + 3600 * 1000));
d.applyTimerStyle();
Script.setWidget(w);
```

Cove, Python:

```python
import cove
from datetime import datetime, timedelta

cove.extension.widget.set(id="water", spec={
    "background": "#E8F4FF",
    "content": {"type": "vstack", "spacing": 4, "children": [
        {"type": "text", "text": "5 of 8 glasses", "size": 18, "weight": "bold"},
        {"type": "date", "date": (datetime.now().astimezone() + timedelta(hours=1)).isoformat(), "style": "timer"},
    ]},
})
```

Cove, Node:

```js
import { extension } from 'cove';

await extension.widget.set({
  id: 'water',
  spec: {
    background: '#E8F4FF',
    content: { type: 'vstack', spacing: 4, children: [
      { type: 'text', text: '5 of 8 glasses', size: 18, weight: 'bold' },
      { type: 'date', date: new Date(Date.now() + 3600 * 1000).toISOString(), style: 'timer' },
    ] },
  },
});
```

Sau đó thêm tiện ích "Cove Script" vào màn hình chính, sửa tiện ích và chọn `water`. Ở những nơi Scriptable truyền tham số tiện ích, hãy chọn một id tiện ích khác nhau cho mỗi tiện ích. Tiện ích trong Cove cũng có thể có các nút chạy script mà không cần mở ứng dụng: xem [Tiện ích uống nước có nút bấm](guides/water-widget.md).

## Phím tắt và liên kết

- Tác vụ "Run Script" của Scriptable trở thành **Run Python Script**, **Run Python Code** hoặc **Run Shell Command** (cho `node`, bash và các lệnh khác) của Cove.
- `args.shortcutParameter` trở thành `cove.shortcuts.get_input()`, tức Đầu vào của **Run Shell Command**; các tác vụ Python truyền Đối số dưới dạng `sys.argv`.
- `Script.setShortcutOutput(value)` trở thành `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` trở thành `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` trở thành `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, trả về `{status, params}`.

Chi tiết trong [Chạy script từ Phím tắt và liên kết](guides/shortcuts.md).

## Thiết bị

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` cũng có `isDarkMode`, `isLowPowerMode`, `batteryState`, kích thước màn hình và múi giờ. Cài đặt ngôn ngữ và vùng nằm trong `cove.device.locale.get_all()`. Tên riêng của thiết bị không khả dụng.

## Chưa có trong Cove

- Chọn thư mục bằng `DocumentPicker.openFolder`: hãy chọn tệp bằng `data.fileImport.pick`, hoặc mở thư mục trong Cove.
- `ContactsContainer`, lời nhắc lặp lại, xóa ảnh khỏi thư viện.

## Những gì Cove bổ sung

Những thứ Scriptable không có: script người dùng Safari tự động (`*.user.js`) cùng với script bảng chia sẻ ([Safari và Bảng chia sẻ](guides/safari-and-share.md)), mô hình trên thiết bị và dịch ngoại tuyến (`ai.*`), Hoạt động trực tiếp, mục Spotlight, báo thức và hẹn giờ, Sức khỏe, thời tiết, bản đồ và chỉ đường, Bluetooth, NFC, chuyển động và la bàn, quét mã vạch và tài liệu, phát và ghi âm thanh, nút tiện ích chạy script, cùng với terminal Python, Node và Linux đầy đủ xung quanh tất cả. [Tài liệu tham khảo](reference/index.md) liệt kê mọi phương thức.

# ย้ายมาจาก Scriptable

แทบทุก Scriptable API มีเมธอดใน Cove SDK ที่ทำงานเหมือนกัน ดังนั้นสคริปต์ส่วนใหญ่จึงย้ายมาได้แค่เปลี่ยนชื่อคำสั่ง คุณสามารถใช้ JavaScript (Cove Node) ต่อหรือเปลี่ยนไปใช้ Python ก็ได้ แถมยังมีเทอร์มินัลเต็มรูปแบบ npm และ pip ให้ใช้ด้วย

## ความแตกต่างหลัก

- **สองภาษา** การเรียกใน Python จะรอผลลัพธ์: `events = cove.pim.calendar.get_events()` ส่วน Node จะคืนค่าเป็น Promise เหมือนใน Scriptable: `await pim.calendar.getEvents()`
- **ฟังก์ชันธรรมดา ไม่ใช่ออบเจกต์** แทนที่จะเขียน `let a = new Alert(); a.title = ...; await a.presentAlert()` คุณเรียกเมธอดเดียวพร้อมค่าทั้งหมดได้เลย: `cove.ui.alert(title=..., actions=[...])`
- **การยกเลิกไม่ใช่ข้อผิดพลาด** กล่องโต้ตอบหรือตัวเลือกที่ถูกปิดจะคืนค่า `None` (Python) หรือ `null` (Node) ขณะที่การแจ้งเตือนของ Scriptable คืนค่า -1
- **วิดเจ็ตคือเลย์เอาต์** Scriptable จะรันสคริปต์ของคุณเพื่อวาดวิดเจ็ต แต่ใน Cove สคริปต์จะส่งเลย์เอาต์ครั้งเดียวด้วย `extension.widget.set` แล้ววิดเจ็ตจะแสดงค่านั้นจนกว่าจะมีการเรียก `set` ครั้งถัดไป สคริปต์รีเฟรชหรือสคริปต์ปุ่มจะส่งเลย์เอาต์ใหม่เข้าไป ไม่มี `DrawContext` ให้สร้างรูปด้วย Pillow หรือ Matplotlib แล้วใส่ลงในเลย์เอาต์เป็นไฟล์รูปภาพแทน
- **ไฟล์คือไฟล์ปกติ** ไม่มี `FileManager`: ให้ใช้ `open()`, `pathlib`, `fs` โฟลเดอร์ของ Cove อยู่ที่ ใน iPhone ของฉัน › Cove ในแอปไฟล์ และใช้ iCloud Drive › Cove ได้เช่นกัน
- **ข้อผิดพลาดมีรหัสกำกับ** การเรียกที่ล้มเหลวจะโยน `cove.CoveError` (Node: `CoveError`) พร้อม `code` เช่น `permission-denied` หรือ `needs-foreground` ดูเพิ่มเติมที่ [แนวคิด](concepts.md)

## API ทั้งหมด

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (ปุ่ม, แผ่นการทำงาน) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` พร้อมช่องข้อความ, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (โหมด `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) สำหรับเลือกแถว; [ui.showWebPage](reference/ui.md#ui.showWebPage) สำหรับอะไรที่ซับซ้อนกว่า |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (แสดงผล) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (โหลดแบบซ่อน, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; แบบสั้น `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); ไฟล์: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), แบบสั้น `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | ค่า `recurrence` ของ `createEvent` และ `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), และ `group` ใน `getContacts` |
| `ContactsContainer` | ไม่มี: รายชื่อจะดึงมาจากทุกบัญชี |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): โหนด `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; สีและฟอนต์เป็นค่าในเลย์เอาต์ |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | ลิงก์ `cove://run?script=...` และ `cove.context` (ดู [รันสคริปต์จากคำสั่งลัดและลิงก์](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) และ `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` หรือ `widget`; `{}` เมื่อคุณรันเอง |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | สคริปต์จะจบการทำงานเอง; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | ไฟล์ปกติใน iCloud Drive › Cove รวมถึง [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

สิ่งที่ไม่จำเป็นใน Cove เพราะ Python และ Node มีให้อยู่แล้ว: `Request` (Requests, `fetch`), `FileManager` (ไฟล์), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` และ `module` (`import`, pip, npm) ส่วน `DrawContext`, `Image`, `Path`, `Rect`, `Point` และ `Size`: วาดด้วย Pillow หรือ Matplotlib ใน Python

## การแจ้งเตือนและกล่องโต้ตอบ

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

ช่องกรอกข้อความ: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` จะคืนค่าข้อความ หรือ `None` หากกดยกเลิก

## ปฏิทินและเตือนความจำ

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

`getEvents` แบบไม่ระบุวันที่จะคืนค่ากิจกรรมในอีก 7 วันข้างหน้าเริ่มจากต้นวันของวันนี้ วันที่เป็นข้อความรูปแบบ ISO 8601 ทั้งขาไปและขากลับ ยังไม่สามารถสร้างเตือนความจำแบบทำซ้ำได้ แต่สร้างกิจกรรมแบบทำซ้ำได้ (`recurrence`)

## การแจ้งเตือน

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

`actions` เพิ่มปุ่มได้สูงสุด 4 ปุ่ม; `run` ระบุชื่อสคริปต์ที่จะรันเมื่อแตะการแจ้งเตือน โดยสคริปต์นั้นจะพบ `{"source": "notification", "notification": {"id", "action"}}` ใน `cove.context` ส่วน `url` ใช้เปิดลิงก์แทน

## วิดเจ็ต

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

จากนั้นเพิ่มวิดเจ็ต "Cove Script" ลงบนหน้าจอโฮม แก้ไขแล้วเลือก `water` ในจุดที่ Scriptable ใช้การส่งพารามิเตอร์วิดเจ็ต ให้เลือก widget id ที่ต่างกันสำหรับแต่ละวิดเจ็ต วิดเจ็ตใน Cove ยังสามารถมีปุ่มที่รันสคริปต์ได้โดยไม่ต้องเปิดแอป ดู [วิดเจ็ตดื่มน้ำพร้อมปุ่มกด](guides/water-widget.md)

## คำสั่งลัดและลิงก์

- คำสั่ง "Run Script" ของ Scriptable จะกลายเป็น **Run Python Script**, **Run Python Code** หรือ **Run Shell Command** (สำหรับ `node`, bash และอื่นๆ) ใน Cove
- `args.shortcutParameter` จะกลายเป็น `cove.shortcuts.get_input()` ซึ่งเป็น Input ของ **Run Shell Command**; คำสั่ง Python จะส่ง Arguments เป็น `sys.argv`
- `Script.setShortcutOutput(value)` จะกลายเป็น `cove.shortcuts.set_output(value=value)`
- `scriptable:///run/Name?x=1` จะกลายเป็น `cove://run?script=Scripts/name.py&arg=1`
- `CallbackURL` จะกลายเป็น `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` ซึ่งจะคืนค่า `{status, params}`

ดูรายละเอียดใน [รันสคริปต์จากคำสั่งลัดและลิงก์](guides/shortcuts.md)

## อุปกรณ์

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` ยังมี `isDarkMode`, `isLowPowerMode`, `batteryState`, ขนาดหน้าจอ และเขตเวลา ส่วนการตั้งค่าภาษาและภูมิภาคอยู่ใน `cove.device.locale.get_all()` ทั้งนี้จะไม่สามารถดูชื่อของอุปกรณ์เองได้

## สิ่งที่ยังไม่มีใน Cove

- การเลือกโฟลเดอร์ด้วย `DocumentPicker.openFolder`: ให้เลือกไฟล์ด้วย `data.fileImport.pick` หรือเปิดโฟลเดอร์ใน Cove
- `ContactsContainer`, เตือนความจำแบบทำซ้ำ, การลบรูปภาพออกจากคลัง

## สิ่งที่ Cove เพิ่มเข้ามา

สิ่งที่ Scriptable ไม่มี: สคริปต์ผู้ใช้ Safari อัตโนมัติ (`*.user.js`) ควบคู่กับสคริปต์ในแผ่นแชร์ ([Safari และแผ่นแชร์](guides/safari-and-share.md)), โมเดลบนอุปกรณ์และการแปลแบบออฟไลน์ (`ai.*`), กิจกรรมสด, รายการ Spotlight, นาฬิกาปลุกและตัวจับเวลา, สุขภาพ, สภาพอากาศ, แผนที่และเส้นทาง, Bluetooth, NFC, การเคลื่อนไหวและเข็มทิศ, การสแกนบาร์โค้ดและเอกสาร, การเล่นและบันทึกเสียง, ปุ่มวิดเจ็ตที่รันสคริปต์ได้ และเทอร์มินัล Python, Node และ Linux เต็มรูปแบบที่ครอบคลุมทั้งหมดนี้ [เอกสารอ้างอิง](reference/index.md) มีรายการเมธอดทั้งหมดระบุไว้

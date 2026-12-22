# Scriptable-аас шилжих нь

Бараг бүх Scriptable API-д ижил үүрэгтэй Cove SDK-ийн арга бий тул ихэнх скриптийг дуудлагын нэрийг нь солиод л шилжүүлж болно; та JavaScript (Cove Node)-ээ авч үлдэх эсвэл Python руу шилжих боломжтой бөгөөд бүрэн терминал, npm болон pip-тэй болно.

## Гол ялгаанууд

- **Хоёр хэл.** Python дуудлагууд хариугаа хүлээдэг: `events = cove.pim.calendar.get_events()`. Node дуудлагууд Scriptable-тай адил Promise буцаана: `await pim.calendar.getEvents()`.
- **Объект биш, энгийн функцүүд.** `let a = new Alert(); a.title = ...; await a.presentAlert()` гэхийн оронд бүх утгыг нь нэг дор өгөөд нэг арга дуудна: `cove.ui.alert(title=..., actions=[...])`.
- **Цуцлах нь алдаа биш.** Хаасан харилцах цонх эсвэл сонгогч `None` (Python) эсвэл `null` (Node) буцаана. Scriptable-ийн сэрэмжлүүлэг -1 буцаадаг.
- **Виджет бол бүдүүвч (layout).** Scriptable виджет зурахын тулд скриптийг тань ажиллуулдаг. Cove-д скрипт `extension.widget.set`-ээр бүдүүвчийг нэг удаа илгээх ба дараагийн `set` хүртэл виджет түүнийг харуулна. Шинэчлэх скрипт эсвэл товчны скрипт шинийг илгээнэ. `DrawContext` байхгүй; Pillow эсвэл Matplotlib-ээр зураг үүсгээд зургийн файл хэлбэрээр бүдүүвчид оруулна.
- **Файл бол энгийн файл.** `FileManager` байхгүй: `open()`, `pathlib`, `fs` ашиглана. Cove-ийн хавтас Файл апп дотор Миний iPhone дотор › Cove байрлалд байна; iCloud Drive › Cove ч мөн ажиллана.
- **Алдаанууд кодтой.** Амжилтгүй болсон дуудлага `permission-denied` эсвэл `needs-foreground` гэх мэт `code`-той `cove.CoveError` (Node: `CoveError`) үүсгэнэ. [Үндсэн ойлголтууд](concepts.md)-ыг үзнэ үү.

## Бүх API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (товчнууд, үйлдлийн хуудас) | [ui.alert](reference/ui.md#ui.alert) |
| Текст талбартай `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (`date`, `time`, `dateAndTime`, `countdown` горимууд) |
| `UITable` | Мөр сонгоход [ui.pickFromList](reference/ui.md#ui.pickFromList); илүү баялаг зүйлд [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (харагдах) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (далд ачаалсан, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; товчоор `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); файлууд: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), товчоор `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` болон `updateEvent`-ийн `recurrence` утга: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), мөн `getContacts` доторх `group` |
| `ContactsContainer` | боломжгүй: харилцагчид бүх бүртгэлээс ирдэг |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol` зангилаанууд; өнгө болон фонтууд нь бүдүүвч доторх утгууд |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` холбоосууд болон `cove.context` ([Shortcuts болон холбоосоос скрипт ажиллуулах](guides/shortcuts.md)-ыг үзнэ үү) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) болон `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` эсвэл `widget`; өөрөө ажиллуулсан үед `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | скрипт зүгээр л дуусна; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove дахь энгийн файлууд, нэмээд [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Python болон Node-д өөрт нь байдаг тул Cove-д шаардлагагүй: `Request` (Requests, `fetch`), `FileManager` (файлууд), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` ба `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` ба `Size`: Python дээр Pillow эсвэл Matplotlib-ээр зурна.

## Сэрэмжлүүлэг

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

Текст талбар: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` нь текстийг буцаах ба Цуцлах үед `None` буцаана.

## Хуанли ба сануулга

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

Огноогүй `getEvents` нь өнөөдрийн эхнээс хойших долоо хоногийг буцаана. Огноо нь хоёр талдаа ISO 8601 текст байна. Давтагддаг сануулга хараахан үүсгэх боломжгүй; давтагддаг үйл явдал боломжтой (`recurrence`).

## Мэдэгдэл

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

`actions` нь дөрөв хүртэлх товч нэмнэ; `run` нь мэдэгдэл дээр товших үед ажиллах скриптийг нэрлэх ба тэр скрипт `cove.context` дотроос `{"source": "notification", "notification": {"id", "action"}}`-ийг олно. `url` нь оронд нь холбоос нээнэ.

## Виджет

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

Дараа нь үндсэн дэлгэц дээр "Cove Script" виджетийг нэмж, засаад `water`-ийг сонгоно уу. Scriptable виджетийн параметр дамжуулдаг газар виджет бүрд өөр виджетийн id сонгоно уу. Cove дахь виджетүүд апп нээхгүйгээр скрипт ажиллуулдаг товчтой байж болно: [Товчтой усны виджет](guides/water-widget.md)-ийг үзнэ үү.

## Shortcuts болон холбоосууд

- Scriptable-ийн "Run Script" үйлдэл нь Cove-ийн **Run Python Script**, **Run Python Code** эсвэл **Run Shell Command** (`node`, bash болон бусад) болно.
- `args.shortcutParameter` нь **Run Shell Command**-ийн Input болох `cove.shortcuts.get_input()` болно; Python үйлдлүүд Arguments-ийг `sys.argv` хэлбэрээр дамжуулдаг.
- `Script.setShortcutOutput(value)` нь `cove.shortcuts.set_output(value=value)` болно.
- `scriptable:///run/Name?x=1` нь `cove://run?script=Scripts/name.py&arg=1` болно.
- `CallbackURL` нь `{status, params}` буцаадаг `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` болно.

Дэлгэрэнгүйг [Shortcuts болон холбоосоос скрипт ажиллуулах](guides/shortcuts.md)-аас үзнэ үү.

## Төхөөрөмж

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` нь мөн `isDarkMode`, `isLowPowerMode`, `batteryState`, дэлгэцийн хэмжээ болон цагийн бүсийг агуулна. Хэл болон бүсийн тохиргоо `cove.device.locale.get_all()` дотор бий. Төхөөрөмжийн өөрийн нэр боломжгүй.

## Cove-д хараахан байхгүй зүйлс

- `DocumentPicker.openFolder`-оор хавтас сонгох: `data.fileImport.pick`-ээр файл сонгох эсвэл Cove дотор хавтсыг нээнэ үү.
- `ContactsContainer`, давтагддаг сануулга, зургийн сангаас зураг устгах.

## Cove-ийн нэмдэг зүйлс

Scriptable-д байхгүй зүйлс: хуваалцах хуудасны скриптүүдтэй зэрэгцэн ажиллах автомат Safari хэрэглэгчийн скриптүүд (`*.user.js`) ([Safari ба Хуваалцах хуудас](guides/safari-and-share.md)), төхөөрөмж дээрх загвар ба офлайн орчуулга (`ai.*`), Шууд үйл ажиллагаа, Spotlight зүйлс, сэрүүлэг ба цаг хэмжигч, Эрүүл мэнд, цаг агаар, газрын зураг ба чиглэл, Bluetooth, NFC, хөдөлгөөн ба луужин, баркод болон баримт сканнердах, аудио тоглуулах ба бичих, скрипт ажиллуулдаг виджетийн товчнууд, мөн энэ бүхнийг хүрээлэх бүрэн Python, Node болон Linux терминал. [Лавлах](reference/index.md) нь бүх аргыг жагсаасан болно.

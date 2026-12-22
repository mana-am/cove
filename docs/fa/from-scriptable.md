# مهاجرت از Scriptable

تقریباً هر API در Scriptable یک متد هم‌کاربرد در Cove SDK دارد، بنابراین بیشتر اسکریپت‌ها با تغییر نام فراخوانی‌ها منتقل می‌شوند؛ می‌توانید JavaScript (Cove Node) را نگه دارید یا به Python بروید، و همچنین یک ترمینال کامل، npm و pip در اختیار دارید.

## تفاوت‌های اصلی

- **دو زبان.** فراخوانی‌های Python منتظر پاسخ خود می‌مانند: `events = cove.pim.calendar.get_events()`. فراخوانی‌های Node مانند Scriptable یک Promise برمی‌گردانند: `await pim.calendar.getEvents()`.
- **توابع ساده، نه آبجکت‌ها.** به‌جای `let a = new Alert(); a.title = ...; await a.presentAlert()`، یک متد را با تمام مقادیرش فراخوانی می‌کنید: `cove.ui.alert(title=..., actions=[...])`.
- **لغو کردن خطا نیست.** یک دیالوگ یا انتخاب‌گر بسته‌شده `None` (Python) یا `null` (Node) برمی‌گرداند. هشدارهای Scriptable مقدار -1 برمی‌گردانند.
- **ویجت‌ها چیدمان (layout) هستند.** Scriptable اسکریپت شما را برای رسم ویجت اجرا می‌کند. در Cove یک اسکریپت چیدمان را یک بار با `extension.widget.set` ارسال می‌کند و ویجت تا `set` بعدی آن را نمایش می‌دهد. یک اسکریپت تازه‌سازی یا یک اسکریپت دکمه، چیدمان جدیدی ارسال می‌کند. `DrawContext` وجود ندارد؛ تصاویر را با Pillow یا Matplotlib بسازید و به‌عنوان فایل تصویری در چیدمان قرار دهید.
- **فایل‌ها، فایل‌های معمولی هستند.** نیازی به `FileManager` نیست: از `open()`، `pathlib`، `fs` استفاده کنید. پوشه Cove در اپلیکیشن فایل‌ها در مسیر در آیفون من › Cove قرار دارد؛ iCloud Drive › Cove هم کار می‌کند.
- **خطاها کد دارند.** یک فراخوانی ناموفق `cove.CoveError` (در Node: `CoveError`) را با `code` ایجاد می‌کند، مانند `permission-denied` یا `needs-foreground`. [مفاهیم](concepts.md) را ببینید.

## همه APIها

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (دکمه‌ها، برگه عملیات) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` با فیلدهای متنی، `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (حالت‌های `date`، `time`، `dateAndTime`، `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) برای انتخاب ردیف‌ها؛ [ui.showWebPage](reference/ui.md#ui.showWebPage) برای موارد پیشرفته‌تر |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (نمایش‌داده‌شده) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (بارگذاری‌شده در پس‌زمینه، `evaluateJavaScript`، `getHTML`) | [web.evaluate](reference/web.md#web.evaluate)، [web.getHTML](reference/web.md#web.getHTML)، [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`، `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`، `write`، `readImage`، `writeImage`؛ خلاصه `cove.paste`، `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`، `set`، `remove`، `has`، `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle)، [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`، `latestScreenshot`، `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen)؛ فایل‌ها: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak)، خلاصه `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents)، `createEvent`، `updateEvent`، `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders)، `createReminder`، `updateReminder`، `deleteReminder`، `getLists` |
| `RecurrenceRule` | مقدار `recurrence` در `createEvent` و `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts)، `getContact`، `createContact`، `updateContact`، `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups)، و `group` در `getContacts` |
| `ContactsContainer` | در دسترس نیست: مخاطبین از همه حساب‌ها می‌آیند |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`، `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode)، [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send)، `getPending`، `getDelivered`، `remove`، `removeAll`، `getResponses` |
| `ListWidget`، `WidgetStack`، `WidgetText`، `WidgetImage`، `WidgetDate`، `WidgetSpacer`، `SFSymbol`، `Color`، `Font`، `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): گره‌های `vstack`، `hstack`، `text`، `image`، `date`، `spacer`، `symbol`؛ رنگ‌ها و فونت‌ها مقادیری در چیدمان هستند |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo)، [device.locale.getAll](reference/device.md#device.locale.getAll)، [device.screen.getBrightness](reference/device.md#device.screen.getBrightness)، `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | پیوندهای `cove://run?script=...` و `cove.context` (ببینید: [اجرای اسکریپت‌ها از میانبرها و پیوندها](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`، [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) و `cove.context` (در Node: `context`) |
| `config` (`runsInWidget`، `runsWithSiri` ...) | `cove.context["source"]`: `link`، `x-callback-url`، `notification` یا `widget`؛ وقتی خودتان اجرا کرده‌اید `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`، `Script.name` | اسکریپت به‌سادگی به پایان می‌رسد؛ `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | فایل‌های معمولی در iCloud Drive › Cove، به‌همراه [data.icloud.getFolder](reference/data.md#data.icloud.getFolder)، `download`، `isDownloaded` |

در Cove نیازی به این موارد نیست، چون Python و Node آن‌ها را دارند: `Request` (Requests، `fetch`)، `FileManager` (فایل‌ها)، `Data`، `UUID`، `DateFormatter`، `RelativeDateTimeFormatter`، `Timer`، `console`، `XMLParser`، `importModule` و `module` (`import`، pip، npm). `DrawContext`، `Image`، `Path`، `Rect`، `Point` و `Size`: با Pillow یا Matplotlib در Python رسم کنید.

## هشدارها

Scriptable:

```js
const alert = new Alert();
alert.title = 'Delete the file?';
alert.addDestructiveAction('Delete');
alert.addCancelAction('Cancel');
const index = await alert.presentAlert();
if (index === 0) console.log('deleted');
```

Cove، Python:

```python
import cove

index = cove.ui.alert(title="Delete the file?", actions=[{"title": "Delete", "style": "destructive"}, {"title": "Cancel", "style": "cancel"}])
if index == 0:
    print("deleted")
```

Cove، Node:

```js
import { ui } from 'cove';

const index = await ui.alert({ title: 'Delete the file?', actions: [{ title: 'Delete', style: 'destructive' }, { title: 'Cancel', style: 'cancel' }] });
if (index === 0) console.log('deleted');
```

یک فیلد متنی: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` متن را برمی‌گرداند، یا در صورت لغو `None`.

## تقویم و یادآورها

Scriptable:

```js
const events = await CalendarEvent.today([]);
for (const e of events) console.log(e.title);
const r = new Reminder();
r.title = 'Buy milk';
r.dueDate = new Date(2026, 11, 16, 18, 0);
r.save();
```

Cove، Python:

```python
import cove

for e in cove.pim.calendar.get_events():
    print(e["startDate"], e["title"])
cove.pim.reminders.create_reminder(title="Buy milk", due_date="2026-12-16T18:00")
```

Cove، Node:

```js
import { pim } from 'cove';

for (const e of await pim.calendar.getEvents()) console.log(e.startDate, e.title);
await pim.reminders.createReminder({ title: 'Buy milk', dueDate: '2026-12-16T18:00' });
```

`getEvents` بدون تاریخ، هفت روز آینده را از ابتدای امروز برمی‌گرداند. تاریخ‌ها در هر دو حالت به‌صورت متن ISO 8601 هستند. هنوز نمی‌توان یادآورهای تکرارشونده ساخت؛ رویدادهای تکرارشونده قابل ساخت هستند (`recurrence`).

## اعلان‌ها

Scriptable:

```js
const n = new Notification();
n.title = 'Stand up';
n.body = 'Time for a walk';
n.setDailyTrigger(15, 0, true);
await n.schedule();
```

Cove، Python:

```python
import cove

cove.notify(title="Stand up", body="Time for a walk", date="2026-12-16T15:00", repeat="daily")
```

Cove، Node:

```js
import { extension } from 'cove';

await extension.notification.send({ title: 'Stand up', body: 'Time for a walk', date: '2026-12-16T15:00', repeat: 'daily' });
```

`actions` تا چهار دکمه اضافه می‌کند؛ `run` نام اسکریپتی را مشخص می‌کند که با ضربه زدن روی اعلان اجرا شود و آن اسکریپت `{"source": "notification", "notification": {"id", "action"}}` را در `cove.context` پیدا می‌کند. `url` به‌جای آن یک پیوند باز می‌کند.

## ویجت‌ها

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

Cove، Python:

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

Cove، Node:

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

سپس ویجت «Cove Script» را به صفحه اصلی اضافه کنید، آن را ویرایش کنید و `water` را انتخاب کنید. در جایی که Scriptable یک پارامتر ویجت ارسال می‌کند، برای هر ویجت یک شناسه (id) متفاوت انتخاب کنید. ویجت‌ها در Cove همچنین می‌توانند دکمه‌هایی داشته باشند که بدون باز کردن برنامه اسکریپتی را اجرا کنند: [یک ویجت آب با دکمه](guides/water-widget.md) را ببینید.

## میانبرها و پیوندها

- اقدام «Run Script» در Scriptable در Cove به **Run Python Script**، **Run Python Code** یا **Run Shell Command** (برای `node`، bash و موارد دیگر) تبدیل می‌شود.
- `args.shortcutParameter` به `cove.shortcuts.get_input()` تبدیل می‌شود، که ورودی **Run Shell Command** است؛ اقدامات Python آرگومان‌ها را به‌عنوان `sys.argv` ارسال می‌کنند.
- `Script.setShortcutOutput(value)` به `cove.shortcuts.set_output(value=value)` تبدیل می‌شود.
- `scriptable:///run/Name?x=1` به `cove://run?script=Scripts/name.py&arg=1` تبدیل می‌شود.
- `CallbackURL` به `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` تبدیل می‌شود که `{status, params}` را برمی‌گرداند.

جزئیات در [اجرای اسکریپت‌ها از میانبرها و پیوندها](guides/shortcuts.md).

## دستگاه

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` همچنین شامل `isDarkMode`، `isLowPowerMode`، `batteryState`، اندازه صفحه نمایش و منطقه زمانی است. تنظیمات زبان و منطقه در `cove.device.locale.get_all()` قرار دارند. نام خود دستگاه در دسترس نیست.

## هنوز در Cove موجود نیست

- انتخاب یک پوشه با `DocumentPicker.openFolder`: فایل‌ها را با `data.fileImport.pick` انتخاب کنید، یا پوشه را در Cove باز کنید.
- `ContactsContainer`، یادآورهای تکرارشونده، حذف عکس‌ها از کتابخانه.

## آنچه Cove اضافه می‌کند

چیزهایی که Scriptable ندارد: اسکریپت‌های کاربری خودکار Safari (`*.user.js`) در کنار اسکریپت‌های برگه اشتراک‌گذاری ([Safari و برگه اشتراک‌گذاری](guides/safari-and-share.md))، مدل روی دستگاه و ترجمه آفلاین (`ai.*`)، فعالیت‌های زنده، موارد Spotlight، زنگ‌ها و تایمرها، سلامت، آب‌وهوا، نقشه‌ها و مسیریابی، بلوتوث، NFC، حرکت و قطب‌نما، اسکن بارکد و سند، پخش و ضبط صدا، دکمه‌های ویجت که اسکریپت اجرا می‌کنند، و یک ترمینال کامل Python، Node و Linux در کنار همه این‌ها. [مرجع](reference/index.md) هر متد را فهرست کرده است.

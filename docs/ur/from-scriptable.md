# Scriptable سے منتقلی

تقریباً ہر Scriptable API کا ایک ہم منصب Cove SDK میتھڈ موجود ہے جو وہی کام کرتا ہے، اس لیے زیادہ تر اسکرپٹس صرف کالز کے نام بدل کر منتقل ہو جاتے ہیں؛ آپ JavaScript (Cove Node) برقرار رکھ سکتے ہیں یا Python پر جا سکتے ہیں، اور آپ کو ایک مکمل ٹرمینل، npm اور pip بھی ملتا ہے۔

## بنیادی فرق

- **دو زبانیں۔** Python کالز اپنے جواب کا انتظار کرتی ہیں: `events = cove.pim.calendar.get_events()`۔ Node کالز Scriptable کی طرح Promises واپس کرتی ہیں: `await pim.calendar.getEvents()`۔
- **سادہ فنکشنز، آبجیکٹس نہیں۔** `let a = new Alert(); a.title = ...; await a.presentAlert()` کے بجائے، آپ تمام ویلیوز کے ساتھ ایک ہی میتھڈ کال کرتے ہیں: `cove.ui.alert(title=..., actions=[...])`۔
- **منسوخ کرنا کوئی خرابی نہیں ہے۔** بند کیا گیا ڈائیلاگ یا پکر `None` (Python) یا `null` (Node) واپس کرتا ہے۔ Scriptable کے الرٹس -1 واپس کرتے ہیں۔
- **وجیٹس لے آؤٹس ہیں۔** Scriptable وجیٹ ڈرا کرنے کے لیے آپ کا اسکرپٹ چلاتا ہے۔ Cove میں اسکرپٹ `extension.widget.set` کے ذریعے ایک بار لے آؤٹ بھیجتا ہے، اور وجیٹ اگلے `set` تک اسے دکھاتا رہتا ہے۔ ریفریش اسکرپٹ یا بٹن اسکرپٹ نیا لے آؤٹ بھیجتا ہے۔ اس میں `DrawContext` نہیں ہے؛ Pillow یا Matplotlib سے تصاویر بنائیں اور انہیں لے آؤٹ میں امیج فائلوں کے طور پر شامل کریں۔
- **فائلیں عام فائلیں ہیں۔** کوئی `FileManager` نہیں: `open()`, `pathlib`, `fs` استعمال کریں۔ فائلز ایپ میں Cove کا فولڈر On My iPhone › Cove ہے؛ iCloud Drive › Cove بھی کام کرتا ہے۔
- **خرابیوں کے کوڈز ہوتے ہیں۔** ناکام کال `cove.CoveError` (Node: `CoveError`) کو `code` کے ساتھ ظاہر کرتی ہے، جیسے `permission-denied` یا `needs-foreground`۔ دیکھیں [بنیادی تصورات](concepts.md)۔

## ہر API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (بٹنز، ایکشن شیٹ) | [ui.alert](reference/ui.md#ui.alert) |
| ٹیکسٹ فیلڈز کے ساتھ `Alert`، `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (موڈز `date`، `time`، `dateAndTime`، `countdown`) |
| `UITable` | قطاریں منتخب کرنے کے لیے [ui.pickFromList](reference/ui.md#ui.pickFromList)؛ کسی بھی مزید تفصیلی کام کے لیے [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (دکھایا گیا) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (نظروں سے اوجھل لوڈ کیا گیا، `evaluateJavaScript`، `getHTML`) | [web.evaluate](reference/web.md#web.evaluate)، [web.getHTML](reference/web.md#web.getHTML)، [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`، `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`، `write`، `readImage`، `writeImage`؛ مختصر `cove.paste`، `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`، `set`، `remove`، `has`، `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle)، [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`، `latestScreenshot`، `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen)؛ فائلیں: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak)، مختصر `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents)، `createEvent`، `updateEvent`، `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders)، `createReminder`، `updateReminder`، `deleteReminder`، `getLists` |
| `RecurrenceRule` | `createEvent` اور `updateEvent` کی `recurrence` ویلیو: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts)، `getContact`، `createContact`، `updateContact`، `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups)، اور `getContacts` میں `group` |
| `ContactsContainer` | دستیاب نہیں: رابطے تمام اکاؤنٹس سے آتے ہیں |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`، `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode)، [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send)، `getPending`، `getDelivered`، `remove`، `removeAll`، `getResponses` |
| `ListWidget`، `WidgetStack`، `WidgetText`، `WidgetImage`، `WidgetDate`، `WidgetSpacer`، `SFSymbol`، `Color`، `Font`، `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): نوڈز `vstack`، `hstack`، `text`، `image`، `date`، `spacer`، `symbol`؛ رنگ اور فونٹس لے آؤٹ میں ویلیوز ہیں |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo)، [device.locale.getAll](reference/device.md#device.locale.getAll)، [device.screen.getBrightness](reference/device.md#device.screen.getBrightness)، `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` لنکس اور `cove.context` (دیکھیں [شارٹ کٹس اور لنکس سے اسکرپٹس چلائیں](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`، [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) اور `cove.context` (Node: `context`) |
| `config` (`runsInWidget`، `runsWithSiri` ...) | `cove.context["source"]`: `link`، `x-callback-url`، `notification` یا `widget`؛ جب آپ اسے خود چلاتے ہیں تو `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`، `Script.name` | اسکرپٹ بس ختم ہو جاتا ہے؛ `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove میں عام فائلیں، علاوہ ازیں [data.icloud.getFolder](reference/data.md#data.icloud.getFolder)، `download`، `isDownloaded` |

Cove میں ان کی ضرورت نہیں، کیونکہ Python اور Node میں یہ پہلے سے موجود ہیں: `Request` (Requests، `fetch`)، `FileManager` (فائلیں)، `Data`، `UUID`، `DateFormatter`، `RelativeDateTimeFormatter`، `Timer`، `console`، `XMLParser`، `importModule` اور `module` (`import`، pip، npm)۔ `DrawContext`، `Image`، `Path`، `Rect`، `Point` اور `Size`: Python میں Pillow یا Matplotlib سے ڈرا کریں۔

## الرٹس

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

ایک ٹیکسٹ فیلڈ: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` ٹیکسٹ واپس کرتا ہے، یا منسوخ کرنے پر `None`۔

## کیلنڈر اور ریمائنڈرز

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

تاریخوں کے بغیر `getEvents` آج کے آغاز سے اگلے سات دنوں کے ایونٹس واپس کرتا ہے۔ دونوں صورتوں میں تاریخیں ISO 8601 ٹیکسٹ میں ہوتی ہیں۔ دہرانے والے ریمائنڈرز ابھی نہیں بنائے جا سکتے؛ دہرانے والے ایونٹس بنائے جا سکتے ہیں (`recurrence`)۔

## نوٹیفکیشنز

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

`actions` چار بٹنز تک شامل کرتا ہے؛ `run` اس اسکرپٹ کا نام بتاتا ہے جو نوٹیفکیشن پر ٹیپ کرنے پر چلے گا، اور وہ اسکرپٹ `cove.context` میں `{"source": "notification", "notification": {"id", "action"}}` پاتا ہے۔ `url` اس کے بجائے ایک لنک کھولتا ہے۔

## وجیٹس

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

پھر ہوم اسکرین پر "Cove Script" وجیٹ شامل کریں، اسے ایڈٹ کریں اور `water` منتخب کریں۔ جہاں Scriptable وجیٹ پیرامیٹر پاس کرتا ہے، وہاں ہر وجیٹ کے لیے ایک مختلف widget id منتخب کریں۔ Cove میں وجیٹس میں ایسے بٹن بھی ہو سکتے ہیں جو ایپ کھولے بغیر اسکرپٹ چلاتے ہیں: دیکھیں [بٹن والا واٹر وجیٹ](guides/water-widget.md)۔

## شارٹ کٹس اور لنکس

- Scriptable کا "Run Script" ایکشن Cove کا **Run Python Script**، **Run Python Code** یا **Run Shell Command** (`node`، bash اور دیگر کے لیے) بن جاتا ہے۔
- `args.shortcutParameter` بن جاتا ہے `cove.shortcuts.get_input()`، یعنی **Run Shell Command** کا Input؛ Python ایکشنز Arguments کو `sys.argv` کے طور پر پاس کرتے ہیں۔
- `Script.setShortcutOutput(value)` بن جاتا ہے `cove.shortcuts.set_output(value=value)`۔
- `scriptable:///run/Name?x=1` بن جاتا ہے `cove://run?script=Scripts/name.py&arg=1`۔
- `CallbackURL` بن جاتا ہے `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`، جو `{status, params}` واپس کرتا ہے۔

تفصیلات [شارٹ کٹس اور لنکس سے اسکرپٹس چلائیں](guides/shortcuts.md) میں دیکھیں۔

## ڈیوائس

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` میں `isDarkMode`، `isLowPowerMode`، `batteryState`، اسکرین کا سائز اور ٹائم زون بھی شامل ہیں۔ زبان اور علاقے کی ترتیبات `cove.device.locale.get_all()` میں ہیں۔ ڈیوائس کا اپنا نام دستیاب نہیں ہے۔

## ابھی Cove میں نہیں ہے

- `DocumentPicker.openFolder` سے فولڈر منتخب کرنا: `data.fileImport.pick` سے فائلیں منتخب کریں، یا Cove میں فولڈر کھولیں۔
- `ContactsContainer`، دہرانے والے ریمائنڈرز، لائبریری سے تصاویر ہٹانا۔

## Cove کیا اضافی سہولت دیتا ہے

وہ چیزیں جو Scriptable میں نہیں ہیں: شیئر شیٹ اسکرپٹس کے ساتھ خودکار Safari یوزر اسکرپٹس (`*.user.js`) ([Safari اور شیئر شیٹ](guides/safari-and-share.md))، آن ڈیوائس ماڈل اور آف لائن ترجمہ (`ai.*`)، لائیو سرگرمیاں، Spotlight آئٹمز، الارمز اور ٹائمرز، Health، موسم، نقشے اور راستے، Bluetooth، NFC، موشن اور کمپاس، بارکوڈ اور دستاویز اسکیننگ، آڈیو پلے بیک اور ریکارڈنگ، اسکرپٹس چلانے والے وجیٹ بٹنز، اور ان سب کے گرد ایک مکمل Python، Node اور Linux ٹرمینل۔ [ریفرنس](reference/index.md) میں ہر میتھڈ کی فہرست موجود ہے۔

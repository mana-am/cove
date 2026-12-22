# ការផ្លាស់ប្តូរពី Scriptable

ស្ទើរតែគ្រប់ Scriptable API ទាំងអស់សុទ្ធតែមានមេតូដ Cove SDK ដែលមានមុខងារដូចគ្នា ដូច្នេះស្គ្រីបភាគច្រើនអាចផ្លាស់ប្តូរមកបានដោយគ្រាន់តែប្តូរឈ្មោះការហៅមេតូដប៉ុណ្ណោះ។ អ្នកអាចបន្តប្រើ JavaScript (Cove Node) ឬប្តូរទៅប្រើ Python ហើយអ្នកក៏ទទួលបាន terminal ពេញលេញ npm និង pip ផងដែរ។

## ភាពខុសគ្នាសំខាន់ៗ

- **ភាសាពីរ។** ការហៅក្នុង Python រង់ចាំចម្លើយរបស់វា៖ `events = cove.pim.calendar.get_events()`។ ការហៅក្នុង Node ត្រឡប់ Promises មកវិញ ដូចក្នុង Scriptable ដែរ៖ `await pim.calendar.getEvents()`។
- **អនុគមន៍ធម្មតា មិនមែនជា object ទេ។** ជំនួសឱ្យ `let a = new Alert(); a.title = ...; await a.presentAlert()` អ្នកហៅមេតូដតែមួយជាមួយនឹងតម្លៃទាំងអស់របស់វា៖ `cove.ui.alert(title=..., actions=[...])`។
- **ការបោះបង់មិនមែនជាកំហុសទេ។** ប្រអប់សារ ឬឧបករណ៍ជ្រើសរើសដែលត្រូវបានបិទនឹងត្រឡប់ `None` (Python) ឬ `null` (Node)។ ផ្ទាំងជូនដំណឹងរបស់ Scriptable ត្រឡប់ -1។
- **ធាតុក្រាហ្វិកគឺជាប្លង់។** Scriptable ដំណើរការស្គ្រីបរបស់អ្នកដើម្បីគូរធាតុក្រាហ្វិក។ នៅក្នុង Cove ស្គ្រីបផ្ញើប្លង់ម្តងជាមួយ `extension.widget.set` ហើយធាតុក្រាហ្វិកបង្ហាញវារហូតដល់ការហៅ `set` បន្ទាប់។ ស្គ្រីបធ្វើឱ្យស្រស់ ឬស្គ្រីបប៊ូតុងនឹងផ្ញើប្លង់ថ្មីមួយ។ មិនមាន `DrawContext` ទេ។ បង្កើតរូបភាពជាមួយ Pillow ឬ Matplotlib ហើយដាក់វាចូលទៅក្នុងប្លង់ជាឯកសាររូបភាព។
- **ឯកសារគឺជាឯកសារធម្មតា។** គ្មាន `FileManager` ទេ៖ ប្រើ `open()`, `pathlib`, `fs`។ ថតឯកសាររបស់ Cove គឺនៅក្នុង នៅលើ iPhone របស់ខ្ញុំ › Cove នៅក្នុងកម្មវិធី ឯកសារ; iCloud Drive › Cove ក៏ដំណើរការផងដែរ។
- **កំហុសមានកូដ។** ការហៅដែលបរាជ័យនឹងបង្ហាញ `cove.CoveError` (Node: `CoveError`) ជាមួយ `code` ដូចជា `permission-denied` ឬ `needs-foreground`។ សូមមើល [គោលគំនិត](concepts.md)។

## រាល់ API ទាំងអស់

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (ប៊ូតុង សន្លឹកសកម្មភាព) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` ជាមួយប្រអប់អត្ថបទ, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (ម៉ូដ `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) សម្រាប់ការជ្រើសរើសជួរ; [ui.showWebPage](reference/ui.md#ui.showWebPage) សម្រាប់អ្វីដែលសម្បូរបែបជាងនេះ |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (បង្ហាញ) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (ផ្ទុកនៅក្រៅការមើលឃើញ, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; ទម្រង់ខ្លី `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); ឯកសារ៖ [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), ទម្រង់ខ្លី `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | តម្លៃ `recurrence` របស់ `createEvent` និង `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), និង `group` នៅក្នុង `getContacts` |
| `ContactsContainer` | មិនមានទេ៖ ទំនាក់ទំនងមកពីគណនីទាំងអស់ |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): ថ្នាំង `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; ពណ៌ និងពុម្ពអក្សរគឺជាតម្លៃនៅក្នុងប្លង់ |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | តំណ `cove://run?script=...` និង `cove.context` (សូមមើល [ដំណើរការស្គ្រីបពី Shortcuts និងតំណ](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) និង `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` ឬ `widget`; `{}` នៅពេលអ្នកដំណើរការវាដោយខ្លួនឯង |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | ស្គ្រីបគ្រាន់តែបញ្ចប់ប៉ុណ្ណោះ; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | ឯកសារធម្មតានៅក្នុង iCloud Drive › Cove បូករួមទាំង [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

មិនចាំបាច់នៅក្នុង Cove ទេ ព្រោះ Python និង Node មានវារួចហើយ៖ `Request` (Requests, `fetch`), `FileManager` (ឯកសារ), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` និង `module` (`import`, pip, npm)។ `DrawContext`, `Image`, `Path`, `Rect`, `Point` និង `Size`៖ គូរជាមួយ Pillow ឬ Matplotlib នៅក្នុង Python។

## ផ្ទាំងជូនដំណឹង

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

ប្រអប់អត្ថបទ៖ `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` ត្រឡប់អត្ថបទ ឬ `None` នៅពេលបោះបង់។

## ប្រតិទិន និងការរំលឹក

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

`getEvents` ដោយគ្មានកាលបរិច្ឆេទត្រឡប់ប្រាំពីរថ្ងៃបន្ទាប់ពីដើមថ្ងៃនេះ។ កាលបរិច្ឆេទគឺជាអត្ថបទ ISO 8601 ទាំងពីរទិសដៅ។ ការរំលឹកដដែលៗមិនទាន់អាចបង្កើតបាននៅឡើយទេ; ព្រឹត្តិការណ៍ដដែលៗអាចធ្វើបាន (`recurrence`)។

## ការជូនដំណឹង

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

`actions` បន្ថែមប៊ូតុងរហូតដល់បួន; `run` ដាក់ឈ្មោះស្គ្រីបដែលត្រូវដំណើរការនៅពេលការជូនដំណឹងត្រូវបានប៉ះ ហើយស្គ្រីបនោះរកឃើញ `{"source": "notification", "notification": {"id", "action"}}` នៅក្នុង `cove.context`។ `url` បើកតំណជំនួសវិញ។

## ធាតុក្រាហ្វិក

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

បន្ទាប់មកបន្ថែមធាតុក្រាហ្វិក "Cove Script" ទៅអេក្រង់ដើម កែសម្រួលវា ហើយជ្រើសរើស `water`។ កន្លែងដែល Scriptable បញ្ជូនប៉ារ៉ាម៉ែត្រធាតុក្រាហ្វិក សូមជ្រើសរើសលេខសម្គាល់ធាតុក្រាហ្វិកផ្សេងគ្នាសម្រាប់ធាតុក្រាហ្វិកនីមួយៗ។ ធាតុក្រាហ្វិកនៅក្នុង Cove ក៏អាចមានប៊ូតុងដែលដំណើរការស្គ្រីបដោយមិនចាំបាច់បើកកម្មវិធីដែរ៖ សូមមើល [ធាតុក្រាហ្វិកទឹកជាមួយប៊ូតុង](guides/water-widget.md)។

## Shortcuts និងតំណ

- សកម្មភាព "Run Script" របស់ Scriptable ក្លាយជា **Run Python Script**, **Run Python Code** ឬ **Run Shell Command** របស់ Cove (សម្រាប់ `node`, bash និងផ្សេងៗទៀត)។
- `args.shortcutParameter` ក្លាយជា `cove.shortcuts.get_input()`, ដែលជា Input របស់ **Run Shell Command**; សកម្មភាព Python បញ្ជូន Arguments ជា `sys.argv`។
- `Script.setShortcutOutput(value)` ក្លាយជា `cove.shortcuts.set_output(value=value)`។
- `scriptable:///run/Name?x=1` ក្លាយជា `cove://run?script=Scripts/name.py&arg=1`។
- `CallbackURL` ក្លាយជា `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, ដែលត្រឡប់ `{status, params}`។

ព័ត៌មានលម្អិតនៅក្នុង [ដំណើរការស្គ្រីបពី Shortcuts និងតំណ](guides/shortcuts.md)។

## ឧបករណ៍

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` ក៏មាន `isDarkMode`, `isLowPowerMode`, `batteryState`, ទំហំអេក្រង់ និងតំបន់ពេលវេលាផងដែរ។ ការកំណត់ភាសា និងតំបន់មាននៅក្នុង `cove.device.locale.get_all()`។ ឈ្មោះរបស់ឧបករណ៍ផ្ទាល់មិនមានទេ។

## មិនទាន់មាននៅក្នុង Cove នៅឡើយទេ

- ការជ្រើសរើសថតឯកសារជាមួយ `DocumentPicker.openFolder`៖ ជ្រើសរើសឯកសារជាមួយ `data.fileImport.pick`, ឬបើកថតឯកសារនៅក្នុង Cove។
- `ContactsContainer`, ការរំលឹកដដែលៗ, ការលុបរូបថតចេញពីបណ្ណាល័យ។

## អ្វីដែល Cove បន្ថែម

អ្វីដែល Scriptable មិនមាន៖ ស្គ្រីបអ្នកប្រើប្រាស់ Safari ដោយស្វ័យប្រវត្តិ (`*.user.js`) រួមជាមួយស្គ្រីបសន្លឹកចែករំលែក ([Safari និងសន្លឹកចែករំលែក](guides/safari-and-share.md)), ម៉ូដែលនៅលើឧបករណ៍ និងការបកប្រែក្រៅបណ្តាញ (`ai.*`), Live Activities, ធាតុ Spotlight, ម៉ោងរោទ៍ និងកម្មវិធីកំណត់ម៉ោង, សុខភាព, អាកាសធាតុ, ផែនទី និងទិសដៅ, Bluetooth, NFC, ចលនា និងត្រីវិស័យ, ការស្កេនបាកូដ និងឯកសារ, ការចាក់ និងថតសំឡេង, ប៊ូតុងធាតុក្រាហ្វិកដែលដំណើរការស្គ្រីប និង terminal Python, Node និង Linux ពេញលេញនៅជុំវិញវាទាំងអស់។ [ឯកសារយោង](reference/index.md) រាយបញ្ជីគ្រប់មេតូដទាំងអស់។

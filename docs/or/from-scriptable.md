# Scriptable ରୁ ଆସୁଛନ୍ତି

ପ୍ରାୟ ପ୍ରତ୍ୟେକ Scriptable API ର ସମାନ କାମ କରୁଥିବା ଏକ Cove SDK ମେଥଡ୍ ଅଛି, ତେଣୁ ଅଧିକାଂଶ ସ୍କ୍ରିପ୍ଟ କେବଳ କଲ୍‌ଗୁଡ଼ିକର ନାମ ବଦଳାଇ ସ୍ଥାନାନ୍ତରିତ ହୋଇପାରେ; ଆପଣ JavaScript (Cove Node) ରଖିପାରିବେ କିମ୍ବା Python କୁ ବଦଳାଇପାରିବେ, ଏବଂ ଆପଣଙ୍କୁ ଏକ ସମ୍ପୂର୍ଣ୍ଣ ଟର୍ମିନାଲ୍, npm ଓ pip ମଧ୍ୟ ମିଳିବ।

## ମୁଖ୍ୟ ପାର୍ଥକ୍ୟଗୁଡ଼ିକ

- **ଦୁଇଟି ଭାଷା।** Python କଲ୍‌ଗୁଡ଼ିକ ସେମାନଙ୍କର ଉତ୍ତର ପାଇଁ ଅପେକ୍ଷା କରନ୍ତି: `events = cove.pim.calendar.get_events()`। Node କଲ୍‌ଗୁଡ଼ିକ Scriptable ପରି Promises ଫେରାନ୍ତି: `await pim.calendar.getEvents()`।
- **ଅବଜେକ୍ଟ ନୁହେଁ, ସାଧାରଣ ଫଙ୍କସନ୍।** `let a = new Alert(); a.title = ...; await a.presentAlert()` ବଦଳରେ, ଆପଣ ଏହାର ସମସ୍ତ ମୂଲ୍ୟ ସହିତ ଗୋଟିଏ ମେଥଡ୍ କଲ୍ କରନ୍ତି: `cove.ui.alert(title=..., actions=[...])`।
- **ବାତିଲ୍ କରିବା ଏକ ତ୍ରୁଟି ନୁହେଁ।** ବନ୍ଦ ହୋଇଥିବା ଡାଏଲଗ୍ କିମ୍ବା ପିକର୍ `None` (Python) କିମ୍ବା `null` (Node) ଫେରାଏ। Scriptable ର ଆଲର୍ଟଗୁଡ଼ିକ -1 ଫେରାଏ।
- **ୱିଜେଟ୍‌ଗୁଡ଼ିକ ଲେଆଉଟ୍ ଅଟନ୍ତି।** Scriptable ୱିଜେଟ୍ ଆଙ୍କିବା ପାଇଁ ଆପଣଙ୍କ ସ୍କ୍ରିପ୍ଟ ଚଳାଏ। Cove ରେ ଏକ ସ୍କ୍ରିପ୍ଟ `extension.widget.set` ସହିତ ଥରେ ଲେଆଉଟ୍ ପଠାଏ, ଏବଂ ପରବର୍ତ୍ତୀ `set` ପର୍ଯ୍ୟନ୍ତ ୱିଜେଟ୍ ତାହା ଦେଖାଏ। ଏକ ରିଫ୍ରେସ୍ ସ୍କ୍ରିପ୍ଟ କିମ୍ବା ବଟନ୍ ସ୍କ୍ରିପ୍ଟ ନୂଆ ଲେଆଉଟ୍ ପଠାଏ। ଏଠାରେ କୌଣସି `DrawContext` ନାହିଁ; Pillow କିମ୍ବା Matplotlib ସହିତ ଚିତ୍ର ତିଆରି କରନ୍ତୁ ଏବଂ ସେଗୁଡ଼ିକୁ ଇମେଜ୍ ଫାଇଲ୍ ଭାବରେ ଲେଆଉଟ୍‌ରେ ରଖନ୍ତୁ।
- **ଫାଇଲ୍‌ଗୁଡ଼ିକ ସାଧାରଣ ଫାଇଲ୍।** କୌଣସି `FileManager` ନାହିଁ: `open()`, `pathlib`, `fs` ବ୍ୟବହାର କରନ୍ତୁ। Files ଆପ୍‌ରେ Cove ର ଫୋଲ୍ଡର୍ ହେଉଛି On My iPhone › Cove; iCloud Drive › Cove ମଧ୍ୟ କାମ କରେ।
- **ତ୍ରୁଟିଗୁଡ଼ିକର କୋଡ୍ ଥାଏ।** ଏକ ବିଫଳ କଲ୍ `code` ସହିତ `cove.CoveError` (Node: `CoveError`) ଉଠାଏ, ଯେପରିକି `permission-denied` କିମ୍ବା `needs-foreground`। [ଧାରଣାଗୁଡ଼ିକ](concepts.md) ଦେଖନ୍ତୁ।

## ପ୍ରତ୍ୟେକ API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (ବଟନ୍, ଆକ୍ସନ୍ ସିଟ୍) | [ui.alert](reference/ui.md#ui.alert) |
| ଟେକ୍ସଟ୍ ଫିଲ୍ଡ ସହିତ `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (ମୋଡ୍ `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | ଧାଡ଼ି ବାଛିବା ପାଇଁ [ui.pickFromList](reference/ui.md#ui.pickFromList); ଅଧିକ ସମୃଦ୍ଧ କିଛି ପାଇଁ [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (ଦେଖାଯାଉଥିବା) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (ଦୃଶ୍ୟ ବାହାରେ ଲୋଡ୍ ହୋଇଥିବା, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; ସଂକ୍ଷିପ୍ତ `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); ଫାଇଲ୍‌ଗୁଡ଼ିକ: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), ସଂକ୍ଷିପ୍ତ `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` ଓ `updateEvent` ର `recurrence` ମୂଲ୍ୟ: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), ଏବଂ `getContacts` ରେ `group` |
| `ContactsContainer` | ଉପଲବ୍ଧ ନାହିଁ: କଣ୍ଟାକ୍ଟଗୁଡ଼ିକ ସମସ୍ତ ଆକାଉଣ୍ଟରୁ ଆସେ |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): ନୋଡ୍‌ଗୁଡ଼ିକ `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; ରଙ୍ଗ ଓ ଫଣ୍ଟ ଲେଆଉଟ୍‌ରେ ମୂଲ୍ୟ ଅଟନ୍ତି |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` ଲିଙ୍କ୍‌ଗୁଡ଼ିକ ଏବଂ `cove.context` ([Shortcuts ଓ ଲିଙ୍କ୍‌ରୁ ସ୍କ୍ରିପ୍ଟ ଚଳାନ୍ତୁ](guides/shortcuts.md) ଦେଖନ୍ତୁ) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) ଏବଂ `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` କିମ୍ବା `widget`; ଯେତେବେଳେ ଆପଣ ନିଜେ ଏହାକୁ ଚଳାନ୍ତି ସେତେବେଳେ `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | ସ୍କ୍ରିପ୍ଟ ସରଳ ଭାବରେ ଶେଷ ହୁଏ; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove ରେ ସାଧାରଣ ଫାଇଲ୍‌ଗୁଡ଼ିକ, ଏବଂ [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Cove ରେ ଆବଶ୍ୟକ ନାହିଁ, କାରଣ Python ଓ Node ରେ ଏଗୁଡ଼ିକ ଅଛି: `Request` (Requests, `fetch`), `FileManager` (ଫାଇଲ୍‌ଗୁଡ଼ିକ), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` ଏବଂ `module` (`import`, pip, npm)। `DrawContext`, `Image`, `Path`, `Rect`, `Point` ଏବଂ `Size`: Python ରେ Pillow କିମ୍ବା Matplotlib ସହିତ ଆଙ୍କନ୍ତୁ।

## ଆଲର୍ଟଗୁଡ଼ିକ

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

ଏକ ଟେକ୍ସଟ୍ ଫିଲ୍ଡ: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` ଟେକ୍ସଟ୍ ଫେରାଏ, କିମ୍ବା ବାତିଲ୍ କଲେ `None` ଫେରାଏ।

## କ୍ୟାଲେଣ୍ଡର ଓ ରିମାଇଣ୍ଡର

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

ତାରିଖ ବିନା `getEvents` ଆଜିର ଆରମ୍ଭରୁ ପରବର୍ତ୍ତୀ ସାତ ଦିନ ଫେରାଏ। ତାରିଖଗୁଡ଼ିକ ଉଭୟ ପଟେ ISO 8601 ଟେକ୍ସଟ୍ ଅଟନ୍ତି। ପୁନରାବୃତ୍ତି ହେଉଥିବା ରିମାଇଣ୍ଡର ଏପର୍ଯ୍ୟନ୍ତ ତିଆରି କରାଯାଇପାରିବ ନାହିଁ; ପୁନରାବୃତ୍ତି ହେଉଥିବା ଇଭେଣ୍ଟ ତିଆରି କରାଯାଇପାରିବ (`recurrence`)।

## ବିଜ୍ଞପ୍ତିଗୁଡ଼ିକ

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

`actions` ଚାରୋଟି ପର୍ଯ୍ୟନ୍ତ ବଟନ୍ ଯୋଡ଼େ; ବିଜ୍ଞପ୍ତିରେ ଟ୍ୟାପ୍ କଲେ ଚଳାଇବାକୁ ଥିବା ଏକ ସ୍କ୍ରିପ୍ଟକୁ `run` ନାମ ଦିଏ, ଏବଂ ସେହି ସ୍କ୍ରିପ୍ଟ `cove.context` ରେ `{"source": "notification", "notification": {"id", "action"}}` ପାଏ। ଏହା ବଦଳରେ `url` ଏକ ଲିଙ୍କ୍ ଖୋଲେ।

## ୱିଜେଟ୍‌ଗୁଡ଼ିକ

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

ତା'ପରେ ହୋମ୍ ସ୍କ୍ରିନ୍‌ରେ "Cove Script" ୱିଜେଟ୍ ଯୋଡ଼ନ୍ତୁ, ଏହାକୁ ଏଡିଟ୍ କରନ୍ତୁ ଏବଂ `water` ବାଛନ୍ତୁ। ଯେଉଁଠାରେ Scriptable ଏକ ୱିଜେଟ୍ ପାରାମିଟର୍ ପାସ୍ କରେ, ସେଠାରେ ପ୍ରତି ୱିଜେଟ୍ ପାଇଁ ଏକ ଭିନ୍ନ ୱିଜେଟ୍ id ବାଛନ୍ତୁ। Cove ରେ ୱିଜେଟ୍‌ଗୁଡ଼ିକରେ ଏପରି ବଟନ୍ ମଧ୍ୟ ରହିପାରେ ଯାହା ଆପ୍ ନ ଖୋଲି ସ୍କ୍ରିପ୍ଟ ଚଳାଏ: [ବଟନ୍ ସହିତ ଏକ ୱାଟର୍ ୱିଜେଟ୍](guides/water-widget.md) ଦେଖନ୍ତୁ।

## Shortcuts ଓ ଲିଙ୍କ୍‌ଗୁଡ଼ିକ

- Scriptable ର "Run Script" ଆକ୍ସନ୍ Cove ର **Run Python Script**, **Run Python Code** କିମ୍ବା **Run Shell Command** (`node`, bash ଓ ଅନ୍ୟାନ୍ୟ ପାଇଁ) ହୋଇଯାଏ।
- `args.shortcutParameter` **Run Shell Command** ର Input `cove.shortcuts.get_input()` ହୋଇଯାଏ; Python ଆକ୍ସନ୍‌ଗୁଡ଼ିକ Arguments କୁ `sys.argv` ଭାବରେ ପାସ୍ କରନ୍ତି।
- `Script.setShortcutOutput(value)` `cove.shortcuts.set_output(value=value)` ହୋଇଯାଏ।
- `scriptable:///run/Name?x=1` `cove://run?script=Scripts/name.py&arg=1` ହୋଇଯାଏ।
- `CallbackURL` `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` ହୋଇଯାଏ, ଯାହା `{status, params}` ଫେରାଏ।

[Shortcuts ଓ ଲିଙ୍କ୍‌ରୁ ସ୍କ୍ରିପ୍ଟ ଚଳାନ୍ତୁ](guides/shortcuts.md) ରେ ବିବରଣୀ ଅଛି।

## ଡିଭାଇସ୍

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` ରେ `isDarkMode`, `isLowPowerMode`, `batteryState`, ସ୍କ୍ରିନ୍ ଆକାର ଏବଂ ଟାଇମ୍ ଜୋନ୍ ମଧ୍ୟ ଅଛି। ଭାଷା ଓ ଅଞ୍ଚଳ ସେଟିଂଗୁଡ଼ିକ `cove.device.locale.get_all()` ରେ ଅଛି। ଡିଭାଇସ୍‌ର ନିଜସ୍ୱ ନାମ ଉପଲବ୍ଧ ନାହିଁ।

## ଏପର୍ଯ୍ୟନ୍ତ Cove ରେ ନାହିଁ

- `DocumentPicker.openFolder` ସହିତ ଏକ ଫୋଲ୍ଡର୍ ବାଛିବା: `data.fileImport.pick` ସହିତ ଫାଇଲ୍ ବାଛନ୍ତୁ, କିମ୍ବା Cove ରେ ଫୋଲ୍ଡର୍ ଖୋଲନ୍ତୁ।
- `ContactsContainer`, ପୁନରାବୃତ୍ତି ହେଉଥିବା ରିମାଇଣ୍ଡର, ଲାଇବ୍ରେରୀରୁ ଫଟୋ ହଟାଇବା।

## Cove କ'ଣ ଯୋଡ଼େ

Scriptable ରେ ନ ଥିବା ଜିନିଷଗୁଡ଼ିକ: ସେୟାର୍-ସିଟ୍ ସ୍କ୍ରିପ୍ଟ ସହିତ ସ୍ୱୟଂଚାଳିତ Safari ୟୁଜର୍ ସ୍କ୍ରିପ୍ଟ (`*.user.js`) ([Safari ଓ Share Sheet](guides/safari-and-share.md)), ଅନ୍-ଡିଭାଇସ୍ ମଡେଲ୍ ଓ ଅଫଲାଇନ୍ ଅନୁବାଦ (`ai.*`), ଲାଇଭ୍ ଆକ୍ଟିଭିଟିଜ୍, Spotlight ଆଇଟମ୍, ଆଲାର୍ମ ଓ ଟାଇମର୍, Health, ପାଣିପାଗ, ମ୍ୟାପ୍ ଓ ଦିଗନିର୍ଦ୍ଦେଶ, Bluetooth, NFC, ମୋସନ୍ ଓ କମ୍ପାସ୍, ବାରକୋଡ୍ ଓ ଡକ୍ୟୁମେଣ୍ଟ୍ ସ୍କାନିଂ, ଅଡିଓ ପ୍ଲେବ୍ୟାକ୍ ଓ ରେକର୍ଡିଂ, ସ୍କ୍ରିପ୍ଟ ଚଳାଉଥିବା ୱିଜେଟ୍ ବଟନ୍, ଏବଂ ଏସବୁ ଚାରିପାଖରେ ଏକ ସମ୍ପୂର୍ଣ୍ଣ Python, Node ଓ Linux ଟର୍ମିନାଲ୍। [ରେଫରେନ୍ସ](reference/index.md) ରେ ପ୍ରତ୍ୟେକ ମେଥଡ୍ ତାଲିକାଭୁକ୍ତ ଅଛି।

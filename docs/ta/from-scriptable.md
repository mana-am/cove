# Scriptable-இலிருந்து வருதல்

ஏறக்குறைய ஒவ்வொரு Scriptable API-க்கும் அதே வேலையைச் செய்யும் Cove SDK முறை உள்ளது, எனவே பெரும்பாலான ஸ்கிரிப்டுகளை அழைப்புகளின் பெயரை மாற்றுவதன் மூலம் எளிதாக மாற்றலாம்; நீங்கள் JavaScript (Cove Node) வைத்திருக்கலாம் அல்லது Python-க்கு மாறலாம், மேலும் உங்களுக்கு முழு டெர்மினல், npm மற்றும் pip ஆகியவையும் கிடைக்கும்.

## முக்கிய வேறுபாடுகள்

- **இரு மொழிகள்.** Python அழைப்புகள் பதிலுக்காகக் காத்திருக்கும்: `events = cove.pim.calendar.get_events()`. Node அழைப்புகள் Scriptable-இல் இருப்பது போல Promises-ஐத் திருப்பும்: `await pim.calendar.getEvents()`.
- **ஆப்ஜெக்டுகள் அல்ல, எளிய செயல்பாடுகள்.** `let a = new Alert(); a.title = ...; await a.presentAlert()` என்பதற்குப் பதிலாக, அனைத்து மதிப்புகளுடனும் ஒரே முறையை அழைக்கிறீர்கள்: `cove.ui.alert(title=..., actions=[...])`.
- **ரத்து செய்வது பிழை அல்ல.** மூடப்பட்ட உரையாடல் பெட்டி அல்லது தேர்வி `None` (Python) அல்லது `null` (Node) என்பதைத் திருப்பும். Scriptable-இன் எச்சரிக்கைகள் -1-ஐத் திருப்பும்.
- **விட்ஜெட்டுகள் என்பவை தளவமைப்புகள் (layouts).** Scriptable ஒரு விட்ஜெட்டை வரைய உங்கள் ஸ்கிரிப்டை இயக்கும். Cove-இல் ஒரு ஸ்கிரிப்ட் `extension.widget.set` மூலம் ஒரு முறை தளவமைப்பை அனுப்பும், அடுத்த `set` வரும் வரை விட்ஜெட் அதைக் காண்பிக்கும். புதுப்பிப்பு ஸ்கிரிப்ட் அல்லது பட்டன் ஸ்கிரிப்ட் புதிய ஒன்றை அனுப்பும். இதில் `DrawContext` இல்லை; Pillow அல்லது Matplotlib மூலம் படங்களை உருவாக்கி, அவற்றை படக் கோப்புகளாகத் தளவமைப்பில் சேர்க்கவும்.
- **கோப்புகள் சாதாரண கோப்புகளே.** `FileManager` இல்லை: `open()`, `pathlib`, `fs` ஆகியவற்றைப் பயன்படுத்தவும். கோப்புகள் செயலியில் Cove-இன் கோப்புறை On My iPhone › Cove ஆகும்; iCloud Drive › Cove-உம் வேலை செய்யும்.
- **பிழைகளுக்குக் குறியீடுகள் உள்ளன.** தோல்வியுற்ற அழைப்பு `permission-denied` அல்லது `needs-foreground` போன்ற `code`-உடன் `cove.CoveError` (Node: `CoveError`) பிழையை எழுப்பும். [கருத்துகள்](concepts.md) பார்க்கவும்.

## ஒவ்வொரு API-யும்

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (பட்டன்கள், செயல் தாள்) | [ui.alert](reference/ui.md#ui.alert) |
| உரைப் புலங்களுடன் `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (`date`, `time`, `dateAndTime`, `countdown` பயன்முறைகள்) |
| `UITable` | வரிசைகளைத் தேர்ந்தெடுக்க [ui.pickFromList](reference/ui.md#ui.pickFromList); மேம்பட்ட எதற்கும் [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (காட்டப்பட்டது) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (பார்வைக்கு வெளியே ஏற்றப்பட்டது, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; சுருக்கம் `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); கோப்புகள்: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), சுருக்கம் `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` மற்றும் `updateEvent`-இன் `recurrence` மதிப்பு: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), மற்றும் `getContacts`-இல் `group` |
| `ContactsContainer` | கிடைக்கவில்லை: தொடர்புகள் அனைத்துக் கணக்குகளிலிருந்தும் வருகின்றன |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol` முனைகள்; வண்ணங்களும் எழுத்துருக்களும் தளவமைப்பில் உள்ள மதிப்புகள் |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` இணைப்புகள் மற்றும் `cove.context` ([குறுக்குவழிகள் மற்றும் இணைப்புகளிலிருந்து ஸ்கிரிப்டுகளை இயக்கு](guides/shortcuts.md) பார்க்கவும்) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) மற்றும் `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` அல்லது `widget`; நீங்களே இயக்கும்போது `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | ஸ்கிரிப்ட் தானாகவே முடிவடையும்; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove-இல் உள்ள சாதாரண கோப்புகள், கூடுதலாக [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Python மற்றும் Node-இல் இவை ஏற்கனவே இருப்பதால் Cove-இல் தேவையில்லை: `Request` (Requests, `fetch`), `FileManager` (கோப்புகள்), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` மற்றும் `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` மற்றும் `Size`: Python-இல் Pillow அல்லது Matplotlib மூலம் வரையவும்.

## எச்சரிக்கைகள்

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

உரைப் புலம்: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` உரையைத் திருப்பும், அல்லது ரத்து செய்தால் `None`-ஐத் திருப்பும்.

## நாள்காட்டி மற்றும் நினைவூட்டல்கள்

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

தேதிகள் இல்லாத `getEvents` இன்றைய தொடக்கத்திலிருந்து அடுத்த ஏழு நாட்களைத் திருப்பும். தேதிகள் இரு வழிகளிலும் ISO 8601 உரையாகும். மீண்டும் வரும் நினைவூட்டல்களை இன்னும் உருவாக்க முடியாது; மீண்டும் வரும் நிகழ்வுகளை உருவாக்கலாம் (`recurrence`).

## அறிவிப்புகள்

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

`actions` நான்கு பட்டன்கள் வரை சேர்க்கும்; அறிவிப்பைத் தட்டும்போது இயக்க வேண்டிய ஸ்கிரிப்டை `run` பெயரிடும், மேலும் அந்த ஸ்கிரிப்ட் `cove.context`-இல் `{"source": "notification", "notification": {"id", "action"}}` என்பதைக் கண்டறியும். அதற்குப் பதிலாக `url` ஒரு இணைப்பைத் திறக்கும்.

## விட்ஜெட்டுகள்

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

பின்னர் முகப்புத் திரையில் "Cove Script" விட்ஜெட்டைச் சேர்த்து, அதைத் திருத்தி `water` என்பதைத் தேர்ந்தெடுக்கவும். Scriptable ஒரு விட்ஜெட் அளவுருவை அனுப்பும் இடத்தில், ஒவ்வொரு விட்ஜெட்டுக்கும் வெவ்வேறு விட்ஜெட் ஐடியைத் தேர்ந்தெடுக்கவும். Cove-இல் உள்ள விட்ஜெட்டுகள் செயலியைத் திறக்காமல் ஸ்கிரிப்டை இயக்கும் பட்டன்களையும் கொண்டிருக்கலாம்: [பட்டனுடன் கூடிய தண்ணீர் விட்ஜெட்](guides/water-widget.md) பார்க்கவும்.

## குறுக்குவழிகள் மற்றும் இணைப்புகள்

- Scriptable-இன் "Run Script" செயல் Cove-இன் **Run Python Script**, **Run Python Code** அல்லது **Run Shell Command** (`node`, bash மற்றும் பிறவற்றிற்கு) ஆக மாறும்.
- `args.shortcutParameter` என்பது `cove.shortcuts.get_input()`, அதாவது **Run Shell Command**-இன் Input ஆக மாறும்; Python செயல்கள் Arguments-ஐ `sys.argv`-ஆக அனுப்பும்.
- `Script.setShortcutOutput(value)` என்பது `cove.shortcuts.set_output(value=value)` ஆக மாறும்.
- `scriptable:///run/Name?x=1` என்பது `cove://run?script=Scripts/name.py&arg=1` ஆக மாறும்.
- `CallbackURL` என்பது `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` ஆக மாறும், இது `{status, params}`-ஐத் திருப்பும்.

விவரங்களுக்கு [குறுக்குவழிகள் மற்றும் இணைப்புகளிலிருந்து ஸ்கிரிப்டுகளை இயக்கு](guides/shortcuts.md) பார்க்கவும்.

## சாதனம்

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info`-இல் `isDarkMode`, `isLowPowerMode`, `batteryState`, திரை அளவு மற்றும் நேர மண்டலம் ஆகியவையும் உள்ளன. மொழி மற்றும் பிராந்திய அமைப்புகள் `cove.device.locale.get_all()`-இல் உள்ளன. சாதனத்தின் சொந்தப் பெயர் கிடைக்காது.

## Cove-இல் இன்னும் இல்லாதவை

- `DocumentPicker.openFolder` மூலம் கோப்புறையைத் தேர்ந்தெடுத்தல்: `data.fileImport.pick` மூலம் கோப்புகளைத் தேர்ந்தெடுக்கவும், அல்லது Cove-இல் கோப்புறையைத் திறக்கவும்.
- `ContactsContainer`, மீண்டும் வரும் நினைவூட்டல்கள், நூலகத்திலிருந்து புகைப்படங்களை நீக்குதல்.

## Cove சேர்ப்பவை

Scriptable-இல் இல்லாதவை: பகிர்வுத் தாள் ஸ்கிரிப்டுகளுடன் ([Safari மற்றும் பகிர்வுத் தாள்](guides/safari-and-share.md)) தானியங்கி Safari பயனர் ஸ்கிரிப்டுகள் (`*.user.js`), சாதனத்திலேயே இயங்கும் மாடல் மற்றும் ஆஃப்லைன் மொழிபெயர்ப்பு (`ai.*`), நேரலை செயல்பாடுகள், Spotlight உருப்படிகள், அலாரங்கள் மற்றும் டைமர்கள், Health, வானிலை, வரைபடங்கள் மற்றும் வழிகள், Bluetooth, NFC, இயக்கம் மற்றும் திசைகாட்டி, பார்கோடு மற்றும் ஆவண ஸ்கேனிங், ஆடியோ இயக்கம் மற்றும் பதிவு, ஸ்கிரிப்டுகளை இயக்கும் விட்ஜெட் பட்டன்கள், மற்றும் இவை அனைத்தையும் சுற்றி ஒரு முழுமையான Python, Node மற்றும் Linux டெர்மினல். [குறிப்பு](reference/index.md) ஒவ்வொரு முறையையும் பட்டியலிடுகிறது.

# Scriptable నుండి వస్తున్నారు

దాదాపు ప్రతి Scriptable APIకి అదే పని చేసే Cove SDK మెథడ్ ఉంది, కాబట్టి చాలా స్క్రిప్ట్‌లు కాల్స్ పేరు మార్చడం ద్వారా తరలించబడతాయి; మీరు JavaScript (Cove Node)ను ఉంచవచ్చు లేదా Pythonకు మారవచ్చు మరియు మీకు పూర్తి టెర్మినల్, npm మరియు pip కూడా లభిస్తాయి.

## ప్రధాన తేడాలు

- **రెండు భాషలు.** Python కాల్స్ వాటి సమాధానం కోసం వేచి ఉంటాయి: `events = cove.pim.calendar.get_events()`. Scriptableలో లాగానే Node కాల్స్ Promisesను రిటర్న్ చేస్తాయి: `await pim.calendar.getEvents()`.
- **ఆబ్జెక్ట్‌లు కాదు, సాధారణ ఫంక్షన్లు.** `let a = new Alert(); a.title = ...; await a.presentAlert()` కు బదులుగా, మీరు దాని అన్ని విలువలతో ఒకే మెథడ్‌ను కాల్ చేస్తారు: `cove.ui.alert(title=..., actions=[...])`.
- **రద్దు చేయడం ఎర్రర్ కాదు.** మూసివేసిన డైలాగ్ లేదా పికర్ `None` (Python) లేదా `null` (Node)ను రిటర్న్ చేస్తుంది. Scriptable యొక్క అలర్ట్‌లు -1ను రిటర్న్ చేస్తాయి.
- **విడ్జెట్‌లు లేఅవుట్‌లు.** విడ్జెట్‌ను గీయడానికి Scriptable మీ స్క్రిప్ట్‌ను రన్ చేస్తుంది. Coveలో ఒక స్క్రిప్ట్ `extension.widget.set`తో లేఅవుట్‌ను ఒకసారి పంపుతుంది మరియు తదుపరి `set` వరకు విడ్జెట్ దానిని చూపుతుంది. రిఫ్రెష్ స్క్రిప్ట్ లేదా బటన్ స్క్రిప్ట్ కొత్తదాన్ని పంపుతుంది. `DrawContext` లేదు; Pillow లేదా Matplotlibతో చిత్రాలను రూపొందించి, వాటిని ఇమేజ్ ఫైల్‌లుగా లేఅవుట్‌లో ఉంచండి.
- **ఫైల్‌లు సాధారణ ఫైల్‌లు.** `FileManager` లేదు: `open()`, `pathlib`, `fs` ఉపయోగించండి. Files యాప్‌లో Cove ఫోల్డర్ On My iPhone › Cove; iCloud Drive › Cove కూడా పనిచేస్తుంది.
- **ఎర్రర్‌లకు కోడ్‌లు ఉంటాయి.** విఫలమైన కాల్ `permission-denied` లేదా `needs-foreground` వంటి `code`తో `cove.CoveError` (Node: `CoveError`)ను రైజ్ చేస్తుంది. [భావనలు](concepts.md) చూడండి.

## ప్రతి API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (బటన్లు, యాక్షన్ షీట్) | [ui.alert](reference/ui.md#ui.alert) |
| టెక్స్ట్ ఫీల్డ్‌లతో `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (`date`, `time`, `dateAndTime`, `countdown` మోడ్‌లు) |
| `UITable` | అడ్డువరుసలను ఎంచుకోవడానికి [ui.pickFromList](reference/ui.md#ui.pickFromList); మరింత మెరుగైన దాని కోసం [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (చూపబడినది) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (కనిపించకుండా లోడ్ చేయబడినది, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; సంక్షిప్తంగా `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); ఫైల్‌లు: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), సంక్షిప్తంగా `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` మరియు `updateEvent` యొక్క `recurrence` విలువ: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), మరియు `getContacts` లో `group` |
| `ContactsContainer` | అందుబాటులో లేదు: కాంటాక్ట్‌లు అన్ని ఖాతాల నుండి వస్తాయి |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): నోడ్‌లు `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; రంగులు మరియు ఫాంట్‌లు లేఅవుట్‌లోని విలువలు |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` లింక్‌లు మరియు `cove.context` ([సత్వరమార్గాలు మరియు లింక్‌ల నుండి స్క్రిప్ట్‌లను రన్ చేయండి](guides/shortcuts.md) చూడండి) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) మరియు `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` లేదా `widget`; మీరు స్వయంగా రన్ చేసినప్పుడు `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | స్క్రిప్ట్ సాధారణంగా ముగుస్తుంది; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Coveలో సాధారణ ఫైల్‌లు, అదనంగా [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Coveలో అవసరం లేదు, ఎందుకంటే Python మరియు Nodeలో అవి ఉన్నాయి: `Request` (Requests, `fetch`), `FileManager` (ఫైల్‌లు), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` మరియు `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` మరియు `Size`: Pythonలో Pillow లేదా Matplotlibతో గీయండి.

## అలర్ట్‌లు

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

టెక్స్ట్ ఫీల్డ్: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` టెక్స్ట్‌ను లేదా రద్దు చేసినప్పుడు `None`ను రిటర్న్ చేస్తుంది.

## క్యాలెండర్ మరియు రిమైండర్లు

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

తేదీలు లేని `getEvents` ఈరోజు ప్రారంభం నుండి తదుపరి ఏడు రోజులను రిటర్న్ చేస్తుంది. రెండు విధాలా తేదీలు ISO 8601 టెక్స్ట్ రూపంలో ఉంటాయి. పునరావృత రిమైండర్‌లను ఇంకా తయారు చేయలేము; పునరావృత ఈవెంట్‌లను తయారు చేయవచ్చు (`recurrence`).

## నోటిఫికేషన్‌లు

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

`actions` నాలుగు బటన్ల వరకు జోడిస్తుంది; నోటిఫికేషన్‌ను నొక్కినప్పుడు రన్ చేయాల్సిన స్క్రిప్ట్ పేరును `run` సూచిస్తుంది మరియు ఆ స్క్రిప్ట్ `cove.context`లో `{"source": "notification", "notification": {"id", "action"}}`ను కనుగొంటుంది. దానికి బదులుగా `url` ఒక లింక్‌ను తెరుస్తుంది.

## విడ్జెట్‌లు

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

ఆపై హోమ్ స్క్రీన్‌కు "Cove Script" విడ్జెట్‌ను జోడించి, దాన్ని ఎడిట్ చేసి `water`ను ఎంచుకోండి. Scriptable విడ్జెట్ పారామీటర్‌ను పాస్ చేసే చోట, ప్రతి విడ్జెట్‌కు వేరే విడ్జెట్ idని ఎంచుకోండి. Coveలోని విడ్జెట్‌లు యాప్‌ను తెరవకుండానే స్క్రిప్ట్‌ను రన్ చేసే బటన్లను కూడా కలిగి ఉండవచ్చు: [బటన్‌తో కూడిన నీటి విడ్జెట్](guides/water-widget.md) చూడండి.

## సత్వరమార్గాలు మరియు లింక్‌లు

- Scriptable యొక్క "Run Script" చర్య Cove యొక్క **Run Python Script**, **Run Python Code** లేదా **Run Shell Command** (`node`, bash మరియు ఇతరుల కోసం) అవుతుంది.
- `args.shortcutParameter` అనేది **Run Shell Command** యొక్క Input అయిన `cove.shortcuts.get_input()` అవుతుంది; Python చర్యలు Argumentsను `sys.argv`గా పాస్ చేస్తాయి.
- `Script.setShortcutOutput(value)` అనేది `cove.shortcuts.set_output(value=value)` అవుతుంది.
- `scriptable:///run/Name?x=1` అనేది `cove://run?script=Scripts/name.py&arg=1` అవుతుంది.
- `CallbackURL` అనేది `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` అవుతుంది, ఇది `{status, params}`ను రిటర్న్ చేస్తుంది.

వివరాలు [సత్వరమార్గాలు మరియు లింక్‌ల నుండి స్క్రిప్ట్‌లను రన్ చేయండి](guides/shortcuts.md)లో ఉన్నాయి.

## పరికరం

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info`లో `isDarkMode`, `isLowPowerMode`, `batteryState`, స్క్రీన్ పరిమాణం మరియు సమయ మండలం కూడా ఉంటాయి. భాష మరియు ప్రాంత సెట్టింగ్‌లు `cove.device.locale.get_all()`లో ఉన్నాయి. పరికరం యొక్క స్వంత పేరు అందుబాటులో లేదు.

## ఇంకా Coveలో లేనివి

- `DocumentPicker.openFolder`తో ఫోల్డర్‌ను ఎంచుకోవడం: `data.fileImport.pick`తో ఫైల్‌లను ఎంచుకోండి లేదా Coveలో ఫోల్డర్‌ను తెరవండి.
- `ContactsContainer`, పునరావృత రిమైండర్లు, లైబ్రరీ నుండి ఫోటోలను తీసివేయడం.

## Cove ఏమి జోడిస్తుంది

Scriptableలో లేనివి: షేర్-షీట్ స్క్రిప్ట్‌లతో పాటు ఆటోమేటిక్ Safari యూజర్ స్క్రిప్ట్‌లు (`*.user.js`) ([Safari మరియు Share Sheet](guides/safari-and-share.md)), ఆన్-డివైస్ మోడల్ మరియు ఆఫ్‌లైన్ అనువాదం (`ai.*`), లైవ్ యాక్టివిటీలు, Spotlight అంశాలు, అలారాలు మరియు టైమర్లు, Health, వాతావరణం, మ్యాప్‌లు మరియు దిశలు, Bluetooth, NFC, మోషన్ మరియు కంపాస్, బార్‌కోడ్ మరియు డాక్యుమెంట్ స్కానింగ్, ఆడియో ప్లేబ్యాక్ మరియు రికార్డింగ్, స్క్రిప్ట్‌లను రన్ చేసే విడ్జెట్ బటన్లు మరియు వీటన్నింటి చుట్టూ పూర్తి Python, Node మరియు Linux టెర్మినల్. [రిఫరెన్స్](reference/index.md) ప్రతి మెథడ్‌ను జాబితా చేస్తుంది.

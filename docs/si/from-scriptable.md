# Scriptable වෙතින් පැමිණීම

සෑම Scriptable API එකකටම පාහේ එම කාර්යයම කරන Cove SDK ක්‍රමයක් ඇත, එබැවින් බොහෝ script කැඳවීම් නැවත නම් කිරීමෙන් මාරු කළ හැකිය; ඔබට JavaScript (Cove Node) තබා ගැනීමට හෝ Python වෙත මාරු වීමට හැකි අතර, ඔබට සම්පූර්ණ terminal එකක්, npm සහ pip ද ලැබේ.

## ප්‍රධාන වෙනස්කම්

- **භාෂා දෙකක්.** Python කැඳවීම් ඒවායේ පිළිතුර සඳහා රැඳී සිටී: `events = cove.pim.calendar.get_events()`. Node කැඳවීම් Scriptable හි මෙන් Promises ලබා දෙයි: `await pim.calendar.getEvents()`.
- **වස්තු (objects) නොව සරල ශ්‍රිත (functions).** `let a = new Alert(); a.title = ...; await a.presentAlert()` වෙනුවට, ඔබ එහි සියලුම අගයන් සමඟ එක් ක්‍රමයක් කැඳවයි: `cove.ui.alert(title=..., actions=[...])`.
- **අවලංගු කිරීම දෝෂයක් නොවේ.** වසා දැමූ සංවාදයක් හෝ තෝරකයක් `None` (Python) හෝ `null` (Node) ලබා දෙයි. Scriptable හි ඇඟවීම් -1 ලබා දෙයි.
- **විජට් යනු පිරිසැලසුම් (layouts) වේ.** Scriptable විජට් එකක් ඇඳීමට ඔබේ script එක ක්‍රියාත්මක කරයි. Cove හි script එකක් `extension.widget.set` සමඟ එක් වරක් පිරිසැලසුමක් යවන අතර, ඊළඟ `set` දක්වා විජට් එක එය පෙන්වයි. නැවුම් කිරීමේ script එකක් හෝ බොත්තම් script එකක් නව එකක් යවයි. `DrawContext` නොමැත; Pillow හෝ Matplotlib සමඟ පින්තූර සාදා ඒවා රූප ගොනු ලෙස පිරිසැලසුමට දමන්න.
- **ගොනු යනු සාමාන්‍ය ගොනු වේ.** `FileManager` නොමැත: `open()`, `pathlib`, `fs` භාවිතා කරන්න. Cove හි ෆෝල්ඩරය Files යෙදුමේ On My iPhone › Cove වේ; iCloud Drive › Cove ද ක්‍රියා කරයි.
- **දෝෂවලට කේත ඇත.** අසාර්ථක වූ කැඳවීමක් `permission-denied` හෝ `needs-foreground` වැනි `code` සමඟ `cove.CoveError` (Node: `CoveError`) මතු කරයි. [සංකල්ප](concepts.md) බලන්න.

## සෑම API එකක්ම

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (බොත්තම්, ක්‍රියා පත්‍රය) | [ui.alert](reference/ui.md#ui.alert) |
| පෙළ ක්ෂේත්‍ර සහිත `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (`date`, `time`, `dateAndTime`, `countdown` ප්‍රකාර) |
| `UITable` | පේළි තේරීම සඳහා [ui.pickFromList](reference/ui.md#ui.pickFromList); වඩාත් පොහොසත් ඕනෑම දෙයක් සඳහා [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (පෙන්වන ලද) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (නොපෙනෙන ලෙස පූරණය කළ, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; කෙටි `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); ගොනු: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), කෙටි `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` සහ `updateEvent` හි `recurrence` අගය: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), සහ `getContacts` හි `group` |
| `ContactsContainer` | ලබා ගත නොහැක: සම්බන්ධතා සියලුම ගිණුම් වලින් පැමිණේ |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol` නෝඩ්; වර්ණ සහ අකුරු පිරිසැලසුමේ අගයන් වේ |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` සබැඳි සහ `cove.context` ([Shortcuts සහ සබැඳි වලින් script ක්‍රියාත්මක කරන්න](guides/shortcuts.md) බලන්න) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) සහ `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` හෝ `widget`; ඔබ විසින්ම ක්‍රියාත්මක කළ විට `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | script එක සරලව අවසන් වේ; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove හි සාමාන්‍ය ගොනු, සහ [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Python සහ Node සතුව ඒවා ඇති බැවින් Cove හි අවශ්‍ය නොවේ: `Request` (Requests, `fetch`), `FileManager` (ගොනු), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` සහ `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` සහ `Size`: Python හි Pillow හෝ Matplotlib සමඟ අඳින්න.

## ඇඟවීම්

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

පෙළ ක්ෂේත්‍රයක්: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` පෙළ ලබා දෙයි, නැතහොත් අවලංගු කළ විට `None` ලබා දෙයි.

## දින දර්ශනය සහ සිහිකැඳවීම්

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

දින නොමැති `getEvents` අද ආරම්භයේ සිට ඉදිරි දින හත ලබා දෙයි. දෙයාකාරයෙන්ම දින ISO 8601 පෙළ වේ. පුනරාවර්තන සිහිකැඳවීම් තවමත් සෑදිය නොහැක; පුනරාවර්තන සිදුවීම් සෑදිය හැක (`recurrence`).

## දැනුම්දීම්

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

`actions` බොත්තම් හතරක් දක්වා එක් කරයි; `run` දැනුම්දීම තට්ටු කළ විට ක්‍රියාත්මක කිරීමට script එකක් නම් කරන අතර, එම script එක `cove.context` හි `{"source": "notification", "notification": {"id", "action"}}` සොයා ගනී. ඒ වෙනුවට `url` සබැඳියක් විවෘත කරයි.

## විජට්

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

ඉන්පසු මුල් තිරයට "Cove Script" විජට් එක එක් කර, එය සංස්කරණය කර `water` තෝරන්න. Scriptable විජට් පරාමිතියක් ලබා දෙන තැන, එක් එක් විජට් එක සඳහා වෙනස් widget id එකක් තෝරන්න. Cove හි විජට් වලට යෙදුම විවෘත නොකර script එකක් ක්‍රියාත්මක කරන බොත්තම් ද තිබිය හැකිය: [බොත්තමක් සහිත ජල විජට් එකක්](guides/water-widget.md) බලන්න.

## Shortcuts සහ සබැඳි

- Scriptable හි "Run Script" ක්‍රියාව Cove හි **Run Python Script**, **Run Python Code** හෝ **Run Shell Command** (`node`, bash සහ වෙනත් අය සඳහා) බවට පත්වේ.
- `args.shortcutParameter` යනු **Run Shell Command** හි Input වන `cove.shortcuts.get_input()` බවට පත්වේ; Python ක්‍රියා Arguments `sys.argv` ලෙස ලබා දෙයි.
- `Script.setShortcutOutput(value)` යනු `cove.shortcuts.set_output(value=value)` බවට පත්වේ.
- `scriptable:///run/Name?x=1` යනු `cove://run?script=Scripts/name.py&arg=1` බවට පත්වේ.
- `CallbackURL` යනු `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` බවට පත්වන අතර, එය `{status, params}` ලබා දෙයි.

විස්තර [Shortcuts සහ සබැඳි වලින් script ක්‍රියාත්මක කරන්න](guides/shortcuts.md) හි ඇත.

## උපාංගය

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` හි `isDarkMode`, `isLowPowerMode`, `batteryState`, තිරයේ ප්‍රමාණය සහ වේලා කලාපය ද ඇත. භාෂාව සහ කලාප සැකසුම් `cove.device.locale.get_all()` හි ඇත. උපාංගයේම නම ලබා ගත නොහැක.

## තවමත් Cove හි නැත

- `DocumentPicker.openFolder` සමඟ ෆෝල්ඩරයක් තේරීම: `data.fileImport.pick` සමඟ ගොනු තෝරන්න, නැතහොත් Cove හි ෆෝල්ඩරය විවෘත කරන්න.
- `ContactsContainer`, පුනරාවර්තන සිහිකැඳවීම්, පුස්තකාලයෙන් ඡායාරූප ඉවත් කිරීම.

## Cove එක් කරන දේ

Scriptable සතුව නැති දේවල්: share-sheet script සමඟ ස්වයංක්‍රීය Safari පරිශීලක script (`*.user.js`) ([Safari සහ Share Sheet](guides/safari-and-share.md)), උපාංගය තුළ ඇති ආකෘතිය සහ නොබැඳි පරිවර්තනය (`ai.*`), Live Activities, Spotlight අයිතම, අනතුරු ඇඟවීම් සහ ටයිමර්, සෞඛ්‍යය, කාලගුණය, සිතියම් සහ දිශාවන්, Bluetooth, NFC, චලනය සහ මාලිමා යන්ත්‍රය, බාර්කෝඩ් සහ ලේඛන ස්කෑන් කිරීම, ශ්‍රව්‍ය වාදනය සහ පටිගත කිරීම, script ක්‍රියාත්මක කරන විජට් බොත්තම් සහ මේ සියල්ල වටා ඇති සම්පූර්ණ Python, Node සහ Linux terminal එකක්. [යොමුව](reference/index.md) සෑම ක්‍රමයක්ම ලැයිස්තුගත කරයි.

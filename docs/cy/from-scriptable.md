# Dod o Scriptable

Mae gan bron bob API Scriptable ddull Cove SDK gyda'r un swydd, felly mae'r rhan fwyaf o sgriptiau yn symud drosodd trwy ailenwi galwadau; gallwch gadw JavaScript (Cove Node) neu newid i Python, ac rydych hefyd yn cael terfynell lawn, npm a pip.

## Y prif wahaniaethau

- **Dwy iaith.** Mae galwadau Python yn aros am eu hateb: `events = cove.pim.calendar.get_events()`. Mae galwadau Node yn dychwelyd Promises, fel yn Scriptable: `await pim.calendar.getEvents()`.
- **Ffwythiannau plaen, nid gwrthrychau.** Yn lle `let a = new Alert(); a.title = ...; await a.presentAlert()`, rydych yn galw un dull gyda'i holl werthoedd: `cove.ui.alert(title=..., actions=[...])`.
- **Nid yw canslo yn wall.** Mae deialog neu ddewisydd sydd wedi'i gau yn dychwelyd `None` (Python) neu `null` (Node). Mae rhybuddion Scriptable yn dychwelyd -1.
- **Mae teclynnau yn gynlluniau.** Mae Scriptable yn rhedeg eich sgript i dynnu teclyn. Yn Cove mae sgript yn anfon cynllun unwaith gyda `extension.widget.set`, ac mae'r teclyn yn ei ddangos tan y `set` nesaf. Mae sgript adnewyddu neu sgript botwm yn anfon un newydd. Nid oes `DrawContext`; gwnewch luniau gyda Pillow neu Matplotlib a'u rhoi yn y cynllun fel ffeiliau delwedd.
- **Mae ffeiliau yn ffeiliau arferol.** Dim `FileManager`: defnyddiwch `open()`, `pathlib`, `fs`. Ffolder Cove yw Ar fy iPhone › Cove yn yr ap Ffeiliau; mae iCloud Drive › Cove yn gweithio hefyd.
- **Mae gan wallau godau.** Mae galwad sy'n methu yn codi `cove.CoveError` (Node: `CoveError`) gyda `code`, fel `permission-denied` neu `needs-foreground`. Gweler [Cysyniadau](concepts.md).

## Pob API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (botymau, dalen weithredu) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` gyda meysydd testun, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (moddau `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) ar gyfer dewis rhesi; [ui.showWebPage](reference/ui.md#ui.showWebPage) ar gyfer unrhyw beth cyfoethocach |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (yn cael ei ddangos) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (wedi'i lwytho allan o'r golwg, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; byr `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); ffeiliau: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), byr `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | gwerth `recurrence` ar gyfer `createEvent` a `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), a `group` yn `getContacts` |
| `ContactsContainer` | ddim ar gael: daw cysylltiadau o bob cyfrif |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): nodau `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; mae lliwiau a ffontiau yn werthoedd yn y cynllun |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | dolenni `cove://run?script=...` a `cove.context` (gweler [Rhedeg sgriptiau o Llwybrau Byr a dolenni](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) a `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` neu `widget`; `{}` pan wnaethoch chi ei redeg eich hun |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | mae'r sgript yn gorffen yn syml; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | ffeiliau arferol yn iCloud Drive › Cove, ynghyd â [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Dim angen yn Cove, oherwydd bod gan Python a Node nhw: `Request` (Requests, `fetch`), `FileManager` (ffeiliau), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` a `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` a `Size`: tynnwch gyda Pillow neu Matplotlib yn Python.

## Rhybuddion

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

Maes testun: mae `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` yn dychwelyd y testun, neu `None` wrth ganslo.

## Calendr a nodiadau atgoffa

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

Mae `getEvents` heb ddyddiadau yn dychwelyd y saith diwrnod nesaf o ddechrau heddiw. Mae dyddiadau yn destun ISO 8601, y ddwy ffordd. Ni ellir gwneud nodiadau atgoffa ailadroddus eto; gellir gwneud digwyddiadau ailadroddus (`recurrence`).

## Hysbysiadau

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

Mae `actions` yn ychwanegu hyd at bedwar botwm; mae `run` yn enwi sgript i'w rhedeg pan delir ar yr hysbysiad, ac mae'r sgript honno'n dod o hyd i `{"source": "notification", "notification": {"id", "action"}}` yn `cove.context`. Mae `url` yn agor dolen yn lle hynny.

## Teclynnau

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

Yna ychwanegwch y teclyn "Cove Script" i'r sgrin gartref, ei olygu a dewis `water`. Lle mae Scriptable yn pasio paramedr teclyn, dewiswch id teclyn gwahanol fesul teclyn. Gall teclynnau yn Cove hefyd gael botymau sy'n rhedeg sgript heb agor yr ap: gweler [Teclyn dŵr gyda botwm](guides/water-widget.md).

## Llwybrau Byr a dolenni

- Daw gweithred "Run Script" Scriptable yn **Run Python Script**, **Run Python Code** neu **Run Shell Command** Cove (ar gyfer `node`, bash ac eraill).
- Daw `args.shortcutParameter` yn `cove.shortcuts.get_input()`, sef Input **Run Shell Command**; mae gweithredoedd Python yn pasio Arguments fel `sys.argv`.
- Daw `Script.setShortcutOutput(value)` yn `cove.shortcuts.set_output(value=value)`.
- Daw `scriptable:///run/Name?x=1` yn `cove://run?script=Scripts/name.py&arg=1`.
- Daw `CallbackURL` yn `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, sy'n dychwelyd `{status, params}`.

Manylion yn [Rhedeg sgriptiau o Llwybrau Byr a dolenni](guides/shortcuts.md).

## Dyfais

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

Mae gan `get_info` hefyd `isDarkMode`, `isLowPowerMode`, `batteryState`, maint y sgrin a'r parth amser. Mae gosodiadau iaith a rhanbarth yn `cove.device.locale.get_all()`. Nid yw enw'r ddyfais ei hun ar gael.

## Ddim yn Cove eto

- Dewis ffolder gyda `DocumentPicker.openFolder`: dewiswch ffeiliau gyda `data.fileImport.pick`, neu agorwch y ffolder yn Cove.
- `ContactsContainer`, nodiadau atgoffa ailadroddus, tynnu lluniau o'r llyfrgell.

## Beth mae Cove yn ei ychwanegu

Pethau nad yw Scriptable yn eu cael: sgriptiau defnyddiwr Safari awtomatig (`*.user.js`) ochr yn ochr â sgriptiau dalen rannu ([Safari a'r Ddalen Rannu](guides/safari-and-share.md)), y model ar y ddyfais a chyfieithu all-lein (`ai.*`), Gweithgareddau Byw, eitemau Spotlight, larymau ac amseryddion, Iechyd, tywydd, mapiau a chyfarwyddiadau, Bluetooth, NFC, symudiad a chwmpawd, sganio codau bar a dogfennau, chwarae a recordio sain, botymau teclynnau sy'n rhedeg sgriptiau, a therfynell Python, Node a Linux lawn o amgylch y cyfan. Mae'r [cyfeirnod](reference/index.md) yn rhestru pob dull.

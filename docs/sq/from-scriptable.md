# Kalimi nga Scriptable

Pothuajse çdo API e Scriptable ka një metodë të Cove SDK me të njëjtin funksion, kështu që shumica e skripteve kalojnë duke riemërtuar thirrjet; mund të mbani JavaScript (Cove Node) ose të kaloni në Python, dhe gjithashtu merrni një terminal të plotë, npm dhe pip.

## Dallimet kryesore

- **Dy gjuhë.** Thirrjet në Python presin përgjigjen e tyre: `events = cove.pim.calendar.get_events()`. Thirrjet në Node kthejnë Promises, si në Scriptable: `await pim.calendar.getEvents()`.
- **Funksione të thjeshta, jo objekte.** Në vend të `let a = new Alert(); a.title = ...; await a.presentAlert()`, ju thërrisni një metodë të vetme me të gjitha vlerat e saj: `cove.ui.alert(title=..., actions=[...])`.
- **Anulimi nuk është gabim.** Një dritare dialogu ose zgjedhësi i mbyllur kthen `None` (Python) ose `null` (Node). Sinjalizimet e Scriptable kthejnë -1.
- **Miniaplikacionet janë paraqitje.** Scriptable ekzekuton skriptin tuaj për të vizatuar një miniaplikacion. Në Cove, një skript dërgon një paraqitje një herë me `extension.widget.set`, dhe miniaplikacioni e shfaq atë deri në `set` tjetër. Një skript rifreskimi ose një skript butoni dërgon një të re. Nuk ka `DrawContext`; krijoni figura me Pillow ose Matplotlib dhe vendosini në paraqitje si skedarë imazhi.
- **Skedarët janë skedarë normalë.** Pa `FileManager`: përdorni `open()`, `pathlib`, `fs`. Dosja e Cove është Në iPhone-in tim › Cove në aplikacionin Skedarët; funksionon edhe iCloud Drive › Cove.
- **Gabimet kanë kode.** Një thirrje e dështuar ngre `cove.CoveError` (Node: `CoveError`) me `code`, si `permission-denied` ose `needs-foreground`. Shihni [Konceptet](concepts.md).

## Çdo API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (butona, fletë veprimesh) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` me fusha teksti, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (modalitetet `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) për zgjedhjen e rreshtave; [ui.showWebPage](reference/ui.md#ui.showWebPage) për çdo gjë më të pasur |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (i shfaqur) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (i ngarkuar jashtë pamjes, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; shkurt `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); skedarët: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), shkurt `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | vlera `recurrence` e `createEvent` dhe `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), dhe `group` në `getContacts` |
| `ContactsContainer` | nuk disponohet: kontaktet vijnë nga të gjitha llogaritë |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): nyjet `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; ngjyrat dhe fontet janë vlera në paraqitje |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | lidhjet `cove://run?script=...` dhe `cove.context` (shihni [Ekzekutoni skripte nga Shkurtoret dhe lidhjet](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) dhe `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` ose `widget`; `{}` kur e keni ekzekutuar vetë |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | skripti thjesht përfundon; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | skedarë normalë në iCloud Drive › Cove, plus [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Nuk nevojiten në Cove, sepse Python dhe Node i kanë: `Request` (Requests, `fetch`), `FileManager` (skedarët), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` dhe `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` dhe `Size`: vizatoni me Pillow ose Matplotlib në Python.

## Sinjalizimet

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

Një fushë teksti: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` kthen tekstin, ose `None` nëse anulohet.

## Kalendari dhe rikujtuesit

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

`getEvents` pa data kthen shtatë ditët e ardhshme nga fillimi i ditës së sotme. Datat janë tekst ISO 8601, në të dyja drejtimet. Rikujtuesit e përsëritur nuk mund të krijohen ende; ngjarjet e përsëritura munden (`recurrence`).

## Njoftimet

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

`actions` shton deri në katër butona; `run` emërton një skript që ekzekutohet kur preket njoftimi, dhe ai skript gjen `{"source": "notification", "notification": {"id", "action"}}` në `cove.context`. `url` hap një lidhje në vend të kësaj.

## Miniaplikacionet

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

Pastaj shtoni miniaplikacionin "Cove Script" në ekranin bazë, modifikoheni dhe zgjidhni `water`. Aty ku Scriptable kalon një parametër miniaplikacioni, zgjidhni një id të ndryshme miniaplikacioni për secilin. Miniaplikacionet në Cove mund të kenë gjithashtu butona që ekzekutojnë një skript pa hapur aplikacionin: shihni [Një miniaplikacion uji me një buton](guides/water-widget.md).

## Shkurtoret dhe lidhjet

- Veprimi "Run Script" i Scriptable bëhet **Run Python Script**, **Run Python Code** ose **Run Shell Command** në Cove (për `node`, bash dhe të tjerë).
- `args.shortcutParameter` bëhet `cove.shortcuts.get_input()`, hyrja e **Run Shell Command**; veprimet në Python i kalojnë argumentet si `sys.argv`.
- `Script.setShortcutOutput(value)` bëhet `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` bëhet `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` bëhet `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, e cila kthen `{status, params}`.

Detajet në [Ekzekutoni skripte nga Shkurtoret dhe lidhjet](guides/shortcuts.md).

## Pajisja

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` ka gjithashtu `isDarkMode`, `isLowPowerMode`, `batteryState`, madhësinë e ekranit dhe zonën kohore. Cilësimet e gjuhës dhe rajonit janë në `cove.device.locale.get_all()`. Emri vetjak i pajisjes nuk është i disponueshëm.

## Ende jo në Cove

- Zgjedhja e një dosjeje me `DocumentPicker.openFolder`: zgjidhni skedarë me `data.fileImport.pick`, ose hapni dosjen në Cove.
- `ContactsContainer`, rikujtuesit e përsëritur, heqja e fotove nga biblioteka.

## Çfarë shton Cove

Gjëra që Scriptable nuk i ka: skripte automatike përdoruesi në Safari (`*.user.js`) krahas skripteve të fletës së ndarjes ([Safari dhe fleta e ndarjes](guides/safari-and-share.md)), modeli në pajisje dhe përkthimi jashtë linje (`ai.*`), Aktivitetet e drejtpërdrejta, artikujt e Spotlight, alarmet dhe kohëmatësit, Shëndeti, moti, hartat dhe udhëzimet, Bluetooth, NFC, lëvizja dhe busulla, skanimi i barkodeve dhe dokumenteve, luajtja dhe regjistrimi i audios, butonat e miniaplikacioneve që ekzekutojnë skripte, dhe një terminal i plotë Python, Node dhe Linux rreth gjithë kësaj. [Referenca](reference/index.md) liston çdo metodë.

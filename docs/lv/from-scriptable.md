# Pāreja no Scriptable

Gandrīz katram Scriptable API ir Cove SDK metode ar tādu pašu uzdevumu, tāpēc lielāko daļu skriptu var pārcelt, pārdēvējot izsaukumus; varat turpināt izmantot JavaScript (Cove Node) vai pāriet uz Python, un jūs iegūstat arī pilnvērtīgu termināli, npm un pip.

## Galvenās atšķirības

- **Divas valodas.** Python izsaukumi gaida atbildi: `events = cove.pim.calendar.get_events()`. Node izsaukumi atgriež Promise objektus, tāpat kā Scriptable: `await pim.calendar.getEvents()`.
- **Parastas funkcijas, nevis objekti.** Tā vietā, lai rakstītu `let a = new Alert(); a.title = ...; await a.presentAlert()`, jūs izsaucat vienu metodi ar visām tās vērtībām: `cove.ui.alert(title=..., actions=[...])`.
- **Atcelšana nav kļūda.** Aizvērts dialoglodziņš vai atlasītājs atgriež `None` (Python) vai `null` (Node). Scriptable brīdinājumi atgriež -1.
- **Logrīki ir izkārtojumi.** Scriptable palaiž jūsu skriptu, lai uzzīmētu logrīku. Lietotnē Cove skripts vienu reizi nosūta izkārtojumu ar `extension.widget.set`, un logrīks to rāda līdz nākamajam `set` izsaukumam. Atsvaidzināšanas skripts vai pogas skripts nosūta jaunu izkārtojumu. Šeit nav `DrawContext`; veidojiet attēlus ar Pillow vai Matplotlib un ievietojiet tos izkārtojumā kā attēlu datnes.
- **Datnes ir parastas datnes.** Nav `FileManager`: izmantojiet `open()`, `pathlib`, `fs`. Cove mape ir Manā iPhone › Cove lietotnē Datnes; darbojas arī iCloud Drive › Cove.
- **Kļūdām ir kodi.** Neveiksmīgs izsaukums izsauc `cove.CoveError` (Node: `CoveError`) ar `code`, piemēram, `permission-denied` vai `needs-foreground`. Skatiet [Jēdzieni](concepts.md).

## Visi API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (pogas, darbību lapa) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` ar teksta laukiem, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (režīmi `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) rindu izvēlei; [ui.showWebPage](reference/ui.md#ui.showWebPage) jebkam bagātīgākam |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (redzams) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (ielādēts neredzami, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; īsās formas `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); datnēm: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), īsā forma `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` un `updateEvent` vērtība `recurrence`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups) un `group` metodē `getContacts` |
| `ContactsContainer` | nav pieejams: kontakti tiek iegūti no visiem kontiem |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): mezgli `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; krāsas un fonti ir vērtības izkārtojumā |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` saites un `cove.context` (skatiet [Skriptu palaišana no Saīsnēm un saitēm](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) un `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` vai `widget`; `{}` kad palaidāt paši |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | skripts vienkārši beidzas; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | parastas datnes mapē iCloud Drive › Cove, kā arī [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Lietotnē Cove nav nepieciešami, jo Python un Node tos jau nodrošina: `Request` (Requests, `fetch`), `FileManager` (datnes), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` un `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` un `Size`: zīmējiet ar Pillow vai Matplotlib valodā Python.

## Brīdinājumi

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

Teksta lauks: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` atgriež tekstu vai `None`, ja tiek nospiesta atcelšana.

## Kalendārs un atgādinājumi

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

`getEvents` bez datumiem atgriež nākamo septiņu dienu notikumus no šodienas sākuma. Datumi abos virzienos ir ISO 8601 teksts. Atkārtotus atgādinājumus vēl nevar izveidot; atkārtotus notikumus var (`recurrence`).

## Paziņojumi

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

`actions` pievieno līdz četrām pogām; `run` norāda skriptu, kas jāpalaiž, kad paziņojums tiek pieskarts, un šis skripts mainīgajā `cove.context` atrod `{"source": "notification", "notification": {"id", "action"}}`. `url` tā vietā atver saiti.

## Logrīki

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

Pēc tam pievienojiet sākuma ekrānam logrīku "Cove Script", rediģējiet to un izvēlieties `water`. Tur, kur Scriptable nodod logrīka parametru, katram logrīkam izvēlieties citu logrīka ID. Logrīkiem lietotnē Cove var būt arī pogas, kas palaiž skriptu, neatverot lietotni: skatiet [Ūdens logrīks ar pogu](guides/water-widget.md).

## Saīsnes un saites

- Scriptable darbība "Run Script" lietotnē Cove kļūst par **Run Python Script**, **Run Python Code** vai **Run Shell Command** (priekš `node`, bash un citiem).
- `args.shortcutParameter` kļūst par `cove.shortcuts.get_input()`, kas ir **Run Shell Command** ievade; Python darbības nodod argumentus kā `sys.argv`.
- `Script.setShortcutOutput(value)` kļūst par `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` kļūst par `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` kļūst par `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, kas atgriež `{status, params}`.

Sīkāka informācija: [Skriptu palaišana no Saīsnēm un saitēm](guides/shortcuts.md).

## Ierīce

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` satur arī `isDarkMode`, `isLowPowerMode`, `batteryState`, ekrāna izmēru un laika joslu. Valodas un reģiona iestatījumi atrodas `cove.device.locale.get_all()`. Pašas ierīces nosaukums nav pieejams.

## Vēl nav lietotnē Cove

- Mapes izvēle ar `DocumentPicker.openFolder`: atlasiet datnes ar `data.fileImport.pick` vai atveriet mapi lietotnē Cove.
- `ContactsContainer`, atkārtoti atgādinājumi, fotoattēlu dzēšana no bibliotēkas.

## Ko Cove pievieno

Lietas, kuru nav Scriptable: automātiski Safari lietotāja skripti (`*.user.js`) līdztekus kopīgošanas lapas skriptiem ([Safari un kopīgošanas lapa](guides/safari-and-share.md)), ierīcē darbojošs modelis un bezsaistes tulkošana (`ai.*`), Tiešraides darbības, Spotlight vienumi, modinātāji un taimeri, Veselība, laikapstākļi, kartes un maršruti, Bluetooth, NFC, kustība un kompass, svītrkodu un dokumentu skenēšana, audio atskaņošana un ierakstīšana, logrīku pogas, kas palaiž skriptus, un pilnvērtīgs Python, Node un Linux terminālis tam visam apkārt. Visas metodes ir uzskaitītas [atsaucē](reference/index.md).

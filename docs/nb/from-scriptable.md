# Når du kommer fra Scriptable

Nesten alle Scriptable-API-er har en Cove SDK-metode med samme oppgave, så de fleste skript kan flyttes over ved å gi kallene nytt navn; du kan beholde JavaScript (Cove Node) eller bytte til Python, og du får også en fullverdig terminal, npm og pip.

## De viktigste forskjellene

- **To språk.** Python-kall venter på svaret sitt: `events = cove.pim.calendar.get_events()`. Node-kall returnerer Promises, som i Scriptable: `await pim.calendar.getEvents()`.
- **Enkle funksjoner, ikke objekter.** I stedet for `let a = new Alert(); a.title = ...; await a.presentAlert()`, kaller du én metode med alle verdiene: `cove.ui.alert(title=..., actions=[...])`.
- **Avbryt er ikke en feil.** En lukket dialog eller velger returnerer `None` (Python) eller `null` (Node). Scriptables varsler returnerer -1.
- **Widgeter er oppsett.** Scriptable kjører skriptet ditt for å tegne en widget. I Cove sender et skript et oppsett én gang med `extension.widget.set`, og widgeten viser det frem til neste `set`. Et oppdateringsskript eller et knappeskript sender et nytt. Det finnes ingen `DrawContext`; lag bilder med Pillow eller Matplotlib og legg dem inn i oppsettet som bildefiler.
- **Filer er vanlige filer.** Ingen `FileManager`: bruk `open()`, `pathlib`, `fs`. Coves mappe er På min iPhone › Cove i Filer-appen; iCloud Drive › Cove fungerer også.
- **Feil har koder.** Et mislykket kall utløser `cove.CoveError` (Node: `CoveError`) med `code`, som `permission-denied` eller `needs-foreground`. Se [Konsepter](concepts.md).

## Alle API-er

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (knapper, handlingsark) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` med tekstfelt, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (modi `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) for å velge rader; [ui.showWebPage](reference/ui.md#ui.showWebPage) for alt rikere |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (vist) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (lastet ute av syne, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; kortform `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); filer: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), kortform `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | verdien `recurrence` i `createEvent` og `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), og `group` i `getContacts` |
| `ContactsContainer` | ikke tilgjengelig: kontakter kommer fra alle kontoer |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): noder `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; farger og fonter er verdier i oppsettet |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | lenker av typen `cove://run?script=...` og `cove.context` (se [Kjør skript fra Snarveier og lenker](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) og `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` eller `widget`; `{}` når du kjørte det selv |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | skriptet avsluttes bare; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | vanlige filer i iCloud Drive › Cove, pluss [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Ikke nødvendig i Cove, fordi Python og Node har dem: `Request` (Requests, `fetch`), `FileManager` (filer), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` og `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` og `Size`: tegn med Pillow eller Matplotlib i Python.

## Varsler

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

Et tekstfelt: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` returnerer teksten, eller `None` ved Avbryt.

## Kalender og påminnelser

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

`getEvents` uten datoer returnerer de neste sju dagene fra starten av i dag. Datoer er ISO 8601-tekst, begge veier. Gjentakende påminnelser kan ikke lages ennå; gjentakende hendelser kan (`recurrence`).

## Varslinger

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

`actions` legger til opptil fire knapper; `run` angir et skript som skal kjøres når varslingen trykkes på, og det skriptet finner `{"source": "notification", "notification": {"id", "action"}}` i `cove.context`. `url` åpner en lenke i stedet.

## Widgeter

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

Legg deretter til widgeten «Cove Script» på hjemskjermen, rediger den og velg `water`. Der Scriptable sender en widgetparameter, velger du en annen widget-id per widget. Widgeter i Cove kan også ha knapper som kjører et skript uten å åpne appen: se [En vannwidget med knapp](guides/water-widget.md).

## Snarveier og lenker

- Scriptables handling «Run Script» blir til Coves **Run Python Script**, **Run Python Code** eller **Run Shell Command** (for `node`, bash og andre).
- `args.shortcutParameter` blir til `cove.shortcuts.get_input()`, som er inndataene til **Run Shell Command**; Python-handlinger sender argumenter som `sys.argv`.
- `Script.setShortcutOutput(value)` blir til `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` blir til `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` blir til `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, som returnerer `{status, params}`.

Detaljer i [Kjør skript fra Snarveier og lenker](guides/shortcuts.md).

## Enhet

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` har også `isDarkMode`, `isLowPowerMode`, `batteryState`, skjermstørrelsen og tidssonen. Språk- og regioninnstillinger ligger i `cove.device.locale.get_all()`. Enhetens eget navn er ikke tilgjengelig.

## Ikke i Cove ennå

- Velge en mappe med `DocumentPicker.openFolder`: velg filer med `data.fileImport.pick`, eller åpne mappen i Cove.
- `ContactsContainer`, gjentakende påminnelser, fjerning av bilder fra biblioteket.

## Hva Cove legger til

Ting Scriptable ikke har: automatiske Safari-brukerskript (`*.user.js`) ved siden av delingsark-skript ([Safari og delingsarket](guides/safari-and-share.md)), modellen på enheten og frakoblet oversettelse (`ai.*`), Direktesendte aktiviteter, Spotlight-elementer, alarmer og nedtellinger, Helse, vær, kart og veibeskrivelser, Bluetooth, NFC, bevegelse og kompass, strekkode- og dokumentskanning, lydavspilling og -opptak, widgetknapper som kjører skript, og en fullverdig Python-, Node- og Linux-terminal rundt det hele. [Referansen](reference/index.md) lister opp alle metoder.

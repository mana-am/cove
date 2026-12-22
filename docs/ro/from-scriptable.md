# Trecerea de la Scriptable

Aproape fiecare API Scriptable are o metodă Cove SDK cu același rol, așa că majoritatea scripturilor se mută prin redenumirea apelurilor; poți păstra JavaScript (Cove Node) sau poți trece la Python, iar în plus primești un terminal complet, npm și pip.

## Principalele diferențe

- **Două limbaje.** Apelurile Python așteaptă răspunsul: `events = cove.pim.calendar.get_events()`. Apelurile Node returnează Promise-uri, la fel ca în Scriptable: `await pim.calendar.getEvents()`.
- **Funcții simple, nu obiecte.** În loc de `let a = new Alert(); a.title = ...; await a.presentAlert()`, apelezi o singură metodă cu toate valorile ei: `cove.ui.alert(title=..., actions=[...])`.
- **Anularea nu este o eroare.** Un dialog sau un selector închis returnează `None` (Python) sau `null` (Node). Alertele din Scriptable returnează -1.
- **Widgeturile sunt layouturi.** Scriptable rulează scriptul tău pentru a desena un widget. În Cove, un script trimite un layout o singură dată cu `extension.widget.set`, iar widgetul îl afișează până la următorul `set`. Un script de reîmprospătare sau un script de buton trimite unul nou. Nu există `DrawContext`; creezi imagini cu Pillow sau Matplotlib și le pui în layout ca fișiere imagine.
- **Fișierele sunt fișiere normale.** Fără `FileManager`: folosește `open()`, `pathlib`, `fs`. Dosarul Cove este Pe iPhone-ul meu › Cove în aplicația Fișiere; funcționează și iCloud Drive › Cove.
- **Erorile au coduri.** Un apel eșuat ridică `cove.CoveError` (Node: `CoveError`) cu `code`, cum ar fi `permission-denied` sau `needs-foreground`. Vezi [Concepte](concepts.md).

## Fiecare API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (butoane, foaie de acțiuni) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` cu câmpuri de text, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (moduri `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) pentru alegerea rândurilor; [ui.showWebPage](reference/ui.md#ui.showWebPage) pentru orice mai complex |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (afișat) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (încărcat în fundal, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; prescurtat `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); fișiere: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), prescurtat `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | valoarea `recurrence` a `createEvent` și `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups) și `group` în `getContacts` |
| `ContactsContainer` | indisponibil: contactele provin din toate conturile |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): noduri `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; culorile și fonturile sunt valori în layout |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | linkuri `cove://run?script=...` și `cove.context` (vezi [Rulează scripturi din Scurtături și linkuri](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) și `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` sau `widget`; `{}` când l-ai rulat tu |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | scriptul pur și simplu se termină; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | fișiere normale în iCloud Drive › Cove, plus [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Nu sunt necesare în Cove, deoarece Python și Node le au deja: `Request` (Requests, `fetch`), `FileManager` (fișiere), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` și `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` și `Size`: desenează cu Pillow sau Matplotlib în Python.

## Alerte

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

Un câmp de text: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` returnează textul sau `None` la Anulare.

## Calendar și mementouri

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

`getEvents` fără date returnează următoarele șapte zile de la începutul zilei de azi. Datele sunt text ISO 8601, în ambele sensuri. Mementourile recurente nu pot fi create încă; evenimentele recurente pot (`recurrence`).

## Notificări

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

`actions` adaugă până la patru butoane; `run` indică un script de rulat când notificarea este atinsă, iar acel script găsește `{"source": "notification", "notification": {"id", "action"}}` în `cove.context`. `url` deschide în schimb un link.

## Widgeturi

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

Apoi adaugă widgetul "Cove Script" pe ecranul principal, editează-l și alege `water`. Acolo unde Scriptable transmite un parametru de widget, alege un id de widget diferit pentru fiecare widget. Widgeturile din Cove pot avea și butoane care rulează un script fără a deschide aplicația: vezi [Un widget pentru apă cu buton](guides/water-widget.md).

## Scurtături și linkuri

- Acțiunea "Run Script" din Scriptable devine în Cove **Run Python Script**, **Run Python Code** sau **Run Shell Command** (pentru `node`, bash și altele).
- `args.shortcutParameter` devine `cove.shortcuts.get_input()`, intrarea pentru **Run Shell Command**; acțiunile Python transmit argumentele ca `sys.argv`.
- `Script.setShortcutOutput(value)` devine `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` devine `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` devine `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, care returnează `{status, params}`.

Detalii în [Rulează scripturi din Scurtături și linkuri](guides/shortcuts.md).

## Dispozitiv

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` include și `isDarkMode`, `isLowPowerMode`, `batteryState`, dimensiunea ecranului și fusul orar. Setările de limbă și regiune se află în `cove.device.locale.get_all()`. Numele propriu al dispozitivului nu este disponibil.

## Încă indisponibile în Cove

- Alegerea unui dosar cu `DocumentPicker.openFolder`: alege fișiere cu `data.fileImport.pick` sau deschide dosarul în Cove.
- `ContactsContainer`, mementouri recurente, eliminarea pozelor din bibliotecă.

## Ce adaugă Cove

Lucruri pe care Scriptable nu le are: scripturi de utilizator Safari automate (`*.user.js`) alături de scripturile din foaia de partajare ([Safari și foaia de partajare](guides/safari-and-share.md)), modelul pe dispozitiv și traducerea offline (`ai.*`), Activități live, elemente Spotlight, alarme și temporizatoare, Sănătate, vreme, hărți și indicații de orientare, Bluetooth, NFC, mișcare și busolă, scanare de coduri de bare și documente, redare și înregistrare audio, butoane pe widgeturi care rulează scripturi și un terminal complet Python, Node și Linux peste toate acestea. [Referința](reference/index.md) listează fiecare metodă.

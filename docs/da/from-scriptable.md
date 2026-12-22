# Når du kommer fra Scriptable

Næsten alle Scriptable-API'er har en Cove SDK-metode med samme opgave, så de fleste scripts kan flyttes ved at omdøbe kaldene; du kan beholde JavaScript (Cove Node) eller skifte til Python, og du får også en fuld terminal, npm og pip.

## De vigtigste forskelle

- **To sprog.** Python-kald venter på svar: `events = cove.pim.calendar.get_events()`. Node-kald returnerer Promises, ligesom i Scriptable: `await pim.calendar.getEvents()`.
- **Almindelige funktioner, ikke objekter.** I stedet for `let a = new Alert(); a.title = ...; await a.presentAlert()` kalder du én metode med alle dens værdier: `cove.ui.alert(title=..., actions=[...])`.
- **Annullering er ikke en fejl.** En lukket dialog eller vælger returnerer `None` (Python) eller `null` (Node). Scriptables alarmer returnerer -1.
- **Widgets er layouts.** Scriptable kører dit script for at tegne en widget. I Cove sender et script et layout én gang med `extension.widget.set`, og widgetten viser det indtil næste `set`. Et opdateringsscript eller et knapscript sender et nyt. Der er ingen `DrawContext`; lav billeder med Pillow eller Matplotlib, og sæt dem ind i layoutet som billedfiler.
- **Filer er almindelige filer.** Ingen `FileManager`: brug `open()`, `pathlib`, `fs`. Coves mappe er På min iPhone › Cove i appen Arkiver; iCloud Drive › Cove virker også.
- **Fejl har koder.** Et mislykket kald udløser `cove.CoveError` (Node: `CoveError`) med `code`, såsom `permission-denied` eller `needs-foreground`. Se [Koncepter](concepts.md).

## Alle API'er

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (knapper, handlingsark) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` med tekstfelter, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (tilstande `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) til valg af rækker; [ui.showWebPage](reference/ui.md#ui.showWebPage) til alt mere avanceret |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (vist) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (indlæst skjult, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; kort `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); filer: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), kort `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | værdien `recurrence` i `createEvent` og `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), og `group` i `getContacts` |
| `ContactsContainer` | ikke tilgængelig: kontakter kommer fra alle konti |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): noder `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; farver og skrifttyper er værdier i layoutet |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...`-links og `cove.context` (se [Kør scripts fra Genveje og links](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) og `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` eller `widget`; `{}` når du selv har kørt det |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | scriptet slutter blot; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | almindelige filer i iCloud Drive › Cove, plus [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Ikke nødvendigt i Cove, fordi Python og Node har dem: `Request` (Requests, `fetch`), `FileManager` (filer), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` og `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` og `Size`: tegn med Pillow eller Matplotlib i Python.

## Alarmer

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

Et tekstfelt: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` returnerer teksten eller `None` ved Annuller.

## Kalender og påmindelser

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

`getEvents` uden datoer returnerer de næste syv dage fra begyndelsen af i dag. Datoer er ISO 8601-tekst begge veje. Gentagne påmindelser kan ikke oprettes endnu; gentagne begivenheder kan (`recurrence`).

## Notifikationer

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

`actions` tilføjer op til fire knapper; `run` angiver et script, der skal køres, når der trykkes på notifikationen, og det script finder `{"source": "notification", "notification": {"id", "action"}}` i `cove.context`. `url` åbner et link i stedet.

## Widgets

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

Tilføj derefter widgetten "Cove Script" til hjemmeskærmen, rediger den, og vælg `water`. Hvor Scriptable sender en widget-parameter, vælger du et forskelligt widget-id pr. widget. Widgets i Cove kan også have knapper, der kører et script uden at åbne appen: se [En vand-widget med en knap](guides/water-widget.md).

## Genveje og links

- Scriptables handling "Run Script" bliver i Cove til **Run Python Script**, **Run Python Code** eller **Run Shell Command** (til `node`, bash og andre).
- `args.shortcutParameter` bliver til `cove.shortcuts.get_input()`, som er inputtet til **Run Shell Command**; Python-handlinger sender argumenter som `sys.argv`.
- `Script.setShortcutOutput(value)` bliver til `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` bliver til `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` bliver til `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, som returnerer `{status, params}`.

Detaljer i [Kør scripts fra Genveje og links](guides/shortcuts.md).

## Enhed

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` indeholder også `isDarkMode`, `isLowPowerMode`, `batteryState`, skærmstørrelsen og tidszonen. Sprog- og områdeindstillinger findes i `cove.device.locale.get_all()`. Enhedens eget navn er ikke tilgængeligt.

## Ikke i Cove endnu

- Valg af en mappe med `DocumentPicker.openFolder`: vælg filer med `data.fileImport.pick`, eller åbn mappen i Cove.
- `ContactsContainer`, gentagne påmindelser, fjernelse af fotos fra biblioteket.

## Det, Cove tilføjer

Ting, Scriptable ikke har: automatiske Safari-brugerscripts (`*.user.js`) sammen med delingsark-scripts ([Safari og delingsarket](guides/safari-and-share.md)), modellen på enheden og offline-oversættelse (`ai.*`), Liveaktiviteter, Spotlight-emner, alarmer og timere, Sundhed, vejr, kort og rutevejledning, Bluetooth, NFC, bevægelse og kompas, stregkode- og dokumentscanning, lydafspilning og -optagelse, widget-knapper der kører scripts, samt en fuld Python-, Node- og Linux-terminal omkring det hele. [Referencen](reference/index.md) oplister hver enkelt metode.

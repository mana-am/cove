# Att byta från Scriptable

Nästan varje Scriptable-API har en Cove SDK-metod med samma funktion, så de flesta skript kan flyttas över genom att byta namn på anropen. Du kan behålla JavaScript (Cove Node) eller byta till Python, och du får dessutom en komplett terminal, npm och pip.

## De största skillnaderna

- **Två språk.** Python-anrop väntar på sitt svar: `events = cove.pim.calendar.get_events()`. Node-anrop returnerar Promises, precis som i Scriptable: `await pim.calendar.getEvents()`.
- **Vanliga funktioner, inte objekt.** I stället för `let a = new Alert(); a.title = ...; await a.presentAlert()` anropar du en metod med alla dess värden: `cove.ui.alert(title=..., actions=[...])`.
- **Avbryt är inget fel.** En stängd dialogruta eller väljare returnerar `None` (Python) eller `null` (Node). Scriptables varningar returnerar -1.
- **Widgetar är layouter.** Scriptable kör ditt skript för att rita en widget. I Cove skickar ett skript en layout en gång med `extension.widget.set`, och widgeten visar den tills nästa `set`. Ett uppdateringsskript eller ett knappskript skickar en ny. Det finns ingen `DrawContext`; skapa bilder med Pillow eller Matplotlib och lägg in dem i layouten som bildfiler.
- **Filer är vanliga filer.** Ingen `FileManager`: använd `open()`, `pathlib`, `fs`. Coves mapp är På min iPhone › Cove i appen Filer; iCloud Drive › Cove fungerar också.
- **Fel har koder.** Ett misslyckat anrop genererar `cove.CoveError` (Node: `CoveError`) med `code`, till exempel `permission-denied` eller `needs-foreground`. Se [Koncept](concepts.md).

## Alla API:er

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (knappar, åtgärdsblad) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` med textfält, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (lägen `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) för att välja rader; [ui.showWebPage](reference/ui.md#ui.showWebPage) för mer avancerat innehåll |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (visad) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (laddad i bakgrunden, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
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
| `RecurrenceRule` | värdet `recurrence` i `createEvent` och `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), och `group` i `getContacts` |
| `ContactsContainer` | inte tillgängligt: kontakter hämtas från alla konton |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): noder `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; färger och typsnitt är värden i layouten |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | länkar med `cove://run?script=...` och `cove.context` (se [Kör skript från Genvägar och länkar](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) och `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` eller `widget`; `{}` när du körde det själv |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | skriptet avslutas helt enkelt; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | vanliga filer i iCloud Drive › Cove, plus [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Behövs inte i Cove, eftersom Python och Node har dem inbyggt: `Request` (Requests, `fetch`), `FileManager` (filer), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` och `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` och `Size`: rita med Pillow eller Matplotlib i Python.

## Varningar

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

Ett textfält: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` returnerar texten, eller `None` vid Avbryt.

## Kalender och påminnelser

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

`getEvents` utan datum returnerar de kommande sju dagarna från början av dagen idag. Datum är ISO 8601-text åt båda hållen. Återkommande påminnelser kan inte skapas än; återkommande händelser kan det (`recurrence`).

## Notiser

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

`actions` lägger till upp till fyra knappar; `run` anger ett skript som körs när man trycker på notisen, och det skriptet hittar `{"source": "notification", "notification": {"id", "action"}}` i `cove.context`. `url` öppnar en länk i stället.

## Widgetar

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

Lägg sedan till widgeten "Cove Script" på hemskärmen, redigera den och välj `water`. Där Scriptable skickar en widgetparameter väljer du i stället ett annat widget-id per widget. Widgetar i Cove kan också ha knappar som kör ett skript utan att öppna appen: se [En vattenwidget med en knapp](guides/water-widget.md).

## Genvägar och länkar

- Scriptables åtgärd "Run Script" blir Coves **Run Python Script**, **Run Python Code** eller **Run Shell Command** (för `node`, bash med flera).
- `args.shortcutParameter` blir `cove.shortcuts.get_input()`, som är indata för **Run Shell Command**; Python-åtgärder skickar argument som `sys.argv`.
- `Script.setShortcutOutput(value)` blir `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` blir `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` blir `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, som returnerar `{status, params}`.

Mer information finns i [Kör skript från Genvägar och länkar](guides/shortcuts.md).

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

`get_info` innehåller också `isDarkMode`, `isLowPowerMode`, `batteryState`, skärmstorleken och tidszonen. Språk- och regioninställningar finns i `cove.device.locale.get_all()`. Enhetens eget namn är inte tillgängligt.

## Inte i Cove ännu

- Att välja en mapp med `DocumentPicker.openFolder`: välj filer med `data.fileImport.pick`, eller öppna mappen i Cove.
- `ContactsContainer`, återkommande påminnelser, att ta bort bilder från biblioteket.

## Vad Cove lägger till

Saker som Scriptable inte har: automatiska Safari-användarskript (`*.user.js`) tillsammans med delningsbladsskript ([Safari och delningsbladet](guides/safari-and-share.md)), den lokala modellen och offline-översättning (`ai.*`), Liveaktiviteter, Spotlight-objekt, alarm och timers, Hälsa, väder, kartor och vägbeskrivningar, Bluetooth, NFC, rörelse och kompass, streckkods- och dokumentskanning, ljuduppspelning och inspelning, widgetknappar som kör skript samt en komplett Python-, Node- och Linux-terminal runt alltihop. I [referensen](reference/index.md) finns alla metoder listade.

# Overstappen van Scriptable

Bijna elke Scriptable-API heeft een Cove SDK-methode met dezelfde functie, dus de meeste scripts zet je over door aanroepen te hernoemen; je kunt JavaScript (Cove Node) blijven gebruiken of overstappen op Python, en je krijgt er ook een volledige terminal, npm en pip bij.

## De belangrijkste verschillen

- **Twee talen.** Python-aanroepen wachten op hun antwoord: `events = cove.pim.calendar.get_events()`. Node-aanroepen geven Promises terug, net als in Scriptable: `await pim.calendar.getEvents()`.
- **Gewone functies, geen objecten.** In plaats van `let a = new Alert(); a.title = ...; await a.presentAlert()` roep je één methode aan met alle waarden: `cove.ui.alert(title=..., actions=[...])`.
- **Annuleren is geen fout.** Een gesloten dialoogvenster of kiezer geeft `None` (Python) of `null` (Node) terug. Meldingen van Scriptable geven -1 terug.
- **Widgets zijn lay-outs.** Scriptable voert je script uit om een widget te tekenen. In Cove stuurt een script eenmaal een lay-out met `extension.widget.set`, en de widget toont deze tot de volgende `set`. Een vernieuwingsscript of een knopscript stuurt een nieuwe. Er is geen `DrawContext`; maak afbeeldingen met Pillow of Matplotlib en zet ze als afbeeldingsbestanden in de lay-out.
- **Bestanden zijn gewone bestanden.** Geen `FileManager`: gebruik `open()`, `pathlib`, `fs`. De map van Cove is Op mijn iPhone › Cove in de Bestanden-app; iCloud Drive › Cove werkt ook.
- **Fouten hebben codes.** Een mislukte aanroep werpt `cove.CoveError` (Node: `CoveError`) op met `code`, zoals `permission-denied` of `needs-foreground`. Zie [Concepten](concepts.md).

## Elke API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (knoppen, actieblad) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` met tekstvelden, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (modi `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) om rijen te kiezen; [ui.showWebPage](reference/ui.md#ui.showWebPage) voor iets uitgebreiders |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (getoond) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (buiten beeld geladen, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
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
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); bestanden: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), kort `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | de `recurrence`-waarde van `createEvent` en `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), en `group` in `getContacts` |
| `ContactsContainer` | niet beschikbaar: contacten komen uit alle accounts |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): knooppunten `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; kleuren en lettertypen zijn waarden in de lay-out |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...`-links en `cove.context` (zie [Scripts uitvoeren vanuit Opdrachten en links](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) en `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` of `widget`; `{}` wanneer je het zelf hebt uitgevoerd |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | het script eindigt gewoon; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | gewone bestanden in iCloud Drive › Cove, plus [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Niet nodig in Cove, omdat Python en Node ze al hebben: `Request` (Requests, `fetch`), `FileManager` (bestanden), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` en `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` en `Size`: teken met Pillow of Matplotlib in Python.

## Meldingen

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

Een tekstveld: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` geeft de tekst terug, of `None` bij Annuleren.

## Agenda en herinneringen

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

`getEvents` zonder datums geeft de komende zeven dagen vanaf het begin van vandaag terug. Datums zijn in beide richtingen ISO 8601-tekst. Herhalende herinneringen kunnen nog niet worden gemaakt; herhalende afspraken wel (`recurrence`).

## Notificaties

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

`actions` voegt tot vier knoppen toe; `run` noemt een script dat wordt uitgevoerd wanneer op de notificatie wordt getikt, en dat script vindt `{"source": "notification", "notification": {"id", "action"}}` in `cove.context`. `url` opent in plaats daarvan een link.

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

Voeg daarna de widget "Cove Script" toe aan het beginscherm, bewerk deze en kies `water`. Waar Scriptable een widgetparameter doorgeeft, kies je een andere widget-id per widget. Widgets in Cove kunnen ook knoppen hebben die een script uitvoeren zonder de app te openen: zie [Een waterwidget met een knop](guides/water-widget.md).

## Opdrachten en links

- De taak "Run Script" van Scriptable wordt in Cove **Run Python Script**, **Run Python Code** of **Run Shell Command** (voor `node`, bash en andere).
- `args.shortcutParameter` wordt `cove.shortcuts.get_input()`, de invoer van **Run Shell Command**; Python-taken geven argumenten door als `sys.argv`.
- `Script.setShortcutOutput(value)` wordt `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` wordt `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` wordt `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, wat `{status, params}` teruggeeft.

Details in [Scripts uitvoeren vanuit Opdrachten en links](guides/shortcuts.md).

## Apparaat

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` bevat ook `isDarkMode`, `isLowPowerMode`, `batteryState`, de schermgrootte en de tijdzone. Taal- en regio-instellingen staan in `cove.device.locale.get_all()`. De eigen naam van het apparaat is niet beschikbaar.

## Nog niet in Cove

- Een map kiezen met `DocumentPicker.openFolder`: kies bestanden met `data.fileImport.pick`, of open de map in Cove.
- `ContactsContainer`, herhalende herinneringen, foto's verwijderen uit de bibliotheek.

## Wat Cove toevoegt

Dingen die Scriptable niet heeft: automatische Safari-gebruikersscripts (`*.user.js`) naast scripts voor het deelmenu ([Safari en het deelmenu](guides/safari-and-share.md)), het on-device model en offline vertaling (`ai.*`), Live-activiteiten, Spotlight-items, wekkers en timers, Gezondheid, weer, kaarten en routebeschrijvingen, Bluetooth, NFC, beweging en kompas, barcode- en documentscanning, audio afspelen en opnemen, widgetknoppen die scripts uitvoeren, en een volledige Python-, Node- en Linux-terminal eromheen. De [referentie](reference/index.md) somt elke methode op.

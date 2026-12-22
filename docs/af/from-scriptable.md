# Kom jy vanaf Scriptable

Byna elke Scriptable-API het 'n Cove SDK-metode met dieselfde taak, so die meeste skripte skuif oor deur net die oproepe te hernoem; jy kan JavaScript (Cove Node) behou of oorskakel na Python, en jy kry ook 'n volledige terminaal, npm en pip.

## Die belangrikste verskille

- **Twee tale.** Python-oproepe wag vir hul antwoord: `events = cove.pim.calendar.get_events()`. Node-oproepe gee Promises terug, net soos in Scriptable: `await pim.calendar.getEvents()`.
- **Gewone funksies, nie objekte nie.** In plaas van `let a = new Alert(); a.title = ...; await a.presentAlert()`, roep jy een metode met al sy waardes: `cove.ui.alert(title=..., actions=[...])`.
- **Kanselleer is nie 'n fout nie.** 'n Geslote dialoog of kieser gee `None` (Python) of `null` (Node) terug. Scriptable se waarskuwings gee -1 terug.
- **Legstukke is uitlegte.** Scriptable laat jou skrip loop om 'n legstuk te teken. In Cove stuur 'n skrip een keer 'n uitleg met `extension.widget.set`, en die legstuk wys dit tot die volgende `set`. 'n Herlaaiskrip of 'n knoppie-skrip stuur 'n nuwe een. Daar is geen `DrawContext` nie; maak prente met Pillow of Matplotlib en sit dit in die uitleg as beeldlêers.
- **Lêers is gewone lêers.** Geen `FileManager` nie: gebruik `open()`, `pathlib`, `fs`. Cove se vouer is Op my iPhone › Cove in die Lêers-app; iCloud Drive › Cove werk ook.
- **Foute het kodes.** 'n Mislukte oproep gooi `cove.CoveError` (Node: `CoveError`) met `code`, soos `permission-denied` of `needs-foreground`. Sien [Konsepte](concepts.md).

## Elke API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (knoppies, aksieblad) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` met teksvelde, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (modusse `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) om rye te kies; [ui.showWebPage](reference/ui.md#ui.showWebPage) vir enigiets ryker |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (gewys) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (buite sig gelaai, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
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
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); lêers: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), kort `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | die `recurrence`-waarde van `createEvent` en `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), en `group` in `getContacts` |
| `ContactsContainer` | nie beskikbaar nie: kontakte kom van alle rekeninge af |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): nodusse `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; kleure en lettertipes is waardes in die uitleg |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...`-skakels en `cove.context` (sien [Laat skripte loop vanaf Kortpaaie en skakels](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) en `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` of `widget`; `{}` wanneer jy dit self laat loop het |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | die skrip eindig eenvoudig; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | gewone lêers in iCloud Drive › Cove, plus [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Nie nodig in Cove nie, want Python en Node het dit reeds: `Request` (Requests, `fetch`), `FileManager` (lêers), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` en `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` en `Size`: teken met Pillow of Matplotlib in Python.

## Waarskuwings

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

'n Teksveld: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` gee die teks terug, of `None` by Kanselleer.

## Kalender en herinneringe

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

`getEvents` sonder datums gee die volgende sewe dae vanaf die begin van vandag terug. Datums is ISO 8601-teks, albei kante toe. Herhalende herinneringe kan nog nie gemaak word nie; herhalende gebeure kan wel (`recurrence`).

## Kennisgewings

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

`actions` voeg tot vier knoppies by; `run` noem 'n skrip om te laat loop wanneer die kennisgewing getik word, en daardie skrip kry `{"source": "notification", "notification": {"id", "action"}}` in `cove.context`. `url` maak eerder 'n skakel oop.

## Legstukke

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

Voeg dan die "Cove Script"-legstuk by die tuisskerm, wysig dit en kies `water`. Waar Scriptable 'n legstukparameter deurgee, kies 'n ander legstuk-ID per legstuk. Legstukke in Cove kan ook knoppies hê wat 'n skrip laat loop sonder om die app oop te maak: sien ['n Waterlegstuk met 'n knoppie](guides/water-widget.md).

## Kortpaaie en skakels

- Scriptable se "Run Script"-aksie word Cove se **Run Python Script**, **Run Python Code** of **Run Shell Command** (vir `node`, bash en ander).
- `args.shortcutParameter` word `cove.shortcuts.get_input()`, die Input van **Run Shell Command**; Python-aksies gee Arguments deur as `sys.argv`.
- `Script.setShortcutOutput(value)` word `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` word `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` word `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, wat `{status, params}` teruggee.

Besonderhede in [Laat skripte loop vanaf Kortpaaie en skakels](guides/shortcuts.md).

## Toestel

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` het ook `isDarkMode`, `isLowPowerMode`, `batteryState`, die skermgrootte en die tydsone. Taal- en streekinstellings is in `cove.device.locale.get_all()`. Die toestel se eie naam is nie beskikbaar nie.

## Nog nie in Cove nie

- Om 'n vouer te kies met `DocumentPicker.openFolder`: kies lêers met `data.fileImport.pick`, of maak die vouer in Cove oop.
- `ContactsContainer`, herhalende herinneringe, verwydering van foto's uit die biblioteek.

## Wat Cove byvoeg

Dinge wat Scriptable nie het nie: outomatiese Safari-gebruikersskripte (`*.user.js`) saam met deelblad-skripte ([Safari en die Deelblad](guides/safari-and-share.md)), die toestelmodel en vanlyn vertaling (`ai.*`), Regstreekse aktiwiteite, Spotlight-items, wekkers en tydtellers, Gesondheid, weer, kaarte en aanwysings, Bluetooth, NFC, beweging en kompas, strepieskode- en dokumentskandering, oudioterugspeel en -opname, legstukknoppies wat skripte laat loop, en 'n volledige Python-, Node- en Linux-terminaal rondom dit alles. Die [verwysing](reference/index.md) lys elke metode.

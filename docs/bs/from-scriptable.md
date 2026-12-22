# Prelazak sa Scriptablea

Gotovo svaki Scriptable API ima metodu u Cove SDK-u s istim zadatkom, pa se većina skripti prebacuje preimenovanjem poziva; možete zadržati JavaScript (Cove Node) ili preći na Python, a dobijate i puni terminal, npm i pip.

## Glavne razlike

- **Dva jezika.** Python pozivi čekaju svoj odgovor: `events = cove.pim.calendar.get_events()`. Node pozivi vraćaju Promise, kao u Scriptableu: `await pim.calendar.getEvents()`.
- **Obične funkcije, a ne objekti.** Umjesto `let a = new Alert(); a.title = ...; await a.presentAlert()`, pozivate jednu metodu sa svim njenim vrijednostima: `cove.ui.alert(title=..., actions=[...])`.
- **Otkazivanje nije greška.** Zatvoreni dijalog ili birač vraća `None` (Python) ili `null` (Node). Scriptableova upozorenja vraćaju -1.
- **Widgeti su rasporedi.** Scriptable pokreće vašu skriptu da nacrta widget. U Coveu skripta jednom pošalje raspored pomoću `extension.widget.set`, a widget ga prikazuje do sljedećeg `set`. Skripta za osvježavanje ili skripta dugmeta šalje novi. Ne postoji `DrawContext`; slike pravite pomoću Pillow ili Matplotlib i stavljate ih u raspored kao datoteke slika.
- **Datoteke su obične datoteke.** Nema `FileManager`: koristite `open()`, `pathlib`, `fs`. Coveova fascikla je Na mom iPhoneu › Cove u aplikaciji Datoteke; iCloud Drive › Cove također radi.
- **Greške imaju kodove.** Neuspjeli poziv podiže `cove.CoveError` (Node: `CoveError`) s `code`, kao što je `permission-denied` ili `needs-foreground`. Pogledajte [Koncepti](concepts.md).

## Svaki API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (dugmad, lista radnji) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` s tekstualnim poljima, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (režimi `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) za biranje redova; [ui.showWebPage](reference/ui.md#ui.showWebPage) za nešto bogatije |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (prikazan) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (učitan van vidokruga, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; skraćeno `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); datoteke: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), skraćeno `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | vrijednost `recurrence` u `createEvent` i `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), i `group` u `getContacts` |
| `ContactsContainer` | nije dostupno: kontakti dolaze sa svih računa |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): čvorovi `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; boje i fontovi su vrijednosti u rasporedu |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | linkovi `cove://run?script=...` i `cove.context` (pogledajte [Pokretanje skripti iz Prečaca i linkova](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) i `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` ili `widget`; `{}` kada ste skriptu pokrenuli sami |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | skripta se jednostavno završi; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | obične datoteke u iCloud Drive › Cove, plus [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Nije potrebno u Coveu, jer ih Python i Node već imaju: `Request` (Requests, `fetch`), `FileManager` (datoteke), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` i `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` i `Size`: crtajte pomoću Pillow ili Matplotlib u Pythonu.

## Upozorenja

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

Tekstualno polje: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` vraća tekst, ili `None` pri otkazivanju.

## Kalendar i podsjetnici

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

`getEvents` bez datuma vraća narednih sedam dana od početka današnjeg dana. Datumi su ISO 8601 tekst, u oba smjera. Ponavljajući podsjetnici se još ne mogu praviti; ponavljajući događaji mogu (`recurrence`).

## Obavještenja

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

`actions` dodaje do četiri dugmeta; `run` navodi skriptu koja će se pokrenuti kada se obavještenje dodirne, a ta skripta pronalazi `{"source": "notification", "notification": {"id", "action"}}` u `cove.context`. `url` umjesto toga otvara link.

## Widgeti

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

Zatim dodajte widget "Cove Script" na početni ekran, uredite ga i odaberite `water`. Tamo gdje Scriptable prosljeđuje parametar widgeta, odaberite drugi id widgeta za svaki widget. Widgeti u Coveu također mogu imati dugmad koja pokreću skriptu bez otvaranja aplikacije: pogledajte [Widget za vodu s dugmetom](guides/water-widget.md).

## Prečaci i linkovi

- Scriptableova radnja "Run Script" postaje Coveov **Run Python Script**, **Run Python Code** ili **Run Shell Command** (za `node`, bash i druge).
- `args.shortcutParameter` postaje `cove.shortcuts.get_input()`, Input za **Run Shell Command**; Python radnje prosljeđuju Arguments kao `sys.argv`.
- `Script.setShortcutOutput(value)` postaje `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` postaje `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` postaje `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, što vraća `{status, params}`.

Detalji su u [Pokretanje skripti iz Prečaca i linkova](guides/shortcuts.md).

## Uređaj

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` također ima `isDarkMode`, `isLowPowerMode`, `batteryState`, veličinu ekrana i vremensku zonu. Postavke jezika i regije nalaze se u `cove.device.locale.get_all()`. Vlastito ime uređaja nije dostupno.

## Još nije u Coveu

- Biranje fascikle pomoću `DocumentPicker.openFolder`: odaberite datoteke pomoću `data.fileImport.pick` ili otvorite fasciklu u Coveu.
- `ContactsContainer`, ponavljajući podsjetnici, uklanjanje fotografija iz biblioteke.

## Šta Cove dodaje

Stvari koje Scriptable nema: automatske Safari korisničke skripte (`*.user.js`) uz skripte za list dijeljenja ([Safari i list dijeljenja](guides/safari-and-share.md)), model na uređaju i offline prevođenje (`ai.*`), Aktivnosti uživo, Spotlight stavke, alarme i tajmere, Zdravlje, vrijeme, mape i upute, Bluetooth, NFC, pokret i kompas, skeniranje barkodova i dokumenata, reprodukciju i snimanje zvuka, dugmad widgeta koja pokreću skripte, te puni Python, Node i Linux terminal oko svega toga. [Referenca](reference/index.md) navodi svaku metodu.

# Prelazak sa Scriptablea

Gotovo svaki Scriptable API ima metodu u Cove SDK-u s istom namjenom, pa se većina skripti može prebaciti preimenovanjem poziva; možete zadržati JavaScript (Cove Node) ili prijeći na Python, a dobivate i puni terminal, npm i pip.

## Glavne razlike

- **Dva jezika.** Pozivi u Pythonu čekaju odgovor: `events = cove.pim.calendar.get_events()`. Pozivi u Nodeu vraćaju Promise, kao u Scriptableu: `await pim.calendar.getEvents()`.
- **Obične funkcije, a ne objekti.** Umjesto `let a = new Alert(); a.title = ...; await a.presentAlert()`, pozivate jednu metodu sa svim njezinim vrijednostima: `cove.ui.alert(title=..., actions=[...])`.
- **Odustajanje nije greška.** Zatvoreni dijaloški okvir ili birač vraća `None` (Python) ili `null` (Node). Upozorenja u Scriptableu vraćaju -1.
- **Widgeti su rasporedi.** Scriptable pokreće vašu skriptu za crtanje widgeta. U aplikaciji Cove skripta jednom šalje raspored putem `extension.widget.set`, a widget ga prikazuje do sljedećeg `set` poziva. Skripta za osvježavanje ili skripta gumba šalje novi raspored. Ne postoji `DrawContext`; slike izradite pomoću biblioteka Pillow ili Matplotlib i uvrstite ih u raspored kao slikovne datoteke.
- **Datoteke su obične datoteke.** Nema `FileManager`: koristite `open()`, `pathlib`, `fs`. Mapa aplikacije Cove nalazi se u Na mom iPhoneu › Cove u aplikaciji Datoteke; radi i iCloud Drive › Cove.
- **Greške imaju kodove.** Neuspjeli poziv izbacuje `cove.CoveError` (Node: `CoveError`) s kodom `code`, kao što su `permission-denied` ili `needs-foreground`. Pogledajte [Koncepti](concepts.md).

## Svaki API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (gumbi, akcijski list) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` s tekstualnim poljima, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (načini `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) za odabir redaka; [ui.showWebPage](reference/ui.md#ui.showWebPage) za sve složenije |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (prikazan) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (učitan u pozadini, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; kraće `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); datoteke: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), kraće `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | vrijednost `recurrence` u `createEvent` i `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups) i `group` u `getContacts` |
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
| `URLScheme` | poveznice `cove://run?script=...` i `cove.context` (pogledajte [Pokretanje skripti iz Prečaca i poveznica](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) i `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` ili `widget`; `{}` kada ste skriptu pokrenuli sami |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | skripta jednostavno završava; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | obične datoteke u iCloud Drive › Cove, plus [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Nisu potrebni u aplikaciji Cove jer ih Python i Node već imaju: `Request` (Requests, `fetch`), `FileManager` (datoteke), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` i `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` i `Size`: crtajte pomoću biblioteka Pillow ili Matplotlib u Pythonu.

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

Tekstualno polje: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` vraća tekst ili `None` pri odustajanju.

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

`getEvents` bez datuma vraća sljedećih sedam dana od početka današnjeg dana. Datumi su tekst u formatu ISO 8601 u oba smjera. Ponavljajući podsjetnici još se ne mogu izraditi; ponavljajući događaji mogu (`recurrence`).

## Obavijesti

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

`actions` dodaje do četiri gumba; `run` imenuje skriptu koja se pokreće dodirom na obavijest, a ta skripta pronalazi `{"source": "notification", "notification": {"id", "action"}}` u `cove.context`. `url` umjesto toga otvara poveznicu.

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

Zatim dodajte widget "Cove Script" na početni zaslon, uredite ga i odaberite `water`. Ondje gdje Scriptable prosljeđuje parametar widgeta, odaberite drugi id widgeta za svaki widget. Widgeti u aplikaciji Cove također mogu imati gumbe koji pokreću skriptu bez otvaranja aplikacije: pogledajte [Widget za vodu s gumbom](guides/water-widget.md).

## Prečaci i poveznice

- Radnja "Run Script" iz Scriptablea postaje **Run Python Script**, **Run Python Code** ili **Run Shell Command** u aplikaciji Cove (za `node`, bash i ostale).
- `args.shortcutParameter` postaje `cove.shortcuts.get_input()`, što je ulaz za **Run Shell Command**; Python radnje prosljeđuju argumente kao `sys.argv`.
- `Script.setShortcutOutput(value)` postaje `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` postaje `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` postaje `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, što vraća `{status, params}`.

Pojedinosti potražite u [Pokretanje skripti iz Prečaca i poveznica](guides/shortcuts.md).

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

`get_info` također sadrži `isDarkMode`, `isLowPowerMode`, `batteryState`, veličinu zaslona i vremensku zonu. Postavke jezika i regije nalaze se u `cove.device.locale.get_all()`. Vlastiti naziv uređaja nije dostupan.

## Još nije u aplikaciji Cove

- Odabir mape pomoću `DocumentPicker.openFolder`: odaberite datoteke pomoću `data.fileImport.pick` ili otvorite mapu u aplikaciji Cove.
- `ContactsContainer`, ponavljajući podsjetnici, uklanjanje fotografija iz medijateke.

## Što Cove dodaje

Stvari koje Scriptable nema: automatske korisničke skripte za Safari (`*.user.js`) uz skripte u listu za dijeljenje ([Safari i list za dijeljenje](guides/safari-and-share.md)), model na uređaju i izvanmrežni prijevod (`ai.*`), Aktivnosti uživo, Spotlight stavke, alarme i brojače vremena, Zdravlje, vrijeme, karte i upute, Bluetooth, NFC, kretanje i kompas, skeniranje crtičnih kodova i dokumenata, reprodukciju i snimanje zvuka, gumbe widgeta koji pokreću skripte te puni Python, Node i Linux terminal oko svega toga. [Referenca](reference/index.md) navodi svaku metodu.

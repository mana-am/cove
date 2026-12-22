# Scriptable'ist üle tulemine

Peaaegu igal Scriptable'i API-l on Cove SDK-s sama töö tegev meetod, nii et enamiku skriptidest saab üle tuua lihtsalt kutseid ümber nimetades; võid jääda JavaScripti (Cove Node) juurde või minna üle Pythonile, ning lisaks saad täieliku terminali, npm-i ja pip-i.

## Peamised erinevused

- **Kaks keelt.** Pythoni kutsed ootavad vastust: `events = cove.pim.calendar.get_events()`. Node'i kutsed tagastavad Promise'id nagu Scriptable'is: `await pim.calendar.getEvents()`.
- **Lihtsad funktsioonid, mitte objektid.** Selle asemel, et teha `let a = new Alert(); a.title = ...; await a.presentAlert()`, kutsud välja ühe meetodi kõigi väärtustega: `cove.ui.alert(title=..., actions=[...])`.
- **Katkestamine ei ole viga.** Suletud dialoog või valija tagastab `None` (Python) või `null` (Node). Scriptable'i teated tagastavad -1.
- **Vidinad on paigutused.** Scriptable käivitab vidina joonistamiseks sinu skripti. Cove'is saadab skript paigutuse korra käsuga `extension.widget.set` ja vidin näitab seda kuni järgmise `set`-kutsungini. Uue paigutuse saadab värskendusskript või nupuskript. `DrawContext` puudub; tee pildid Pillow või Matplotlibi abil ja lisa need paigutusse pildifailidena.
- **Failid on tavalised failid.** `FileManager` puudub: kasuta `open()`, `pathlib`, `fs`. Cove'i kaust asub rakenduses Failid asukohas Minu iPhone'is › Cove; töötab ka iCloud Drive › Cove.
- **Vigadel on koodid.** Ebaõnnestunud kutse tekitab vea `cove.CoveError` (Node: `CoveError`) koos väljaga `code`, näiteks `permission-denied` või `needs-foreground`. Vaata [Põhimõtted](concepts.md).

## Kõik API-d

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (nupud, tegevusleht) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` tekstiväljadega, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (režiimid `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) ridade valimiseks; [ui.showWebPage](reference/ui.md#ui.showWebPage) kõige rikkalikuma jaoks |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (kuvatav) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (laaditud taustal, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; lühidalt `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); failid: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), lühidalt `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` ja `updateEvent` parameetri `recurrence` väärtus: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups) ja `group` meetodis `getContacts` |
| `ContactsContainer` | pole saadaval: kontaktid tulevad kõigilt kontodelt |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): sõlmed `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; värvid ja fondid on paigutuse väärtused |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` lingid ja `cove.context` (vaata [Skriptide käivitamine Otseteede ja linkide kaudu](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) ja `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` või `widget`; `{}` kui käivitasid selle ise |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | skript lihtsalt lõpeb; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | tavalised failid kaustas iCloud Drive › Cove, lisaks [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Pole Cove'is vajalikud, sest Pythonil ja Node'il on need olemas: `Request` (Requests, `fetch`), `FileManager` (failid), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` ja `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` ja `Size`: joonista Pythonis Pillow või Matplotlibiga.

## Teated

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

Tekstiväli: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` tagastab teksti või katkestamisel `None`.

## Kalender ja meeldetuletused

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

`getEvents` ilma kuupäevadeta tagastab järgmised seitse päeva alates tänase algusest. Kuupäevad on ISO 8601 tekstina mõlemat pidi. Korduvaid meeldetuletusi ei saa veel luua; korduvaid sündmusi saab (`recurrence`).

## Märguanded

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

`actions` lisab kuni neli nuppu; `run` määrab skripti, mis käivitatakse märguandele koputamisel, ja see skript leiab `cove.context`-ist väärtuse `{"source": "notification", "notification": {"id", "action"}}`. `url` avab selle asemel lingi.

## Vidinad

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

Seejärel lisa avaekraanile vidin "Cove Script", muuda seda ja vali `water`. Seal, kus Scriptable edastab vidina parameetri, vali iga vidina jaoks erinev vidina ID. Cove'i vidinatel võivad olla ka nupud, mis käivitavad skripti ilma rakendust avamata: vaata [Nupuga veevidin](guides/water-widget.md).

## Otseteed ja lingid

- Scriptable'i toiming "Run Script" saab Cove'is toiminguks **Run Python Script**, **Run Python Code** või **Run Shell Command** (`node`, bash ja muu jaoks).
- `args.shortcutParameter` saab väärtuseks `cove.shortcuts.get_input()`, mis on toimingu **Run Shell Command** sisend; Pythoni toimingud edastavad argumendid muutujana `sys.argv`.
- `Script.setShortcutOutput(value)` saab kutseks `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` saab lingiks `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` saab kutseks `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, mis tagastab `{status, params}`.

Üksikasjad leiad juhendist [Skriptide käivitamine Otseteede ja linkide kaudu](guides/shortcuts.md).

## Seade

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` sisaldab ka välju `isDarkMode`, `isLowPowerMode`, `batteryState`, ekraani suurust ja ajavööndit. Keele- ja piirkonnaseaded asuvad meetodis `cove.device.locale.get_all()`. Seadme enda nimi ei ole saadaval.

## Pole veel Cove'is

- Kausta valimine käsuga `DocumentPicker.openFolder`: vali failid käsuga `data.fileImport.pick` või ava kaust Cove'is.
- `ContactsContainer`, korduvad meeldetuletused, fotode eemaldamine teegist.

## Mida Cove lisab

Asjad, mida Scriptable'il ei ole: automaatsed Safari kasutajaskriptid (`*.user.js`) koos jagamislehe skriptidega ([Safari ja jagamisleht](guides/safari-and-share.md)), seadmesisene mudel ja võrguühenduseta tõlge (`ai.*`), Reaalajas tegevused, Spotlighti üksused, äratused ja taimerid, Tervis, ilm, kaardid ja juhised, Bluetooth, NFC, liikumine ja kompass, vöötkoodi ja dokumendi skannimine, heli taasesitus ja salvestamine, vidinanupud, mis käivitavad skripte, ning täielik Pythoni, Node'i ja Linuxi terminal kõige selle ümber. [Viide](reference/index.md) loetleb kõik meetodid.

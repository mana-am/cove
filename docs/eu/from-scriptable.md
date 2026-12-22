# Scriptable-tik etortzea

Scriptable-ko API ia guztiek lan bera egiten duen Cove SDK metodo bat dute, beraz, script gehienak deiak berrizendatuz mugitzen dira; JavaScript (Cove Node) mantendu edo Python-era alda zaitezke, eta terminal osoa, npm eta pip ere badituzu.

## Desberdintasun nagusiak

- **Bi hizkuntza.** Python deiek erantzunaren zain egoten dira: `events = cove.pim.calendar.get_events()`. Node deiek Promesak itzultzen dituzte, Scriptable-n bezala: `await pim.calendar.getEvents()`.
- **Funtzio soilak, ez objektuak.** `let a = new Alert(); a.title = ...; await a.presentAlert()` erabili beharrean, metodo bakar bati deitzen diozu bere balio guztiekin: `cove.ui.alert(title=..., actions=[...])`.
- **Uztea ez da errorea.** Itxitako elkarrizketa-koadro edo hautatzaile batek `None` (Python) edo `null` (Node) itzultzen du. Scriptable-ko alertek -1 itzultzen dute.
- **Widgetak diseinuak dira.** Scriptable-k zure scripta exekutatzen du widget bat marrazteko. Cove-n, script batek diseinu bat bidaltzen du behin `extension.widget.set` erabiliz, eta widgetak hurrengo `set` arte erakusten du. Freskatze-script batek edo botoi-script batek berri bat bidaltzen du. Ez dago `DrawContext`-ik; sortu irudiak Pillow edo Matplotlib-ekin eta jarri diseinuan irudi-fitxategi gisa.
- **Fitxategiak fitxategi arruntak dira.** Ez dago `FileManager`-ik: erabili `open()`, `pathlib`, `fs`. Cove-ren karpeta Nire iPhonean › Cove da Fitxategiak aplikazioan; iCloud Drive › Cove ere badabil.
- **Erroreek kodeak dituzte.** Huts egindako dei batek `cove.CoveError` (Node: `CoveError`) altxatzen du `code` batekin, hala nola `permission-denied` edo `needs-foreground`. Ikusi [Kontzeptuak](concepts.md).

## API guztiak

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (botoiak, ekintza-orria) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` testu-eremuekin, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (`date`, `time`, `dateAndTime`, `countdown` moduak) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) errenkadak aukeratzeko; [ui.showWebPage](reference/ui.md#ui.showWebPage) aberatsagoa den edozertarako |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (erakutsita) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (bistatik kanpo kargatuta, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; labur `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); fitxategiak: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), labur `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` eta `updateEvent`-en `recurrence` balioa: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), eta `group` `getContacts`-en |
| `ContactsContainer` | ez dago erabilgarri: kontaktuak kontu guztietatik datoz |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): nodoak `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; koloreak eta letra-tipoak diseinuko balioak dira |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` estekak eta `cove.context` (ikusi [Exekutatu scriptak Lasterbideak eta esteketatik](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) eta `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` edo `widget`; `{}` zuk zeuk exekutatzean |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | scripta besterik gabe amaitzen da; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | fitxategi arruntak iCloud Drive › Cove-n, gehi [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Ez dira beharrezkoak Cove-n, Python-ek eta Node-k badituztelako: `Request` (Requests, `fetch`), `FileManager` (fitxategiak), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` eta `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` eta `Size`: marraztu Pillow edo Matplotlib-ekin Python-en.

## Alertak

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

Testu-eremu bat: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` testua itzultzen du, edo `None` uztean.

## Egutegia eta abisuak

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

`getEvents` datarik gabe gaurko hasieratik hurrengo zazpi egunak itzultzen ditu. Datak ISO 8601 testua dira, bi noranzkoetan. Oraindik ezin dira abisu errepikakorrak sortu; gertaera errepikakorrak bai (`recurrence`).

## Jakinarazpenak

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

`actions`-ek gehienez lau botoi gehitzen ditu; `run`-ek jakinarazpena sakatzean exekutatuko den script bat izendatzen du, eta script horrek `{"source": "notification", "notification": {"id", "action"}}` aurkitzen du `cove.context`-en. `url`-ek esteka bat irekitzen du horren ordez.

## Widgetak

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

Ondoren, gehitu "Cove Script" widgeta hasierako pantailara, editatu eta aukeratu `water`. Scriptable-k widget parametro bat pasatzen duen tokian, aukeratu widget id desberdin bat widget bakoitzeko. Cove-ko widgetek aplikazioa ireki gabe script bat exekutatzen duten botoiak ere izan ditzakete: ikusi [Ur-widget bat botoi batekin](guides/water-widget.md).

## Lasterbideak eta estekak

- Scriptable-ren "Run Script" ekintza Cove-ren **Run Python Script**, **Run Python Code** edo **Run Shell Command** (`node`, bash eta beste batzuentzat) bihurtzen da.
- `args.shortcutParameter` `cove.shortcuts.get_input()` bihurtzen da, **Run Shell Command**-en Input-a; Python ekintzek Argumentuak `sys.argv` gisa pasatzen dituzte.
- `Script.setShortcutOutput(value)` `cove.shortcuts.set_output(value=value)` bihurtzen da.
- `scriptable:///run/Name?x=1` `cove://run?script=Scripts/name.py&arg=1` bihurtzen da.
- `CallbackURL` `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` bihurtzen da, `{status, params}` itzultzen duena.

Xehetasunak hemen: [Exekutatu scriptak Lasterbideak eta esteketatik](guides/shortcuts.md).

## Gailua

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info`-k `isDarkMode`, `isLowPowerMode`, `batteryState`, pantailaren tamaina eta ordu-zona ere baditu. Hizkuntza eta eskualde ezarpenak `cove.device.locale.get_all()`-en daude. Gailuaren izena bera ez dago erabilgarri.

## Oraindik ez Cove-n

- Karpeta bat aukeratzea `DocumentPicker.openFolder`-ekin: aukeratu fitxategiak `data.fileImport.pick`-ekin, edo ireki karpeta Cove-n.
- `ContactsContainer`, abisu errepikakorrak, argazkiak liburutegitik kentzea.

## Cove-k gehitzen duena

Scriptable-k ez dituen gauzak: Safari erabiltzaile-script automatikoak (`*.user.js`) partekatzeko orriko scriptekin batera ([Safari eta Partekatzeko Orria](guides/safari-and-share.md)), gailuko modeloa eta lineaz kanpoko itzulpena (`ai.*`), Zuzeneko jarduerak, Spotlight elementuak, alarmak eta tenporizadoreak, Osasuna, eguraldia, mapak eta jarraibideak, Bluetooth, NFC, mugimendua eta iparrorratza, barra-kodeen eta dokumentuen eskaneatzea, audio erreprodukzioa eta grabazioa, scriptak exekutatzen dituzten widget botoiak, eta Python, Node eta Linux terminal osoa horren guztiaren inguruan. [Erreferentziak](reference/index.md) metodo guztiak zerrendatzen ditu.

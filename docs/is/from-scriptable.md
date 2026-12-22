# Að koma frá Scriptable

Næstum öll Scriptable-API eiga samsvarandi aðferð í Cove SDK með sama hlutverki, svo flestar skriftur flytjast yfir með því að endurnefna köll; þú getur haldið þig við JavaScript (Cove Node) eða skipt yfir í Python, og þú færð líka fulla skipanalínu, npm og pip.

## Helstu munirnir

- **Tvö tungumál.** Python-köll bíða eftir svari sínu: `events = cove.pim.calendar.get_events()`. Node-köll skila Promises, rétt eins og í Scriptable: `await pim.calendar.getEvents()`.
- **Venjuleg föll, ekki hlutir.** Í stað `let a = new Alert(); a.title = ...; await a.presentAlert()` kallarðu á eina aðferð með öllum gildum hennar: `cove.ui.alert(title=..., actions=[...])`.
- **Að hætta við er ekki villa.** Lokaður gluggi eða valmynd skilar `None` (Python) eða `null` (Node). Viðvaranir í Scriptable skila -1.
- **Græjur eru útlitssnið.** Scriptable keyrir skriftuna þína til að teikna græju. Í Cove sendir skrifta útlitssnið einu sinni með `extension.widget.set` og græjan sýnir það fram að næsta `set`. Endurnýjunarskrifta eða hnappaskrifta sendir nýtt útlitssnið. Það er ekkert `DrawContext`; búðu til myndir með Pillow eða Matplotlib og settu þær í útlitssniðið sem myndaskrár.
- **Skrár eru venjulegar skrár.** Ekkert `FileManager`: notaðu `open()`, `pathlib`, `fs`. Mappa Cove er Á mínum iPhone › Cove í Skrár-appinu; iCloud Drive › Cove virkar líka.
- **Villur hafa kóða.** Misheppnað kall kastar `cove.CoveError` (Node: `CoveError`) með `code`, eins og `permission-denied` eða `needs-foreground`. Sjá [Hugtök](concepts.md).

## Öll API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (hnappar, aðgerðablað) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` með textareitum, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (hamir `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) til að velja raðir; [ui.showWebPage](reference/ui.md#ui.showWebPage) fyrir allt ítarlegra |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (sýnt) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (hlaðið úr augsýn, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; stytt `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); skrár: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), stytt `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | gildið `recurrence` í `createEvent` og `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), og `group` í `getContacts` |
| `ContactsContainer` | ekki í boði: tengiliðir koma frá öllum reikningum |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): hnútar `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; litir og letur eru gildi í útlitssniðinu |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` tenglar og `cove.context` (sjá [Keyra skriftur úr Flýtileiðum og tenglum](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) og `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` eða `widget`; `{}` þegar þú keyrðir hana sjálf(ur) |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | skriftan endar einfaldlega; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | venjulegar skrár í iCloud Drive › Cove, auk [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Ekki þörf á í Cove, því Python og Node eru með þetta: `Request` (Requests, `fetch`), `FileManager` (skrár), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` og `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` og `Size`: teiknaðu með Pillow eða Matplotlib í Python.

## Viðvaranir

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

Textareitur: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` skilar textanum, eða `None` ef hætt er við.

## Dagatal og áminningar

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

`getEvents` án dagsetninga skilar næstu sjö dögum frá upphafi dagsins í dag. Dagsetningar eru ISO 8601 texti í báðar áttir. Ekki er hægt að búa til endurteknar áminningar ennþá; endurteknir viðburðir eru í boði (`recurrence`).

## Tilkynningar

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

`actions` bætir við allt að fjórum hnöppum; `run` nefnir skriftu til að keyra þegar pikkað er á tilkynninguna, og sú skrifta finnur `{"source": "notification", "notification": {"id", "action"}}` í `cove.context`. `url` opnar tengil í staðinn.

## Græjur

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

Bættu síðan „Cove Script“-græjunni við heimaskjáinn, breyttu henni og veldu `water`. Þar sem Scriptable sendir græjubreyta velurðu annað græjuauðkenni fyrir hverja græju. Græjur í Cove geta líka haft hnappa sem keyra skriftu án þess að opna appið: sjá [Vatnsgræja með hnappi](guides/water-widget.md).

## Flýtileiðir og tenglar

- Aðgerðin „Run Script“ í Scriptable verður **Run Python Script**, **Run Python Code** eða **Run Shell Command** í Cove (fyrir `node`, bash og fleira).
- `args.shortcutParameter` verður `cove.shortcuts.get_input()`, inntakið í **Run Shell Command**; Python-aðgerðir senda viðföng sem `sys.argv`.
- `Script.setShortcutOutput(value)` verður `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` verður `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` verður `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, sem skilar `{status, params}`.

Nánar í [Keyra skriftur úr Flýtileiðum og tenglum](guides/shortcuts.md).

## Tæki

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` inniheldur einnig `isDarkMode`, `isLowPowerMode`, `batteryState`, skjástærðina og tímabeltið. Tungumála- og svæðisstillingar eru í `cove.device.locale.get_all()`. Heiti tækisins sjálfs er ekki tiltækt.

## Ekki í Cove ennþá

- Að velja möppu með `DocumentPicker.openFolder`: veldu skrár með `data.fileImport.pick`, eða opnaðu möppuna í Cove.
- `ContactsContainer`, endurteknar áminningar, að fjarlægja myndir úr safninu.

## Það sem Cove bætir við

Hlutir sem Scriptable hefur ekki: sjálfvirkar Safari-notendaskriftur (`*.user.js`) ásamt deilingarblaðs-skriftum ([Safari og deilingarblaðið](guides/safari-and-share.md)), líkan á tækinu og þýðing án nettengingar (`ai.*`), Lifandi virkni, Spotlight-atriði, vekjaraklukkur og tímamælar, Heilsa, veður, kort og leiðsögn, Bluetooth, NFC, hreyfing og áttaviti, strikamerkja- og skjalaskönnun, hljóðspilun og upptaka, græjuhnappar sem keyra skriftur og full Python-, Node- og Linux-skipanalína utan um allt saman. Í [tilvísuninni](reference/index.md) eru allar aðferðir skráðar.

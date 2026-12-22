# Ag teacht ó Scriptable

Tá modh ag Cove SDK leis an gcúram céanna do bheagnach gach API Scriptable, mar sin bogann formhór na scripteanna trí ainmneacha na nglaonna a athrú; is féidir leat JavaScript (Cove Node) a choinneáil nó aistriú go Python, agus faigheann tú teirminéal iomlán, npm agus pip chomh maith.

## Na príomhdhifríochtaí

- **Dhá theanga.** Fanann glaonna Python ar a bhfreagra: `events = cove.pim.calendar.get_events()`. Tugann glaonna Node Promises ar ais, mar atá i Scriptable: `await pim.calendar.getEvents()`.
- **Feidhmeanna simplí, ní réada.** In ionad `let a = new Alert(); a.title = ...; await a.presentAlert()`, glaonn tú ar mhodh amháin lena luachanna go léir: `cove.ui.alert(title=..., actions=[...])`.
- **Ní earráid é cealú.** Tugann dialóg nó roghnóir dúnta `None` (Python) nó `null` (Node) ar ais. Tugann foláirimh Scriptable -1 ar ais.
- **Is leaganacha amach iad giuirléidí.** Ritheann Scriptable do script chun giuirléid a tharraingt. I Cove seolann script leagan amach uair amháin le `extension.widget.set`, agus taispeánann an ghiuirléid é go dtí an chéad `set` eile. Seolann script athnuachana nó script cnaipe ceann nua. Níl aon `DrawContext` ann; déan pictiúir le Pillow nó Matplotlib agus cuir sa leagan amach iad mar chomhaid íomhá.
- **Is gnáthchomhaid iad comhaid.** Gan `FileManager`: úsáid `open()`, `pathlib`, `fs`. Tá fillteán Cove ag Ar Mo iPhone › Cove san aip Comhaid; oibríonn iCloud Drive › Cove freisin.
- **Tá cóid ag earráidí.** Ardaíonn glao teipthe `cove.CoveError` (Node: `CoveError`) le `code`, amhail `permission-denied` nó `needs-foreground`. Féach [Coincheapa](concepts.md).

## Gach API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (cnaipí, bileog gníomhaíochta) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` le réimsí téacs, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (móid `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) chun rónna a roghnú; [ui.showWebPage](reference/ui.md#ui.showWebPage) le haghaidh aon rud níos saibhre |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (taispeánta) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (lódáilte as radharc, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; gearr `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); comhaid: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), gearr `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | luach `recurrence` de `createEvent` agus `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), agus `group` i `getContacts` |
| `ContactsContainer` | níl sé ar fáil: tagann teagmhálaithe ó gach cuntas |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): nóid `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; is luachanna sa leagan amach iad dathanna agus clónna |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | naisc `cove://run?script=...` agus `cove.context` (féach [Rith scripteanna ó Aicearraí agus naisc](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) agus `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` nó `widget`; `{}` nuair a rith tú féin é |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | críochnaíonn an script go simplí; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | gnáthchomhaid in iCloud Drive › Cove, chomh maith le [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Níl gá leo i Cove, mar tá siad ag Python agus Node cheana féin: `Request` (Requests, `fetch`), `FileManager` (comhaid), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` agus `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` agus `Size`: tarraing le Pillow nó Matplotlib i Python.

## Foláirimh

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

Réimse téacs: tugann `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` an téacs ar ais, nó `None` ar Cealaigh.

## Féilire agus meabhrúcháin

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

Tugann `getEvents` gan dátaí na seacht lá amach romhainn ar ais ó thús an lae inniu. Is téacs ISO 8601 iad dátaí, ar an dá bhealach. Ní féidir meabhrúcháin athfhillteacha a dhéanamh fós; is féidir imeachtaí athfhillteacha a dhéanamh (`recurrence`).

## Fógraí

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

Cuireann `actions` suas le ceithre chnaipe leis; ainmníonn `run` script le rith nuair a thapáiltear an fógra, agus aimsíonn an script sin `{"source": "notification", "notification": {"id", "action"}}` i `cove.context`. Osclaíonn `url` nasc ina ionad sin.

## Giuirléidí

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

Ansin cuir an ghiuirléid "Cove Script" leis an scáileán baile, cuir in eagar í agus roghnaigh `water`. Nuair a sheolann Scriptable paraiméadar giuirléide, roghnaigh id giuirléide éagsúil do gach giuirléid. Is féidir cnaipí a bheith ag giuirléidí i Cove freisin a ritheann script gan an aip a oscailt: féach [Giuirléid uisce le cnaipe](guides/water-widget.md).

## Aicearraí agus naisc

- Déantar **Run Python Script**, **Run Python Code** nó **Run Shell Command** de chuid Cove de ghníomh "Run Script" Scriptable (le haghaidh `node`, bash agus cinn eile).
- Déantar `cove.shortcuts.get_input()`, Ionchur **Run Shell Command**, de `args.shortcutParameter`; seolann gníomhartha Python Argóintí mar `sys.argv`.
- Déantar `cove.shortcuts.set_output(value=value)` de `Script.setShortcutOutput(value)`.
- Déantar `cove://run?script=Scripts/name.py&arg=1` de `scriptable:///run/Name?x=1`.
- Déantar `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` de `CallbackURL`, a thugann `{status, params}` ar ais.

Sonraí in [Rith scripteanna ó Aicearraí agus naisc](guides/shortcuts.md).

## Gléas

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

Tá `isDarkMode`, `isLowPowerMode`, `batteryState`, méid an scáileáin agus an crios ama ag `get_info` freisin. Tá socruithe teanga agus réigiúin i `cove.device.locale.get_all()`. Níl ainm an ghléis féin ar fáil.

## Níl i Cove fós

- Fillteán a roghnú le `DocumentPicker.openFolder`: roghnaigh comhaid le `data.fileImport.pick`, nó oscail an fillteán i Cove.
- `ContactsContainer`, meabhrúcháin athfhillteacha, grianghraif a bhaint den leabharlann.

## Cad a chuireann Cove leis

Rudaí nach bhfuil ag Scriptable: scripteanna úsáideora Safari uathoibríocha (`*.user.js`) taobh le scripteanna bileog chomhroinnte ([Safari agus an Bhileog Chomhroinnte](guides/safari-and-share.md)), an tsamhail ar an ngléas agus aistriúchán as líne (`ai.*`), Gníomhaíochtaí Beo, míreanna Spotlight, aláraim agus lascairí, Sláinte, aimsir, léarscáileanna agus treoracha, Bluetooth, NFC, gluaisne agus compás, scanadh barrachóid agus doiciméid, seinm agus taifeadadh fuaime, cnaipí giuirléide a ritheann scripteanna, agus teirminéal iomlán Python, Node agus Linux timpeall air ar fad. Liostaíonn an [tagairt](reference/index.md) gach modh.

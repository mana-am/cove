# Ukusuka ku-Scriptable

Cishe yonke i-API ye-Scriptable inendlela ye-Cove SDK enomsebenzi ofanayo, ngakho imibhalo eminingi ithutha ngokuqamba kabusha izingcingo; ungagcina i-JavaScript (Cove Node) noma ushintshele ku-Python, futhi uthola netheminali ephelele, i-npm ne-pip.

## Umehluko omkhulu

- **Izilimi ezimbili.** Izingcingo ze-Python zilinda impendulo yazo: `events = cove.pim.calendar.get_events()`. Izingcingo ze-Node zibuyisela ama-Promises, njengaku-Scriptable: `await pim.calendar.getEvents()`.
- **Imisebenzi elula, hhayi izinto.** Esikhundleni sika-`let a = new Alert(); a.title = ...; await a.presentAlert()`, ubiza indlela eyodwa enawo wonke amanani ayo: `cove.ui.alert(title=..., actions=[...])`.
- **Ukukhansela akulona iphutha.** Ibhokisi lengxoxo elivaliwe noma isikhethi sibuyisela `None` (Python) noma `null` (Node). Izexwayiso ze-Scriptable zibuyisela -1.
- **Amawijethi ayizakhiwo.** I-Scriptable isebenzisa umbhalo wakho ukudweba iwijethi. Ku-Cove umbhalo uthumela isakhiwo kanye nge-`extension.widget.set`, futhi iwijethi iyasibonisa kuze kube i-`set` elandelayo. Umbhalo wokuvuselela noma umbhalo wenkinobho uthumela omusha. Ayikho i-`DrawContext`; yenza izithombe nge-Pillow noma nge-Matplotlib bese uzifaka esakhiweni njengamafayela ezithombe.
- **Amafayela angamafayela ajwayelekile.** Ayikho i-`FileManager`: sebenzisa `open()`, `pathlib`, `fs`. Ifolda ye-Cove ithi Ku-iPhone Yami › Cove kuhlelo lwe-Files; i-iCloud Drive › Cove nayo iyasebenza.
- **Amaphutha anamakhodi.** Ucingo oluhlulekile luphakamisa `cove.CoveError` (Node: `CoveError`) nge-`code`, njengokuthi `permission-denied` noma `needs-foreground`. Bona [Imiqondo](concepts.md).

## Yonke i-API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (izinkinobho, ishidi lesenzo) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` enezinkambu zombhalo, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (izindlela `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) yokukhetha imigqa; [ui.showWebPage](reference/ui.md#ui.showWebPage) yanoma yini ecebile |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (kubonisiwe) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (kulayishwe ngaphandle kokubonakala, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; okufushane `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); amafayela: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), okufushane `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | inani le-`recurrence` lika-`createEvent` no-`updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), kanye ne-`group` ku-`getContacts` |
| `ContactsContainer` | akutholakali: oxhumana nabo bavela kuwo wonke ama-akhawunti |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): amanodi `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; imibala namafonti angamanani esakhiweni |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | izixhumanisi ze-`cove://run?script=...` kanye ne-`cove.context` (bona [Sebenzisa imibhalo kusuka ku-Shortcuts nezixhumanisi](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) kanye ne-`cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` noma `widget`; `{}` uma uzisebenzisele wena |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | umbhalo umane uphele; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | amafayela ajwayelekile ku-iCloud Drive › Cove, kanye ne-[data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Akudingeki ku-Cove, ngoba i-Python ne-Node zinakho: `Request` (Requests, `fetch`), `FileManager` (amafayela), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` kanye ne-`module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` kanye ne-`Size`: dweba nge-Pillow noma nge-Matplotlib ku-Python.

## Izexwayiso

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

Inkambu yombhalo: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` ibuyisela umbhalo, noma `None` uma ukhansela.

## Ikhalenda nezikhumbuzi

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

I-`getEvents` ngaphandle kwezinsuku ibuyisela izinsuku eziyisikhombisa ezilandelayo kusukela ekuqaleni kwanamuhla. Izinsuku zingumbhalo we-ISO 8601, nhlangothi zombili. Izikhumbuzi eziphindaphindayo azikwazi ukwenziwa okwamanje; imicimbi ephindaphindayo ingakwazi (`recurrence`).

## Izaziso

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

I-`actions` ingeza izinkinobho ezifika kwezine; i-`run` iqamba umbhalo ozosebenza lapho isaziso sithintwa, futhi lowo mbhalo uthola `{"source": "notification", "notification": {"id", "action"}}` ku-`cove.context`. I-`url` ivula isixhumanisi esikhundleni salokho.

## Amawijethi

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

Bese wengeza iwijethi ye-"Cove Script" esikrinini sasekhaya, uyihlele bese ukhetha `water`. Lapho i-Scriptable idlulisa ipharamitha yewijethi, khetha i-id yewijethi ehlukile iwijethi ngayinye. Amawijethi ku-Cove angaba nezinkinobho ezisebenzisa umbhalo ngaphandle kokuvula uhlelo lokusebenza: bona [Iwijethi yamanzi enenkinobho](guides/water-widget.md).

## I-Shortcuts nezixhumanisi

- Isenzo se-Scriptable esithi "Run Script" siba **Run Python Script**, **Run Python Code** noma **Run Shell Command** ku-Cove (ye-`node`, bash nokunye).
- I-`args.shortcutParameter` iba yi-`cove.shortcuts.get_input()`, i-Input ye-**Run Shell Command**; izenzo ze-Python zidlulisa ama-Arguments njenge-`sys.argv`.
- I-`Script.setShortcutOutput(value)` iba yi-`cove.shortcuts.set_output(value=value)`.
- I-`scriptable:///run/Name?x=1` iba yi-`cove://run?script=Scripts/name.py&arg=1`.
- I-`CallbackURL` iba yi-`cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, ebuyisela `{status, params}`.

Imininingwane iku-[Sebenzisa imibhalo kusuka ku-Shortcuts nezixhumanisi](guides/shortcuts.md).

## Idivayisi

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

I-`get_info` iphinde ibe ne-`isDarkMode`, `isLowPowerMode`, `batteryState`, usayizi wesikrini kanye nendawo yesikhathi. Izilungiselelo zolimi nesifunda ziku-`cove.device.locale.get_all()`. Igama ledivayisi uqobo alitholakali.

## Akukho ku-Cove okwamanje

- Ukukhetha ifolda nge-`DocumentPicker.openFolder`: khetha amafayela nge-`data.fileImport.pick`, noma uvule ifolda ku-Cove.
- `ContactsContainer`, izikhumbuzi eziphindaphindayo, ukususa izithombe kumtapo wezithombe.

## Okwengezwa yi-Cove

Izinto i-Scriptable engenazo: imibhalo yomsebenzisi ye-Safari ezenzakalelayo (`*.user.js`) kanye nemibhalo yeshidi lokwabelana ([I-Safari ne-Share Sheet](guides/safari-and-share.md)), imodeli ekudivayisi nokuhumusha ungaxhunyiwe ku-inthanethi (`ai.*`), i-Live Activities, izinto ze-Spotlight, ama-alamu nezibali-sikhathi, i-Health, isimo sezulu, amamephu nezikhombisi-ndlela, i-Bluetooth, i-NFC, ukunyakaza nekhampasi, ukuskena ibhakhodi nedokhumenti, ukudlala nokuqopha umsindo, izinkinobho zewijethi ezisebenzisa imibhalo, kanye netheminali ephelele ye-Python, i-Node ne-Linux kukho konke lokhu. I-[reference](reference/index.md) ibala yonke indlela.

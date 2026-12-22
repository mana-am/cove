# Perėjimas iš Scriptable

Beveik kiekviena Scriptable API turi tą pačią funkciją atliekantį Cove SDK metodą, todėl daugumą scenarijų galima perkelti tiesiog pervardijant iškvietimus; galite likti prie JavaScript (Cove Node) arba pereiti prie Python, be to, gausite visavertį terminalą, npm ir pip.

## Pagrindiniai skirtumai

- **Dvi kalbos.** Python iškvietimai laukia atsakymo: `events = cove.pim.calendar.get_events()`. Node iškvietimai grąžina „Promise“, kaip ir Scriptable: `await pim.calendar.getEvents()`.
- **Paprastos funkcijos, o ne objektai.** Vietoj `let a = new Alert(); a.title = ...; await a.presentAlert()` iškviečiate vieną metodą su visomis jo reikšmėmis: `cove.ui.alert(title=..., actions=[...])`.
- **Atšaukimas nėra klaida.** Uždarytas dialogo langas arba parinkiklis grąžina `None` (Python) arba `null` (Node). Scriptable įspėjimai grąžina -1.
- **Valdikliai yra išdėstymai.** Scriptable paleidžia jūsų scenarijų, kad nupieštų valdiklį. Cove sistemoje scenarijus vieną kartą išsiunčia išdėstymą naudodamas `extension.widget.set`, ir valdiklis jį rodo iki kito `set`. Atnaujinimo arba mygtuko scenarijus išsiunčia naują. Nėra `DrawContext`; kurkite paveikslėlius su Pillow arba Matplotlib ir įdėkite juos į išdėstymą kaip vaizdo failus.
- **Failai yra įprasti failai.** Jokio `FileManager`: naudokite `open()`, `pathlib`, `fs`. Cove aplankas yra Mano iPhone › Cove programoje „Failai“; iCloud Drive › Cove taip pat veikia.
- **Klaidos turi kodus.** Nepavykęs iškvietimas iškelia `cove.CoveError` (Node: `CoveError`) su `code`, pavyzdžiui, `permission-denied` arba `needs-foreground`. Žr. [Sąvokos](concepts.md).

## Visos API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (mygtukai, veiksmų lapas) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` su teksto laukais, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (režimai `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) eilutėms pasirinkti; [ui.showWebPage](reference/ui.md#ui.showWebPage) viskam, kas sudėtingiau |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (rodomas) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (įkeliamas nematomai, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; trumpiniai `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); failai: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), trumpinys `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` ir `updateEvent` reikšmė `recurrence`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups) ir `group` metode `getContacts` |
| `ContactsContainer` | nepasiekiama: kontaktai gaunami iš visų paskyrų |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): mazgai `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; spalvos ir šriftai yra išdėstymo reikšmės |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` nuorodos ir `cove.context` (žr. [Scenarijų paleidimas iš Sparčiųjų komandų ir nuorodų](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) ir `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` arba `widget`; `{}`, kai paleidote patys |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | scenarijus tiesiog baigiasi; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | įprasti failai iCloud Drive › Cove, taip pat [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Cove programoje nereikia, nes Python ir Node juos turi: `Request` (Requests, `fetch`), `FileManager` (failai), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` ir `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` ir `Size`: pieškite su Pillow arba Matplotlib kalboje Python.

## Įspėjimai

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

Teksto laukas: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` grąžina tekstą arba `None` paspaudus Atšaukti.

## Kalendorius ir priminimai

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

`getEvents` be datų grąžina ateinančias septynias dienas nuo šios dienos pradžios. Datos abiem kryptimis yra ISO 8601 tekstas. Pasikartojančių priminimų kol kas kurti negalima; pasikartojančius įvykius – galima (`recurrence`).

## Pranešimai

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

`actions` prideda iki keturių mygtukų; `run` nurodo scenarijų, kurį reikia paleisti bakstelėjus pranešimą, o tas scenarijus randa `{"source": "notification", "notification": {"id", "action"}}` objekte `cove.context`. `url` vietoj to atidaro nuorodą.

## Valdikliai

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

Tada pridėkite „Cove Script“ valdiklį prie pradžios ekrano, redaguokite jį ir pasirinkite `water`. Ten, kur Scriptable perduoda valdiklio parametrą, kiekvienam valdikliui pasirinkite skirtingą valdiklio ID. Cove valdikliai taip pat gali turėti mygtukus, kurie paleidžia scenarijų neatidarant programos: žr. [Vandens valdiklis su mygtuku](guides/water-widget.md).

## Sparčiosios komandos ir nuorodos

- Scriptable veiksmas „Run Script“ tampa Cove **Run Python Script**, **Run Python Code** arba **Run Shell Command** (skirta `node`, bash ir kt.).
- `args.shortcutParameter` tampa `cove.shortcuts.get_input()`, t. y. **Run Shell Command** įvestis; Python veiksmai perduoda argumentus kaip `sys.argv`.
- `Script.setShortcutOutput(value)` tampa `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` tampa `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` tampa `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, kuris grąžina `{status, params}`.

Išsami informacija pateikiama skyriuje [Scenarijų paleidimas iš Sparčiųjų komandų ir nuorodų](guides/shortcuts.md).

## Įrenginys

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` taip pat turi `isDarkMode`, `isLowPowerMode`, `batteryState`, ekrano dydį ir laiko juostą. Kalbos ir regiono nustatymai yra `cove.device.locale.get_all()`. Paties įrenginio pavadinimas nepasiekiamas.

## Kol kas nėra Cove

- Aplanko pasirinkimas su `DocumentPicker.openFolder`: pasirinkite failus su `data.fileImport.pick` arba atidarykite aplanką Cove.
- `ContactsContainer`, pasikartojantys priminimai, nuotraukų šalinimas iš bibliotekos.

## Ką prideda Cove

Dalykai, kurių Scriptable neturi: automatiniai Safari naudotojo scenarijai (`*.user.js`) kartu su bendrinimo lapo scenarijais ([Safari ir bendrinimo lapas](guides/safari-and-share.md)), įrenginyje veikiantis modelis ir vertimas neprisijungus (`ai.*`), Tiesioginės veiklos, Spotlight elementai, žadintuvai ir laikmačiai, Sveikata, orai, žemėlapiai ir maršrutai, Bluetooth, NFC, judesys ir kompasas, brūkšninių kodų ir dokumentų nuskaitymas, garso atkūrimas ir įrašymas, valdiklių mygtukai, paleidžiantys scenarijus, ir visavertis Python, Node bei Linux terminalas aplink visa tai. Visi metodai išvardyti [nuorodose](reference/index.md).

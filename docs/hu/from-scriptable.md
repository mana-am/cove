# Áttérés a Scriptable-ből

Szinte minden Scriptable API-nak van egy ugyanazt a feladatot ellátó Cove SDK-metódusa, így a legtöbb szkript egyszerűen a hívások átnevezésével átvihető; maradhatsz a JavaScriptnél (Cove Node), vagy válthatsz Pythonra, és emellett egy teljes terminált, npm-et és pip-et is kapsz.

## A fő különbségek

- **Két nyelv.** A Python-hívások megvárják a választ: `events = cove.pim.calendar.get_events()`. A Node-hívások Promise-t adnak vissza, akárcsak a Scriptable-ben: `await pim.calendar.getEvents()`.
- **Egyszerű függvények, nem objektumok.** A `let a = new Alert(); a.title = ...; await a.presentAlert()` helyett egyetlen metódust hívsz meg az összes értékkel: `cove.ui.alert(title=..., actions=[...])`.
- **A megszakítás nem hiba.** A bezárt párbeszédablak vagy választó `None` (Python) vagy `null` (Node) értéket ad vissza. A Scriptable figyelmeztetései -1-et adnak vissza.
- **A widgetek elrendezések.** A Scriptable lefuttatja a szkriptedet a widget megrajzolásához. A Cove-ban a szkript egyszer elküld egy elrendezést az `extension.widget.set` segítségével, és a widget ezt mutatja a következő `set` hívásig. Egy frissítő szkript vagy egy gomb szkriptje küld egy újat. Nincs `DrawContext`; készíts képeket a Pillow vagy a Matplotlib segítségével, és tedd be őket képfájlként az elrendezésbe.
- **A fájlok normál fájlok.** Nincs `FileManager`: használd az `open()`, `pathlib`, `fs` megoldásokat. A Cove mappája a Fájlok alkalmazásban az Az iPhone-omon › Cove; az iCloud Drive › Cove is működik.
- **A hibáknak kódjuk van.** A sikertelen hívás `cove.CoveError` (Node: `CoveError`) hibát dob `code` értékkel, például `permission-denied` vagy `needs-foreground`. Lásd: [Alapfogalmak](concepts.md).

## Minden API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (gombok, műveleti lap) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` szövegmezőkkel, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (`date`, `time`, `dateAndTime`, `countdown` módok) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) sorok kiválasztásához; [ui.showWebPage](reference/ui.md#ui.showWebPage) bármi összetettebbhez |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (megjelenített) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (háttérben betöltött, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; röviden `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); fájlok: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), röviden `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | a `createEvent` és `updateEvent` `recurrence` értéke: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), és `group` a `getContacts`-ban |
| `ContactsContainer` | nem elérhető: a kontaktok minden fiókból érkeznek |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol` csomópontok; a színek és betűtípusok az elrendezés értékei |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` linkek és `cove.context` (lásd: [Szkriptek futtatása a Parancsokból és linkekből](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) és `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` vagy `widget`; `{}` ha saját magad futtattad |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | a szkript egyszerűen véget ér; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | normál fájlok az iCloud Drive › Cove mappában, plusz [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Nincs rájuk szükség a Cove-ban, mert a Python és a Node alapból tartalmazza őket: `Request` (Requests, `fetch`), `FileManager` (fájlok), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` és `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` és `Size`: rajzolj a Pillow vagy a Matplotlib segítségével Pythonban.

## Figyelmeztetések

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

Szövegmező: a `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` visszaadja a szöveget, vagy `None` értéket ad Mégse esetén.

## Naptár és emlékeztetők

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

A `getEvents` dátumok nélkül a mai nap kezdetétől számított következő hét napot adja vissza. A dátumok mindkét irányban ISO 8601 formátumú szövegek. Ismétlődő emlékeztetők még nem hozhatók létre; ismétlődő események igen (`recurrence`).

## Értesítések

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

Az `actions` legfeljebb négy gombot ad hozzá; a `run` megad egy szkriptet, amely az értesítésre koppintva fut le, és ez a szkript a `cove.context`-ben találja a `{"source": "notification", "notification": {"id", "action"}}` adatokat. Az `url` ehelyett egy linket nyit meg.

## Widgetek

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

Ezután add hozzá a "Cove Script" widgetet a főképernyőhöz, szerkeszd, és válaszd a `water` azonosítót. Ahol a Scriptable widgetparamétert ad át, válassz widgetenként eltérő widgetazonosítót. A Cove widgetjeiben gombok is lehetnek, amelyek az alkalmazás megnyitása nélkül futtatnak egy szkriptet: lásd: [Vizes widget gombbal](guides/water-widget.md).

## Parancsok és linkek

- A Scriptable "Run Script" műveletéből a Cove **Run Python Script**, **Run Python Code** vagy **Run Shell Command** (`node`, bash és egyebek számára) művelete lesz.
- Az `args.shortcutParameter`-ből `cove.shortcuts.get_input()` lesz, amely a **Run Shell Command** bemenete; a Python-műveletek az argumentumokat `sys.argv`-ként adják át.
- A `Script.setShortcutOutput(value)` helyett `cove.shortcuts.set_output(value=value)` használatos.
- A `scriptable:///run/Name?x=1` helyett `cove://run?script=Scripts/name.py&arg=1` lesz.
- A `CallbackURL` helyett `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` használatos, amely `{status, params}` értéket ad vissza.

Részletek: [Szkriptek futtatása a Parancsokból és linkekből](guides/shortcuts.md).

## Eszköz

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

A `get_info` tartalmazza még az `isDarkMode`, `isLowPowerMode`, `batteryState` értékeket, a képernyőméretet és az időzónát is. A nyelvi és régióbeállítások a `cove.device.locale.get_all()` függvényben találhatók. Az eszköz saját neve nem érhető el.

## Még nincs a Cove-ban

- Mappa kiválasztása a `DocumentPicker.openFolder` segítségével: válassz fájlokat a `data.fileImport.pick` segítségével, vagy nyisd meg a mappát a Cove-ban.
- `ContactsContainer`, ismétlődő emlékeztetők, fotók eltávolítása a könyvtárból.

## Amit a Cove hozzáad

Olyan dolgok, amelyekkel a Scriptable nem rendelkezik: automatikus Safari felhasználói szkriptek (`*.user.js`) a megosztási lap szkriptjei mellett ([Safari és a megosztási lap](guides/safari-and-share.md)), az eszközön futó modell és offline fordítás (`ai.*`), Élő tevékenységek, Spotlight-elemek, ébresztők és időzítők, Egészség, időjárás, térképek és útvonaltervezés, Bluetooth, NFC, mozgás és iránytű, vonalkód- és dokumentumszkennelés, hanglejátszás és -rögzítés, szkripteket futtató widgetgombok, valamint egy teljes Python, Node és Linux terminál mindezek körül. A [referencia](reference/index.md) minden metódust felsorol.

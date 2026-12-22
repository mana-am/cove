# Přechod ze Scriptable

Téměř každé API ze Scriptable má v Cove SDK metodu se stejnou funkcí, takže většinu skriptů přenesete pouhým přejmenováním volání; můžete zůstat u JavaScriptu (Cove Node) nebo přejít na Python a navíc získáte plnohodnotný terminál, npm a pip.

## Hlavní rozdíly

- **Dva jazyky.** Volání v Pythonu čekají na odpověď: `events = cove.pim.calendar.get_events()`. Volání v Node vracejí Promises, stejně jako ve Scriptable: `await pim.calendar.getEvents()`.
- **Prosté funkce, ne objekty.** Místo `let a = new Alert(); a.title = ...; await a.presentAlert()` zavoláte jednu metodu se všemi hodnotami: `cove.ui.alert(title=..., actions=[...])`.
- **Zrušení není chyba.** Zavřený dialog nebo výběr vrátí `None` (Python) nebo `null` (Node). Upozornění ve Scriptable vracejí -1.
- **Widgety jsou rozvržení.** Scriptable spouští váš skript, aby widget vykreslil. V Cove skript odešle rozvržení jednou pomocí `extension.widget.set` a widget ho zobrazuje až do dalšího volání `set`. Nové rozvržení odešle obnovovací skript nebo skript tlačítka. `DrawContext` neexistuje; obrázky vytvořte pomocí Pillow nebo Matplotlib a vložte je do rozvržení jako soubory obrázků.
- **Soubory jsou běžné soubory.** Žádný `FileManager`: použijte `open()`, `pathlib`, `fs`. Složka Cove je v aplikaci Soubory pod V mém iPhonu › Cove; funguje i iCloud Drive › Cove.
- **Chyby mají kódy.** Neúspěšné volání vyvolá `cove.CoveError` (Node: `CoveError`) s vlastností `code`, například `permission-denied` nebo `needs-foreground`. Viz [Koncepty](concepts.md).

## Přehled všech API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (tlačítka, akční nabídka) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` s textovými poli, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (režimy `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) pro výběr řádků; [ui.showWebPage](reference/ui.md#ui.showWebPage) pro cokoli složitějšího |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (zobrazený) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (načtený na pozadí, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; zkráceně `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); soubory: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), zkráceně `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | hodnota `recurrence` u `createEvent` a `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups) a `group` v `getContacts` |
| `ContactsContainer` | není k dispozici: kontakty pocházejí ze všech účtů |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): uzly `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; barvy a písma jsou hodnoty v rozvržení |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | odkazy `cove://run?script=...` a `cove.context` (viz [Spouštění skriptů ze Zkratek a odkazů](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) a `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` nebo `widget`; `{}` když skript spustíte sami |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | skript jednoduše skončí; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | běžné soubory v iCloud Drive › Cove a navíc [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

V Cove nejsou potřeba, protože je mají Python a Node: `Request` (Requests, `fetch`), `FileManager` (soubory), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` a `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` a `Size`: kreslete v Pythonu pomocí Pillow nebo Matplotlib.

## Upozornění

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

Textové pole: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` vrátí text, nebo `None` při zrušení.

## Kalendář a připomínky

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

`getEvents` bez dat vrátí následujících sedm dní od začátku dnešního dne. Data jsou obousměrně ve formátu textu ISO 8601. Opakující se připomínky zatím vytvářet nelze; opakující se události ano (`recurrence`).

## Oznámení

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

`actions` přidá až čtyři tlačítka; `run` určuje skript, který se spustí po klepnutí na oznámení, a tento skript najde `{"source": "notification", "notification": {"id", "action"}}` v `cove.context`. `url` místo toho otevře odkaz.

## Widgety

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

Poté přidejte widget "Cove Script" na plochu, upravte ho a vyberte `water`. Tam, kde Scriptable předává parametr widgetu, zvolte pro každý widget jiné id. Widgety v Cove mohou mít také tlačítka, která spustí skript bez otevření aplikace: viz [Widget pro pitný režim s tlačítkem](guides/water-widget.md).

## Zkratky a odkazy

- Akce "Run Script" ze Scriptable odpovídá v Cove akcím **Run Python Script**, **Run Python Code** nebo **Run Shell Command** (pro `node`, bash a další).
- `args.shortcutParameter` se mění na `cove.shortcuts.get_input()`, tedy vstup akce **Run Shell Command**; akce pro Python předávají argumenty jako `sys.argv`.
- `Script.setShortcutOutput(value)` se mění na `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` se mění na `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` se mění na `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, což vrátí `{status, params}`.

Podrobnosti najdete v [Spouštění skriptů ze Zkratek a odkazů](guides/shortcuts.md).

## Zařízení

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` obsahuje také `isDarkMode`, `isLowPowerMode`, `batteryState`, velikost obrazovky a časové pásmo. Nastavení jazyka a oblasti najdete v `cove.device.locale.get_all()`. Vlastní název zařízení není k dispozici.

## V Cove zatím není

- Výběr složky pomocí `DocumentPicker.openFolder`: vyberte soubory pomocí `data.fileImport.pick`, nebo složku otevřete v Cove.
- `ContactsContainer`, opakující se připomínky, odstraňování fotek z knihovny.

## Co přidává Cove

Funkce, které Scriptable nemá: automatické uživatelské skripty pro Safari (`*.user.js`) vedle skriptů pro list sdílení ([Safari a list sdílení](guides/safari-and-share.md)), model přímo v zařízení a offline překlad (`ai.*`), Živé aktivity, položky Spotlight, budíky a minutky, Zdraví, počasí, mapy a navigaci, Bluetooth, NFC, pohyb a kompas, skenování čárových kódů a dokumentů, přehrávání a nahrávání zvuku, tlačítka widgetů spouštějící skripty a kolem toho všeho plnohodnotný terminál pro Python, Node a Linux. Kompletní seznam metod najdete v [referenci](reference/index.md).

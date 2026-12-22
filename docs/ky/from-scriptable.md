# Scriptable'дан өтүү

Дээрлик ар бир Scriptable API'синин Cove SDK'да ошол эле ишти аткарган ыкмасы бар, андыктан көпчүлүк скрипттер чалуулардын атын өзгөртүү менен эле көчөт; сиз JavaScript'ти (Cove Node) калтырып же Python'го өтө аласыз, ошондой эле толук терминал, npm жана pip да жеткиликтүү болот.

## Негизги айырмачылыктар

- **Эки тил.** Python чалуулары жоопту күтөт: `events = cove.pim.calendar.get_events()`. Node чалуулары Scriptable'дагыдай эле Promise кайтарат: `await pim.calendar.getEvents()`.
- **Объекттер эмес, жөнөкөй функциялар.** `let a = new Alert(); a.title = ...; await a.presentAlert()` ордуна бардык маанилери менен бир ыкманы чакырасыз: `cove.ui.alert(title=..., actions=[...])`.
- **Жокко чыгаруу — ката эмес.** Жабылган диалог же тандоочу `None` (Python) же `null` (Node) кайтарат. Scriptable'дын эскертүүлөрү -1 кайтарат.
- **Виджеттер — бул макеттер.** Scriptable виджетти тартуу үчүн скриптиңизди иштетет. Cove'до скрипт макетти `extension.widget.set` аркылуу бир жолу жөнөтөт, жана виджет кийинки `set` чалуусуна чейин ошону көрсөтөт. Жаңылоо скриптин же баскыч скриптин иштеткенде жаңысы жөнөтүлөт. `DrawContext` жок; сүрөттөрдү Pillow же Matplotlib менен жасап, макетке сүрөт файлдары катары кошуңуз.
- **Файлдар — кадимки файлдар.** `FileManager` жок: `open()`, `pathlib`, `fs` колдонуңуз. Cove'дун папкасы Файлдар колдонмосунда Менин iPhone'умда › Cove дарегинде жайгашкан; iCloud Drive › Cove да иштейт.
- **Каталардын коддору бар.** Ишке ашпай калган чалуу `permission-denied` же `needs-foreground` сыяктуу `code` менен `cove.CoveError` (Node: `CoveError`) катасын чыгарат. [Түшүнүктөр](concepts.md) бөлүмүн караңыз.

## Бардык API'лер

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (баскычтар, аракеттер барагы) | [ui.alert](reference/ui.md#ui.alert) |
| Текст талаалары бар `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (режимдер `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | саптарды тандоо үчүн [ui.pickFromList](reference/ui.md#ui.pickFromList); кененирээк мүмкүнчүлүктөр үчүн [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (көрсөтүлгөн) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (көрүнбөй жүктөлгөн, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; кыскача `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); файлдар: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), кыскача `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` жана `updateEvent` ичиндеги `recurrence` мааниси: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), жана `getContacts` ичиндеги `group` |
| `ContactsContainer` | жеткиликтүү эмес: байланыштар бардык аккаунттардан алынат |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): түйүндөр `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; түстөр жана шрифттер макеттеги маанилер болуп саналат |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` шилтемелери жана `cove.context` ([Ыкчам буйруктардан жана шилтемелерден скрипттерди иштетүү](guides/shortcuts.md) бөлүмүн караңыз) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) жана `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` же `widget`; өзүңүз иштеткенде `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | скрипт жөн гана аяктайт; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove ичиндеги кадимки файлдар, ошондой эле [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Cove'до кереги жок, анткени Python жана Node аларды камтыйт: `Request` (Requests, `fetch`), `FileManager` (файлдар), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` жана `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` жана `Size`: Python'до Pillow же Matplotlib менен тартыңыз.

## Эскертүүлөр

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

Текст талаасы: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` текстти кайтарат, же Жокко чыгаруу басылса `None` кайтарат.

## Календарь жана эскертүүлөр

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

Датасы жок `getEvents` бүгүнкү күндүн башынан тартып кийинки жети күндү кайтарат. Даталар эки тарапка тең ISO 8601 тексти түрүндө берилет. Кайталануучу эскертүүлөрдү азырынча түзүүгө болбойт; кайталануучу окуяларды түзүүгө болот (`recurrence`).

## Билдирүүлөр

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

`actions` төрткө чейин баскыч кошот; `run` билдирүүнү басканда иштей турган скрипттин атын көрсөтөт, жана ал скрипт `cove.context` ичинен `{"source": "notification", "notification": {"id", "action"}}` маанисин табат. `url` анын ордуна шилтемени ачат.

## Виджеттер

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

Андан кийин башкы экранга "Cove Script" виджетин кошуп, аны түзөтүп, `water` тандаңыз. Scriptable виджет параметрин өткөргөн жерде, ар бир виджет үчүн башка виджет id тандаңыз. Cove'догу виджеттерде колдонмону ачпастан скриптти иштетүүчү баскычтар да болушу мүмкүн: [Баскычы бар суу виджети](guides/water-widget.md) бөлүмүн караңыз.

## Ыкчам буйруктар жана шилтемелер

- Scriptable'дын "Run Script" аракети Cove'до **Run Python Script**, **Run Python Code** же **Run Shell Command** (`node`, bash ж.б. үчүн) болуп калат.
- `args.shortcutParameter` **Run Shell Command** киргизүүсү болгон `cove.shortcuts.get_input()` болуп калат; Python аракеттери Аргументтерди `sys.argv` катары өткөрөт.
- `Script.setShortcutOutput(value)` `cove.shortcuts.set_output(value=value)` болуп калат.
- `scriptable:///run/Name?x=1` `cove://run?script=Scripts/name.py&arg=1` болуп калат.
- `CallbackURL` `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` болуп калат, ал `{status, params}` кайтарат.

Толук маалымат [Ыкчам буйруктардан жана шилтемелерден скрипттерди иштетүү](guides/shortcuts.md) бөлүмүндө.

## Түзмөк

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` ичинде ошондой эле `isDarkMode`, `isLowPowerMode`, `batteryState`, экран өлчөмү жана убакыт алкагы бар. Тил жана аймак жөндөөлөрү `cove.device.locale.get_all()` ичинде. Түзмөктүн өзүнүн аты жеткиликтүү эмес.

## Cove'до азырынча жок

- `DocumentPicker.openFolder` менен папка тандоо: `data.fileImport.pick` менен файлдарды тандаңыз, же папканы Cove'до ачыңыз.
- `ContactsContainer`, кайталануучу эскертүүлөр, сүрөттөрдү китепканадан өчүрүү.

## Cove эмнелерди кошот

Scriptable'да жок нерселер: бөлүшүү барагынын скрипттери менен катар автоматтык Safari колдонуучу скрипттери (`*.user.js`) ([Safari жана Бөлүшүү барагы](guides/safari-and-share.md)), түзмөктөгү модель жана оффлайн котормо (`ai.*`), Түз аракеттер, Spotlight элементтери, ойготкучтар жана таймерлер, Ден соолук, аба ырайы, карталар жана багыттар, Bluetooth, NFC, кыймыл жана компас, штрих-код жана документтерди сканерлөө, аудио ойнотуу жана жаздыруу, скрипттерди иштетүүчү виджет баскычтары, жана мунун баарынын айланасында толук Python, Node жана Linux терминалы. [Маалымдама](reference/index.md) ар бир ыкманы тизмелейт.

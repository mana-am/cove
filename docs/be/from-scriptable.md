# Пераход з Scriptable

Амаль кожны API Scriptable мае метад у Cove SDK з той жа задачай, таму большасць скрыптоў пераносіцца простым перайменаваннем выклікаў; вы можаце пакінуць JavaScript (Cove Node) або перайсці на Python, а таксама атрымаць паўнавартасны тэрмінал, npm і pip.

## Галоўныя адрозненні

- **Дзве мовы.** Выклікі Python чакаюць адказу: `events = cove.pim.calendar.get_events()`. Выклікі Node вяртаюць Promises, як у Scriptable: `await pim.calendar.getEvents()`.
- **Звычайныя функцыі, а не аб'екты.** Замест `let a = new Alert(); a.title = ...; await a.presentAlert()`, вы выклікаеце адзін метад з усімі значэннямі: `cove.ui.alert(title=..., actions=[...])`.
- **Адмена — гэта не памылка.** Закрытае дыялогавае акно або выбар вяртае `None` (Python) або `null` (Node). Абвесткі Scriptable вяртаюць -1.
- **Віджэты — гэта макеты.** Scriptable запускае ваш скрыпт, каб намаляваць віджэт. У Cove скрыпт адпраўляе макет адзін раз праз `extension.widget.set`, і віджэт паказвае яго да наступнага `set`. Скрыпт абнаўлення або скрыпт кнопкі адпраўляе новы. Тут няма `DrawContext`; стварайце выявы з дапамогай Pillow або Matplotlib і дадавайце іх у макет як файлы выяў.
- **Файлы — гэта звычайныя файлы.** Няма `FileManager`: выкарыстоўвайце `open()`, `pathlib`, `fs`. Папка Cove знаходзіцца ў На маім iPhone › Cove у праграме «Файлы»; iCloud Drive › Cove таксама працуе.
- **Памылкі маюць коды.** Няўдалы выклік выклікае `cove.CoveError` (Node: `CoveError`) з `code`, напрыклад `permission-denied` або `needs-foreground`. Гл. [Канцэпцыі](concepts.md).

## Кожны API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (кнопкі, меню дзеянняў) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` з тэкставымі палямі, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (рэжымы `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) для выбару радкоў; [ui.showWebPage](reference/ui.md#ui.showWebPage) для чагосьці больш складанага |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (паказаны) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (загружаны ў фоне, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; коратка `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); файлы: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), коратка `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | значэнне `recurrence` у `createEvent` і `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), і `group` у `getContacts` |
| `ContactsContainer` | недаступна: кантакты паступаюць з усіх уліковых запісаў |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): вузлы `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; колеры і шрыфты — гэта значэнні ў макеце |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | спасылкі `cove://run?script=...` і `cove.context` (гл. [Запуск скрыптоў з Каманд і па спасылках](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) і `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` або `widget`; `{}` калі вы запусцілі яго самі |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | скрыпт проста завяршаецца; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | звычайныя файлы ў iCloud Drive › Cove, плюс [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Не патрэбна ў Cove, таму што ў Python і Node яны ёсць: `Request` (Requests, `fetch`), `FileManager` (файлы), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` і `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` і `Size`: малюйце з дапамогай Pillow або Matplotlib у Python.

## Абвесткі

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

Тэкставае поле: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` вяртае тэкст або `None` пры адмене.

## Каляндар і напаміны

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

`getEvents` без дат вяртае наступныя сем дзён ад пачатку сённяшняга дня. Даты маюць фармат тэксту ISO 8601 у абодва бакі. Паўторныя напаміны пакуль нельга ствараць; паўторныя падзеі — можна (`recurrence`).

## Апавяшчэнні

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

`actions` дадае да чатырох кнопак; `run` указвае скрыпт, які запускаецца пры націсканні на апавяшчэнне, і гэты скрыпт знаходзіць `{"source": "notification", "notification": {"id", "action"}}` у `cove.context`. `url` замест гэтага адкрывае спасылку.

## Віджэты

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

Затым дадайце віджэт "Cove Script" на галоўны экран, адрэдагуйце яго і выберыце `water`. Там, дзе Scriptable перадае параметр віджэта, выберыце іншы ідэнтыфікатар віджэта для кожнага віджэта. Віджэты ў Cove таксама могуць мець кнопкі, якія запускаюць скрыпт без адкрыцця праграмы: гл. [Віджэт вады з кнопкай](guides/water-widget.md).

## Каманды і спасылкі

- Дзеянне "Run Script" у Scriptable становіцца **Run Python Script**, **Run Python Code** або **Run Shell Command** у Cove (для `node`, bash і іншых).
- `args.shortcutParameter` становіцца `cove.shortcuts.get_input()`, уваходам для **Run Shell Command**; дзеянні Python перадаюць аргументы як `sys.argv`.
- `Script.setShortcutOutput(value)` становіцца `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` становіцца `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` становіцца `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, што вяртае `{status, params}`.

Падрабязнасці ў [Запуск скрыптоў з Каманд і па спасылках](guides/shortcuts.md).

## Прылада

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` таксама мае `isDarkMode`, `isLowPowerMode`, `batteryState`, памер экрана і часавы пояс. Налады мовы і рэгіёна знаходзяцца ў `cove.device.locale.get_all()`. Уласная назва прылады недаступная.

## Пакуль няма ў Cove

- Выбар папкі з дапамогай `DocumentPicker.openFolder`: выбірайце файлы праз `data.fileImport.pick` або адкрывайце папку ў Cove.
- `ContactsContainer`, паўторныя напаміны, выдаленне фота з бібліятэкі.

## Што дадае Cove

Рэчы, якіх няма ў Scriptable: аўтаматычныя карыстальніцкія скрыпты Safari (`*.user.js`) разам са скрыптамі аркуша абагульвання ([Safari і аркуш абагульвання](guides/safari-and-share.md)), мадэль на прыладзе і афлайн-пераклад (`ai.*`), Жывыя дзеянні, элементы Spotlight, будзільнікі і таймеры, Здароўе, надвор'е, карты і маршруты, Bluetooth, NFC, рух і компас, сканаванне штрых-кодаў і дакументаў, прайграванне і запіс аўдыя, кнопкі віджэтаў, якія запускаюць скрыпты, і паўнавартасны тэрмінал Python, Node і Linux вакол усяго гэтага. У [даведніку](reference/index.md) пералічаны кожны метад.

# Перехід зі Scriptable

Майже кожен API Scriptable має метод Cove SDK з такою самою функцією, тож більшість скриптів можна перенести, просто перейменувавши виклики; ви можете залишити JavaScript (Cove Node) або перейти на Python, а також отримаєте повноцінний термінал, npm і pip.

## Головні відмінності

- **Дві мови.** Виклики Python очікують на відповідь: `events = cove.pim.calendar.get_events()`. Виклики Node повертають Promise, як у Scriptable: `await pim.calendar.getEvents()`.
- **Звичайні функції, а не об’єкти.** Замість `let a = new Alert(); a.title = ...; await a.presentAlert()` ви викликаєте один метод з усіма значеннями: `cove.ui.alert(title=..., actions=[...])`.
- **Скасування — це не помилка.** Закрите діалогове вікно або засіб вибору повертає `None` (Python) або `null` (Node). Сповіщення Scriptable повертають -1.
- **Віджети — це макети.** Scriptable запускає ваш скрипт для малювання віджета. У Cove скрипт надсилає макет один раз за допомогою `extension.widget.set`, і віджет показує його до наступного `set`. Скрипт оновлення або скрипт кнопки надсилає новий макет. Тут немає `DrawContext`; створюйте зображення за допомогою Pillow або Matplotlib і додавайте їх у макет як файли зображень.
- **Файли — це звичайні файли.** Без `FileManager`: використовуйте `open()`, `pathlib`, `fs`. Папка Cove розташована в На моєму iPhone › Cove у програмі «Файли»; iCloud Drive › Cove також працює.
- **Помилки мають коди.** Невдалий виклик спричиняє `cove.CoveError` (Node: `CoveError`) із параметром `code`, наприклад `permission-denied` або `needs-foreground`. Див. [Основні поняття](concepts.md).

## Усі API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (кнопки, аркуш дій) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` із текстовими полями, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (режими `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) для вибору рядків; [ui.showWebPage](reference/ui.md#ui.showWebPage) для складніших інтерфейсів |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (видимий) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (завантажений приховано, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; скорочено `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); файли: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), скорочено `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | значення `recurrence` у `createEvent` та `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups) і `group` у `getContacts` |
| `ContactsContainer` | недоступно: контакти надходять з усіх облікових записів |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): вузли `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; кольори та шрифти є значеннями в макеті |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | посилання `cove://run?script=...` і `cove.context` (див. [Запуск скриптів із «Команд» і посилань](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) і `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` або `widget`; `{}` при самостійному запуску |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | скрипт просто завершується; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | звичайні файли в iCloud Drive › Cove, а також [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

У Cove не потрібні, оскільки вони вже є в Python і Node: `Request` (Requests, `fetch`), `FileManager` (файли), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` і `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` і `Size`: малюйте за допомогою Pillow або Matplotlib у Python.

## Попередження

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

Текстове поле: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` повертає текст або `None` при скасуванні.

## Календар і нагадування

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

`getEvents` без дат повертає події на наступні сім днів від початку сьогоднішнього дня. Дати передаються у форматі тексту ISO 8601 в обох напрямках. Повторювані нагадування поки що не можна створювати; повторювані події — можна (`recurrence`).

## Сповіщення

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

`actions` додає до чотирьох кнопок; `run` вказує скрипт, який запускається при натисканні сповіщення, і цей скрипт знаходить `{"source": "notification", "notification": {"id", "action"}}` у `cove.context`. `url` натомість відкриває посилання.

## Віджети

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

Потім додайте віджет «Cove Script» на початковий екран, змініть його та виберіть `water`. Там, де Scriptable передає параметр віджета, виберіть окремий ідентифікатор віджета для кожного віджета. Віджети в Cove також можуть мати кнопки, які запускають скрипт без відкриття програми: див. [Віджет води з кнопкою](guides/water-widget.md).

## Команди та посилання

- Дія «Run Script» зі Scriptable у Cove стає **Run Python Script**, **Run Python Code** або **Run Shell Command** (для `node`, bash та інших).
- `args.shortcutParameter` стає `cove.shortcuts.get_input()`, вхідним значенням **Run Shell Command**; дії Python передають аргументи як `sys.argv`.
- `Script.setShortcutOutput(value)` стає `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` стає `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` стає `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, що повертає `{status, params}`.

Детальніше у статті [Запуск скриптів із «Команд» і посилань](guides/shortcuts.md).

## Пристрій

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` також містить `isDarkMode`, `isLowPowerMode`, `batteryState`, розмір екрана та часовий пояс. Параметри мови й регіону містяться в `cove.device.locale.get_all()`. Власна назва пристрою недоступна.

## Поки що немає в Cove

- Вибір папки за допомогою `DocumentPicker.openFolder`: вибирайте файли через `data.fileImport.pick` або відкривайте папку в Cove.
- `ContactsContainer`, повторювані нагадування, видалення фотографій із медіатеки.

## Що додає Cove

Можливості, яких немає в Scriptable: автоматичні користувацькі скрипти Safari (`*.user.js`) разом зі скриптами аркуша поширення ([Safari та аркуш поширення](guides/safari-and-share.md)), вбудована на пристрої модель та офлайн-переклад (`ai.*`), інтерактивні дії, елементи Spotlight, будильники й таймери, «Здоров’я», погода, карти та маршрути, Bluetooth, NFC, рух і компас, сканування штрих-кодів і документів, відтворення та запис аудіо, кнопки віджетів, які запускають скрипти, а також повноцінний термінал Python, Node і Linux. Усі методи перелічено в [довіднику](reference/index.md).

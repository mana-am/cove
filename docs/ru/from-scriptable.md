# Переход со Scriptable

Почти у каждого API в Scriptable есть метод в Cove SDK с той же задачей, поэтому большинство скриптов переносятся простым переименованием вызовов; вы можете оставить JavaScript (Cove Node) или перейти на Python, а также получите полноценный терминал, npm и pip.

## Основные отличия

- **Два языка.** Вызовы в Python ждут ответа: `events = cove.pim.calendar.get_events()`. Вызовы в Node возвращают Promise, как в Scriptable: `await pim.calendar.getEvents()`.
- **Обычные функции вместо объектов.** Вместо `let a = new Alert(); a.title = ...; await a.presentAlert()` вы вызываете один метод со всеми параметрами: `cove.ui.alert(title=..., actions=[...])`.
- **Отмена — это не ошибка.** Закрытый диалог или окно выбора возвращает `None` (Python) или `null` (Node). Уведомления в Scriptable возвращают -1.
- **Виджеты — это макеты.** Scriptable запускает ваш скрипт для отрисовки виджета. В Cove скрипт один раз отправляет макет через `extension.widget.set`, и виджет показывает его до следующего вызова `set`. Скрипт обновления или скрипт кнопки отправляет новый макет. Здесь нет `DrawContext`; создавайте изображения с помощью Pillow или Matplotlib и добавляйте их в макет как файлы изображений.
- **Файлы — это обычные файлы.** Никакого `FileManager`: используйте `open()`, `pathlib`, `fs`. Папка Cove находится в «На моем iPhone» › Cove в приложении «Файлы»; iCloud Drive › Cove тоже работает.
- **У ошибок есть коды.** Неудачный вызов выбрасывает `cove.CoveError` (в Node: `CoveError`) с полем `code`, например `permission-denied` или `needs-foreground`. См. [Основные понятия](concepts.md).

## Все API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (кнопки, список действий) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` с текстовыми полями, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (режимы `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) для выбора строк; [ui.showWebPage](reference/ui.md#ui.showWebPage) для более сложных интерфейсов |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (отображаемый) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (скрытая загрузка, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; сокращенно `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); файлы: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), сокращенно `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | параметр `recurrence` в `createEvent` и `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups) и `group` в `getContacts` |
| `ContactsContainer` | недоступно: контакты берутся из всех учетных записей |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): узлы `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; цвета и шрифты задаются значениями в макете |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | ссылки `cove://run?script=...` и `cove.context` (см. [Запуск скриптов из «Команд» и по ссылкам](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) и `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` или `widget`; `{}`, если скрипт запущен вручную |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | скрипт просто завершается; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | обычные файлы в iCloud Drive › Cove, а также [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Не требуются в Cove, так как есть в Python и Node: `Request` (Requests, `fetch`), `FileManager` (файлы), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` и `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` и `Size`: рисуйте с помощью Pillow или Matplotlib в Python.

## Уведомления (Alert)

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

Текстовое поле: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` возвращает введенный текст или `None` при отмене.

## Календарь и напоминания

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

Вызов `getEvents` без дат возвращает события на ближайшие семь дней с начала сегодняшнего дня. Даты передаются и возвращаются в формате ISO 8601. Повторяющиеся напоминания пока создавать нельзя; повторяющиеся события — можно (`recurrence`).

## Уведомления (Notifications)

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

`actions` добавляет до четырех кнопок; `run` указывает скрипт, который запустится при нажатии на уведомление, и этот скрипт получит `{"source": "notification", "notification": {"id", "action"}}` в `cove.context`. `url` вместо этого открывает ссылку.

## Виджеты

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

Затем добавьте виджет «Cove Script» на экран «Домой», откройте его настройки и выберите `water`. Там, где Scriptable передает параметр виджета, выберите отдельный id для каждого виджета. Виджеты в Cove также могут содержать кнопки, запускающие скрипт без открытия приложения: см. [Виджет учета воды с кнопкой](guides/water-widget.md).

## Команды и ссылки

- Действие «Run Script» из Scriptable в Cove заменяется на **Run Python Script**, **Run Python Code** или **Run Shell Command** (для `node`, bash и других).
- `args.shortcutParameter` становится `cove.shortcuts.get_input()`, входными данными для **Run Shell Command**; действия Python передают аргументы в `sys.argv`.
- `Script.setShortcutOutput(value)` становится `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` становится `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` становится `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, который возвращает `{status, params}`.

Подробности в разделе [Запуск скриптов из «Команд» и по ссылкам](guides/shortcuts.md).

## Устройство

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` также возвращает `isDarkMode`, `isLowPowerMode`, `batteryState`, размер экрана и часовой пояс. Настройки языка и региона находятся в `cove.device.locale.get_all()`. Имя самого устройства недоступно.

## Чего пока нет в Cove

- Выбор папки через `DocumentPicker.openFolder`: выбирайте файлы через `data.fileImport.pick` или откройте папку в Cove.
- `ContactsContainer`, повторяющиеся напоминания, удаление фото из медиатеки.

## Что добавляет Cove

Возможности, которых нет в Scriptable: автоматические пользовательские скрипты Safari (`*.user.js`) наряду со скриптами для меню «Поделиться» ([Safari и меню «Поделиться»](guides/safari-and-share.md)), встроенная модель на устройстве и офлайн-перевод (`ai.*`), «Эфир активности», объекты Spotlight, будильники и таймеры, «Здоровье», погода, карты и маршруты, Bluetooth, NFC, датчики движения и компас, сканирование штрихкодов и документов, воспроизведение и запись аудио, кнопки на виджетах, запускающие скрипты, а также полноценный терминал с Python, Node и Linux. Все методы перечислены в [справочнике](reference/index.md).

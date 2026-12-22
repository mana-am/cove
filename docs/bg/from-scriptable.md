# Преминаване от Scriptable

Почти всеки API на Scriptable има метод в Cove SDK със същата задача, така че повечето скриптове се преместват само с преименуване на извикванията; можете да запазите JavaScript (Cove Node) или да преминете към Python, а освен това получавате пълен терминал, npm и pip.

## Основните разлики

- **Два езика.** Извикванията в Python изчакват своя отговор: `events = cove.pim.calendar.get_events()`. Извикванията в Node връщат Promise, както в Scriptable: `await pim.calendar.getEvents()`.
- **Обикновени функции, а не обекти.** Вместо `let a = new Alert(); a.title = ...; await a.presentAlert()`, извиквате един метод с всичките му стойности: `cove.ui.alert(title=..., actions=[...])`.
- **Отказът не е грешка.** Затворен диалог или инструмент за избор връща `None` (Python) или `null` (Node). Известията на Scriptable връщат -1.
- **Уиджетите са оформления.** Scriptable изпълнява вашия скрипт, за да нарисува уиджет. В Cove скриптът изпраща оформление веднъж чрез `extension.widget.set` и уиджетът го показва до следващото `set`. Скрипт за опресняване или скрипт на бутон изпраща ново оформление. Няма `DrawContext`; създавайте изображения с Pillow или Matplotlib и ги поставяйте в оформлението като файлове с изображения.
- **Файловете са обикновени файлове.** Без `FileManager`: използвайте `open()`, `pathlib`, `fs`. Папката на Cove е На моя iPhone › Cove в приложението Файлове; iCloud Drive › Cove също работи.
- **Грешките имат кодове.** Неуспешното извикване поражда `cove.CoveError` (Node: `CoveError`) с `code`, като например `permission-denied` или `needs-foreground`. Вижте [Основни понятия](concepts.md).

## Всеки API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (бутони, лист с действия) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` с текстови полета, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (режими `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) за избор на редове; [ui.showWebPage](reference/ui.md#ui.showWebPage) за нещо по-богато |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (показан) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (зареден скрито, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; накратко `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); файлове: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), накратко `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | стойността `recurrence` на `createEvent` и `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups) и `group` в `getContacts` |
| `ContactsContainer` | не е налично: контактите идват от всички акаунти |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): възли `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; цветовете и шрифтовете са стойности в оформлението |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | връзки `cove://run?script=...` и `cove.context` (вижте [Изпълнение на скриптове от Бързи команди и връзки](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) и `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` или `widget`; `{}` когато сте го пуснали сами |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | скриптът просто завършва; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | обикновени файлове в iCloud Drive › Cove, плюс [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Не са нужни в Cove, защото Python и Node ги имат: `Request` (Requests, `fetch`), `FileManager` (файлове), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` и `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` и `Size`: рисувайте с Pillow или Matplotlib в Python.

## Известия и диалози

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

Текстово поле: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` връща текста или `None` при Отказ.

## Календар и напомняния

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

`getEvents` без дати връща следващите седем дни от началото на днешния ден. Датите са текст по ISO 8601 и в двете посоки. Повтарящи се напомняния все още не могат да се създават; повтарящи се събития могат (`recurrence`).

## Известия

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

`actions` добавя до четири бутона; `run` задава скрипт, който да се изпълни при докосване на известието, и този скрипт намира `{"source": "notification", "notification": {"id", "action"}}` в `cove.context`. `url` вместо това отваря връзка.

## Уиджети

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

След това добавете уиджета „Cove Script“ към началния екран, редактирайте го и изберете `water`. Където Scriptable подава параметър на уиджета, изберете различен идентификатор на уиджет за всеки уиджет. Уиджетите в Cove могат да имат и бутони, които изпълняват скрипт без да отварят приложението: вижте [Уиджет за вода с бутон](guides/water-widget.md).

## Бързи команди и връзки

- Действието „Run Script“ на Scriptable става **Run Python Script**, **Run Python Code** или **Run Shell Command** в Cove (за `node`, bash и други).
- `args.shortcutParameter` става `cove.shortcuts.get_input()`, входът на **Run Shell Command**; действията на Python подават аргументите като `sys.argv`.
- `Script.setShortcutOutput(value)` става `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` става `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` става `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, което връща `{status, params}`.

Подробности в [Изпълнение на скриптове от Бързи команди и връзки](guides/shortcuts.md).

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

`get_info` също има `isDarkMode`, `isLowPowerMode`, `batteryState`, размера на екрана и часовата зона. Настройките за език и регион са в `cove.device.locale.get_all()`. Собственото име на устройството не е налично.

## Все още не е в Cove

- Избор на папка с `DocumentPicker.openFolder`: избирайте файлове с `data.fileImport.pick` или отворете папката в Cove.
- `ContactsContainer`, повтарящи се напомняния, премахване на снимки от библиотеката.

## Какво добавя Cove

Неща, които Scriptable няма: автоматични потребителски скриптове в Safari (`*.user.js`) заедно със скриптове за листа за споделяне ([Safari и листът за споделяне](guides/safari-and-share.md)), модел на устройството и офлайн превод (`ai.*`), Активности на живо, елементи в Spotlight, аларми и таймери, Здраве, времето, карти и упътвания, Bluetooth, NFC, движение и компас, сканиране на баркодове и документи, възпроизвеждане и запис на аудио, бутони на уиджети, които изпълняват скриптове, и пълен терминал с Python, Node и Linux около всичко това. В [справочника](reference/index.md) са изброени всички методи.

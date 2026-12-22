# Преминување од Scriptable

Речиси секој Scriptable API има метод во Cove SDK со иста функција, па повеќето скрипти се префрлаат со преименување на повиците; можете да го задржите JavaScript (Cove Node) или да се префрлите на Python, а добивате и целосен терминал, npm и pip.

## Главните разлики

- **Два јазика.** Повиците во Python чекаат одговор: `events = cove.pim.calendar.get_events()`. Повиците во Node враќаат Promises, како во Scriptable: `await pim.calendar.getEvents()`.
- **Обични функции, не објекти.** Наместо `let a = new Alert(); a.title = ...; await a.presentAlert()`, повикувате еден метод со сите негови вредности: `cove.ui.alert(title=..., actions=[...])`.
- **Откажувањето не е грешка.** Затворен дијалог или избирач враќа `None` (Python) или `null` (Node). Известувањата на Scriptable враќаат -1.
- **Виџетите се распореди.** Scriptable ја извршува вашата скрипта за да нацрта виџет. Во Cove, скриптата испраќа распоред еднаш со `extension.widget.set`, и виџетот го прикажува до следното `set`. Скрипта за освежување или скрипта на копче испраќа нов распоред. Нема `DrawContext`; правете слики со Pillow или Matplotlib и ставете ги во распоредот како датотеки со слики.
- **Датотеките се обични датотеки.** Нема `FileManager`: користете `open()`, `pathlib`, `fs`. Папката на Cove е На мојот iPhone › Cove во апликацијата Датотеки; iCloud Drive › Cove исто така работи.
- **Грешките имаат кодови.** Неуспешен повик покренува `cove.CoveError` (Node: `CoveError`) со `code`, како што се `permission-denied` или `needs-foreground`. Погледнете [Концепти](concepts.md).

## Секој API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (копчиња, лист со дејства) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` со полиња за текст, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (режими `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) за избирање редови; [ui.showWebPage](reference/ui.md#ui.showWebPage) за нешто побогато |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (прикажано) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (вчитано надвор од приказ, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; скратено `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); датотеки: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), скратено `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | вредноста `recurrence` на `createEvent` и `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), и `group` во `getContacts` |
| `ContactsContainer` | не е достапно: контактите доаѓаат од сите сметки |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): јазли `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; боите и фонтовите се вредности во распоредот |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | врски `cove://run?script=...` и `cove.context` (погледнете [Извршување скрипти од Кратенки и врски](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) и `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` или `widget`; `{}` кога самите сте ја извршиле |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | скриптата едноставно завршува; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | обични датотеки во iCloud Drive › Cove, плус [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Не се потребни во Cove, бидејќи Python и Node ги имаат: `Request` (Requests, `fetch`), `FileManager` (датотеки), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` и `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` и `Size`: цртајте со Pillow или Matplotlib во Python.

## Известувања (Alerts)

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

Поле за текст: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` го враќа текстот, или `None` при Откажи.

## Календар и потсетници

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

`getEvents` без датуми ги враќа следните седум дена од почетокот на денешниот ден. Датумите се текст во ISO 8601 формат, во двете насоки. Повторувачките потсетници сè уште не можат да се прават; повторувачките настани можат (`recurrence`).

## Известувања (Notifications)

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

`actions` додава до четири копчиња; `run` именува скрипта што ќе се изврши кога ќе се допре известувањето, и таа скрипта го наоѓа `{"source": "notification", "notification": {"id", "action"}}` во `cove.context`. `url` наместо тоа отвора врска.

## Виџети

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

Потоа додадете го виџетот "Cove Script" на почетниот екран, уредете го и изберете `water`. Таму каде што Scriptable проследува параметар на виџет, изберете различен id на виџет за секој виџет. Виџетите во Cove можат да имаат и копчиња што извршуваат скрипта без да ја отворат апликацијата: погледнете [Виџет за вода со копче](guides/water-widget.md).

## Кратенки и врски

- Дејството "Run Script" на Scriptable станува **Run Python Script**, **Run Python Code** или **Run Shell Command** на Cove (за `node`, bash и друго).
- `args.shortcutParameter` станува `cove.shortcuts.get_input()`, влезниот параметар на **Run Shell Command**; дејствата во Python ги проследуваат аргументите како `sys.argv`.
- `Script.setShortcutOutput(value)` станува `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` станува `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` станува `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, што враќа `{status, params}`.

Детали во [Извршување скрипти од Кратенки и врски](guides/shortcuts.md).

## Уред

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` исто така ги има `isDarkMode`, `isLowPowerMode`, `batteryState`, големината на екранот и временската зона. Поставките за јазик и регион се во `cove.device.locale.get_all()`. Сопственото име на уредот не е достапно.

## Сè уште не е во Cove

- Избирање папка со `DocumentPicker.openFolder`: изберете датотеки со `data.fileImport.pick` или отворете ја папката во Cove.
- `ContactsContainer`, повторувачки потсетници, отстранување фотографии од библиотеката.

## Што додава Cove

Работи што Scriptable ги нема: автоматски кориснички скрипти за Safari (`*.user.js`) заедно со скрипти за листот за споделување ([Safari и листот за споделување](guides/safari-and-share.md)), моделот на уредот и офлајн превод (`ai.*`), Активности во живо, ставки за Spotlight, аларми и тајмери, Здравје, време, мапи и насоки, Bluetooth, NFC, движење и компас, скенирање баркодови и документи, репродукција и снимање аудио, копчиња на виџети што извршуваат скрипти, и целосен терминал за Python, Node и Linux околу сето тоа. [Референцата](reference/index.md) го наведува секој метод.

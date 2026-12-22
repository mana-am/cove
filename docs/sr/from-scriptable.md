# Прелазак са Scriptable-а

Готово сваки Scriptable API има Cove SDK методу са истим задатком, па се већина скрипти премешта једноставним преименовањем позива; можете задржати JavaScript (Cove Node) или прећи на Python, а уз то добијате и пун терминал, npm и pip.

## Главне разлике

- **Два језика.** Python позиви чекају на одговор: `events = cove.pim.calendar.get_events()`. Node позиви враћају Promise, као у Scriptable-у: `await pim.calendar.getEvents()`.
- **Обичне функције, не објекти.** Уместо `let a = new Alert(); a.title = ...; await a.presentAlert()`, позивате једну методу са свим њеним вредностима: `cove.ui.alert(title=..., actions=[...])`.
- **Отказивање није грешка.** Затворени дијалог или бирач враћа `None` (Python) или `null` (Node). Scriptable упозорења враћају -1.
- **Виџети су распореди.** Scriptable покреће вашу скрипту да би исцртао виџет. У Cove-у скрипта једном шаље распоред помоћу `extension.widget.set`, и виџет га приказује до следећег `set`. Скрипта за освежавање или скрипта дугмета шаље нови. Нема `DrawContext`; правите слике помоћу Pillow или Matplotlib и стављате их у распоред као датотеке слика.
- **Датотеке су обичне датотеке.** Нема `FileManager`: користите `open()`, `pathlib`, `fs`. Cove фасцикла је На мом iPhone-у › Cove у апликацији Датотеке; iCloud Drive › Cove такође ради.
- **Грешке имају кодове.** Неуспешан позив подиже `cove.CoveError` (Node: `CoveError`) са `code`, као што је `permission-denied` или `needs-foreground`. Погледајте [Концепте](concepts.md).

## Сваки API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (дугмад, лист радњи) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` са пољима за текст, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (режими `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) за избор редова; [ui.showWebPage](reference/ui.md#ui.showWebPage) за било шта богатије |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (приказан) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (учитан ван видокруга, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; скраћено `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); датотеке: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), скраћено `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | вредност `recurrence` за `createEvent` и `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), и `group` у `getContacts` |
| `ContactsContainer` | није доступно: контакти долазе са свих налога |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): чворови `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; боје и фонтови су вредности у распореду |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | линкови `cove://run?script=...` и `cove.context` (погледајте [Покретање скрипти из Пречица и линкова](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) и `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` или `widget`; `{}` када сте је сами покренули |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | скрипта се једноставно завршава; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | обичне датотеке у iCloud Drive › Cove, плус [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Није потребно у Cove-у, јер их Python и Node већ имају: `Request` (Requests, `fetch`), `FileManager` (датотеке), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` и `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` и `Size`: цртајте помоћу Pillow или Matplotlib у Python-у.

## Упозорења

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

Текстуално поље: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` враћа текст, или `None` при отказивању.

## Календар и подсетници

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

`getEvents` без датума враћа наредних седам дана од почетка данашњег дана. Датуми су ISO 8601 текст, у оба смера. Понављајући подсетници се још не могу правити; понављајући догађаји могу (`recurrence`).

## Обавештења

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

`actions` додаје до четири дугмета; `run` именује скрипту која се покреће када се обавештење додирне, а та скрипта налази `{"source": "notification", "notification": {"id", "action"}}` у `cove.context`. `url` уместо тога отвара линк.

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

Затим додајте виџет „Cove Script“ на почетни екран, уредите га и изаберите `water`. Тамо где Scriptable прослеђује параметар виџета, изаберите другачији id виџета за сваки виџет. Виџети у Cove-у такође могу имати дугмад која покрећу скрипту без отварања апликације: погледајте [Виџет за воду са дугметом](guides/water-widget.md).

## Пречице и линкови

- Scriptable радња „Run Script“ у Cove-у постаје **Run Python Script**, **Run Python Code** или **Run Shell Command** (за `node`, bash и друге).
- `args.shortcutParameter` постаје `cove.shortcuts.get_input()`, улаз за **Run Shell Command**; Python радње прослеђују аргументе као `sys.argv`.
- `Script.setShortcutOutput(value)` постаје `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` постаје `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` постаје `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, што враћа `{status, params}`.

Детаљи су у [Покретање скрипти из Пречица и линкова](guides/shortcuts.md).

## Уређај

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` такође садржи `isDarkMode`, `isLowPowerMode`, `batteryState`, величину екрана и временску зону. Подешавања језика и региона налазе се у `cove.device.locale.get_all()`. Сопствено име уређаја није доступно.

## Још није у Cove-у

- Избор фасцикле помоћу `DocumentPicker.openFolder`: изаберите датотеке помоћу `data.fileImport.pick`, или отворите фасциклу у Cove-у.
- `ContactsContainer`, понављајући подсетници, уклањање фотографија из библиотеке.

## Шта Cove додаје

Ствари које Scriptable нема: аутоматске Safari корисничке скрипте (`*.user.js`) уз скрипте за лист дељења ([Safari и лист дељења](guides/safari-and-share.md)), модел на уређају и превођење ван мреже (`ai.*`), Активности уживо, Spotlight ставке, аларми и тајмери, Здравље, време, мапе и упутства, Bluetooth, NFC, покрет и компас, скенирање бар-кодова и докумената, репродукција и снимање звука, дугмад виџета која покрећу скрипте и пун Python, Node и Linux терминал око свега тога. [Референца](reference/index.md) наводи сваку методу.

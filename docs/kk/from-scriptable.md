# Scriptable-дан көшу

Scriptable-дың барлық дерлік API-ына дәл сондай қызмет атқаратын Cove SDK әдісі бар, сондықтан скрипттердің көбін шақыру атауларын өзгерту арқылы көшіруге болады; JavaScript-ті (Cove Node) қалдыруға немесе Python-ға ауысуға болады, сондай-ақ сізде толық терминал, npm және pip болады.

## Негізгі айырмашылықтар

- **Екі тіл.** Python шақырулары жауапты күтеді: `events = cove.pim.calendar.get_events()`. Node шақырулары Scriptable сияқты Promise қайтарады: `await pim.calendar.getEvents()`.
- **Нысандар емес, қарапайым функциялар.** `let a = new Alert(); a.title = ...; await a.presentAlert()` орнына барлық мәндері бар бір әдісті шақырасыз: `cove.ui.alert(title=..., actions=[...])`.
- **Болдырмау қате емес.** Жабылған диалог немесе таңдау терезесі `None` (Python) немесе `null` (Node) қайтарады. Scriptable ескертулері -1 қайтарады.
- **Виджеттер — бұл орналасулар.** Scriptable виджетті салу үшін скриптті іске қосады. Cove-та скрипт `extension.widget.set` арқылы орналасуды бір рет жібереді, ал виджет келесі `set` шақыруына дейін соны көрсетеді. Жаңарту скрипті немесе түйме скрипті жаңасын жібереді. `DrawContext` жоқ; суреттерді Pillow немесе Matplotlib көмегімен жасап, орналасуға сурет файлдары ретінде қосыңыз.
- **Файлдар — кәдімгі файлдар.** `FileManager` жоқ: `open()`, `pathlib`, `fs` қолданыңыз. Cove қалтасы Файлдар қолданбасында Менің iPhone-ымда › Cove жолында орналасқан; iCloud Drive › Cove да жұмыс істейді.
- **Қателердің кодтары бар.** Сәтсіз шақыру `permission-denied` немесе `needs-foreground` сияқты `code` мәні бар `cove.CoveError` (Node: `CoveError`) қатесін тудырады. [Тұжырымдамалар](concepts.md) бөлімін қараңыз.

## Барлық API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (түймелер, әрекеттер парағы) | [ui.alert](reference/ui.md#ui.alert) |
| Мәтін өрістері бар `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (`date`, `time`, `dateAndTime`, `countdown` режимдері) |
| `UITable` | Жолдарды таңдау үшін [ui.pickFromList](reference/ui.md#ui.pickFromList); күрделірек нәрселер үшін [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (көрсетілетін) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (көрінбей жүктелетін, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; қысқаша `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); файлдар: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), қысқаша `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` және `updateEvent` ішіндегі `recurrence` мәні: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups) және `getContacts` ішіндегі `group` |
| `ContactsContainer` | қолжетімді емес: контактілер барлық аккаунттардан келеді |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol` түйіндері; түстер мен қаріптер орналасудағы мәндер |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` сілтемелері және `cove.context` ([Пәрмендер мен сілтемелерден скрипттерді іске қосу](guides/shortcuts.md) бөлімін қараңыз) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) және `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` немесе `widget`; өзіңіз іске қосқанда `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | скрипт жай ғана аяқталады; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove ішіндегі кәдімгі файлдар, сонымен қатар [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Cove-та қажет емес, себебі Python мен Node-та бар: `Request` (Requests, `fetch`), `FileManager` (файлдар), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` және `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` және `Size`: Python-да Pillow немесе Matplotlib арқылы салыңыз.

## Ескертулер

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

Мәтін өрісі: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` мәтінді немесе Болдырмау басылғанда `None` қайтарады.

## Күнтізбе және еске салғыштар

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

Күндер көрсетілмеген `getEvents` бүгінгі күннің басынан бастап келесі жеті күнді қайтарады. Күндер екі жаққа да ISO 8601 мәтіні ретінде беріледі. Қайталанатын еске салғыштарды әзірге жасау мүмкін емес; қайталанатын оқиғаларды жасауға болады (`recurrence`).

## Хабарландырулар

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

`actions` төрт түймеге дейін қосады; `run` хабарландыруды басқанда іске қосылатын скриптті атайды, ал ол скрипт `cove.context` ішінен `{"source": "notification", "notification": {"id", "action"}}` мәнін табады. Оның орнына `url` сілтемені ашады.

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

Содан кейін басты экранға "Cove Script" виджетін қосып, оны өңдеңіз және `water` таңдаңыз. Scriptable виджет параметрін беретін жерде әр виджетке бөлек виджет идентификаторын таңдаңыз. Cove-тағы виджеттерде қолданбаны ашпай-ақ скриптті іске қосатын түймелер де болуы мүмкін: [Түймесі бар су виджеті](guides/water-widget.md) бөлімін қараңыз.

## Пәрмендер және сілтемелер

- Scriptable-дағы "Run Script" әрекеті Cove-та **Run Python Script**, **Run Python Code** немесе **Run Shell Command** (`node`, bash және басқалар үшін) болады.
- `args.shortcutParameter` — `cove.shortcuts.get_input()`, яғни **Run Shell Command** кірісі болады; Python әрекеттері аргументтерді `sys.argv` ретінде береді.
- `Script.setShortcutOutput(value)` — `cove.shortcuts.set_output(value=value)` болады.
- `scriptable:///run/Name?x=1` — `cove://run?script=Scripts/name.py&arg=1` болады.
- `CallbackURL` — `{status, params}` қайтаратын `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` болады.

Толығырақ [Пәрмендер мен сілтемелерден скрипттерді іске қосу](guides/shortcuts.md) бөлімінде.

## Құрылғы

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` ішінде сонымен қатар `isDarkMode`, `isLowPowerMode`, `batteryState`, экран өлшемі және уақыт белдеуі бар. Тіл мен аймақ параметрлері `cove.device.locale.get_all()` ішінде. Құрылғының өз атауы қолжетімді емес.

## Cove-та әзірге жоқ

- `DocumentPicker.openFolder` арқылы қалтаны таңдау: файлдарды `data.fileImport.pick` арқылы таңдаңыз немесе қалтаны Cove-та ашыңыз.
- `ContactsContainer`, қайталанатын еске салғыштар, фотосуреттерді медиатекадан жою.

## Cove не қосады

Scriptable-да жоқ мүмкіндіктер: бөлісу парағы скрипттерімен қатар автоматты Safari пайдаланушы скрипттері (`*.user.js`) ([Safari және бөлісу парағы](guides/safari-and-share.md)), құрылғыдағы модель және офлайн аударма (`ai.*`), Жанды әрекеттер, Spotlight элементтері, оятқыштар мен таймерлер, Денсаулық, ауа райы, карталар мен бағыттар, Bluetooth, NFC, қозғалыс пен компас, штрих-код пен құжаттарды сканерлеу, аудио ойнату мен жазу, скрипттерді іске қосатын виджет түймелері және осының бәрін қамтитын толық Python, Node және Linux терминалы. [Анықтамалықта](reference/index.md) барлық әдістер тізімделген.

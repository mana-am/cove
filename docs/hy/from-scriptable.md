# Անցում Scriptable-ից

Scriptable-ի գրեթե յուրաքանչյուր API ունի նույն գործառույթը կատարող Cove SDK մեթոդ, ուստի սկրիպտների մեծ մասը տեղափոխվում է պարզապես կանչերը վերանվանելով. կարող եք շարունակել օգտագործել JavaScript (Cove Node) կամ անցնել Python-ի, ինչպես նաև ստանալ լիարժեք տերմինալ, npm և pip:

## Հիմնական տարբերությունները

- **Երկու լեզու:** Python-ի կանչերը սպասում են պատասխանին՝ `events = cove.pim.calendar.get_events()`: Node-ի կանչերը վերադարձնում են Promise-ներ, ինչպես Scriptable-ում՝ `await pim.calendar.getEvents()`:
- **Պարզ ֆունկցիաներ, ոչ թե օբյեկտներ:** `let a = new Alert(); a.title = ...; await a.presentAlert()` գրելու փոխարեն կանչում եք մեկ մեթոդ՝ բոլոր արժեքներով՝ `cove.ui.alert(title=..., actions=[...])`:
- **Չեղարկումը սխալ չէ:** Փակված երկխոսության պատուհանը կամ ընտրիչը վերադարձնում է `None` (Python) կամ `null` (Node): Scriptable-ի նախազգուշացումները վերադարձնում են -1:
- **Վիջեթները դասավորություններ են:** Scriptable-ը վիջեթը նկարելու համար գործարկում է ձեր սկրիպտը: Cove-ում սկրիպտը մեկ անգամ ուղարկում է դասավորությունը `extension.widget.set`-ի միջոցով, և վիջեթը ցուցադրում է այն մինչև հաջորդ `set`-ը: Թարմացման կամ կոճակի սկրիպտը ուղարկում է նորը: `DrawContext` չկա. ստեղծեք պատկերներ Pillow-ի կամ Matplotlib-ի միջոցով և տեղադրեք դասավորության մեջ որպես պատկերի ֆայլեր:
- **Ֆայլերը սովորական ֆայլեր են:** `FileManager` չկա. օգտագործեք `open()`, `pathlib`, `fs`: Cove-ի պանակը գտնվում է «Ֆայլեր» հավելվածի Իմ iPhone-ում › Cove հասցեում. iCloud Drive › Cove-ը նույնպես աշխատում է:
- **Սխալներն ունեն կոդեր:** Ձախողված կանչը առաջացնում է `cove.CoveError` (Node-ում՝ `CoveError`)՝ `code` դաշտով, օրինակ՝ `permission-denied` կամ `needs-foreground`: Տե՛ս [Հասկացություններ](concepts.md):

## Բոլոր API-ները

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (կոճակներ, գործողությունների թերթիկ) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` տեքստային դաշտերով, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (ռեժիմներ՝ `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList)՝ տողեր ընտրելու համար, [ui.showWebPage](reference/ui.md#ui.showWebPage)՝ ավելի հարուստ ինտերֆեյսի համար |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (ցուցադրված) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (բեռնված տեսադաշտից դուրս, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read)՝ `read`, `write`, `readImage`, `writeImage`, կրճատ՝ `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get)՝ `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen), ֆայլեր՝ [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), կրճատ՝ `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent`-ի և `updateEvent`-ի `recurrence` արժեքը՝ `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), և `group`՝ `getContacts`-ում |
| `ContactsContainer` | հասանելի չէ. կոնտակտները գալիս են բոլոր հաշիվներից |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set)՝ հանգույցներ `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`. գույներն ու տառատեսակները արժեքներ են դասավորության մեջ |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` հղումներ և `cove.context` (տե՛ս [Սկրիպտների գործարկում Shortcuts-ից և հղումներից](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) և `cove.context` (Node-ում՝ `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`՝ `link`, `x-callback-url`, `notification` կամ `widget`, `{}` երբ դուք եք գործարկել ինքնուրույն |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | սկրիպտը պարզապես ավարտվում է. `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | սովորական ֆայլեր iCloud Drive › Cove-ում, գումարած [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Cove-ում անհրաժեշտ չեն, քանի որ Python-ը և Node-ն արդեն ունեն դրանք՝ `Request` (Requests, `fetch`), `FileManager` (ֆայլեր), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` և `module` (`import`, pip, npm): `DrawContext`, `Image`, `Path`, `Rect`, `Point` և `Size`՝ նկարեք Pillow-ով կամ Matplotlib-ով Python-ում:

## Նախազգուշացումներ

Scriptable.

```js
const alert = new Alert();
alert.title = 'Delete the file?';
alert.addDestructiveAction('Delete');
alert.addCancelAction('Cancel');
const index = await alert.presentAlert();
if (index === 0) console.log('deleted');
```

Cove, Python.

```python
import cove

index = cove.ui.alert(title="Delete the file?", actions=[{"title": "Delete", "style": "destructive"}, {"title": "Cancel", "style": "cancel"}])
if index == 0:
    print("deleted")
```

Cove, Node.

```js
import { ui } from 'cove';

const index = await ui.alert({ title: 'Delete the file?', actions: [{ title: 'Delete', style: 'destructive' }, { title: 'Cancel', style: 'cancel' }] });
if (index === 0) console.log('deleted');
```

Տեքստային դաշտ՝ `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` վերադարձնում է տեքստը, կամ `None`՝ չեղարկելու դեպքում:

## Օրացույց և հիշեցումներ

Scriptable.

```js
const events = await CalendarEvent.today([]);
for (const e of events) console.log(e.title);
const r = new Reminder();
r.title = 'Buy milk';
r.dueDate = new Date(2026, 11, 16, 18, 0);
r.save();
```

Cove, Python.

```python
import cove

for e in cove.pim.calendar.get_events():
    print(e["startDate"], e["title"])
cove.pim.reminders.create_reminder(title="Buy milk", due_date="2026-12-16T18:00")
```

Cove, Node.

```js
import { pim } from 'cove';

for (const e of await pim.calendar.getEvents()) console.log(e.startDate, e.title);
await pim.reminders.createReminder({ title: 'Buy milk', dueDate: '2026-12-16T18:00' });
```

`getEvents`-ը առանց ամսաթվերի վերադարձնում է հաջորդ յոթ օրերը՝ սկսած այսօրվա սկզբից: Ամսաթվերը ISO 8601 տեքստ են երկու ուղղությամբ էլ: Կրկնվող հիշեցումներ դեռ հնարավոր չէ ստեղծել, կրկնվող իրադարձություններ՝ այո (`recurrence`):

## Ծանուցումներ

Scriptable.

```js
const n = new Notification();
n.title = 'Stand up';
n.body = 'Time for a walk';
n.setDailyTrigger(15, 0, true);
await n.schedule();
```

Cove, Python.

```python
import cove

cove.notify(title="Stand up", body="Time for a walk", date="2026-12-16T15:00", repeat="daily")
```

Cove, Node.

```js
import { extension } from 'cove';

await extension.notification.send({ title: 'Stand up', body: 'Time for a walk', date: '2026-12-16T15:00', repeat: 'daily' });
```

`actions`-ը ավելացնում է մինչև չորս կոճակ. `run`-ը նշում է սկրիպտի անունը, որը պետք է գործարկվի ծանուցմանը սեղմելիս, և այդ սկրիպտը `cove.context`-ում գտնում է `{"source": "notification", "notification": {"id", "action"}}`: `url`-ը փոխարենը բացում է հղում:

## Վիջեթներ

Scriptable.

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

Cove, Python.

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

Cove, Node.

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

Այնուհետև ավելացրեք «Cove Script» վիջեթը հիմնական էկրանին, խմբագրեք այն և ընտրեք `water`: Այնտեղ, որտեղ Scriptable-ը փոխանցում է վիջեթի պարամետր, յուրաքանչյուր վիջեթի համար ընտրեք տարբեր widget id: Cove-ում վիջեթները կարող են նաև ունենալ կոճակներ, որոնք գործարկում են սկրիպտ առանց հավելվածը բացելու. տե՛ս [Ջրի վիջեթ կոճակով](guides/water-widget.md):

## Կարճ հրամաններ և հղումներ

- Scriptable-ի «Run Script» գործողությունը դառնում է Cove-ի **Run Python Script**, **Run Python Code** կամ **Run Shell Command** (`node`-ի, bash-ի և այլոց համար):
- `args.shortcutParameter`-ը դառնում է `cove.shortcuts.get_input()`, **Run Shell Command**-ի Input-ը. Python գործողությունները փոխանցում են Arguments-ը որպես `sys.argv`:
- `Script.setShortcutOutput(value)`-ը դառնում է `cove.shortcuts.set_output(value=value)`:
- `scriptable:///run/Name?x=1`-ը դառնում է `cove://run?script=Scripts/name.py&arg=1`:
- `CallbackURL`-ը դառնում է `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, որը վերադարձնում է `{status, params}`:

Մանրամասները՝ [Սկրիպտների գործարկում Shortcuts-ից և հղումներից](guides/shortcuts.md):

## Սարք

Scriptable.

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove.

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info`-ն ունի նաև `isDarkMode`, `isLowPowerMode`, `batteryState`, էկրանի չափը և ժամային գոտին: Լեզվի և տարածաշրջանի կարգավորումները գտնվում են `cove.device.locale.get_all()`-ում: Սարքի սեփական անունը հասանելի չէ:

## Դեռ չկա Cove-ում

- Պանակի ընտրություն `DocumentPicker.openFolder`-ով. ընտրեք ֆայլեր `data.fileImport.pick`-ով կամ բացեք պանակը Cove-ում:
- `ContactsContainer`, կրկնվող հիշեցումներ, լուսանկարների հեռացում գրադարանից:

## Ինչ է ավելացնում Cove-ը

Բաներ, որոնք Scriptable-ը չունի. ավտոմատ Safari օգտատիրոջ սկրիպտներ (`*.user.js`)՝ կիսվելու թերթիկի սկրիպտների հետ մեկտեղ ([Safari և Կիսվելու թերթիկ](guides/safari-and-share.md)), սարքի վրա աշխատող մոդել և անցանց թարգմանություն (`ai.*`), Live Activities, Spotlight տարրեր, զարթուցիչներ և ժամաչափեր, Health, եղանակ, քարտեզներ և երթուղիներ, Bluetooth, NFC, շարժում և կողմնացույց, շտրիխ կոդերի և փաստաթղթերի սկանավորում, ձայնի նվագարկում և ձայնագրում, սկրիպտներ գործարկող վիջեթի կոճակներ, և լիարժեք Python, Node և Linux տերմինալ այդ ամենի շուրջ: [Տեղեկատուն](reference/index.md) թվարկում է յուրաքանչյուր մեթոդ:

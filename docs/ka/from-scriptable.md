# Scriptable-დან გადმოსვლა

თითქმის ყველა Scriptable API-ს აქვს Cove SDK-ის მეთოდი იმავე ფუნქციით, ამიტომ სკრიპტების უმეტესობა გამოძახებების გადარქმევით გადადის; შეგიძლიათ დარჩეთ JavaScript-ზე (Cove Node) ან გადახვიდეთ Python-ზე, ამასთან გექნებათ სრული ტერმინალი, npm და pip.

## მთავარი განსხვავებები

- **ორი ენა.** Python-ის გამოძახებები პასუხს ელოდება: `events = cove.pim.calendar.get_events()`. Node-ის გამოძახებები აბრუნებს Promise-ებს, როგორც Scriptable-ში: `await pim.calendar.getEvents()`.
- **ჩვეულებრივი ფუნქციები, არა ობიექტები.** `let a = new Alert(); a.title = ...; await a.presentAlert()`-ის ნაცვლად იძახებთ ერთ მეთოდს ყველა მნიშვნელობით: `cove.ui.alert(title=..., actions=[...])`.
- **გაუქმება შეცდომა არ არის.** დახურული დიალოგი ან ამომრჩევი აბრუნებს `None`-ს (Python) ან `null`-ს (Node). Scriptable-ის გაფრთხილებები აბრუნებს -1-ს.
- **ვიჯეტები განლაგებებია.** Scriptable უშვებს თქვენს სკრიპტს ვიჯეტის დასახატად. Cove-ში სკრიპტი ერთხელ აგზავნის განლაგებას `extension.widget.set`-ით და ვიჯეტი მას აჩვენებს შემდეგ `set`-მდე. განახლების სკრიპტი ან ღილაკის სკრიპტი აგზავნის ახალს. აქ არ არის `DrawContext`; შექმენით სურათები Pillow-ით ან Matplotlib-ით და ჩასვით განლაგებაში სურათის ფაილებად.
- **ფაილები ჩვეულებრივი ფაილებია.** `FileManager` არ არის: გამოიყენეთ `open()`, `pathlib`, `fs`. Cove-ის საქაღალდეა On My iPhone › Cove აპში Files; მუშაობს iCloud Drive › Cove-იც.
- **შეცდომებს აქვს კოდები.** წარუმატებელი გამოძახება აგდებს `cove.CoveError`-ს (Node: `CoveError`) `code`-ით, მაგალითად `permission-denied` ან `needs-foreground`. იხილეთ [კონცეფციები](concepts.md).

## ყველა API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (ღილაკები, მოქმედებების ფურცელი) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` ტექსტური ველებით, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (რეჟიმები `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) მწკრივების ასარჩევად; [ui.showWebPage](reference/ui.md#ui.showWebPage) უფრო მდიდარი ინტერფეისისთვის |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (ნაჩვენები) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (ფარულად ჩატვირთული, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; შემოკლებით `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); ფაილები: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), შემოკლებით `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent`-ისა და `updateEvent`-ის `recurrence` მნიშვნელობა: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups) და `group` პარამეტრი `getContacts`-ში |
| `ContactsContainer` | მიუწვდომელია: კონტაქტები ყველა ანგარიშიდან მოდის |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): კვანძები `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; ფერები და შრიფტები განლაგების მნიშვნელობებია |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` ბმულები და `cove.context` (იხილეთ [სკრიპტების გაშვება Shortcuts-იდან და ბმულებიდან](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) და `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` ან `widget`; `{}` როცა თავად გაუშვით |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | სკრიპტი უბრალოდ სრულდება; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | ჩვეულებრივი ფაილები iCloud Drive › Cove-ში, პლუს [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Cove-ში საჭირო არ არის, რადგან Python-სა და Node-ს ისინი უკვე აქვს: `Request` (Requests, `fetch`), `FileManager` (ფაილები), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` და `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` და `Size`: დახატეთ Pillow-ით ან Matplotlib-ით Python-ში.

## გაფრთხილებები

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

ტექსტური ველი: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` აბრუნებს ტექსტს, ან `None`-ს გაუქმებისას.

## კალენდარი და შეხსენებები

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

`getEvents` თარიღების გარეშე აბრუნებს მომდევნო შვიდ დღეს დღევანდელი დღის დასაწყისიდან. თარიღები ISO 8601 ტექსტია ორივე მიმართულებით. განმეორებადი შეხსენებების შექმნა ჯერ შეუძლებელია; განმეორებადი მოვლენების შექმნა შესაძლებელია (`recurrence`).

## შეტყობინებები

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

`actions` ამატებს ოთხამდე ღილაკს; `run` ასახელებს სკრიპტს, რომელიც შეტყობინებაზე შეხებისას გაეშვება, და ეს სკრიპტი `cove.context`-ში პოულობს `{"source": "notification", "notification": {"id", "action"}}`-ს. `url` ამის ნაცვლად ბმულს ხსნის.

## ვიჯეტები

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

შემდეგ დაამატეთ "Cove Script" ვიჯეტი მთავარ ეკრანზე, შეცვალეთ იგი და აირჩიეთ `water`. სადაც Scriptable ვიჯეტის პარამეტრს გადასცემს, აირჩიეთ განსხვავებული widget id თითოეული ვიჯეტისთვის. Cove-ის ვიჯეტებს ასევე შეიძლება ჰქონდეს ღილაკები, რომლებიც სკრიპტს აპის გახსნის გარეშე უშვებს: იხილეთ [წყლის ვიჯეტი ღილაკით](guides/water-widget.md).

## Shortcuts და ბმულები

- Scriptable-ის "Run Script" მოქმედება ხდება Cove-ის **Run Python Script**, **Run Python Code** ან **Run Shell Command** (`node`-სთვის, bash-ისთვის და სხვებისთვის).
- `args.shortcutParameter` ხდება `cove.shortcuts.get_input()`, **Run Shell Command**-ის Input; Python-ის მოქმედებები არგუმენტებს გადასცემს როგორც `sys.argv`.
- `Script.setShortcutOutput(value)` ხდება `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` ხდება `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` ხდება `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, რომელიც აბრუნებს `{status, params}`-ს.

დეტალები იხილეთ აქ: [სკრიპტების გაშვება Shortcuts-იდან და ბმულებიდან](guides/shortcuts.md).

## მოწყობილობა

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info`-ს ასევე აქვს `isDarkMode`, `isLowPowerMode`, `batteryState`, ეკრანის ზომა და დროის სარტყელი. ენისა და რეგიონის პარამეტრები არის `cove.device.locale.get_all()`-ში. მოწყობილობის საკუთარი სახელი მიუწვდომელია.

## ჯერ არ არის Cove-ში

- საქაღალდის არჩევა `DocumentPicker.openFolder`-ით: აირჩიეთ ფაილები `data.fileImport.pick`-ით ან გახსენით საქაღალდე Cove-ში.
- `ContactsContainer`, განმეორებადი შეხსენებები, ფოტოების წაშლა ბიბლიოთეკიდან.

## რას ამატებს Cove

რა არ აქვს Scriptable-ს: Safari-ის ავტომატური მომხმარებლის სკრიპტები (`*.user.js`) გაზიარების ფურცლის სკრიპტებთან ერთად ([Safari და გაზიარების ფურცელი](guides/safari-and-share.md)), მოწყობილობაზე მომუშავე მოდელი და ოფლაინ თარგმანი (`ai.*`), Live Activities, Spotlight ელემენტები, მაღვიძარები და ტაიმერები, Health, ამინდი, რუკები და მიმართულებები, Bluetooth, NFC, მოძრაობა და კომპასი, შტრიხკოდებისა და დოკუმენტების სკანირება, აუდიოს დაკვრა და ჩაწერა, ვიჯეტის ღილაკები სკრიპტების გასაშვებად და სრული Python, Node და Linux ტერმინალი ამ ყველაფრის გარშემო. [ცნობარში](reference/index.md) ჩამოთვლილია ყველა მეთოდი.

# Scriptable वरून येत आहात

जवळजवळ प्रत्येक Scriptable API साठी Cove SDK मध्ये त्याच कामाची एक मेथड आहे, त्यामुळे बहुतेक स्क्रिप्ट्स फक्त कॉलची नावे बदलून वापरता येतात; तुम्ही JavaScript (Cove Node) ठेवू शकता किंवा Python वर स्विच करू शकता, आणि तुम्हाला पूर्ण टर्मिनल, npm आणि pip देखील मिळते.

## मुख्य फरक

- **दोन भाषा.** Python कॉल्स त्यांच्या उत्तराची वाट पाहतात: `events = cove.pim.calendar.get_events()`. Node कॉल्स Scriptable प्रमाणेच Promises परत करतात: `await pim.calendar.getEvents()`.
- **साधी फंक्शन्स, ऑब्जेक्ट्स नाहीत.** `let a = new Alert(); a.title = ...; await a.presentAlert()` ऐवजी, तुम्ही सर्व व्हॅल्यूजसह एकच मेथड कॉल करता: `cove.ui.alert(title=..., actions=[...])`.
- **कॅन्सल करणे ही एरर नाही.** बंद केलेला डायलॉग किंवा पिकर `None` (Python) किंवा `null` (Node) परत करतो. Scriptable चे अलर्ट्स -1 परत करतात.
- **विजेट्स हे लेआउट्स आहेत.** Scriptable विजेट काढण्यासाठी तुमची स्क्रिप्ट चालवते. Cove मध्ये स्क्रिप्ट `extension.widget.set` सह एकदा लेआउट पाठवते, आणि पुढच्या `set` पर्यंत विजेट तेच दाखवते. रिफ्रेश स्क्रिप्ट किंवा बटण स्क्रिप्ट नवीन लेआउट पाठवते. येथे `DrawContext` नाही; Pillow किंवा Matplotlib वापरून चित्रे बनवा आणि ती इमेज फाइल्स म्हणून लेआउटमध्ये टाका.
- **फाइल्स या सामान्य फाइल्स आहेत.** `FileManager` नाही: `open()`, `pathlib`, `fs` वापरा. फाइल्स ॲपमध्ये माझ्या iPhone वर › Cove हा Cove चा फोल्डर आहे; iCloud Drive › Cove देखील काम करते.
- **एरर्सना कोड्स असतात.** अयशस्वी कॉल `code` सह `cove.CoveError` (Node: `CoveError`) देतो, जसे की `permission-denied` किंवा `needs-foreground`. पहा [संकल्पना](concepts.md).

## प्रत्येक API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (बटणे, ॲक्शन शीट) | [ui.alert](reference/ui.md#ui.alert) |
| टेक्स्ट फील्ड्ससह `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (`date`, `time`, `dateAndTime`, `countdown` मोड्स) |
| `UITable` | ओळी निवडण्यासाठी [ui.pickFromList](reference/ui.md#ui.pickFromList); अधिक समृद्ध गोष्टींसाठी [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (दाखवलेले) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (न दिसता लोड केलेले, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; संक्षिप्त `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); फाइल्स: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), संक्षिप्त `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` आणि `updateEvent` मधील `recurrence` व्हॅल्यू: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), आणि `getContacts` मध्ये `group` |
| `ContactsContainer` | उपलब्ध नाही: सर्व खात्यांमधून संपर्क येतात |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): नोड्स `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; रंग आणि फॉन्ट्स लेआउटमधील व्हॅल्यूज आहेत |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` लिंक्स आणि `cove.context` (पहा [शॉर्टकट्स आणि लिंक्सवरून स्क्रिप्ट्स चालवा](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) आणि `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` किंवा `widget`; जेव्हा तुम्ही स्वतः चालवले असेल तेव्हा `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | स्क्रिप्ट फक्त संपते; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove मधील सामान्य फाइल्स, अधिक [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Cove मध्ये गरज नाही, कारण Python आणि Node मध्ये त्या आधीच आहेत: `Request` (Requests, `fetch`), `FileManager` (फाइल्स), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` आणि `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` आणि `Size`: Python मध्ये Pillow किंवा Matplotlib ने काढा.

## अलर्ट्स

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

टेक्स्ट फील्ड: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` टेक्स्ट परत करते, किंवा कॅन्सल केल्यावर `None`.

## कॅलेंडर आणि रिमाइंडर्स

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

तारखांशिवाय `getEvents` आजच्या सुरुवातीपासून पुढचे सात दिवस परत करते. तारखा दोन्ही बाजूंनी ISO 8601 टेक्स्ट आहेत. रिपीट होणारे रिमाइंडर्स अद्याप बनवता येत नाहीत; रिपीट होणारे इव्हेंट्स बनवता येतात (`recurrence`).

## नोटिफिकेशन्स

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

`actions` चारपर्यंत बटणे जोडते; नोटिफिकेशनवर टॅप केल्यावर चालवण्याच्या स्क्रिप्टचे नाव `run` देते, आणि त्या स्क्रिप्टला `cove.context` मध्ये `{"source": "notification", "notification": {"id", "action"}}` सापडते. त्याऐवजी `url` लिंक उघडते.

## विजेट्स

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

नंतर होम स्क्रीनवर "Cove Script" विजेट जोडा, ते एडिट करा आणि `water` निवडा. जिथे Scriptable विजेट पॅरामीटर पास करते, तिथे प्रत्येक विजेटसाठी वेगळा विजेट आयडी निवडा. Cove मधील विजेट्समध्ये अशी बटणे देखील असू शकतात जी ॲप न उघडता स्क्रिप्ट चालवतात: पहा [बटणासह पाण्याचे विजेट](guides/water-widget.md).

## शॉर्टकट्स आणि लिंक्स

- Scriptable ची "Run Script" ॲक्शन Cove ची **Run Python Script**, **Run Python Code** किंवा **Run Shell Command** (`node`, bash आणि इतरांसाठी) बनते.
- `args.shortcutParameter` हे `cove.shortcuts.get_input()` बनते, जे **Run Shell Command** चे Input आहे; Python ॲक्शन्स Arguments हे `sys.argv` म्हणून पास करतात.
- `Script.setShortcutOutput(value)` हे `cove.shortcuts.set_output(value=value)` बनते.
- `scriptable:///run/Name?x=1` हे `cove://run?script=Scripts/name.py&arg=1` बनते.
- `CallbackURL` हे `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` बनते, जे `{status, params}` परत करते.

तपशील [शॉर्टकट्स आणि लिंक्सवरून स्क्रिप्ट्स चालवा](guides/shortcuts.md) मध्ये.

## डिव्हाइस

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` मध्ये `isDarkMode`, `isLowPowerMode`, `batteryState`, स्क्रीनचा आकार आणि टाइम झोन देखील असतात. भाषा आणि प्रदेश सेटिंग्ज `cove.device.locale.get_all()` मध्ये आहेत. डिव्हाइसचे स्वतःचे नाव उपलब्ध नाही.

## अद्याप Cove मध्ये नाही

- `DocumentPicker.openFolder` ने फोल्डर निवडणे: `data.fileImport.pick` ने फाइल्स निवडा, किंवा Cove मध्ये फोल्डर उघडा.
- `ContactsContainer`, रिपीट होणारे रिमाइंडर्स, लायब्ररीमधून फोटो काढून टाकणे.

## Cove मध्ये काय नवीन आहे

Scriptable मध्ये नसलेल्या गोष्टी: शेअर-शीट स्क्रिप्ट्ससोबत स्वयंचलित Safari युजर स्क्रिप्ट्स (`*.user.js`) ([Safari आणि शेअर शीट](guides/safari-and-share.md)), ऑन-डिव्हाइस मॉडेल आणि ऑफलाइन भाषांतर (`ai.*`), लाइव्ह ॲक्टिव्हिटीज, Spotlight आयटम्स, अलार्म आणि टायमर्स, हेल्थ, हवामान, नकाशे आणि दिशा, ब्लूटूथ, NFC, मोशन आणि कंपास, बारकोड आणि डॉक्युमेंट स्कॅनिंग, ऑडिओ प्लेबॅक आणि रेकॉर्डिंग, स्क्रिप्ट्स चालवणारी विजेट बटणे, आणि या सर्वांभोवती पूर्ण Python, Node आणि Linux टर्मिनल. [संदर्भ](reference/index.md) मध्ये प्रत्येक मेथडची यादी आहे.

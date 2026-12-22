# Scriptable से माइग्रेशन

लगभग हर Scriptable API के लिए Cove SDK में समान काम करने वाला मेथड मौजूद है, इसलिए ज़्यादातर स्क्रिप्ट्स केवल कॉल के नाम बदलकर आसानी से मूव हो जाती हैं; आप JavaScript (Cove Node) जारी रख सकते हैं या Python पर स्विच कर सकते हैं, और साथ ही आपको पूरा टर्मिनल, npm और pip भी मिलता है।

## मुख्य अंतर

- **दो भाषाएँ।** Python कॉल अपने उत्तर का इंतज़ार करते हैं: `events = cove.pim.calendar.get_events()`। Node कॉल Scriptable की तरह Promises लौटाते हैं: `await pim.calendar.getEvents()`।
- **ऑब्जेक्ट नहीं, सीधे फ़ंक्शन।** `let a = new Alert(); a.title = ...; await a.presentAlert()` के बजाय, आप एक ही मेथड को उसके सभी मानों के साथ कॉल करते हैं: `cove.ui.alert(title=..., actions=[...])`।
- **रद्द करना कोई एरर नहीं है।** बंद किया गया डायलॉग या पिकर `None` (Python) या `null` (Node) लौटाता है। Scriptable के अलर्ट -1 लौटाते हैं।
- **विजेट लेआउट होते हैं।** Scriptable विजेट बनाने के लिए आपकी स्क्रिप्ट चलाता है। Cove में स्क्रिप्ट `extension.widget.set` के साथ एक बार लेआउट भेजती है, और अगली `set` कॉल तक विजेट वही दिखाता है। रिफ़्रेश स्क्रिप्ट या बटन स्क्रिप्ट नया लेआउट भेजती है। इसमें `DrawContext` नहीं है; Pillow या Matplotlib से चित्र बनाएँ और उन्हें इमेज फ़ाइलों के रूप में लेआउट में डालें।
- **फ़ाइलें सामान्य फ़ाइलें हैं।** कोई `FileManager` नहीं: `open()`, `pathlib`, `fs` का उपयोग करें। फ़ाइलें ऐप में Cove का फ़ोल्डर On My iPhone › Cove है; iCloud Drive › Cove भी काम करता है।
- **एरर के कोड होते हैं।** विफल कॉल `code` के साथ `cove.CoveError` (Node: `CoveError`) देता है, जैसे `permission-denied` या `needs-foreground`। देखें [मुख्य अवधारणाएँ](concepts.md)।

## हर API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (बटन, ऐक्शन शीट) | [ui.alert](reference/ui.md#ui.alert) |
| टेक्स्ट फ़ील्ड के साथ `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (मोड `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | पंक्तियाँ चुनने के लिए [ui.pickFromList](reference/ui.md#ui.pickFromList); अधिक समृद्ध UI के लिए [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (दिखाया गया) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (पृष्ठभूमि में लोड, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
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
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); फ़ाइलें: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), संक्षिप्त `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` और `updateEvent` का `recurrence` मान: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), और `getContacts` में `group` |
| `ContactsContainer` | उपलब्ध नहीं है: संपर्क सभी खातों से आते हैं |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): नोड्स `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; रंग और फ़ॉन्ट लेआउट में मान होते हैं |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` लिंक और `cove.context` (देखें [शॉर्टकट और लिंक से स्क्रिप्ट चलाएँ](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) और `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` या `widget`; स्वयं चलाने पर `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | स्क्रिप्ट बस समाप्त हो जाती है; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove में सामान्य फ़ाइलें, साथ ही [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Cove में इनकी आवश्यकता नहीं है, क्योंकि Python और Node में ये पहले से मौजूद हैं: `Request` (Requests, `fetch`), `FileManager` (फ़ाइलें), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` और `module` (`import`, pip, npm)। `DrawContext`, `Image`, `Path`, `Rect`, `Point` और `Size`: Python में Pillow या Matplotlib से चित्र बनाएँ।

## अलर्ट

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

टेक्स्ट फ़ील्ड: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` टेक्स्ट लौटाता है, या रद्द करने पर `None`।

## कैलेंडर और रिमाइंडर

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

बिना तारीख के `getEvents` आज की शुरुआत से अगले सात दिनों के इवेंट लौटाता है। तारीखें दोनों तरफ़ ISO 8601 टेक्स्ट के रूप में होती हैं। दोहराए जाने वाले रिमाइंडर अभी नहीं बनाए जा सकते; दोहराए जाने वाले इवेंट बनाए जा सकते हैं (`recurrence`)।

## सूचनाएँ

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

`actions` चार बटन तक जोड़ता है; `run` उस स्क्रिप्ट का नाम बताता है जिसे सूचना पर टैप करने पर चलाना है, और उस स्क्रिप्ट को `cove.context` में `{"source": "notification", "notification": {"id", "action"}}` मिलता है। `url` इसके बजाय कोई लिंक खोलता है।

## विजेट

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

इसके बाद होम स्क्रीन पर "Cove Script" विजेट जोड़ें, उसे संपादित करें और `water` चुनें। जहाँ Scriptable विजेट पैरामीटर पास करता है, वहाँ हर विजेट के लिए अलग विजेट आईडी चुनें। Cove में विजेट के अंदर ऐसे बटन भी हो सकते हैं जो ऐप खोले बिना स्क्रिप्ट चलाते हैं: देखें [बटन वाला वॉटर विजेट](guides/water-widget.md)।

## शॉर्टकट और लिंक

- Scriptable की "Run Script" क्रिया Cove में **Run Python Script**, **Run Python Code** या **Run Shell Command** (`node`, bash आदि के लिए) बन जाती है।
- `args.shortcutParameter` बन जाता है `cove.shortcuts.get_input()`, जो **Run Shell Command** का इनपुट है; Python क्रियाएँ आर्ग्युमेंट्स को `sys.argv` के रूप में पास करती हैं।
- `Script.setShortcutOutput(value)` बन जाता है `cove.shortcuts.set_output(value=value)`।
- `scriptable:///run/Name?x=1` बन जाता है `cove://run?script=Scripts/name.py&arg=1`।
- `CallbackURL` बन जाता है `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, जो `{status, params}` लौटाता है।

विवरण के लिए देखें [शॉर्टकट और लिंक से स्क्रिप्ट चलाएँ](guides/shortcuts.md)।

## डिवाइस

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` में `isDarkMode`, `isLowPowerMode`, `batteryState`, स्क्रीन का आकार और टाइम ज़ोन भी शामिल हैं। भाषा और क्षेत्र की सेटिंग्स `cove.device.locale.get_all()` में हैं। डिवाइस का अपना नाम उपलब्ध नहीं है।

## जो अभी Cove में नहीं है

- `DocumentPicker.openFolder` से फ़ोल्डर चुनना: `data.fileImport.pick` से फ़ाइलें चुनें, या Cove में फ़ोल्डर खोलें।
- `ContactsContainer`, दोहराए जाने वाले रिमाइंडर, लाइब्रेरी से फ़ोटो हटाना।

## Cove क्या अतिरिक्त देता है

वे चीज़ें जो Scriptable में नहीं हैं: शेयर-शीट स्क्रिप्ट्स के साथ स्वचालित Safari यूज़र स्क्रिप्ट्स (`*.user.js`) ([Safari और शेयर शीट](guides/safari-and-share.md)), ऑन-डिवाइस मॉडल और ऑफ़लाइन अनुवाद (`ai.*`), लाइव एक्टिविटीज़, Spotlight आइटम, अलार्म और टाइमर, सेहत, मौसम, मैप्स और दिशा-निर्देश, ब्लूटूथ, NFC, मोशन और कंपास, बारकोड और दस्तावेज़ स्कैनिंग, ऑडियो प्लेबैक और रिकॉर्डिंग, स्क्रिप्ट चलाने वाले विजेट बटन, और इन सबके साथ पूरा Python, Node और Linux टर्मिनल। [संदर्भ](reference/index.md) में हर मेथड की सूची दी गई है।

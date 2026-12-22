# Scriptable बाट आउँदै हुनुहुन्छ

लगभग हरेक Scriptable API को उही काम गर्ने Cove SDK मेथड छ, त्यसैले धेरैजसो स्क्रिप्टहरू कलहरूको नाम बदलेर सार्न सकिन्छ; तपाईं JavaScript (Cove Node) राख्न सक्नुहुन्छ वा Python मा स्विच गर्न सक्नुहुन्छ, र तपाईंले पूर्ण टर्मिनल, npm र pip पनि पाउनुहुन्छ।

## मुख्य भिन्नताहरू

- **दुई भाषाहरू।** Python कलहरूले आफ्नो उत्तरको प्रतीक्षा गर्छन्: `events = cove.pim.calendar.get_events()`। Node कलहरूले Scriptable मा जस्तै Promises फर्काउँछन्: `await pim.calendar.getEvents()`।
- **अब्जेक्ट होइन, साधारण फङ्सनहरू।** `let a = new Alert(); a.title = ...; await a.presentAlert()` को सट्टा, तपाईंले यसका सबै मानहरूसहित एउटा मेथड कल गर्नुहुन्छ: `cove.ui.alert(title=..., actions=[...])`।
- **रद्द गर्नु (Cancel) त्रुटि होइन।** बन्द गरिएको डायलग वा पिकरले `None` (Python) वा `null` (Node) फर्काउँछ। Scriptable का अलर्टहरूले -1 फर्काउँछन्।
- **विजेटहरू लेआउट हुन्।** Scriptable ले विजेट कोर्न तपाईंको स्क्रिप्ट चलाउँछ। Cove मा स्क्रिप्टले `extension.widget.set` मार्फत एक पटक लेआउट पठाउँछ, र अर्को `set` सम्म विजेटले त्यही देखाउँछ। रिफ्रेस स्क्रिप्ट वा बटन स्क्रिप्टले नयाँ पठाउँछ। यसमा `DrawContext` छैन; Pillow वा Matplotlib बाट चित्रहरू बनाउनुहोस् र तिनलाई इमेज फाइलको रूपमा लेआउटमा राख्नुहोस्।
- **फाइलहरू सामान्य फाइलहरू हुन्।** `FileManager` छैन: `open()`, `pathlib`, `fs` प्रयोग गर्नुहोस्। Cove को फोल्डर फाइलहरू एपमा On My iPhone › Cove मा छ; iCloud Drive › Cove ले पनि काम गर्छ।
- **त्रुटिहरूमा कोड हुन्छन्।** असफल भएको कलले `code` सहित `cove.CoveError` (Node: `CoveError`) उत्पन्न गर्छ, जस्तै `permission-denied` वा `needs-foreground`। [अवधारणाहरू](concepts.md) हेर्नुहोस्।

## हरेक API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (बटनहरू, एक्सन सिट) | [ui.alert](reference/ui.md#ui.alert) |
| टेक्स्ट फिल्डसहितको `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (मोडहरू `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | पङ्क्तिहरू छान्नको लागि [ui.pickFromList](reference/ui.md#ui.pickFromList); अझ समृद्ध कुराको लागि [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (देखाइएको) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (नदेखिने गरी लोड गरिएको, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; छोटोमा `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); फाइलहरू: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), छोटोमा `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` र `updateEvent` को `recurrence` मान: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), र `getContacts` मा `group` |
| `ContactsContainer` | उपलब्ध छैन: सम्पर्कहरू सबै खाताहरूबाट आउँछन् |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): नोडहरू `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; रङ र फन्टहरू लेआउटका मानहरू हुन् |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` लिङ्कहरू र `cove.context` ([Shortcuts र लिङ्कहरूबाट स्क्रिप्ट चलाउनुहोस्](guides/shortcuts.md) हेर्नुहोस्) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) र `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` वा `widget`; तपाईंले आफैँ चलाउँदा `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | स्क्रिप्ट साधारणतया समाप्त हुन्छ; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove मा सामान्य फाइलहरू, साथै [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Cove मा आवश्यक नपर्ने, किनकि Python र Node सँग ती छन्: `Request` (Requests, `fetch`), `FileManager` (फाइलहरू), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` र `module` (`import`, pip, npm)। `DrawContext`, `Image`, `Path`, `Rect`, `Point` र `Size`: Python मा Pillow वा Matplotlib बाट कोर्नुहोस्।

## अलर्टहरू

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

टेक्स्ट फिल्ड: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` ले टेक्स्ट फर्काउँछ, वा रद्द गर्दा `None` फर्काउँछ।

## पात्रो र रिमाइन्डरहरू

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

मिति बिनाको `getEvents` ले आजको सुरुवातदेखि अर्को सात दिनको घटनाहरू फर्काउँछ। मितिहरू दुवै तरिकामा ISO 8601 टेक्स्ट हुन्। दोहोरिने रिमाइन्डरहरू अझै बनाउन सकिँदैन; दोहोरिने घटनाहरू सकिन्छ (`recurrence`)।

## सूचनाहरू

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

`actions` ले चारवटा सम्म बटनहरू थप्छ; `run` ले सूचनामा ट्याप गर्दा चल्ने स्क्रिप्टको नाम दिन्छ, र त्यो स्क्रिप्टले `cove.context` मा `{"source": "notification", "notification": {"id", "action"}}` फेला पार्छ। `url` ले सट्टामा लिङ्क खोल्छ।

## विजेटहरू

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

त्यसपछि गृह स्क्रिनमा "Cove Script" विजेट थप्नुहोस्, यसलाई सम्पादन गर्नुहोस् र `water` छान्नुहोस्। जहाँ Scriptable ले विजेट प्यारामिटर पठाउँछ, त्यहाँ प्रत्येक विजेटको लागि फरक विजेट id छान्नुहोस्। Cove का विजेटहरूमा एप नखोलीकनै स्क्रिप्ट चलाउने बटनहरू पनि हुन सक्छन्: [बटनसहितको पानी विजेट](guides/water-widget.md) हेर्नुहोस्।

## Shortcuts र लिङ्कहरू

- Scriptable को "Run Script" एक्सन Cove को **Run Python Script**, **Run Python Code** वा **Run Shell Command** (`node`, bash र अरूको लागि) बन्छ।
- `args.shortcutParameter` चाहिँ `cove.shortcuts.get_input()`, अर्थात् **Run Shell Command** को Input बन्छ; Python एक्सनहरूले Arguments लाई `sys.argv` को रूपमा पठाउँछन्।
- `Script.setShortcutOutput(value)` चाहिँ `cove.shortcuts.set_output(value=value)` बन्छ।
- `scriptable:///run/Name?x=1` चाहिँ `cove://run?script=Scripts/name.py&arg=1` बन्छ।
- `CallbackURL` चाहिँ `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` बन्छ, जसले `{status, params}` फर्काउँछ।

विस्तृत विवरण [Shortcuts र लिङ्कहरूबाट स्क्रिप्ट चलाउनुहोस्](guides/shortcuts.md) मा छ।

## डिभाइस

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` मा `isDarkMode`, `isLowPowerMode`, `batteryState`, स्क्रिनको साइज र समय क्षेत्र पनि हुन्छन्। भाषा र क्षेत्र सेटिङहरू `cove.device.locale.get_all()` मा छन्। डिभाइसको आफ्नै नाम उपलब्ध छैन।

## Cove मा अझै नभएका कुराहरू

- `DocumentPicker.openFolder` बाट फोल्डर छान्ने: `data.fileImport.pick` बाट फाइलहरू छान्नुहोस्, वा Cove मा फोल्डर खोल्नुहोस्।
- `ContactsContainer`, दोहोरिने रिमाइन्डरहरू, लाइब्रेरीबाट फोटोहरू हटाउने।

## Cove ले थपेका कुराहरू

Scriptable मा नभएका कुराहरू: सेयर-सिट स्क्रिप्टहरूसँगै स्वचालित Safari प्रयोगकर्ता स्क्रिप्टहरू (`*.user.js`) ([Safari र सेयर सिट](guides/safari-and-share.md)), अन-डिभाइस मोडेल र अफलाइन अनुवाद (`ai.*`), Live Activities, Spotlight वस्तुहरू, अलार्म र टाइमरहरू, स्वास्थ्य, मौसम, नक्सा र दिशाहरू, ब्लुटुथ, NFC, मोसन र कम्पास, बारकोड र कागजात स्क्यानिङ, अडियो प्लेब्याक र रेकर्डिङ, स्क्रिप्ट चलाउने विजेट बटनहरू, र यी सबैको वरिपरि पूर्ण Python, Node र Linux टर्मिनल। [सन्दर्भ](reference/index.md) ले हरेक मेथडको सूची दिन्छ।

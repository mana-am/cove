# Scriptable থেকে আসা

প্রায় প্রতিটি Scriptable API-এরই একই কাজের জন্য একটি Cove SDK মেথড রয়েছে, তাই বেশিরভাগ স্ক্রিপ্ট শুধু কলগুলোর নাম পরিবর্তন করেই স্থানান্তর করা যায়; আপনি JavaScript (Cove Node) রাখতে পারেন অথবা Python-এ চলে আসতে পারেন, এবং সাথে একটি সম্পূর্ণ টার্মিনাল, npm ও pip-ও পাচ্ছেন।

## প্রধান পার্থক্যগুলো

- **দুটি ভাষা।** Python কলগুলো তাদের উত্তরের জন্য অপেক্ষা করে: `events = cove.pim.calendar.get_events()`। Node কলগুলো Scriptable-এর মতোই Promise রিটার্ন করে: `await pim.calendar.getEvents()`।
- **সাধারণ ফাংশন, অবজেক্ট নয়।** `let a = new Alert(); a.title = ...; await a.presentAlert()`-এর বদলে আপনি সব মানসহ একটি মেথড কল করবেন: `cove.ui.alert(title=..., actions=[...])`।
- **বাতিল করা কোনো এরর নয়।** বন্ধ করা ডায়ালগ বা পিকার `None` (Python) বা `null` (Node) রিটার্ন করে। Scriptable-এর অ্যালার্টগুলো -1 রিটার্ন করে।
- **উইজেটগুলো হলো লেআউট।** Scriptable একটি উইজেট আঁকতে আপনার স্ক্রিপ্ট চালায়। Cove-এ একটি স্ক্রিপ্ট `extension.widget.set` দিয়ে একবার একটি লেআউট পাঠায়, এবং পরবর্তী `set` না আসা পর্যন্ত উইজেট সেটিই দেখায়। একটি রিফ্রেশ স্ক্রিপ্ট বা বাটন স্ক্রিপ্ট নতুন একটি পাঠায়। এখানে কোনো `DrawContext` নেই; Pillow বা Matplotlib দিয়ে ছবি তৈরি করুন এবং সেগুলো ইমেজ ফাইল হিসেবে লেআউটে রাখুন।
- **ফাইলগুলো সাধারণ ফাইল।** কোনো `FileManager` নেই: `open()`, `pathlib`, `fs` ব্যবহার করুন। Cove-এর ফোল্ডারটি ফাইলস অ্যাপে On My iPhone › Cove-এ থাকে; iCloud Drive › Cove-ও কাজ করে।
- **এররগুলোর কোড থাকে।** কোনো কল ব্যর্থ হলে `cove.CoveError` (Node: `CoveError`) এরর দেয় এবং সাথে `code` থাকে, যেমন `permission-denied` বা `needs-foreground`। [ধারণাসমূহ](concepts.md) দেখুন।

## প্রতিটি API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (বাটন, অ্যাকশন শিট) | [ui.alert](reference/ui.md#ui.alert) |
| টেক্সট ফিল্ডসহ `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (`date`, `time`, `dateAndTime`, `countdown` মোড) |
| `UITable` | সারি বেছে নেওয়ার জন্য [ui.pickFromList](reference/ui.md#ui.pickFromList); আরও সমৃদ্ধ কিছুর জন্য [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (দেখানো) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (আড়ালে লোড করা, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; সংক্ষিপ্ত `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); ফাইল: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), সংক্ষিপ্ত `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` এবং `updateEvent`-এর `recurrence` মান: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), এবং `getContacts`-এ `group` |
| `ContactsContainer` | উপলব্ধ নয়: কন্টাক্টগুলো সব অ্যাকাউন্ট থেকে আসে |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): নোড `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; রঙ এবং ফন্ট লেআউটের মান হিসেবে থাকে |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` লিংক এবং `cove.context` (দেখুন [শর্টকাটস এবং লিংক থেকে স্ক্রিপ্ট চালান](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) এবং `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` অথবা `widget`; আপনি নিজে চালালে `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | স্ক্রিপ্টটি সহজভাবেই শেষ হয়; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove-এ সাধারণ ফাইল, সাথে [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Cove-এ এগুলোর প্রয়োজন নেই, কারণ Python এবং Node-এ এগুলো আছে: `Request` (Requests, `fetch`), `FileManager` (ফাইল), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` এবং `module` (`import`, pip, npm)। `DrawContext`, `Image`, `Path`, `Rect`, `Point` এবং `Size`: Python-এ Pillow বা Matplotlib দিয়ে আঁকুন।

## অ্যালার্ট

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

একটি টেক্সট ফিল্ড: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` টেক্সট রিটার্ন করে, অথবা বাতিল করলে `None`।

## ক্যালেন্ডার এবং রিমাইন্ডার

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

তারিখ ছাড়া `getEvents` আজকের শুরু থেকে পরবর্তী সাত দিন রিটার্ন করে। উভয় ক্ষেত্রেই তারিখগুলো ISO 8601 টেক্সট। পুনরাবৃত্তিমূলক রিমাইন্ডার এখনো তৈরি করা যায় না; পুনরাবৃত্তিমূলক ইভেন্ট তৈরি করা যায় (`recurrence`)।

## নোটিফিকেশন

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

`actions` সর্বোচ্চ চারটি বাটন যোগ করে; নোটিফিকেশনে ট্যাপ করলে কোন স্ক্রিপ্টটি চলবে `run` তার নাম দেয়, এবং সেই স্ক্রিপ্টটি `cove.context`-এ `{"source": "notification", "notification": {"id", "action"}}` পায়। এর বদলে `url` একটি লিংক খোলে।

## উইজেট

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

তারপর হোম স্ক্রিনে "Cove Script" উইজেটটি যোগ করুন, সেটি এডিট করুন এবং `water` বেছে নিন। যেখানে Scriptable একটি উইজেট প্যারামিটার পাস করে, সেখানে প্রতিটি উইজেটের জন্য আলাদা উইজেট id বেছে নিন। Cove-এর উইজেটগুলোতে এমন বাটনও থাকতে পারে যা অ্যাপ না খুলেই স্ক্রিপ্ট চালায়: দেখুন [বাটনসহ একটি পানির উইজেট](guides/water-widget.md)।

## শর্টকাটস এবং লিংক

- Scriptable-এর "Run Script" অ্যাকশনটি Cove-এর **Run Python Script**, **Run Python Code** অথবা **Run Shell Command** (`node`, bash এবং অন্যান্যদের জন্য) হয়ে যায়।
- `args.shortcutParameter` হয়ে যায় `cove.shortcuts.get_input()`, যা **Run Shell Command**-এর ইনপুট; Python অ্যাকশনগুলো আর্গুমেন্টকে `sys.argv` হিসেবে পাস করে।
- `Script.setShortcutOutput(value)` হয়ে যায় `cove.shortcuts.set_output(value=value)`।
- `scriptable:///run/Name?x=1` হয়ে যায় `cove://run?script=Scripts/name.py&arg=1`।
- `CallbackURL` হয়ে যায় `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, যা `{status, params}` রিটার্ন করে।

বিস্তারিত [শর্টকাটস এবং লিংক থেকে স্ক্রিপ্ট চালান](guides/shortcuts.md)-এ।

## ডিভাইস

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info`-তে `isDarkMode`, `isLowPowerMode`, `batteryState`, স্ক্রিনের আকার এবং টাইম জোনও থাকে। ভাষা এবং অঞ্চলের সেটিংস `cove.device.locale.get_all()`-এ থাকে। ডিভাইসের নিজস্ব নাম পাওয়া যায় না।

## Cove-এ এখনো যা নেই

- `DocumentPicker.openFolder` দিয়ে ফোল্ডার বেছে নেওয়া: `data.fileImport.pick` দিয়ে ফাইল বেছে নিন, অথবা Cove-এ ফোল্ডারটি খুলুন।
- `ContactsContainer`, পুনরাবৃত্তিমূলক রিমাইন্ডার, লাইব্রেরি থেকে ছবি মুছে ফেলা।

## Cove যা নতুন যোগ করে

Scriptable-এ যা নেই: শেয়ার-শিট স্ক্রিপ্টের পাশাপাশি স্বয়ংক্রিয় Safari ইউজার স্ক্রিপ্ট (`*.user.js`) ([Safari এবং শেয়ার শিট](guides/safari-and-share.md)), অন-ডিভাইস মডেল এবং অফলাইন অনুবাদ (`ai.*`), লাইভ অ্যাক্টিভিটিজ, স্পটলাইট আইটেম, অ্যালার্ম ও টাইমার, হেলথ, আবহাওয়া, ম্যাপ ও দিকনির্দেশনা, ব্লুটুথ, NFC, মোশন ও কম্পাস, বারকোড ও ডকুমেন্ট স্ক্যানিং, অডিও প্লেব্যাক ও রেকর্ডিং, স্ক্রিপ্ট চালানো উইজেট বাটন, এবং এই সবকিছুর সাথে একটি সম্পূর্ণ Python, Node ও Linux টার্মিনাল। [রেফারেন্স](reference/index.md)-এ প্রতিটি মেথডের তালিকা রয়েছে।

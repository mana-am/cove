# ከScriptable መምጣት

ከሞላ ጎደል እያንዳንዱ የScriptable API ተመሳሳይ ሥራ የሚሠራ የCove SDK ዘዴ አለው፤ ስለዚህ አብዛኞቹ ስክሪፕቶች ጥሪዎችን በመሰየም ብቻ ይሸጋገራሉ። JavaScript (Cove Node) መጠቀም መቀጠል ወይም ወደ Python መቀየር ይችላሉ፤ እንዲሁም ሙሉ ተርሚናል፣ npm እና pip ያገኛሉ።

## ዋና ዋና ልዩነቶች

- **ሁለት ቋንቋዎች።** የPython ጥሪዎች መልሳቸውን ይጠብቃሉ፡ `events = cove.pim.calendar.get_events()`። የNode ጥሪዎች ልክ እንደ Scriptable Promises ይመልሳሉ፡ `await pim.calendar.getEvents()`።
- **ነገሮች ሳይሆኑ ግልጽ ተግባራት።** ከ`let a = new Alert(); a.title = ...; await a.presentAlert()` ይልቅ ሁሉንም እሴቶቹን የያዘ አንድ ዘዴ ይጠራሉ፡ `cove.ui.alert(title=..., actions=[...])`።
- **መሰረዝ ስህተት አይደለም።** የተዘጋ ንግግር ወይም መምረጫ `None` (Python) ወይም `null` (Node) ይመልሳል። የScriptable ማንቂያዎች -1 ይመልሳሉ።
- **ዊጄቶች አቀማመጦች ናቸው።** Scriptable ዊጄት ለመሳል ስክሪፕትዎን ያስኬዳል። በCove ውስጥ አንድ ስክሪፕት በ`extension.widget.set` አማካኝነት አቀማመጡን አንድ ጊዜ ይልካል፣ እና ዊጄቱ እስከሚቀጥለው `set` ድረስ ያሳየዋል። የማደስ ስክሪፕት ወይም የአዝራር ስክሪፕት አዲስ ይልካል። `DrawContext` የለም፤ በPillow ወይም Matplotlib ስዕሎችን ይስሩ እና እንደ ምስል ፋይሎች በአቀማመጡ ውስጥ ያስገቧቸው።
- **ፋይሎች መደበኛ ፋይሎች ናቸው።** `FileManager` የለም፡ `open()`፣ `pathlib`፣ `fs` ይጠቀሙ። የCove አቃፊ በፋይሎች መተግበሪያ ውስጥ በiPhoneዬ ላይ › Cove ነው፤ iCloud Drive › Cove እንዲሁ ይሰራል።
- **ስህተቶች ኮዶች አሏቸው።** ያልተሳካ ጥሪ `cove.CoveError` (Node: `CoveError`) ከ`code` ጋር ያስነሳል፣ ለምሳሌ `permission-denied` ወይም `needs-foreground`። [ፅንሰ-ሀሳቦች](concepts.md)ን ይመልከቱ።

## እያንዳንዱ API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (አዝራሮች፣ የድርጊት ሉህ) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` ከጽሑፍ መስኮች ጋር፣ `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (ሁነታዎች `date`፣ `time`፣ `dateAndTime`፣ `countdown`) |
| `UITable` | ረድፎችን ለመምረጥ [ui.pickFromList](reference/ui.md#ui.pickFromList)፤ ለበለጸገ ማንኛውም ነገር [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (የሚታይ) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (ከእይታ ውጭ የተጫነ፣ `evaluateJavaScript`፣ `getHTML`) | [web.evaluate](reference/web.md#web.evaluate)፣ [web.getHTML](reference/web.md#web.getHTML)፣ [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`፣ `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read)፡ `read`፣ `write`፣ `readImage`፣ `writeImage`፤ በአጭሩ `cove.paste`፣ `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get)፡ `get`፣ `set`፣ `remove`፣ `has`፣ `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle)፣ [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`፣ `latestScreenshot`፣ `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen)፤ ፋይሎች፡ [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak)፣ በአጭሩ `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents)፣ `createEvent`፣ `updateEvent`፣ `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders)፣ `createReminder`፣ `updateReminder`፣ `deleteReminder`፣ `getLists` |
| `RecurrenceRule` | የ`createEvent` እና `updateEvent` የ`recurrence` እሴት፡ `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts)፣ `getContact`፣ `createContact`፣ `updateContact`፣ `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups)፣ እና `group` በ`getContacts` ውስጥ |
| `ContactsContainer` | አይገኝም፡ እውቂያዎች ከሁሉም መለያዎች ይመጣሉ |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`፣ `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode)፣ [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send)፣ `getPending`፣ `getDelivered`፣ `remove`፣ `removeAll`፣ `getResponses` |
| `ListWidget`፣ `WidgetStack`፣ `WidgetText`፣ `WidgetImage`፣ `WidgetDate`፣ `WidgetSpacer`፣ `SFSymbol`፣ `Color`፣ `Font`፣ `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set)፡ አንጓዎች `vstack`፣ `hstack`፣ `text`፣ `image`፣ `date`፣ `spacer`፣ `symbol`፤ ቀለሞች እና ቅርጸ-ቁምፊዎች በአቀማመጡ ውስጥ ያሉ እሴቶች ናቸው |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo)፣ [device.locale.getAll](reference/device.md#device.locale.getAll)፣ [device.screen.getBrightness](reference/device.md#device.screen.getBrightness)፣ `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` አገናኞች እና `cove.context` ([ስክሪፕቶችን ከአቋራጮች እና አገናኞች ያስኪዱ](guides/shortcuts.md)ን ይመልከቱ) |
| `args` | `sys.argv` / `process.argv`፣ [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) እና `cove.context` (Node: `context`) |
| `config` (`runsInWidget`፣ `runsWithSiri` ...) | `cove.context["source"]`፡ `link`፣ `x-callback-url`፣ `notification` ወይም `widget`፤ እራስዎ ሲያስኬዱት `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`፣ `Script.name` | ስክሪፕቱ በቀላሉ ያበቃል፤ `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | በiCloud Drive › Cove ውስጥ ያሉ መደበኛ ፋይሎች፣ እንዲሁም [data.icloud.getFolder](reference/data.md#data.icloud.getFolder)፣ `download`፣ `isDownloaded` |

በCove ውስጥ አያስፈልጉም፣ ምክንያቱም Python እና Node ስላሏቸው፡ `Request` (Requests፣ `fetch`)፣ `FileManager` (ፋይሎች)፣ `Data`፣ `UUID`፣ `DateFormatter`፣ `RelativeDateTimeFormatter`፣ `Timer`፣ `console`፣ `XMLParser`፣ `importModule` እና `module` (`import`፣ pip፣ npm)። `DrawContext`፣ `Image`፣ `Path`፣ `Rect`፣ `Point` እና `Size`፡ በPython ውስጥ በPillow ወይም Matplotlib ይሳሉ።

## ማንቂያዎች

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

የጽሑፍ መስክ፡ `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` ጽሑፉን ይመልሳል፣ ወይም በመሰረዝ ላይ `None` ይመልሳል።

## ቀን መቁጠሪያ እና አስታዋሾች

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

ያለ ቀናት `getEvents` ከዛሬ መጀመሪያ ጀምሮ የሚቀጥሉትን ሰባት ቀናት ይመልሳል። ቀናት በሁለቱም መንገድ የISO 8601 ጽሑፍ ናቸው። ተደጋጋሚ አስታዋሾች ገና ሊፈጠሩ አይችሉም፤ ተደጋጋሚ ክስተቶች ግን ይችላሉ (`recurrence`)።

## ማሳወቂያዎች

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

`actions` እስከ አራት አዝራሮችን ይጨምራል፤ `run` ማሳወቂያው ሲነካ የሚሰራ ስክሪፕት ይሰይማል፣ እና ያ ስክሪፕት `{"source": "notification", "notification": {"id", "action"}}`ን በ`cove.context` ውስጥ ያገኛል። `url` በምትኩ አገናኝ ይከፍታል።

## ዊጄቶች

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

ከዚያ የ"Cove Script" ዊጄትን ወደ መነሻ ማያ ገጽ ያክሉ፣ ያርትዑት እና `water`ን ይምረጡ። Scriptable የዊጄት መለኪያ በሚያልፍበት ቦታ፣ ለእያንዳንዱ ዊጄት የተለየ የዊጄት መታወቂያ ይምረጡ። በCove ውስጥ ያሉ ዊጄቶች መተግበሪያውን ሳይከፍቱ ስክሪፕት የሚያስኬዱ አዝራሮችም ሊኖራቸው ይችላል፡ [አዝራር ያለው የውሃ ዊጄት](guides/water-widget.md)ን ይመልከቱ።

## አቋራጮች እና አገናኞች

- የScriptable "Run Script" እርምጃ የCove **Run Python Script**፣ **Run Python Code** ወይም **Run Shell Command** (ለ`node`፣ bash እና ሌሎች) ይሆናል።
- `args.shortcutParameter` የ**Run Shell Command** ግብዓት የሆነው `cove.shortcuts.get_input()` ይሆናል፤ የPython እርምጃዎች ነጋሪ እሴቶችን እንደ `sys.argv` ያሳልፋሉ።
- `Script.setShortcutOutput(value)` ወደ `cove.shortcuts.set_output(value=value)` ይሆናል።
- `scriptable:///run/Name?x=1` ወደ `cove://run?script=Scripts/name.py&arg=1` ይሆናል።
- `CallbackURL` ወደ `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` ይሆናል፣ ይህም `{status, params}`ን ይመልሳል።

ዝርዝሮች በ[ስክሪፕቶችን ከአቋራጮች እና አገናኞች ያስኪዱ](guides/shortcuts.md) ውስጥ።

## መሣሪያ

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` እንዲሁ `isDarkMode`፣ `isLowPowerMode`፣ `batteryState`፣ የማያ ገጽ መጠኑን እና የሰዓት ሰቁን አለው። የቋንቋ እና የክልል ቅንብሮች በ`cove.device.locale.get_all()` ውስጥ ናቸው። የመሣሪያው የራሱ ስም አይገኝም።

## ገና በCove ውስጥ የለም

- በ`DocumentPicker.openFolder` አቃፊ መምረጥ፡ ፋይሎችን በ`data.fileImport.pick` ይምረጡ፣ ወይም አቃፊውን በCove ውስጥ ይክፈቱ።
- `ContactsContainer`፣ ተደጋጋሚ አስታዋሾች፣ ፎቶዎችን ከቤተ-መጽሐፍት ማስወገድ።

## Cove የሚጨምረው

Scriptable የሌላቸው ነገሮች፡ ከማጋሪያ ሉህ ስክሪፕቶች ጎን ለጎን ራስ-ሰር የSafari ተጠቃሚ ስክሪፕቶች (`*.user.js`) ([Safari እና የማጋሪያ ሉህ](guides/safari-and-share.md))፣ በመሣሪያ ላይ ያለው ሞዴል እና ከመስመር ውጭ ትርጉም (`ai.*`)፣ Live Activities፣ የSpotlight ንጥሎች፣ ማንቂያዎች እና ሰዓት ቆጣሪዎች፣ ጤና፣ የአየር ሁኔታ፣ ካርታዎች እና አቅጣጫዎች፣ ብሉቱዝ፣ NFC፣ እንቅስቃሴ እና ኮምፓስ፣ የባርኮድ እና የሰነድ ቅኝት፣ የድምጽ መልሶ ማጫወት እና መቅዳት፣ ስክሪፕቶችን የሚያስኬዱ የዊጄት አዝራሮች፣ እና በዙሪያው ሙሉ የPython፣ Node እና Linux ተርሚናል። [ማጣቀሻው](reference/index.md) እያንዳንዱን ዘዴ ይዘረዝራል።

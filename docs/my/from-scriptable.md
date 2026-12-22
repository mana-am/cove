# Scriptable မှ ပြောင်းရွှေ့ခြင်း

Scriptable API တိုင်းနီးပါးတွင် တူညီသောအလုပ်ကို လုပ်ဆောင်သည့် Cove SDK method တစ်ခုရှိသောကြောင့် script အများစုကို ခေါ်ဆိုမှုအမည်များ ပြောင်းလဲရုံဖြင့် ရွှေ့ပြောင်းနိုင်ပါသည်၊ JavaScript (Cove Node) ကို ဆက်သုံးနိုင်သလို Python သို့လည်း ပြောင်းနိုင်ပြီး terminal အပြည့်အစုံ၊ npm နှင့် pip တို့ကိုပါ ရရှိမည်ဖြစ်သည်။

## အဓိက ကွာခြားချက်များ

- **ဘာသာစကား နှစ်မျိုး။** Python ခေါ်ဆိုမှုများသည် ၎င်းတို့၏ အဖြေကို စောင့်ဆိုင်းသည်- `events = cove.pim.calendar.get_events()`။ Node ခေါ်ဆိုမှုများသည် Scriptable ကဲ့သို့ Promises ကို ပြန်ပေးသည်- `await pim.calendar.getEvents()`။
- **object များမဟုတ်ဘဲ ရိုးရှင်းသော function များ။** `let a = new Alert(); a.title = ...; await a.presentAlert()` အစား ၎င်း၏ တန်ဖိုးအားလုံးဖြင့် method တစ်ခုတည်းကို ခေါ်ဆိုသည်- `cove.ui.alert(title=..., actions=[...])`။
- **ပယ်ဖျက်ခြင်းသည် အမှား (error) မဟုတ်ပါ။** ပိတ်လိုက်သော dialog သို့မဟုတ် picker သည် `None` (Python) သို့မဟုတ် `null` (Node) ကို ပြန်ပေးသည်။ Scriptable ၏ alert များသည် -1 ကို ပြန်ပေးသည်။
- **Widget များသည် layout များဖြစ်သည်။** Scriptable သည် widget တစ်ခုဆွဲရန် သင့် script ကို run သည်။ Cove တွင် script တစ်ခုသည် `extension.widget.set` ဖြင့် layout တစ်ခုကို တစ်ကြိမ်ပို့ပေးပြီး နောက်တစ်ကြိမ် `set` မလုပ်မချင်း widget က ၎င်းကို ပြသထားသည်။ refresh script သို့မဟုတ် ခလုတ် script တစ်ခုက အသစ်တစ်ခု ထပ်ပို့ပေးသည်။ `DrawContext` မရှိပါ၊ Pillow သို့မဟုတ် Matplotlib ဖြင့် ပုံများဖန်တီးပြီး layout ထဲတွင် ပုံဖိုင်များအဖြစ် ထည့်သွင်းပါ။
- **ဖိုင်များသည် ပုံမှန်ဖိုင်များဖြစ်သည်။** `FileManager` မလိုပါ- `open()`၊ `pathlib`၊ `fs` တို့ကို သုံးပါ။ Cove ၏ ဖိုဒါသည် Files အက်ပ်ရှိ On My iPhone › Cove ဖြစ်သည်၊ iCloud Drive › Cove လည်း အလုပ်လုပ်ပါသည်။
- **အမှားများတွင် code များရှိသည်။** မအောင်မြင်သော ခေါ်ဆိုမှုသည် `permission-denied` သို့မဟုတ် `needs-foreground` ကဲ့သို့သော `code` ပါဝင်သည့် `cove.CoveError` (Node: `CoveError`) ကို ထုတ်ပေးသည်။ [သဘောတရားများ](concepts.md) တွင် ကြည့်ပါ။

## API တိုင်း

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (ခလုတ်များ၊ action sheet) | [ui.alert](reference/ui.md#ui.alert) |
| စာသားအကွက်များပါသော `Alert`၊ `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (`date`၊ `time`၊ `dateAndTime`၊ `countdown` mode များ) |
| `UITable` | အတန်းများ ရွေးချယ်ရန် [ui.pickFromList](reference/ui.md#ui.pickFromList)၊ ပိုမိုစုံလင်သော အရာများအတွက် [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (ပြသထားသော) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (မမြင်ရအောင် load လုပ်ထားသော၊ `evaluateJavaScript`၊ `getHTML`) | [web.evaluate](reference/web.md#web.evaluate)၊ [web.getHTML](reference/web.md#web.getHTML)၊ [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; အတိုကောက် `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle)၊ [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); ဖိုင်များ- [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak)၊ အတိုကောက် `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` နှင့် `updateEvent` ၏ `recurrence` တန်ဖိုး- `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups) နှင့် `getContacts` ထဲရှိ `group` |
| `ContactsContainer` | မရနိုင်ပါ- အဆက်အသွယ်များသည် အကောင့်အားလုံးမှ လာပါသည် |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode)၊ [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): node များ `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; အရောင်များနှင့် ဖောင့်များသည် layout ထဲရှိ တန်ဖိုးများဖြစ်သည် |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` လင့်ခ်များနှင့် `cove.context` ([Shortcuts နှင့် လင့်ခ်များမှ script များ run ခြင်း](guides/shortcuts.md) တွင် ကြည့်ပါ) |
| `args` | `sys.argv` / `process.argv`၊ [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) နှင့် `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` သို့မဟုတ် `widget`; သင်ကိုယ်တိုင် run သည့်အခါ `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | script သည် ရိုးရှင်းစွာ ပြီးဆုံးသွားသည်၊ `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove ထဲရှိ ပုံမှန်ဖိုင်များနှင့် [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Python နှင့် Node တို့တွင် ၎င်းတို့ပါရှိပြီးဖြစ်သောကြောင့် Cove တွင် မလိုအပ်သောအရာများ- `Request` (Requests, `fetch`), `FileManager` (ဖိုင်များ), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` နှင့် `module` (`import`, pip, npm)။ `DrawContext`, `Image`, `Path`, `Rect`, `Point` နှင့် `Size`: Python တွင် Pillow သို့မဟုတ် Matplotlib ဖြင့် ဆွဲပါ။

## Alert များ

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

စာသားအကွက်တစ်ခု- `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` သည် စာသားကို ပြန်ပေးသည်၊ သို့မဟုတ် Cancel နှိပ်ပါက `None` ကို ပြန်ပေးသည်။

## ပြက္ခဒိန်နှင့် သတိပေးချက်များ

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

ရက်စွဲမပါသော `getEvents` သည် ယနေ့အစမှစ၍ နောက်ခုနစ်ရက်စာကို ပြန်ပေးသည်။ ရက်စွဲများသည် နှစ်ဖက်စလုံးတွင် ISO 8601 စာသားဖြစ်သည်။ ထပ်ခါတလဲလဲ သတိပေးချက်များကို မဖန်တီးနိုင်သေးပါ၊ ထပ်ခါတလဲလဲ ဖြစ်ရပ်များကိုမူ ဖန်တီးနိုင်သည် (`recurrence`)။

## အကြောင်းကြားချက်များ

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

`actions` သည် ခလုတ်လေးခုအထိ ထည့်ပေးသည်၊ `run` သည် အကြောင်းကြားချက်ကို နှိပ်သည့်အခါ run မည့် script အမည်ကို သတ်မှတ်ပေးပြီး ထို script သည် `cove.context` ထဲတွင် `{"source": "notification", "notification": {"id", "action"}}` ကို တွေ့ရမည်ဖြစ်သည်။ `url` သည် ယင်းအစား လင့်ခ်တစ်ခုကို ဖွင့်ပေးသည်။

## Widget များ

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

ထို့နောက် ပင်မစခရင်သို့ "Cove Script" widget ကို ထည့်ပြီး တည်းဖြတ်ကာ `water` ကို ရွေးချယ်ပါ။ Scriptable က widget parameter တစ်ခု ပေးပို့သည့်နေရာတွင် widget တစ်ခုချင်းစီအတွက် မတူညီသော widget id တစ်ခုစီ ရွေးချယ်ပါ။ Cove ရှိ widget များတွင် အက်ပ်ကို မဖွင့်ဘဲ script တစ်ခု run နိုင်သည့် ခလုတ်များလည်း ပါဝင်နိုင်သည်- [ခလုတ်ပါသော ရေသောက် widget](guides/water-widget.md) တွင် ကြည့်ပါ။

## Shortcuts နှင့် လင့်ခ်များ

- Scriptable ၏ "Run Script" လုပ်ဆောင်ချက်သည် Cove ၏ **Run Python Script**၊ **Run Python Code** သို့မဟုတ် **Run Shell Command** (`node`, bash နှင့် အခြားအရာများအတွက်) ဖြစ်လာသည်။
- `args.shortcutParameter` သည် **Run Shell Command** ၏ Input ဖြစ်သော `cove.shortcuts.get_input()` ဖြစ်လာသည်၊ Python လုပ်ဆောင်ချက်များသည် Arguments များကို `sys.argv` အဖြစ် ပေးပို့သည်။
- `Script.setShortcutOutput(value)` သည် `cove.shortcuts.set_output(value=value)` ဖြစ်လာသည်။
- `scriptable:///run/Name?x=1` သည် `cove://run?script=Scripts/name.py&arg=1` ဖြစ်လာသည်။
- `CallbackURL` သည် `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` ဖြစ်လာပြီး `{status, params}` ကို ပြန်ပေးသည်။

အသေးစိတ်ကို [Shortcuts နှင့် လင့်ခ်များမှ script များ run ခြင်း](guides/shortcuts.md) တွင် ကြည့်ပါ။

## စက်ပစ္စည်း

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` တွင် `isDarkMode`, `isLowPowerMode`, `batteryState`၊ စခရင်အရွယ်အစားနှင့် အချိန်ဇုန်တို့လည်း ပါဝင်သည်။ ဘာသာစကားနှင့် ဒေသဆိုင်ရာ ဆက်တင်များသည် `cove.device.locale.get_all()` ထဲတွင် ရှိသည်။ စက်ပစ္စည်း၏ ကိုယ်ပိုင်အမည်ကိုမူ မရနိုင်ပါ။

## Cove တွင် မရှိသေးသောအရာများ

- `DocumentPicker.openFolder` ဖြင့် ဖိုဒါတစ်ခု ရွေးချယ်ခြင်း- `data.fileImport.pick` ဖြင့် ဖိုင်များရွေးချယ်ပါ၊ သို့မဟုတ် Cove ထဲတွင် ဖိုဒါကို ဖွင့်ပါ။
- `ContactsContainer`၊ ထပ်ခါတလဲလဲ သတိပေးချက်များ၊ ဓာတ်ပုံစာကြည့်တိုက်မှ ဓာတ်ပုံများ ဖယ်ရှားခြင်း။

## Cove က ထပ်ပေါင်းပေးသောအရာများ

Scriptable တွင် မရှိသောအရာများ- share-sheet script များနှင့်အတူ အလိုအလျောက် Safari user script များ (`*.user.js`) ([Safari နှင့် Share Sheet](guides/safari-and-share.md))၊ စက်ပေါ်ရှိ model နှင့် အော့ဖ်လိုင်း ဘာသာပြန်ခြင်း (`ai.*`)၊ တိုက်ရိုက်လှုပ်ရှားမှုများ (Live Activities)၊ Spotlight အိုင်တမ်များ၊ နှိုးစက်များနှင့် timer များ၊ ကျန်းမာရေး၊ မိုးလေဝသ၊ မြေပုံနှင့် လမ်းညွှန်များ၊ Bluetooth၊ NFC၊ လှုပ်ရှားမှုနှင့် သံလိုက်အိမ်မြှောင်၊ ဘားကုဒ်နှင့် စာရွက်စာတမ်း စကင်န်ဖတ်ခြင်း၊ အသံဖွင့်ခြင်းနှင့် အသံသွင်းခြင်း၊ script များ run သည့် widget ခလုတ်များနှင့် ၎င်းတို့အားလုံးအတွက် Python၊ Node နှင့် Linux terminal အပြည့်အစုံ။ [ကိုးကားချက်](reference/index.md) တွင် method တိုင်းကို ဖော်ပြထားပါသည်။

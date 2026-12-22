# Scriptable ਤੋਂ ਆਉਣਾ

ਲਗਭਗ ਹਰ Scriptable API ਲਈ Cove SDK ਵਿੱਚ ਉਹੀ ਕੰਮ ਕਰਨ ਵਾਲਾ ਇੱਕ ਮੈਥਡ ਮੌਜੂਦ ਹੈ, ਇਸ ਲਈ ਜ਼ਿਆਦਾਤਰ ਸਕ੍ਰਿਪਟਾਂ ਸਿਰਫ਼ ਕਾਲਾਂ ਦੇ ਨਾਮ ਬਦਲ ਕੇ ਹੀ ਚੱਲ ਜਾਂਦੀਆਂ ਹਨ; ਤੁਸੀਂ JavaScript (Cove Node) ਰੱਖ ਸਕਦੇ ਹੋ ਜਾਂ Python 'ਤੇ ਜਾ ਸਕਦੇ ਹੋ, ਅਤੇ ਤੁਹਾਨੂੰ ਇੱਕ ਪੂਰਾ ਟਰਮੀਨਲ, npm ਅਤੇ pip ਵੀ ਮਿਲਦਾ ਹੈ।

## ਮੁੱਖ ਅੰਤਰ

- **ਦੋ ਭਾਸ਼ਾਵਾਂ।** Python ਕਾਲਾਂ ਆਪਣੇ ਜਵਾਬ ਦੀ ਉਡੀਕ ਕਰਦੀਆਂ ਹਨ: `events = cove.pim.calendar.get_events()`। Node ਕਾਲਾਂ Scriptable ਵਾਂਗ Promises ਵਾਪਸ ਕਰਦੀਆਂ ਹਨ: `await pim.calendar.getEvents()`।
- **ਸਾਦੇ ਫੰਕਸ਼ਨ, ਆਬਜੈਕਟ ਨਹੀਂ।** `let a = new Alert(); a.title = ...; await a.presentAlert()` ਦੀ ਬਜਾਏ, ਤੁਸੀਂ ਸਾਰੇ ਮੁੱਲਾਂ ਦੇ ਨਾਲ ਇੱਕ ਹੀ ਮੈਥਡ ਕਾਲ ਕਰਦੇ ਹੋ: `cove.ui.alert(title=..., actions=[...])`।
- **ਰੱਦ ਕਰਨਾ ਕੋਈ ਗਲਤੀ ਨਹੀਂ ਹੈ।** ਬੰਦ ਕੀਤਾ ਗਿਆ ਡਾਇਲਾਗ ਜਾਂ ਪਿਕਰ `None` (Python) ਜਾਂ `null` (Node) ਵਾਪਸ ਕਰਦਾ ਹੈ। Scriptable ਦੇ ਅਲਰਟ -1 ਵਾਪਸ ਕਰਦੇ ਹਨ।
- **ਵਿਜੇਟ ਲੇਆਉਟ ਹੁੰਦੇ ਹਨ।** Scriptable ਵਿਜੇਟ ਬਣਾਉਣ ਲਈ ਤੁਹਾਡੀ ਸਕ੍ਰਿਪਟ ਚਲਾਉਂਦਾ ਹੈ। Cove ਵਿੱਚ ਇੱਕ ਸਕ੍ਰਿਪਟ `extension.widget.set` ਨਾਲ ਇੱਕ ਵਾਰ ਲੇਆਉਟ ਭੇਜਦੀ ਹੈ, ਅਤੇ ਵਿਜੇਟ ਅਗਲੇ `set` ਤੱਕ ਉਹੀ ਦਿਖਾਉਂਦਾ ਹੈ। ਰਿਫ੍ਰੈਸ਼ ਸਕ੍ਰਿਪਟ ਜਾਂ ਬਟਨ ਸਕ੍ਰਿਪਟ ਨਵਾਂ ਲੇਆਉਟ ਭੇਜਦੀ ਹੈ। ਇਸ ਵਿੱਚ `DrawContext` ਨਹੀਂ ਹੈ; Pillow ਜਾਂ Matplotlib ਨਾਲ ਤਸਵੀਰਾਂ ਬਣਾਓ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਲੇਆਉਟ ਵਿੱਚ ਇਮੇਜ ਫਾਈਲਾਂ ਵਜੋਂ ਰੱਖੋ।
- **ਫਾਈਲਾਂ ਆਮ ਫਾਈਲਾਂ ਹਨ।** ਕੋਈ `FileManager` ਨਹੀਂ: `open()`, `pathlib`, `fs` ਵਰਤੋ। Files ਐਪ ਵਿੱਚ Cove ਦਾ ਫੋਲਡਰ On My iPhone › Cove ਹੈ; iCloud Drive › Cove ਵੀ ਕੰਮ ਕਰਦਾ ਹੈ।
- **ਗਲਤੀਆਂ ਦੇ ਕੋਡ ਹੁੰਦੇ ਹਨ।** ਅਸਫਲ ਕਾਲ `code` ਦੇ ਨਾਲ `cove.CoveError` (Node: `CoveError`) ਦਿੰਦੀ ਹੈ, ਜਿਵੇਂ ਕਿ `permission-denied` ਜਾਂ `needs-foreground`। [ਧਾਰਨਾਵਾਂ](concepts.md) ਦੇਖੋ।

## ਹਰ API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (ਬਟਨ, ਐਕਸ਼ਨ ਸ਼ੀਟ) | [ui.alert](reference/ui.md#ui.alert) |
| ਟੈਕਸਟ ਫੀਲਡਾਂ ਵਾਲਾ `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (`date`, `time`, `dateAndTime`, `countdown` ਮੋਡ) |
| `UITable` | ਕਤਾਰਾਂ ਚੁਣਨ ਲਈ [ui.pickFromList](reference/ui.md#ui.pickFromList); ਹੋਰ ਭਰਪੂਰ ਚੀਜ਼ਾਂ ਲਈ [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (ਦਿਖਾਇਆ ਗਿਆ) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (ਪਰਦੇ ਪਿੱਛੇ ਲੋਡ ਕੀਤਾ, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; ਛੋਟਾ ਰੂਪ `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); ਫਾਈਲਾਂ: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), ਛੋਟਾ ਰੂਪ `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` ਅਤੇ `updateEvent` ਦਾ `recurrence` ਮੁੱਲ: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), ਅਤੇ `getContacts` ਵਿੱਚ `group` |
| `ContactsContainer` | ਉਪਲਬਧ ਨਹੀਂ: ਸੰਪਰਕ ਸਾਰੇ ਖਾਤਿਆਂ ਤੋਂ ਆਉਂਦੇ ਹਨ |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): ਨੋਡ `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; ਰੰਗ ਅਤੇ ਫੌਂਟ ਲੇਆਉਟ ਵਿੱਚ ਮੁੱਲ ਹੁੰਦੇ ਹਨ |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` ਲਿੰਕ ਅਤੇ `cove.context` ([Shortcuts ਅਤੇ ਲਿੰਕਾਂ ਤੋਂ ਸਕ੍ਰਿਪਟਾਂ ਚਲਾਓ](guides/shortcuts.md) ਦੇਖੋ) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) ਅਤੇ `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` ਜਾਂ `widget`; ਜਦੋਂ ਤੁਸੀਂ ਇਸਨੂੰ ਖੁਦ ਚਲਾਇਆ ਹੋਵੇ ਤਾਂ `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | ਸਕ੍ਰਿਪਟ ਬਸ ਖਤਮ ਹੋ ਜਾਂਦੀ ਹੈ; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove ਵਿੱਚ ਆਮ ਫਾਈਲਾਂ, ਅਤੇ [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Cove ਵਿੱਚ ਇਹਨਾਂ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ, ਕਿਉਂਕਿ Python ਅਤੇ Node ਵਿੱਚ ਇਹ ਪਹਿਲਾਂ ਹੀ ਹਨ: `Request` (Requests, `fetch`), `FileManager` (ਫਾਈਲਾਂ), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` ਅਤੇ `module` (`import`, pip, npm)। `DrawContext`, `Image`, `Path`, `Rect`, `Point` ਅਤੇ `Size`: Python ਵਿੱਚ Pillow ਜਾਂ Matplotlib ਨਾਲ ਡਰਾਅ ਕਰੋ।

## ਅਲਰਟ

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

ਇੱਕ ਟੈਕਸਟ ਫੀਲਡ: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` ਟੈਕਸਟ ਵਾਪਸ ਕਰਦਾ ਹੈ, ਜਾਂ ਰੱਦ ਕਰਨ 'ਤੇ `None`।

## ਕੈਲੰਡਰ ਅਤੇ ਰਿਮਾਈਂਡਰ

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

ਤਾਰੀਖਾਂ ਤੋਂ ਬਿਨਾਂ `getEvents` ਅੱਜ ਦੀ ਸ਼ੁਰੂਆਤ ਤੋਂ ਅਗਲੇ ਸੱਤ ਦਿਨ ਵਾਪਸ ਕਰਦਾ ਹੈ। ਤਾਰੀਖਾਂ ਦੋਵਾਂ ਤਰੀਕਿਆਂ ਨਾਲ ISO 8601 ਟੈਕਸਟ ਹਨ। ਦੁਹਰਾਏ ਜਾਣ ਵਾਲੇ ਰਿਮਾਈਂਡਰ ਅਜੇ ਨਹੀਂ ਬਣਾਏ ਜਾ ਸਕਦੇ; ਦੁਹਰਾਏ ਜਾਣ ਵਾਲੇ ਇਵੈਂਟ ਬਣਾਏ ਜਾ ਸਕਦੇ ਹਨ (`recurrence`)।

## ਸੂਚਨਾਵਾਂ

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

`actions` ਚਾਰ ਬਟਨਾਂ ਤੱਕ ਜੋੜਦਾ ਹੈ; `run` ਸੂਚਨਾ 'ਤੇ ਟੈਪ ਕਰਨ ਵੇਲੇ ਚੱਲਣ ਵਾਲੀ ਸਕ੍ਰਿਪਟ ਦਾ ਨਾਮ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਉਸ ਸਕ੍ਰਿਪਟ ਨੂੰ `cove.context` ਵਿੱਚ `{"source": "notification", "notification": {"id", "action"}}` ਮਿਲਦਾ ਹੈ। `url` ਇਸਦੀ ਬਜਾਏ ਇੱਕ ਲਿੰਕ ਖੋਲ੍ਹਦਾ ਹੈ।

## ਵਿਜੇਟ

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

ਫਿਰ ਹੋਮ ਸਕ੍ਰੀਨ 'ਤੇ "Cove Script" ਵਿਜੇਟ ਸ਼ਾਮਲ ਕਰੋ, ਇਸਨੂੰ ਸੰਪਾਦਿਤ ਕਰੋ ਅਤੇ `water` ਚੁਣੋ। ਜਿੱਥੇ Scriptable ਵਿਜੇਟ ਪੈਰਾਮੀਟਰ ਪਾਸ ਕਰਦਾ ਹੈ, ਉੱਥੇ ਹਰ ਵਿਜੇਟ ਲਈ ਵੱਖਰਾ ਵਿਜੇਟ id ਚੁਣੋ। Cove ਵਿੱਚ ਵਿਜੇਟਸ ਵਿੱਚ ਅਜਿਹੇ ਬਟਨ ਵੀ ਹੋ ਸਕਦੇ ਹਨ ਜੋ ਐਪ ਖੋਲ੍ਹੇ ਬਿਨਾਂ ਸਕ੍ਰਿਪਟ ਚਲਾਉਂਦੇ ਹਨ: [ਬਟਨ ਵਾਲਾ ਪਾਣੀ ਦਾ ਵਿਜੇਟ](guides/water-widget.md) ਦੇਖੋ।

## Shortcuts ਅਤੇ ਲਿੰਕ

- Scriptable ਦੀ "Run Script" ਕਾਰਵਾਈ Cove ਦੀ **Run Python Script**, **Run Python Code** ਜਾਂ **Run Shell Command** (`node`, bash ਅਤੇ ਹੋਰਾਂ ਲਈ) ਬਣ ਜਾਂਦੀ ਹੈ।
- `args.shortcutParameter` `cove.shortcuts.get_input()` ਬਣ ਜਾਂਦਾ ਹੈ, ਜੋ **Run Shell Command** ਦਾ ਇਨਪੁਟ ਹੈ; Python ਕਾਰਵਾਈਆਂ ਆਰਗੂਮੈਂਟਾਂ ਨੂੰ `sys.argv` ਵਜੋਂ ਪਾਸ ਕਰਦੀਆਂ ਹਨ।
- `Script.setShortcutOutput(value)` `cove.shortcuts.set_output(value=value)` ਬਣ ਜਾਂਦਾ ਹੈ।
- `scriptable:///run/Name?x=1` `cove://run?script=Scripts/name.py&arg=1` ਬਣ ਜਾਂਦਾ ਹੈ।
- `CallbackURL` `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` ਬਣ ਜਾਂਦਾ ਹੈ, ਜੋ `{status, params}` ਵਾਪਸ ਕਰਦਾ ਹੈ।

ਵੇਰਵੇ [Shortcuts ਅਤੇ ਲਿੰਕਾਂ ਤੋਂ ਸਕ੍ਰਿਪਟਾਂ ਚਲਾਓ](guides/shortcuts.md) ਵਿੱਚ ਹਨ।

## ਡਿਵਾਈਸ

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` ਵਿੱਚ `isDarkMode`, `isLowPowerMode`, `batteryState`, ਸਕ੍ਰੀਨ ਦਾ ਆਕਾਰ ਅਤੇ ਟਾਈਮ ਜ਼ੋਨ ਵੀ ਹੁੰਦੇ ਹਨ। ਭਾਸ਼ਾ ਅਤੇ ਖੇਤਰ ਸੈਟਿੰਗਾਂ `cove.device.locale.get_all()` ਵਿੱਚ ਹਨ। ਡਿਵਾਈਸ ਦਾ ਆਪਣਾ ਨਾਮ ਉਪਲਬਧ ਨਹੀਂ ਹੈ।

## ਅਜੇ Cove ਵਿੱਚ ਨਹੀਂ ਹੈ

- `DocumentPicker.openFolder` ਨਾਲ ਫੋਲਡਰ ਚੁਣਨਾ: `data.fileImport.pick` ਨਾਲ ਫਾਈਲਾਂ ਚੁਣੋ, ਜਾਂ Cove ਵਿੱਚ ਫੋਲਡਰ ਖੋਲ੍ਹੋ।
- `ContactsContainer`, ਦੁਹਰਾਏ ਜਾਣ ਵਾਲੇ ਰਿਮਾਈਂਡਰ, ਲਾਇਬ੍ਰੇਰੀ ਤੋਂ ਫੋਟੋਆਂ ਹਟਾਉਣਾ।

## Cove ਕੀ ਜੋੜਦਾ ਹੈ

ਉਹ ਚੀਜ਼ਾਂ ਜੋ Scriptable ਵਿੱਚ ਨਹੀਂ ਹਨ: ਸ਼ੇਅਰ-ਸ਼ੀਟ ਸਕ੍ਰਿਪਟਾਂ ਦੇ ਨਾਲ ਆਟੋਮੈਟਿਕ Safari ਯੂਜ਼ਰ ਸਕ੍ਰਿਪਟਾਂ (`*.user.js`) ([Safari ਅਤੇ Share Sheet](guides/safari-and-share.md)), ਆਨ-ਡਿਵਾਈਸ ਮਾਡਲ ਅਤੇ ਔਫਲਾਈਨ ਅਨੁਵਾਦ (`ai.*`), Live Activities, Spotlight ਆਈਟਮਾਂ, ਅਲਾਰਮ ਅਤੇ ਟਾਈਮਰ, ਸਿਹਤ, ਮੌਸਮ, ਨਕਸ਼ੇ ਅਤੇ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼, Bluetooth, NFC, ਮੋਸ਼ਨ ਅਤੇ ਕੰਪਾਸ, ਬਾਰਕੋਡ ਅਤੇ ਦਸਤਾਵੇਜ਼ ਸਕੈਨਿੰਗ, ਆਡੀਓ ਪਲੇਬੈਕ ਅਤੇ ਰਿਕਾਰਡਿੰਗ, ਸਕ੍ਰਿਪਟਾਂ ਚਲਾਉਣ ਵਾਲੇ ਵਿਜੇਟ ਬਟਨ, ਅਤੇ ਇਹਨਾਂ ਸਭ ਦੇ ਨਾਲ ਇੱਕ ਪੂਰਾ Python, Node ਅਤੇ Linux ਟਰਮੀਨਲ। [ਹਵਾਲਾ](reference/index.md) ਹਰ ਮੈਥਡ ਦੀ ਸੂਚੀ ਦਿੰਦਾ ਹੈ।

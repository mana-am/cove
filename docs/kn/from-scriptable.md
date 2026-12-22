# Scriptable ನಿಂದ ಬರುತ್ತಿದ್ದೀರಾ

ಬಹುತೇಕ ಪ್ರತಿಯೊಂದು Scriptable API ಗೂ ಅದೇ ಕೆಲಸ ಮಾಡುವ Cove SDK ವಿಧಾನವಿದೆ, ಆದ್ದರಿಂದ ಕರೆಗಳ ಹೆಸರನ್ನು ಬದಲಾಯಿಸುವ ಮೂಲಕ ಹೆಚ್ಚಿನ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ಸುಲಭವಾಗಿ ವರ್ಗಾಯಿಸಬಹುದು; ನೀವು JavaScript (Cove Node) ಅನ್ನು ಉಳಿಸಿಕೊಳ್ಳಬಹುದು ಅಥವಾ Python ಗೆ ಬದಲಾಯಿಸಬಹುದು, ಜೊತೆಗೆ ನಿಮಗೆ ಪೂರ್ಣ ಟರ್ಮಿನಲ್, npm ಮತ್ತು pip ಕೂಡ ಸಿಗುತ್ತವೆ.

## ಮುಖ್ಯ ವ್ಯತ್ಯಾಸಗಳು

- **ಎರಡು ಭಾಷೆಗಳು.** Python ಕರೆಗಳು ತಮ್ಮ ಉತ್ತರಕ್ಕಾಗಿ ಕಾಯುತ್ತವೆ: `events = cove.pim.calendar.get_events()`. Node ಕರೆಗಳು Scriptable ನಂತೆ Promises ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತವೆ: `await pim.calendar.getEvents()`.
- **ಸರಳ ಫಂಕ್ಷನ್‌ಗಳು, ಆಬ್ಜೆಕ್ಟ್‌ಗಳಲ್ಲ.** `let a = new Alert(); a.title = ...; await a.presentAlert()` ಬದಲಿಗೆ, ನೀವು ಅದರ ಎಲ್ಲಾ ಮೌಲ್ಯಗಳೊಂದಿಗೆ ಒಂದೇ ವಿಧಾನವನ್ನು ಕರೆಯುತ್ತೀರಿ: `cove.ui.alert(title=..., actions=[...])`.
- **ರದ್ದುಗೊಳಿಸುವುದು ದೋಷವಲ್ಲ.** ಮುಚ್ಚಿದ ಡೈಲಾಗ್ ಅಥವಾ ಪಿಕರ್ `None` (Python) ಅಥವಾ `null` (Node) ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. Scriptable ನ ಅಲರ್ಟ್‌ಗಳು -1 ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತವೆ.
- **ವಿಜೆಟ್‌ಗಳು ಲೇಔಟ್‌ಗಳಾಗಿವೆ.** Scriptable ವಿಜೆಟ್ ಅನ್ನು ಚಿತ್ರಿಸಲು ನಿಮ್ಮ ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು ರನ್ ಮಾಡುತ್ತದೆ. Cove ನಲ್ಲಿ ಸ್ಕ್ರಿಪ್ಟ್ `extension.widget.set` ಮೂಲಕ ಒಮ್ಮೆ ಲೇಔಟ್ ಅನ್ನು ಕಳುಹಿಸುತ್ತದೆ, ಮತ್ತು ಮುಂದಿನ `set` ವರೆಗೆ ವಿಜೆಟ್ ಅದನ್ನು ತೋರಿಸುತ್ತದೆ. ರಿಫ್ರೆಶ್ ಸ್ಕ್ರಿಪ್ಟ್ ಅಥವಾ ಬಟನ್ ಸ್ಕ್ರಿಪ್ಟ್ ಹೊಸದನ್ನು ಕಳುಹಿಸುತ್ತದೆ. ಇಲ್ಲಿ `DrawContext` ಇಲ್ಲ; Pillow ಅಥವಾ Matplotlib ಬಳಸಿ ಚಿತ್ರಗಳನ್ನು ಮಾಡಿ ಮತ್ತು ಅವುಗಳನ್ನು ಇಮೇಜ್ ಫೈಲ್‌ಗಳಾಗಿ ಲೇಔಟ್‌ನಲ್ಲಿ ಹಾಕಿ.
- **ಫೈಲ್‌ಗಳು ಸಾಮಾನ್ಯ ಫೈಲ್‌ಗಳಾಗಿವೆ.** `FileManager` ಇಲ್ಲ: `open()`, `pathlib`, `fs` ಬಳಸಿ. Cove ನ ಫೋಲ್ಡರ್ ಫೈಲ್ಸ್ ಆ್ಯಪ್‌ನಲ್ಲಿ ನನ್ನ iPhone ನಲ್ಲಿ › Cove ಆಗಿದೆ; iCloud Drive › Cove ಕೂಡ ಕೆಲಸ ಮಾಡುತ್ತದೆ.
- **ದೋಷಗಳಿಗೆ ಕೋಡ್‌ಗಳಿವೆ.** ವಿಫಲವಾದ ಕರೆಯು `permission-denied` ಅಥವಾ `needs-foreground` ನಂತಹ `code` ನೊಂದಿಗೆ `cove.CoveError` (Node: `CoveError`) ಅನ್ನು ನೀಡುತ್ತದೆ. [ಪರಿಕಲ್ಪನೆಗಳು](concepts.md) ನೋಡಿ.

## ಪ್ರತಿಯೊಂದು API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (ಬಟನ್‌ಗಳು, ಆ್ಯಕ್ಷನ್ ಶೀಟ್) | [ui.alert](reference/ui.md#ui.alert) |
| ಟೆಕ್ಸ್ಟ್ ಫೀಲ್ಡ್‌ಗಳೊಂದಿಗೆ `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (`date`, `time`, `dateAndTime`, `countdown` ಮೋಡ್‌ಗಳು) |
| `UITable` | ಸಾಲುಗಳನ್ನು ಆಯ್ಕೆ ಮಾಡಲು [ui.pickFromList](reference/ui.md#ui.pickFromList); ಹೆಚ್ಚಿನದಕ್ಕಾಗಿ [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (ತೋರಿಸಲಾದ) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (ತೆರೆಯ ಹಿಂದೆ ಲೋಡ್ ಆದ, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; ಸಂಕ್ಷಿಪ್ತ `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); ಫೈಲ್‌ಗಳು: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), ಸಂಕ್ಷಿಪ್ತ `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` ಮತ್ತು `updateEvent` ನ `recurrence` ಮೌಲ್ಯ: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), ಮತ್ತು `getContacts` ನಲ್ಲಿ `group` |
| `ContactsContainer` | ಲಭ್ಯವಿಲ್ಲ: ಕಾಂಟ್ಯಾಕ್ಟ್‌ಗಳು ಎಲ್ಲಾ ಖಾತೆಗಳಿಂದ ಬರುತ್ತವೆ |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): ನೋಡ್‌ಗಳು `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; ಬಣ್ಣಗಳು ಮತ್ತು ಫಾಂಟ್‌ಗಳು ಲೇಔಟ್‌ನಲ್ಲಿರುವ ಮೌಲ್ಯಗಳಾಗಿವೆ |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` ಲಿಂಕ್‌ಗಳು ಮತ್ತು `cove.context` ([ಶಾರ್ಟ್‌ಕಟ್ಸ್ ಮತ್ತು ಲಿಂಕ್‌ಗಳಿಂದ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ರನ್ ಮಾಡಿ](guides/shortcuts.md) ನೋಡಿ) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) ಮತ್ತು `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` ಅಥವಾ `widget`; ನೀವೇ ರನ್ ಮಾಡಿದಾಗ `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | ಸ್ಕ್ರಿಪ್ಟ್ ಸರಳವಾಗಿ ಕೊನೆಗೊಳ್ಳುತ್ತದೆ; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove ನಲ್ಲಿರುವ ಸಾಮಾನ್ಯ ಫೈಲ್‌ಗಳು, ಜೊತೆಗೆ [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Cove ನಲ್ಲಿ ಇವುಗಳ ಅಗತ್ಯವಿಲ್ಲ, ಏಕೆಂದರೆ Python ಮತ್ತು Node ಅವುಗಳನ್ನು ಹೊಂದಿವೆ: `Request` (Requests, `fetch`), `FileManager` (ಫೈಲ್‌ಗಳು), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` ಮತ್ತು `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` ಮತ್ತು `Size`: Python ನಲ್ಲಿ Pillow ಅಥವಾ Matplotlib ನೊಂದಿಗೆ ಚಿತ್ರಿಸಿ.

## ಅಲರ್ಟ್‌ಗಳು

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

ಟೆಕ್ಸ್ಟ್ ಫೀಲ್ಡ್: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` ಪಠ್ಯವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ, ಅಥವಾ ರದ್ದು ಮಾಡಿದರೆ `None` ಹಿಂತಿರುಗಿಸುತ್ತದೆ.

## ಕ್ಯಾಲೆಂಡರ್ ಮತ್ತು ರಿಮೈಂಡರ್‌ಗಳು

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

ದಿನಾಂಕಗಳಿಲ್ಲದ `getEvents` ಇಂದಿನ ಆರಂಭದಿಂದ ಮುಂದಿನ ಏಳು ದಿನಗಳನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ದಿನಾಂಕಗಳು ಎರಡೂ ಕಡೆ ISO 8601 ಪಠ್ಯವಾಗಿರುತ್ತವೆ. ಪುನರಾವರ್ತಿತ ರಿಮೈಂಡರ್‌ಗಳನ್ನು ಇನ್ನೂ ಮಾಡಲು ಸಾಧ್ಯವಿಲ್ಲ; ಪುನರಾವರ್ತಿತ ಈವೆಂಟ್‌ಗಳನ್ನು ಮಾಡಬಹುದು (`recurrence`).

## ನೋಟಿಫಿಕೇಶನ್‌ಗಳು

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

`actions` ನಾಲ್ಕು ಬಟನ್‌ಗಳವರೆಗೆ ಸೇರಿಸುತ್ತದೆ; ನೋಟಿಫಿಕೇಶನ್ ಟ್ಯಾಪ್ ಮಾಡಿದಾಗ ರನ್ ಆಗುವ ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು `run` ಹೆಸರಿಸುತ್ತದೆ, ಮತ್ತು ಆ ಸ್ಕ್ರಿಪ್ಟ್ `cove.context` ನಲ್ಲಿ `{"source": "notification", "notification": {"id", "action"}}` ಅನ್ನು ಕಂಡುಕೊಳ್ಳುತ್ತದೆ. `url` ಬದಲಿಗೆ ಲಿಂಕ್ ಅನ್ನು ತೆರೆಯುತ್ತದೆ.

## ವಿಜೆಟ್‌ಗಳು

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

ನಂತರ ಹೋಮ್ ಸ್ಕ್ರೀನ್‌ಗೆ "Cove Script" ವಿಜೆಟ್ ಸೇರಿಸಿ, ಅದನ್ನು ಎಡಿಟ್ ಮಾಡಿ ಮತ್ತು `water` ಆಯ್ಕೆಮಾಡಿ. Scriptable ವಿಜೆಟ್ ಪ್ಯಾರಾಮೀಟರ್ ಅನ್ನು ಪಾಸ್ ಮಾಡುವಲ್ಲಿ, ಪ್ರತಿ ವಿಜೆಟ್‌ಗೆ ಬೇರೆ ವಿಜೆಟ್ id ಆಯ್ಕೆಮಾಡಿ. Cove ನಲ್ಲಿರುವ ವಿಜೆಟ್‌ಗಳು ಆ್ಯಪ್ ತೆರೆಯದೆಯೇ ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು ರನ್ ಮಾಡುವ ಬಟನ್‌ಗಳನ್ನು ಸಹ ಹೊಂದಿರಬಹುದು: [ಬಟನ್ ಇರುವ ವಾಟರ್ ವಿಜೆಟ್](guides/water-widget.md) ನೋಡಿ.

## ಶಾರ್ಟ್‌ಕಟ್ಸ್ ಮತ್ತು ಲಿಂಕ್‌ಗಳು

- Scriptable ನ "Run Script" ಕ್ರಿಯೆಯು Cove ನ **Run Python Script**, **Run Python Code** ಅಥವಾ **Run Shell Command** (`node`, bash ಮತ್ತು ಇತರವುಗಳಿಗೆ) ಆಗುತ್ತದೆ.
- `args.shortcutParameter` ಎಂಬುದು `cove.shortcuts.get_input()`, **Run Shell Command** ನ Input ಆಗುತ್ತದೆ; Python ಕ್ರಿಯೆಗಳು ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು `sys.argv` ಆಗಿ ಪಾಸ್ ಮಾಡುತ್ತವೆ.
- `Script.setShortcutOutput(value)` ಎಂಬುದು `cove.shortcuts.set_output(value=value)` ಆಗುತ್ತದೆ.
- `scriptable:///run/Name?x=1` ಎಂಬುದು `cove://run?script=Scripts/name.py&arg=1` ಆಗುತ್ತದೆ.
- `CallbackURL` ಎಂಬುದು `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` ಆಗುತ್ತದೆ, ಇದು `{status, params}` ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ.

ವಿವರಗಳು [ಶಾರ್ಟ್‌ಕಟ್ಸ್ ಮತ್ತು ಲಿಂಕ್‌ಗಳಿಂದ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ರನ್ ಮಾಡಿ](guides/shortcuts.md) ನಲ್ಲಿವೆ.

## ಸಾಧನ

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` ನಲ್ಲಿ `isDarkMode`, `isLowPowerMode`, `batteryState`, ಸ್ಕ್ರೀನ್ ಗಾತ್ರ ಮತ್ತು ಟೈಮ್ ಜೋನ್ ಕೂಡ ಇವೆ. ಭಾಷೆ ಮತ್ತು ಪ್ರದೇಶದ ಸೆಟ್ಟಿಂಗ್‌ಗಳು `cove.device.locale.get_all()` ನಲ್ಲಿವೆ. ಸಾಧನದ ಸ್ವಂತ ಹೆಸರು ಲಭ್ಯವಿಲ್ಲ.

## ಇನ್ನೂ Cove ನಲ್ಲಿಲ್ಲದವುಗಳು

- `DocumentPicker.openFolder` ಮೂಲಕ ಫೋಲ್ಡರ್ ಆಯ್ಕೆ ಮಾಡುವುದು: `data.fileImport.pick` ಮೂಲಕ ಫೈಲ್‌ಗಳನ್ನು ಆಯ್ಕೆಮಾಡಿ, ಅಥವಾ Cove ನಲ್ಲಿ ಫೋಲ್ಡರ್ ತೆರೆಯಿರಿ.
- `ContactsContainer`, ಪುನರಾವರ್ತಿತ ರಿಮೈಂಡರ್‌ಗಳು, ಲೈಬ್ರರಿಯಿಂದ ಫೋಟೋಗಳನ್ನು ತೆಗೆದುಹಾಕುವುದು.

## Cove ಏನನ್ನು ಸೇರಿಸುತ್ತದೆ

Scriptable ನಲ್ಲಿಲ್ಲದ ವಿಷಯಗಳು: ಶೇರ್-ಶೀಟ್ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳ ಜೊತೆಗೆ ಸ್ವಯಂಚಾಲಿತ Safari ಯೂಸರ್ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು (`*.user.js`) ([Safari ಮತ್ತು ಶೇರ್ ಶೀಟ್](guides/safari-and-share.md)), ಆನ್-ಡಿವೈಸ್ ಮಾಡೆಲ್ ಮತ್ತು ಆಫ್‌ಲೈನ್ ಅನುವಾದ (`ai.*`), ಲೈವ್ ಆ್ಯಕ್ಟಿವಿಟೀಸ್, Spotlight ಐಟಂಗಳು, ಅಲಾರಮ್‌ಗಳು ಮತ್ತು ಟೈಮರ್‌ಗಳು, ಹೆಲ್ತ್, ಹವಾಮಾನ, ನಕ್ಷೆಗಳು ಮತ್ತು ದಿಕ್ಕುಗಳು, Bluetooth, NFC, ಮೋಷನ್ ಮತ್ತು ಕಂಪಾಸ್, ಬಾರ್‌ಕೋಡ್ ಮತ್ತು ಡಾಕ್ಯುಮೆಂಟ್ ಸ್ಕ್ಯಾನಿಂಗ್, ಆಡಿಯೋ ಪ್ಲೇಬ್ಯಾಕ್ ಮತ್ತು ರೆಕಾರ್ಡಿಂಗ್, ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ರನ್ ಮಾಡುವ ವಿಜೆಟ್ ಬಟನ್‌ಗಳು, ಮತ್ತು ಇವೆಲ್ಲದರ ಸುತ್ತಲೂ ಪೂರ್ಣ Python, Node ಮತ್ತು Linux ಟರ್ಮಿನಲ್. [ಉಲ್ಲೇಖ](reference/index.md) ಪ್ರತಿಯೊಂದು ವಿಧಾನವನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ.

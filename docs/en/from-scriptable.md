# Coming from Scriptable

Almost every Scriptable API has a Cove SDK method with the same job, so most scripts move over by renaming calls; you can keep JavaScript (Cove Node) or switch to Python, and you also get a full terminal, npm and pip.

## The main differences

- **Two languages.** Python calls wait for their answer: `events = cove.pim.calendar.get_events()`. Node calls return Promises, as in Scriptable: `await pim.calendar.getEvents()`.
- **Plain functions, not objects.** Instead of `let a = new Alert(); a.title = ...; await a.presentAlert()`, you call one method with all its values: `cove.ui.alert(title=..., actions=[...])`.
- **Cancel is not an error.** A closed dialog or picker returns `None` (Python) or `null` (Node). Scriptable's alerts return -1.
- **Widgets are layouts.** Scriptable runs your script to draw a widget. In Cove a script sends a layout once with `extension.widget.set`, and the widget shows it until the next `set`. A refresh script or a button script sends a new one. There is no `DrawContext`; make pictures with Pillow or Matplotlib and put them in the layout as image files.
- **Files are normal files.** No `FileManager`: use `open()`, `pathlib`, `fs`. Cove's folder is On My iPhone › Cove in the Files app; iCloud Drive › Cove works too.
- **Errors have codes.** A failed call raises `cove.CoveError` (Node: `CoveError`) with `code`, such as `permission-denied` or `needs-foreground`. See [Concepts](concepts.md).

## Every API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (buttons, action sheet) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` with text fields, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (modes `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) for choosing rows; [ui.showWebPage](reference/ui.md#ui.showWebPage) for anything richer |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (shown) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (loaded out of sight, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; short `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); files: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), short `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | the `recurrence` value of `createEvent` and `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), and `group` in `getContacts` |
| `ContactsContainer` | not available: contacts come from all accounts |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): nodes `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; colors and fonts are values in the layout |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` links and `cove.context` (see [Run scripts from Shortcuts and links](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) and `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` or `widget`; `{}` when you ran it yourself |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | the script simply ends; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | normal files in iCloud Drive › Cove, plus [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Not needed in Cove, because Python and Node have them: `Request` (Requests, `fetch`), `FileManager` (files), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` and `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` and `Size`: draw with Pillow or Matplotlib in Python.

## Alerts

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

A text field: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` returns the text, or `None` on Cancel.

## Calendar and reminders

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

`getEvents` without dates returns the next seven days from the start of today. Dates are ISO 8601 text, both ways. Repeating reminders cannot be made yet; repeating events can (`recurrence`).

## Notifications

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

`actions` adds up to four buttons; `run` names a script to run when the notification is tapped, and that script finds `{"source": "notification", "notification": {"id", "action"}}` in `cove.context`. `url` opens a link instead.

## Widgets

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

Then add the "Cove Script" widget to the home screen, edit it and choose `water`. Where Scriptable passes a widget parameter, choose a different widget id per widget. Widgets in Cove can also have buttons that run a script without opening the app: see [A water widget with a button](guides/water-widget.md).

## Shortcuts and links

- Scriptable's "Run Script" action becomes Cove's **Run Python Script**, **Run Python Code** or **Run Shell Command** (for `node`, bash and others).
- `args.shortcutParameter` becomes `cove.shortcuts.get_input()`, the Input of **Run Shell Command**; Python actions pass Arguments as `sys.argv`.
- `Script.setShortcutOutput(value)` becomes `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` becomes `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` becomes `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, which returns `{status, params}`.

Details in [Run scripts from Shortcuts and links](guides/shortcuts.md).

## Device

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` also has `isDarkMode`, `isLowPowerMode`, `batteryState`, the screen size and the time zone. Language and region settings are in `cove.device.locale.get_all()`. The device's own name is not available.

## Not in Cove yet

- Choosing a folder with `DocumentPicker.openFolder`: pick files with `data.fileImport.pick`, or open the folder in Cove.
- `ContactsContainer`, repeating reminders, removing photos from the library.

## What Cove adds

Things Scriptable does not have: automatic Safari user scripts (`*.user.js`) alongside share-sheet scripts ([Safari and the Share Sheet](guides/safari-and-share.md)), the on-device model and offline translation (`ai.*`), Live Activities, Spotlight items, alarms and timers, Health, weather, maps and directions, Bluetooth, NFC, motion and compass, barcode and document scanning, audio playback and recording, widget buttons that run scripts, and a full Python, Node and Linux terminal around it all. The [reference](reference/index.md) lists every method.

# ການຍ້າຍມາຈາກ Scriptable

ເກືອບທຸກ API ຂອງ Scriptable ມີເມທອດຂອງ Cove SDK ທີ່ເຮັດໜ້າທີ່ດຽວກັນ, ດັ່ງນັ້ນສະຄຣິບສ່ວນໃຫຍ່ຈຶ່ງສາມາດຍ້າຍມາໄດ້ໂດຍການປ່ຽນຊື່ການເອີ້ນໃຊ້; ທ່ານສາມາດໃຊ້ JavaScript (Cove Node) ຕໍ່ໄປ ຫຼື ປ່ຽນໄປໃຊ້ Python, ແລະ ທ່ານຍັງໄດ້ຮັບເທີມິນັລເຕັມຮູບແບບ, npm ແລະ pip ອີກດ້ວຍ.

## ຄວາມແຕກຕ່າງຫຼັກ

- **ສອງພາສາ.** ການເອີ້ນໃຊ້ໃນ Python ຈະລໍຖ້າຄຳຕອບ: `events = cove.pim.calendar.get_events()`. ການເອີ້ນໃຊ້ໃນ Node ຈະສົ່ງຄືນ Promises, ຄືກັບໃນ Scriptable: `await pim.calendar.getEvents()`.
- **ຟັງຊັນທຳມະດາ, ບໍ່ແມ່ນອອບເຈັກ.** ແທນທີ່ຈະຂຽນ `let a = new Alert(); a.title = ...; await a.presentAlert()`, ທ່ານເອີ້ນໃຊ້ເມທອດດຽວພ້ອມຄ່າທັງໝົດຂອງມັນ: `cove.ui.alert(title=..., actions=[...])`.
- **ການຍົກເລີກບໍ່ແມ່ນຂໍ້ຜິດພາດ.** ກ່ອງໂຕ້ຕອບ ຫຼື ຕົວເລືອກທີ່ຖືກປິດຈະສົ່ງຄືນ `None` (Python) ຫຼື `null` (Node). ການແຈ້ງເຕືອນຂອງ Scriptable ຈະສົ່ງຄືນ -1.
- **ວິດເຈັດແມ່ນເລເອົ້າ.** Scriptable ຈະລັນສະຄຣິບຂອງທ່ານເພື່ອແຕ້ມວິດເຈັດ. ໃນ Cove ສະຄຣິບຈະສົ່ງເລເອົ້າຄັ້ງດຽວດ້ວຍ `extension.widget.set`, ແລະ ວິດເຈັດຈະສະແດງມັນຈົນກວ່າຈະມີການ `set` ຄັ້ງຕໍ່ໄປ. ສະຄຣິບຣີເຟຣຊ ຫຼື ສະຄຣິບປຸ່ມຈະສົ່ງອັນໃໝ່ໄປ. ບໍ່ມີ `DrawContext`; ໃຫ້ສ້າງຮູບພາບດ້ວຍ Pillow ຫຼື Matplotlib ແລ້ວໃສ່ໃນເລເອົ້າເປັນໄຟລ໌ຮູບພາບ.
- **ໄຟລ໌ແມ່ນໄຟລ໌ປົກກະຕິ.** ບໍ່ມີ `FileManager`: ໃຫ້ໃຊ້ `open()`, `pathlib`, `fs`. ໂຟນເດີຂອງ Cove ແມ່ນ On My iPhone › Cove ໃນແອັບ Files; iCloud Drive › Cove ກໍໃຊ້ໄດ້ເຊັ່ນກັນ.
- **ຂໍ້ຜິດພາດມີລະຫັດ.** ການເອີ້ນໃຊ້ທີ່ລົ້ມເຫຼວຈະເກີດ `cove.CoveError` (Node: `CoveError`) ພ້ອມ `code`, ເຊັ່ນ `permission-denied` ຫຼື `needs-foreground`. ເບິ່ງ [ແນວຄວາມຄິດ](concepts.md).

## ທຸກ API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (ປຸ່ມ, action sheet) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` ພ້ອມຊ່ອງຂໍ້ຄວາມ, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (ໂໝດ `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) ສຳລັບການເລືອກແຖວ; [ui.showWebPage](reference/ui.md#ui.showWebPage) ສຳລັບສິ່ງທີ່ຫຼາກຫຼາຍກວ່າ |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (ສະແດງຜົນ) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (ໂຫຼດລັບຫຼັງ, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; ແບບສັ້ນ `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); ໄຟລ໌: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), ແບບສັ້ນ `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | ຄ່າ `recurrence` ຂອງ `createEvent` ແລະ `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), ແລະ `group` ໃນ `getContacts` |
| `ContactsContainer` | ບໍ່ມີໃຫ້ໃຊ້: ລາຍຊື່ຜູ້ຕິດຕໍ່ມາຈາກທຸກບັນຊີ |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): ໂໜດ `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; ສີ ແລະ ຟອນແມ່ນຄ່າໃນເລເອົ້າ |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | ລິ້ງ `cove://run?script=...` ແລະ `cove.context` (ເບິ່ງ [ລັນສະຄຣິບຈາກ Shortcuts ແລະ ລິ້ງ](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) ແລະ `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` ຫຼື `widget`; `{}` ເມື່ອທ່ານລັນມັນດ້ວຍຕົນເອງ |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | ສະຄຣິບພຽງແຕ່ສິ້ນສຸດລົງ; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | ໄຟລ໌ປົກກະຕິໃນ iCloud Drive › Cove, ບວກກັບ [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

ບໍ່ຈຳເປັນຕ້ອງໃຊ້ໃນ Cove, ເພາະວ່າ Python ແລະ Node ມີຢູ່ແລ້ວ: `Request` (Requests, `fetch`), `FileManager` (ໄຟລ໌), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` ແລະ `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` ແລະ `Size`: ແຕ້ມດ້ວຍ Pillow ຫຼື Matplotlib ໃນ Python.

## ການແຈ້ງເຕືອນ (Alerts)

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

ຊ່ອງຂໍ້ຄວາມ: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` ຈະສົ່ງຄືນຂໍ້ຄວາມ, ຫຼື `None` ເມື່ອກົດຍົກເລີກ.

## ປະຕິທິນ ແລະ ການເຕືອນຄວາມຈຳ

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

`getEvents` ທີ່ບໍ່ມີວັນທີຈະສົ່ງຄືນເຈັດມື້ຕໍ່ໜ້ານັບຈາກຕົ້ນມື້ນີ້. ວັນທີແມ່ນຂໍ້ຄວາມ ISO 8601, ທັງສອງທາງ. ຍັງບໍ່ສາມາດສ້າງການເຕືອນຄວາມຈຳທີ່ຊ້ຳກັນໄດ້ເທື່ອ; ກິດຈະກຳທີ່ຊ້ຳກັນສາມາດເຮັດໄດ້ (`recurrence`).

## ການແຈ້ງເຕືອນ (Notifications)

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

`actions` ເພີ່ມປຸ່ມໄດ້ສູງສຸດສີ່ປຸ່ມ; `run` ຕັ້ງຊື່ສະຄຣິບທີ່ຈະລັນເມື່ອແຕະການແຈ້ງເຕືອນ, ແລະ ສະຄຣິບນັ້ນຈະພົບ `{"source": "notification", "notification": {"id", "action"}}` ໃນ `cove.context`. `url` ຈະເປີດລິ້ງແທນ.

## ວິດເຈັດ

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

ຈາກນັ້ນເພີ່ມວິດເຈັດ "Cove Script" ໃສ່ໜ້າຈໍຫຼັກ, ແກ້ໄຂມັນ ແລະ ເລືອກ `water`. ບ່ອນທີ່ Scriptable ສົ່ງພາຣາມິເຕີວິດເຈັດ, ໃຫ້ເລືອກ id ວິດເຈັດທີ່ແຕກຕ່າງກັນສຳລັບແຕ່ລະວິດເຈັດ. ວິດເຈັດໃນ Cove ຍັງສາມາດມີປຸ່ມທີ່ລັນສະຄຣິບໂດຍບໍ່ຕ້ອງເປີດແອັບໄດ້ອີກດ້ວຍ: ເບິ່ງ [ວິດເຈັດນ້ຳດື່ມພ້ອມປຸ່ມກົດ](guides/water-widget.md).

## Shortcuts ແລະ ລິ້ງ

- ຄຳສັ່ງ "Run Script" ຂອງ Scriptable ກາຍເປັນ **Run Python Script**, **Run Python Code** ຫຼື **Run Shell Command** ຂອງ Cove (ສຳລັບ `node`, bash ແລະ ອື່ນໆ).
- `args.shortcutParameter` ກາຍເປັນ `cove.shortcuts.get_input()`, ເຊິ່ງເປັນ Input ຂອງ **Run Shell Command**; ຄຳສັ່ງ Python ຈະສົ່ງ Arguments ເປັນ `sys.argv`.
- `Script.setShortcutOutput(value)` ກາຍເປັນ `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` ກາຍເປັນ `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` ກາຍເປັນ `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, ເຊິ່ງສົ່ງຄືນ `{status, params}`.

ລາຍລະອຽດໃນ [ລັນສະຄຣິບຈາກ Shortcuts ແລະ ລິ້ງ](guides/shortcuts.md).

## ອຸປະກອນ

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` ຍັງມີ `isDarkMode`, `isLowPowerMode`, `batteryState`, ຂະໜາດໜ້າຈໍ ແລະ ເຂດເວລາ. ການຕັ້ງຄ່າພາສາ ແລະ ພາກພື້ນແມ່ນຢູ່ໃນ `cove.device.locale.get_all()`. ຊື່ຂອງອຸປະກອນເອງແມ່ນບໍ່ມີໃຫ້ໃຊ້.

## ຍັງບໍ່ມີໃນ Cove ເທື່ອ

- ການເລືອກໂຟນເດີດ້ວຍ `DocumentPicker.openFolder`: ເລືອກໄຟລ໌ດ້ວຍ `data.fileImport.pick`, ຫຼື ເປີດໂຟນເດີໃນ Cove.
- `ContactsContainer`, ການເຕືອນຄວາມຈຳທີ່ຊ້ຳກັນ, ການລຶບຮູບພາບອອກຈາກຄັງຮູບພາບ.

## ສິ່ງທີ່ Cove ເພີ່ມເຂົ້າມາ

ສິ່ງທີ່ Scriptable ບໍ່ມີ: ສະຄຣິບຜູ້ໃຊ້ Safari ອັດຕະໂນມັດ (`*.user.js`) ຄຽງຄູ່ກັບສະຄຣິບ share-sheet ([Safari ແລະ Share Sheet](guides/safari-and-share.md)), ໂມເດວເທິງອຸປະກອນ ແລະ ການແປແບບອອບລາຍ (`ai.*`), Live Activities, ລາຍການ Spotlight, ໂມງປຸກ ແລະ ໂມງຈັບເວລາ, ສຸຂະພາບ, ສະພາບອາກາດ, ແຜນທີ່ ແລະ ການນຳທາງ, Bluetooth, NFC, ການເຄື່ອນໄຫວ ແລະ ເຂັມທິດ, ການສະແກນບາໂຄດ ແລະ ເອກະສານ, ການຫຼິ້ນ ແລະ ບັນທຶກສຽງ, ປຸ່ມວິດເຈັດທີ່ລັນສະຄຣິບ, ແລະ ເທີມິນັລ Python, Node ແລະ Linux ເຕັມຮູບແບບທີ່ອ້ອມຮອບທັງໝົດນີ້. [ເອກະສານອ້າງອີງ](reference/index.md) ໄດ້ລະບຸທຸກເມທອດໄວ້ແລ້ວ.

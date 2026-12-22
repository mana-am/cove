# Paglipat mula sa Scriptable

Halos bawat Scriptable API ay may pamamaraan sa Cove SDK na may parehong trabaho, kaya karamihan sa mga script ay maililipat sa pamamagitan ng pagpapalit ng pangalan ng mga tawag; maaari mong panatilihin ang JavaScript (Cove Node) o lumipat sa Python, at makakakuha ka rin ng kumpletong terminal, npm at pip.

## Ang mga pangunahing pagkakaiba

- **Dalawang wika.** Naghihintay ng sagot ang mga tawag sa Python: `events = cove.pim.calendar.get_events()`. Nagbabalik ng mga Promise ang mga tawag sa Node, tulad ng sa Scriptable: `await pim.calendar.getEvents()`.
- **Mga simpleng function, hindi mga object.** Sa halip na `let a = new Alert(); a.title = ...; await a.presentAlert()`, tatawag ka ng isang pamamaraan na may lahat ng value nito: `cove.ui.alert(title=..., actions=[...])`.
- **Hindi error ang pagkansela.** Ang isinarang dialog o picker ay nagbabalik ng `None` (Python) o `null` (Node). Nagbabalik ng -1 ang mga alert ng Scriptable.
- **Mga layout ang mga widget.** Pinapatakbo ng Scriptable ang iyong script upang gumuhit ng widget. Sa Cove, nagpapadala ang isang script ng layout nang isang beses gamit ang `extension.widget.set`, at ipinapakita ito ng widget hanggang sa susunod na `set`. Ang isang refresh script o button script ay nagpapadala ng bago. Walang `DrawContext`; gumawa ng mga larawan gamit ang Pillow o Matplotlib at ilagay ang mga ito sa layout bilang mga file ng larawan.
- **Mga normal na file ang mga file.** Walang `FileManager`: gamitin ang `open()`, `pathlib`, `fs`. Ang folder ng Cove ay On My iPhone › Cove sa Files app; gumagana rin ang iCloud Drive › Cove.
- **May mga code ang mga error.** Ang nabigong tawag ay naglalabas ng `cove.CoveError` (Node: `CoveError`) na may `code`, tulad ng `permission-denied` o `needs-foreground`. Tingnan ang [Mga Konsepto](concepts.md).

## Bawat API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (mga button, action sheet) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` na may mga text field, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (mga mode na `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) para sa pagpili ng mga row; [ui.showWebPage](reference/ui.md#ui.showWebPage) para sa anumang mas detalyado |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (ipinapakita) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (na-load nang hindi nakikita, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; maikling `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); mga file: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), maikling `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | ang value ng `recurrence` ng `createEvent` at `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), at `group` sa `getContacts` |
| `ContactsContainer` | hindi available: galing sa lahat ng account ang mga contact |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): mga node na `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; ang mga kulay at font ay mga value sa layout |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | mga link na `cove://run?script=...` at `cove.context` (tingnan ang [Magpatakbo ng mga script mula sa Shortcuts at mga link](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) at `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` o `widget`; `{}` kapag ikaw mismo ang nagpatakbo nito |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | kusang natatapos ang script; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | mga normal na file sa iCloud Drive › Cove, dagdag pa ang [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Hindi kailangan sa Cove, dahil mayroon na nito ang Python at Node: `Request` (Requests, `fetch`), `FileManager` (mga file), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` at `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` at `Size`: gumuhit gamit ang Pillow o Matplotlib sa Python.

## Mga Alert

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

Isang text field: ang `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` ay nagbabalik ng text, o `None` kapag kinansela.

## Kalendaryo at mga paalala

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

Ang `getEvents` nang walang mga petsa ay nagbabalik ng susunod na pitong araw mula sa simula ng araw na ito. Ang mga petsa ay ISO 8601 na text, sa parehong direksyon. Hindi pa maaaring gumawa ng mga umuulit na paalala; ang mga umuulit na kaganapan ay maaari (`recurrence`).

## Mga Notification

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

Ang `actions` ay nagdaragdag ng hanggang apat na button; ang `run` ay nagpapangalan ng script na patatakbuhin kapag na-tap ang notification, at makikita ng script na iyon ang `{"source": "notification", "notification": {"id", "action"}}` sa `cove.context`. Ang `url` ay nagbubukas ng link sa halip.

## Mga Widget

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

Pagkatapos ay idagdag ang widget na "Cove Script" sa home screen, i-edit ito at piliin ang `water`. Kung saan nagpapasa ng parameter ng widget ang Scriptable, pumili ng ibang widget id bawat widget. Ang mga widget sa Cove ay maaari ding magkaroon ng mga button na nagpapatakbo ng script nang hindi binubuksan ang app: tingnan ang [Isang water widget na may button](guides/water-widget.md).

## Shortcuts at mga link

- Ang aksyon na "Run Script" ng Scriptable ay nagiging **Run Python Script**, **Run Python Code** o **Run Shell Command** ng Cove (para sa `node`, bash at iba pa).
- Ang `args.shortcutParameter` ay nagiging `cove.shortcuts.get_input()`, ang Input ng **Run Shell Command**; ang mga aksyon sa Python ay nagpapasa ng Mga Argumento bilang `sys.argv`.
- Ang `Script.setShortcutOutput(value)` ay nagiging `cove.shortcuts.set_output(value=value)`.
- Ang `scriptable:///run/Name?x=1` ay nagiging `cove://run?script=Scripts/name.py&arg=1`.
- Ang `CallbackURL` ay nagiging `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, na nagbabalik ng `{status, params}`.

Mga detalye sa [Magpatakbo ng mga script mula sa Shortcuts at mga link](guides/shortcuts.md).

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

Mayroon ding `isDarkMode`, `isLowPowerMode`, `batteryState`, laki ng screen at time zone ang `get_info`. Ang mga setting ng wika at rehiyon ay nasa `cove.device.locale.get_all()`. Hindi available ang sariling pangalan ng device.

## Wala pa sa Cove

- Pagpili ng folder gamit ang `DocumentPicker.openFolder`: pumili ng mga file gamit ang `data.fileImport.pick`, o buksan ang folder sa Cove.
- `ContactsContainer`, mga umuulit na paalala, pag-aalis ng mga larawan mula sa library.

## Ang idinadagdag ng Cove

Mga bagay na wala sa Scriptable: mga awtomatikong user script sa Safari (`*.user.js`) kasama ng mga share-sheet script ([Safari at ang Share Sheet](guides/safari-and-share.md)), ang on-device na modelo at offline na pagsasalin (`ai.*`), Live Activities, mga item sa Spotlight, mga alarm at timer, Health, panahon, mga mapa at direksyon, Bluetooth, NFC, galaw at compass, pag-scan ng barcode at dokumento, pag-play at pag-record ng audio, mga button ng widget na nagpapatakbo ng mga script, at isang kumpletong Python, Node at Linux terminal sa paligid nito. Nakalista sa [sanggunian](reference/index.md) ang bawat pamamaraan.

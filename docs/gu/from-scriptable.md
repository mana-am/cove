# Scriptable માંથી આવવું

લગભગ દરેક Scriptable API પાસે સમાન કામ કરતી Cove SDK મેથડ છે, તેથી મોટાભાગની સ્ક્રિપ્ટ્સ ફક્ત કૉલ્સનું નામ બદલીને ખસેડી શકાય છે; તમે JavaScript (Cove Node) રાખી શકો છો અથવા Python પર સ્વિચ કરી શકો છો, અને તમને સંપૂર્ણ ટર્મિનલ, npm અને pip પણ મળે છે.

## મુખ્ય તફાવતો

- **બે ભાષાઓ.** Python કૉલ્સ તેમના જવાબની રાહ જુએ છે: `events = cove.pim.calendar.get_events()`. Node કૉલ્સ Scriptable ની જેમ Promises રિટર્ન કરે છે: `await pim.calendar.getEvents()`.
- **ઑબ્જેક્ટ્સ નહીં, સાદા ફંક્શન્સ.** `let a = new Alert(); a.title = ...; await a.presentAlert()` ને બદલે, તમે તેની બધી વેલ્યુ સાથે એક મેથડ કૉલ કરો છો: `cove.ui.alert(title=..., actions=[...])`.
- **રદ કરવું એ ભૂલ નથી.** બંધ કરેલો ડાયલૉગ અથવા પિકર `None` (Python) અથવા `null` (Node) રિટર્ન કરે છે. Scriptable ના અલર્ટ્સ -1 રિટર્ન કરે છે.
- **વિજેટ્સ લેઆઉટ છે.** Scriptable વિજેટ દોરવા માટે તમારી સ્ક્રિપ્ટ ચલાવે છે. Cove માં સ્ક્રિપ્ટ `extension.widget.set` વડે એકવાર લેઆઉટ મોકલે છે, અને વિજેટ આગામી `set` સુધી તે બતાવે છે. રિફ્રેશ સ્ક્રિપ્ટ અથવા બટન સ્ક્રિપ્ટ નવું લેઆઉટ મોકલે છે. તેમાં કોઈ `DrawContext` નથી; Pillow અથવા Matplotlib વડે ચિત્રો બનાવો અને તેમને ઇમેજ ફાઇલો તરીકે લેઆઉટમાં મૂકો.
- **ફાઇલો સામાન્ય ફાઇલો છે.** કોઈ `FileManager` નથી: `open()`, `pathlib`, `fs` નો ઉપયોગ કરો. ફાઇલ્સ ઍપમાં Cove નું ફોલ્ડર On My iPhone › Cove છે; iCloud Drive › Cove પણ કામ કરે છે.
- **ભૂલોના કોડ હોય છે.** નિષ્ફળ કૉલ `code` સાથે `cove.CoveError` (Node: `CoveError`) ઊભો કરે છે, જેમ કે `permission-denied` અથવા `needs-foreground`. જુઓ [ખ્યાલો](concepts.md).

## દરેક API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (બટનો, ઍક્શન શીટ) | [ui.alert](reference/ui.md#ui.alert) |
| ટેક્સ્ટ ફીલ્ડ્સ સાથે `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (મોડ્સ `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | પંક્તિઓ પસંદ કરવા માટે [ui.pickFromList](reference/ui.md#ui.pickFromList); વધુ સમૃદ્ધ કંઈપણ માટે [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (બતાવેલ) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (નજરથી દૂર લોડ કરેલ, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; ટૂંકું `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); ફાઇલો: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), ટૂંકું `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` અને `updateEvent` ની `recurrence` વેલ્યુ: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), અને `getContacts` માં `group` |
| `ContactsContainer` | ઉપલબ્ધ નથી: સંપર્કો બધા એકાઉન્ટ્સમાંથી આવે છે |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): નોડ્સ `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; રંગો અને ફોન્ટ્સ લેઆઉટમાં વેલ્યુ છે |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` લિંક્સ અને `cove.context` (જુઓ [શોર્ટકટ્સ અને લિંક્સમાંથી સ્ક્રિપ્ટ્સ ચલાવો](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) અને `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` અથવા `widget`; જ્યારે તમે જાતે ચલાવો ત્યારે `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | સ્ક્રિપ્ટ ફક્ત સમાપ્ત થાય છે; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove માં સામાન્ય ફાઇલો, ઉપરાંત [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Cove માં જરૂરી નથી, કારણ કે Python અને Node પાસે તે છે: `Request` (Requests, `fetch`), `FileManager` (ફાઇલો), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` અને `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` અને `Size`: Python માં Pillow અથવા Matplotlib વડે દોરો.

## અલર્ટ્સ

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

ટેક્સ્ટ ફીલ્ડ: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` ટેક્સ્ટ રિટર્ન કરે છે, અથવા રદ કરવા પર `None`.

## કેલેન્ડર અને રિમાઇન્ડર્સ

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

તારીખો વિના `getEvents` આજની શરૂઆતથી આગામી સાત દિવસ રિટર્ન કરે છે. બંને રીતે તારીખો ISO 8601 ટેક્સ્ટ છે. પુનરાવર્તિત રિમાઇન્ડર્સ હજુ બનાવી શકાતા નથી; પુનરાવર્તિત ઇવેન્ટ્સ બનાવી શકાય છે (`recurrence`).

## નોટિફિકેશન્સ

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

`actions` ચાર સુધીના બટનો ઉમેરે છે; `run` એ સ્ક્રિપ્ટનું નામ આપે છે જે નોટિફિકેશન પર ટૅપ કરવાથી ચાલે છે, અને તે સ્ક્રિપ્ટને `cove.context` માં `{"source": "notification", "notification": {"id", "action"}}` મળે છે. તેના બદલે `url` લિંક ખોલે છે.

## વિજેટ્સ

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

પછી હોમ સ્ક્રીન પર "Cove Script" વિજેટ ઉમેરો, તેને સંપાદિત કરો અને `water` પસંદ કરો. જ્યાં Scriptable વિજેટ પેરામીટર પાસ કરે છે, ત્યાં દરેક વિજેટ માટે અલગ વિજેટ id પસંદ કરો. Cove માં વિજેટ્સમાં એવા બટનો પણ હોઈ શકે છે જે ઍપ ખોલ્યા વિના સ્ક્રિપ્ટ ચલાવે છે: જુઓ [બટન સાથેનું વૉટર વિજેટ](guides/water-widget.md).

## શોર્ટકટ્સ અને લિંક્સ

- Scriptable ની "Run Script" ઍક્શન Cove ના **Run Python Script**, **Run Python Code** અથવા **Run Shell Command** (`node`, bash અને અન્ય માટે) બને છે.
- `args.shortcutParameter` એ **Run Shell Command** નું Input, `cove.shortcuts.get_input()` બને છે; Python ઍક્શન્સ Arguments ને `sys.argv` તરીકે પાસ કરે છે.
- `Script.setShortcutOutput(value)` એ `cove.shortcuts.set_output(value=value)` બને છે.
- `scriptable:///run/Name?x=1` એ `cove://run?script=Scripts/name.py&arg=1` બને છે.
- `CallbackURL` એ `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` બને છે, જે `{status, params}` રિટર્ન કરે છે.

વિગતો [શોર્ટકટ્સ અને લિંક્સમાંથી સ્ક્રિપ્ટ્સ ચલાવો](guides/shortcuts.md) માં.

## ડિવાઇસ

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` માં `isDarkMode`, `isLowPowerMode`, `batteryState`, સ્ક્રીનનું કદ અને ટાઇમ ઝોન પણ હોય છે. ભાષા અને પ્રદેશની સેટિંગ્સ `cove.device.locale.get_all()` માં હોય છે. ડિવાઇસનું પોતાનું નામ ઉપલબ્ધ નથી.

## હજુ Cove માં નથી

- `DocumentPicker.openFolder` વડે ફોલ્ડર પસંદ કરવું: `data.fileImport.pick` વડે ફાઇલો પસંદ કરો, અથવા Cove માં ફોલ્ડર ખોલો.
- `ContactsContainer`, પુનરાવર્તિત રિમાઇન્ડર્સ, લાઇબ્રેરીમાંથી ફોટા દૂર કરવા.

## Cove શું ઉમેરે છે

જે વસ્તુઓ Scriptable પાસે નથી: શેર-શીટ સ્ક્રિપ્ટ્સ સાથે ઑટોમૅટિક Safari યુઝર સ્ક્રિપ્ટ્સ (`*.user.js`) ([Safari અને શેર શીટ](guides/safari-and-share.md)), ઑન-ડિવાઇસ મૉડલ અને ઑફલાઇન અનુવાદ (`ai.*`), લાઇવ એક્ટિવિટીઝ, Spotlight આઇટમ્સ, અલાર્મ અને ટાઇમર્સ, હેલ્થ, હવામાન, નકશા અને દિશાઓ, Bluetooth, NFC, મોશન અને કંપાસ, બારકોડ અને ડૉક્યુમેન્ટ સ્કેનિંગ, ઑડિયો પ્લેબેક અને રેકોર્ડિંગ, સ્ક્રિપ્ટ્સ ચલાવતા વિજેટ બટનો, અને આ બધાની આસપાસ સંપૂર્ણ Python, Node અને Linux ટર્મિનલ. [સંદર્ભ](reference/index.md) દરેક મેથડની યાદી આપે છે.

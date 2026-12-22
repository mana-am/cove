# Scriptable-ൽ നിന്ന് വരുന്നവർക്കായി

മിക്കവാറും എല്ലാ Scriptable API-ക്കും അതേ ജോലി ചെയ്യുന്ന ഒരു Cove SDK മെത്തേഡ് ഉണ്ട്, അതിനാൽ കോളുകളുടെ പേര് മാറ്റിയാൽ മിക്ക സ്ക്രിപ്റ്റുകളും എളുപ്പത്തിൽ മാറ്റാം; നിങ്ങൾക്ക് JavaScript (Cove Node) തുടരുകയോ Python-ലേക്ക് മാറുകയോ ചെയ്യാം, കൂടാതെ പൂർണ്ണമായ ടെർമിനൽ, npm, pip എന്നിവയും ലഭിക്കും.

## പ്രധാന വ്യത്യാസങ്ങൾ

- **രണ്ട് ഭാഷകൾ.** Python കോളുകൾ ഉത്തരത്തിനായി കാത്തിരിക്കും: `events = cove.pim.calendar.get_events()`. Scriptable-ലേത് പോലെ Node കോളുകൾ Promises തിരികെ നൽകുന്നു: `await pim.calendar.getEvents()`.
- **ഒബ്ജക്റ്റുകളല്ല, സാധാരണ ഫംഗ്ഷനുകൾ.** `let a = new Alert(); a.title = ...; await a.presentAlert()` എന്നതിന് പകരം, എല്ലാ മൂല്യങ്ങളും ഉൾപ്പെടുത്തി ഒരൊറ്റ മെത്തേഡ് വിളിച്ചാൽ മതി: `cove.ui.alert(title=..., actions=[...])`.
- **Cancel എന്നത് ഒരു പിശകല്ല.** അടച്ച ഡയലോഗോ പിക്കറോ `None` (Python) അല്ലെങ്കിൽ `null` (Node) തിരികെ നൽകുന്നു. Scriptable-ലെ അലേർട്ടുകൾ -1 ആണ് തിരികെ നൽകുന്നത്.
- **വിജറ്റുകൾ ലേഔട്ടുകളാണ്.** ഒരു വിജറ്റ് വരയ്ക്കാൻ Scriptable നിങ്ങളുടെ സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുന്നു. Cove-ൽ, സ്ക്രിപ്റ്റ് `extension.widget.set` ഉപയോഗിച്ച് ഒരിക്കൽ ഒരു ലേഔട്ട് അയയ്ക്കുന്നു, അടുത്ത `set` വരെ വിജറ്റ് അത് കാണിക്കുന്നു. ഒരു റിഫ്രഷ് സ്ക്രിപ്റ്റോ ബട്ടൺ സ്ക്രിപ്റ്റോ പുതിയൊരെണ്ണം അയയ്ക്കും. `DrawContext` ഇല്ല; Pillow അല്ലെങ്കിൽ Matplotlib ഉപയോഗിച്ച് ചിത്രങ്ങൾ നിർമ്മിച്ച് ഇമേജ് ഫയലുകളായി ലേഔട്ടിൽ ചേർക്കുക.
- **ഫയലുകൾ സാധാരണ ഫയലുകളാണ്.** `FileManager` ഇല്ല: `open()`, `pathlib`, `fs` എന്നിവ ഉപയോഗിക്കുക. ഫയലുകൾ (Files) ആപ്പിൽ എന്റെ iPhone-ൽ › Cove എന്നതാണ് Cove-ന്റെ ഫോൾഡർ; iCloud Drive › Cove എന്നതും പ്രവർത്തിക്കും.
- **പിശകുകൾക്ക് കോഡുകളുണ്ട്.** പരാജയപ്പെടുന്ന ഒരു കോൾ `permission-denied` അല്ലെങ്കിൽ `needs-foreground` പോലുള്ള `code` സഹിതം `cove.CoveError` (Node: `CoveError`) നൽകുന്നു. [ആശയങ്ങൾ](concepts.md) കാണുക.

## എല്ലാ API-കളും

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (ബട്ടണുകൾ, ആക്ഷൻ ഷീറ്റ്) | [ui.alert](reference/ui.md#ui.alert) |
| ടെക്സ്റ്റ് ഫീൽഡുകളുള്ള `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (`date`, `time`, `dateAndTime`, `countdown` മോഡുകൾ) |
| `UITable` | വരികൾ തിരഞ്ഞെടുക്കാൻ [ui.pickFromList](reference/ui.md#ui.pickFromList); കൂടുതൽ സൗകര്യങ്ങൾക്ക് [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (കാണിക്കുന്നത്) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (കാണാതെ ലോഡ് ചെയ്യുന്നത്, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; ചുരുക്കരൂപം `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); ഫയലുകൾക്ക്: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), ചുരുക്കരൂപം `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent`, `updateEvent` എന്നിവയിലെ `recurrence` മൂല്യം: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), കൂടാതെ `getContacts`-ൽ `group` |
| `ContactsContainer` | ലഭ്യമല്ല: എല്ലാ അക്കൗണ്ടുകളിൽ നിന്നും കോൺടാക്റ്റുകൾ വരുന്നു |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol` എന്നീ നോഡുകൾ; നിറങ്ങളും ഫോണ്ടുകളും ലേഔട്ടിലെ മൂല്യങ്ങളാണ് |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` ലിങ്കുകളും `cove.context`-ഉം ([ഷോർട്ട്കട്ടുകളിൽ നിന്നും ലിങ്കുകളിൽ നിന്നും സ്ക്രിപ്റ്റുകൾ പ്രവർത്തിപ്പിക്കുക](guides/shortcuts.md) കാണുക) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput), `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` അല്ലെങ്കിൽ `widget`; നിങ്ങൾ സ്വയം പ്രവർത്തിപ്പിക്കുമ്പോൾ `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | സ്ക്രിപ്റ്റ് സാധാരണ പോലെ അവസാനിക്കുന്നു; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove-ലെ സാധാരണ ഫയലുകൾ, കൂടാതെ [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Python-ലും Node-ലും ഇവ ഉള്ളതിനാൽ Cove-ൽ ആവശ്യമില്ല: `Request` (Requests, `fetch`), `FileManager` (ഫയലുകൾ), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule`, `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point`, `Size`: Python-ൽ Pillow അല്ലെങ്കിൽ Matplotlib ഉപയോഗിച്ച് വരയ്ക്കുക.

## അലേർട്ടുകൾ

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

ഒരു ടെക്സ്റ്റ് ഫീൽഡ്: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` ടെക്സ്റ്റ് തിരികെ നൽകുന്നു, അല്ലെങ്കിൽ Cancel ചെയ്യുമ്പോൾ `None` നൽകുന്നു.

## കലണ്ടറും റിമൈൻഡറുകളും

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

തീയതികളില്ലാത്ത `getEvents` ഇന്നത്തെ തുടക്കം മുതൽ അടുത്ത ഏഴ് ദിവസത്തെ വിവരങ്ങൾ തിരികെ നൽകുന്നു. തീയതികൾ രണ്ട് വഴികളിലും ISO 8601 ടെക്സ്റ്റ് ആണ്. ആവർത്തിക്കുന്ന റിമൈൻഡറുകൾ ഇതുവരെ നിർമ്മിക്കാൻ കഴിയില്ല; ആവർത്തിക്കുന്ന ഇവന്റുകൾ നിർമ്മിക്കാം (`recurrence`).

## അറിയിപ്പുകൾ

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

`actions` നാല് ബട്ടണുകൾ വരെ ചേർക്കുന്നു; അറിയിപ്പിൽ ടാപ്പ് ചെയ്യുമ്പോൾ പ്രവർത്തിക്കേണ്ട സ്ക്രിപ്റ്റിന്റെ പേര് `run` നൽകുന്നു, ആ സ്ക്രിപ്റ്റിന് `cove.context`-ൽ `{"source": "notification", "notification": {"id", "action"}}` ലഭിക്കും. പകരം `url` ഒരു ലിങ്ക് തുറക്കുന്നു.

## വിജറ്റുകൾ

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

തുടർന്ന് ഹോം സ്ക്രീനിലേക്ക് "Cove Script" വിജറ്റ് ചേർക്കുക, അത് എഡിറ്റ് ചെയ്ത് `water` തിരഞ്ഞെടുക്കുക. Scriptable ഒരു വിജറ്റ് പാരാമീറ്റർ കൈമാറുന്നിടത്ത്, ഓരോ വിജറ്റിനും വ്യത്യസ്ത വിജറ്റ് id തിരഞ്ഞെടുക്കുക. ആപ്പ് തുറക്കാതെ തന്നെ സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുന്ന ബട്ടണുകളും Cove-ലെ വിജറ്റുകളിൽ ഉണ്ടാകാം: [ബട്ടണുള്ള ഒരു വാട്ടർ വിജറ്റ്](guides/water-widget.md) കാണുക.

## ഷോർട്ട്കട്ടുകളും ലിങ്കുകളും

- Scriptable-ന്റെ "Run Script" ആക്ഷൻ Cove-ൽ **Run Python Script**, **Run Python Code** അല്ലെങ്കിൽ **Run Shell Command** (`node`, bash എന്നിവയ്ക്കും മറ്റുള്ളവയ്ക്കും) ആയി മാറുന്നു.
- `args.shortcutParameter` എന്നത് `cove.shortcuts.get_input()` ആയി മാറുന്നു, അതായത് **Run Shell Command**-ന്റെ Input; Python ആക്ഷനുകൾ Arguments-നെ `sys.argv` ആയി കൈമാറുന്നു.
- `Script.setShortcutOutput(value)` എന്നത് `cove.shortcuts.set_output(value=value)` ആയി മാറുന്നു.
- `scriptable:///run/Name?x=1` എന്നത് `cove://run?script=Scripts/name.py&arg=1` ആയി മാറുന്നു.
- `CallbackURL` എന്നത് `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` ആയി മാറുന്നു, ഇത് `{status, params}` തിരികെ നൽകുന്നു.

വിശദാംശങ്ങൾക്ക് [ഷോർട്ട്കട്ടുകളിൽ നിന്നും ലിങ്കുകളിൽ നിന്നും സ്ക്രിപ്റ്റുകൾ പ്രവർത്തിപ്പിക്കുക](guides/shortcuts.md) കാണുക.

## ഉപകരണം

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info`-ൽ `isDarkMode`, `isLowPowerMode`, `batteryState`, സ്ക്രീൻ വലിപ്പം, സമയ മേഖല എന്നിവയും ഉണ്ട്. ഭാഷയും പ്രദേശവും സംബന്ധിച്ച ക്രമീകരണങ്ങൾ `cove.device.locale.get_all()`-ൽ ഉണ്ട്. ഉപകരണത്തിന്റെ സ്വന്തം പേര് ലഭ്യമല്ല.

## Cove-ൽ ഇതുവരെ ഇല്ലാത്തവ

- `DocumentPicker.openFolder` ഉപയോഗിച്ച് ഒരു ഫോൾഡർ തിരഞ്ഞെടുക്കൽ: `data.fileImport.pick` ഉപയോഗിച്ച് ഫയലുകൾ തിരഞ്ഞെടുക്കുക, അല്ലെങ്കിൽ Cove-ൽ ഫോൾഡർ തുറക്കുക.
- `ContactsContainer`, ആവർത്തിക്കുന്ന റിമൈൻഡറുകൾ, ലൈബ്രറിയിൽ നിന്ന് ഫോട്ടോകൾ നീക്കം ചെയ്യൽ.

## Cove പുതുതായി ചേർക്കുന്നവ

Scriptable-ൽ ഇല്ലാത്തവ: ഷെയർ-ഷീറ്റ് സ്ക്രിപ്റ്റുകൾക്കൊപ്പം ഓട്ടോമാറ്റിക് Safari യൂസർ സ്ക്രിപ്റ്റുകൾ (`*.user.js`) ([Safari-യും ഷെയർ ഷീറ്റും](guides/safari-and-share.md)), ഓൺ-ഡിവൈസ് മോഡലും ഓഫ്‌ലൈൻ വിവർത്തനവും (`ai.*`), ലൈവ് ആക്റ്റിവിറ്റികൾ, Spotlight ഇനങ്ങൾ, അലാറങ്ങളും ടൈമറുകളും, ആരോഗ്യം, കാലാവസ്ഥ, മാപ്പുകളും ദിശകളും, Bluetooth, NFC, മോഷനും കോമ്പസും, ബാർകോഡ്, ഡോക്യുമെന്റ് സ്കാനിംഗ്, ഓഡിയോ പ്ലേബാക്കും റെക്കോർഡിംഗും, സ്ക്രിപ്റ്റുകൾ പ്രവർത്തിപ്പിക്കുന്ന വിജറ്റ് ബട്ടണുകൾ, ഒപ്പം ഇവയ്ക്കെല്ലാം ചുറ്റും പൂർണ്ണമായ ഒരു Python, Node, Linux ടെർമിനലും. [റഫറൻസ്](reference/index.md) എല്ലാ മെത്തേഡുകളും പട്ടികപ്പെടുത്തുന്നു.

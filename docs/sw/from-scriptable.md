# Kuhamia kutoka Scriptable

Karibu kila API ya Scriptable ina mbinu ya Cove SDK yenye kazi ileile, kwa hivyo hati nyingi huhamia kwa kubadilisha majina ya miito; unaweza kuendelea kutumia JavaScript (Cove Node) au kuhamia Python, na pia unapata terminal kamili, npm na pip.

## Tofauti kuu

- **Lugha mbili.** Miito ya Python husubiri jibu lake: `events = cove.pim.calendar.get_events()`. Miito ya Node hurudisha Promises, kama katika Scriptable: `await pim.calendar.getEvents()`.
- **Kazi za kawaida, si vitu (objects).** Badala ya `let a = new Alert(); a.title = ...; await a.presentAlert()`, unaita mbinu moja yenye thamani zake zote: `cove.ui.alert(title=..., actions=[...])`.
- **Kughairi si kosa.** Kisanduku cha mazungumzo au kichaguzi kilichofungwa hurudisha `None` (Python) au `null` (Node). Arifa za Scriptable hurudisha -1.
- **Wijeti ni mipangilio (layouts).** Scriptable huendesha hati yako kuchora wijeti. Katika Cove hati hutuma mpangilio mara moja kwa `extension.widget.set`, na wijeti huuonyesha hadi `set` inayofuata. Hati ya kuonyesha upya au hati ya kitufe hutuma mpangilio mpya. Hakuna `DrawContext`; tengeneza picha kwa Pillow au Matplotlib na uziweke kwenye mpangilio kama faili za picha.
- **Faili ni faili za kawaida.** Hakuna `FileManager`: tumia `open()`, `pathlib`, `fs`. Folda ya Cove ni On My iPhone › Cove katika programu ya Files; iCloud Drive › Cove pia hufanya kazi.
- **Makosa yana misimbo.** Mwito ulioshindwa hutoa `cove.CoveError` (Node: `CoveError`) yenye `code`, kama vile `permission-denied` au `needs-foreground`. Tazama [Dhana](concepts.md).

## Kila API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (vitufe, laha ya vitendo) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` yenye sehemu za maandishi, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (hali za `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) kwa kuchagua safu; [ui.showWebPage](reference/ui.md#ui.showWebPage) kwa chochote kizito zaidi |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (inayoonyeshwa) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (iliyopakiwa bila kuonekana, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; kwa kifupi `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); faili: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), kwa kifupi `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | thamani ya `recurrence` ya `createEvent` na `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), na `group` katika `getContacts` |
| `ContactsContainer` | haipatikani: anwani zinatoka kwenye akaunti zote |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): nodi `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; rangi na fonti ni thamani katika mpangilio |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | viungo vya `cove://run?script=...` na `cove.context` (tazama [Endesha hati kutoka Shortcuts na viungo](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) na `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` au `widget`; `{}` ulipoiendesha mwenyewe |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | hati humalizika tu; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | faili za kawaida katika iCloud Drive › Cove, pamoja na [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Hazihitajiki katika Cove, kwa sababu Python na Node zinazo: `Request` (Requests, `fetch`), `FileManager` (faili), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` na `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` na `Size`: chora kwa Pillow au Matplotlib katika Python.

## Arifa (Alerts)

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

Sehemu ya maandishi: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` hurudisha maandishi, au `None` ukighairi.

## Kalenda na vikumbusho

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

`getEvents` bila tarehe hurudisha siku saba zijazo kuanzia mwanzo wa leo. Tarehe ni maandishi ya ISO 8601, pande zote mbili. Vikumbusho vinavyojirudia haviwezi kutengenezwa bado; matukio yanayojirudia yanaweza (`recurrence`).

## Arifa (Notifications)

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

`actions` huongeza hadi vitufe vinne; `run` hutaja hati ya kuendesha arifa inapoguswa, na hati hiyo hupata `{"source": "notification", "notification": {"id", "action"}}` katika `cove.context`. `url` hufungua kiungo badala yake.

## Wijeti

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

Kisha ongeza wijeti ya "Cove Script" kwenye skrini ya nyumbani, ihariri na uchague `water`. Pale ambapo Scriptable hupitisha kigezo cha wijeti, chagua kitambulisho tofauti cha wijeti kwa kila wijeti. Wijeti katika Cove pia zinaweza kuwa na vitufe vinavyoendesha hati bila kufungua programu: tazama [Wijeti ya maji yenye kitufe](guides/water-widget.md).

## Shortcuts na viungo

- Kitendo cha "Run Script" cha Scriptable kinakuwa **Run Python Script**, **Run Python Code** au **Run Shell Command** ya Cove (kwa `node`, bash na nyinginezo).
- `args.shortcutParameter` inakuwa `cove.shortcuts.get_input()`, ambayo ni Input ya **Run Shell Command**; vitendo vya Python hupitisha Arguments kama `sys.argv`.
- `Script.setShortcutOutput(value)` inakuwa `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` inakuwa `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` inakuwa `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, ambayo hurudisha `{status, params}`.

Maelezo zaidi katika [Endesha hati kutoka Shortcuts na viungo](guides/shortcuts.md).

## Kifaa

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` pia ina `isDarkMode`, `isLowPowerMode`, `batteryState`, ukubwa wa skrini na saa za eneo. Mipangilio ya lugha na eneo iko katika `cove.device.locale.get_all()`. Jina la kifaa chenyewe halipatikani.

## Bado haipo katika Cove

- Kuchagua folda kwa `DocumentPicker.openFolder`: chagua faili kwa `data.fileImport.pick`, au fungua folda katika Cove.
- `ContactsContainer`, vikumbusho vinavyojirudia, kuondoa picha kutoka kwenye maktaba.

## Kile ambacho Cove inaongeza

Mambo ambayo Scriptable haina: hati za mtumiaji za Safari za kiotomatiki (`*.user.js`) pamoja na hati za laha ya kushiriki ([Safari na Laha ya Kushiriki](guides/safari-and-share.md)), muundo wa kwenye kifaa na tafsiri ya nje ya mtandao (`ai.*`), Live Activities, vipengee vya Spotlight, kengele na vipima muda, Afya, hali ya hewa, ramani na maelekezo, Bluetooth, NFC, mwendo na dira, uchanganuzi wa msimbopau na hati, uchezaji na urekodi wa sauti, vitufe vya wijeti vinavyoendesha hati, na terminal kamili ya Python, Node na Linux kuizunguka yote. [Rejea](reference/index.md) inaorodhesha kila mbinu.

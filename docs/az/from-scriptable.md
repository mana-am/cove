# Scriptable-dan keçid

Demək olar ki, hər bir Scriptable API-sinin eyni işi görən Cove SDK metodu var, buna görə də əksər skriptlər sadəcə çağırışların adını dəyişməklə köçürülür; JavaScript (Cove Node) istifadə etməyə davam edə və ya Python-a keçə bilərsiniz, üstəlik tam terminal, npm və pip əldə edirsiniz.

## Əsas fərqlər

- **İki dil.** Python çağırışları cavabı gözləyir: `events = cove.pim.calendar.get_events()`. Node çağırışları isə Scriptable-da olduğu kimi Promise qaytarır: `await pim.calendar.getEvents()`.
- **Obyektlər əvəzinə sadə funksiyalar.** `let a = new Alert(); a.title = ...; await a.presentAlert()` əvəzinə bütün dəyərlərlə bir metod çağırırsınız: `cove.ui.alert(title=..., actions=[...])`.
- **Ləğv etmək xəta deyil.** Bağlanmış dialoq və ya seçici `None` (Python) və ya `null` (Node) qaytarır. Scriptable xəbərdarlıqları -1 qaytarır.
- **Vidcetlər tərtibatdır.** Scriptable vidceti çəkmək üçün skriptinizi işə salır. Cove-da skript `extension.widget.set` ilə tərtibatı bir dəfə göndərir və vidcet növbəti `set`-ə qədər onu göstərir. Yeniləmə skripti və ya düymə skripti yenisini göndərir. `DrawContext` yoxdur; şəkilləri Pillow və ya Matplotlib ilə hazırlayıb tərtibata şəkil faylları kimi əlavə edin.
- **Fayllar adi fayllardır.** `FileManager` yoxdur: `open()`, `pathlib`, `fs` istifadə edin. Cove-un qovluğu Fayllar tətbiqində Mənim iPhone-um › Cove ünvanındadır; iCloud Drive › Cove da işləyir.
- **Xətaların kodları var.** Uğursuz çağırış `permission-denied` və ya `needs-foreground` kimi `code` ilə `cove.CoveError` (Node: `CoveError`) xətası verir. Baxın: [Konsepsiyalar](concepts.md).

## Hər bir API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (düymələr, əməliyyat vərəqi) | [ui.alert](reference/ui.md#ui.alert) |
| Mətn sahəli `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (`date`, `time`, `dateAndTime`, `countdown` rejimləri) |
| `UITable` | sətirləri seçmək üçün [ui.pickFromList](reference/ui.md#ui.pickFromList); daha zəngin interfeys üçün [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (göstərilən) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (arxa planda yüklənən, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; qısa: `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); fayllar: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), qısa: `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` və `updateEvent`-in `recurrence` dəyəri: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups) və `getContacts`-da `group` |
| `ContactsContainer` | mövcud deyil: kontaktlar bütün hesablardan gəlir |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol` düyünləri; rənglər və şriftlər tərtibatdakı dəyərlərdir |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` keçidləri və `cove.context` (baxın: [Qısa Yollar və keçidlərdən skriptləri işə salmaq](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) və `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` və ya `widget`; özünüz işə saldıqda `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | skript sadəcə bitir; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove-dakı adi fayllar, üstəlik [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Cove-da lazım deyil, çünki Python və Node-da bunlar var: `Request` (Requests, `fetch`), `FileManager` (fayllar), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` və `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` və `Size`: Python-da Pillow və ya Matplotlib ilə çəkin.

## Xəbərdarlıqlar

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

Mətn sahəsi: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` mətni, Ləğv etdikdə isə `None` qaytarır.

## Təqvim və xatırlatmalar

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

Tarixsiz `getEvents` bu günün başlanğıcından etibarən növbəti yeddi günü qaytarır. Tarixlər hər iki tərəfdə ISO 8601 mətnidir. Təkrarlanan xatırlatmalar hələ yaradıla bilməz; təkrarlanan tədbirlər isə yaradıla bilər (`recurrence`).

## Bildirişlər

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

`actions` dördə qədər düymə əlavə edir; `run` bildirişə toxunduqda işə salınacaq skriptin adını göstərir və həmin skript `cove.context` daxilində `{"source": "notification", "notification": {"id", "action"}}` tapır. `url` isə bunun əvəzinə keçid açır.

## Vidcetlər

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

Sonra əsas ekrana "Cove Script" vidcetini əlavə edin, onu redaktə edin və `water` seçin. Scriptable vidcet parametri ötürdüyü yerdə, hər vidcet üçün fərqli vidcet id-si seçin. Cove-dakı vidcetlərdə tətbiqi açmadan skripti işə salan düymələr də ola bilər: baxın [Düyməli su vidceti](guides/water-widget.md).

## Qısa Yollar və keçidlər

- Scriptable-ın "Run Script" əməliyyatı Cove-un **Run Python Script**, **Run Python Code** və ya **Run Shell Command** (`node`, bash və digərləri üçün) əməliyyatına çevrilir.
- `args.shortcutParameter` `cove.shortcuts.get_input()`-a — **Run Shell Command** əməliyyatının Input dəyərinə çevrilir; Python əməliyyatları Arqumentləri `sys.argv` kimi ötürür.
- `Script.setShortcutOutput(value)` `cove.shortcuts.set_output(value=value)` olur.
- `scriptable:///run/Name?x=1` `cove://run?script=Scripts/name.py&arg=1` olur.
- `CallbackURL` `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` olur və `{status, params}` qaytarır.

Təfərrüatlar [Qısa Yollar və keçidlərdən skriptləri işə salmaq](guides/shortcuts.md) bölməsindədir.

## Cihaz

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` həmçinin `isDarkMode`, `isLowPowerMode`, `batteryState`, ekran ölçüsü və saat qurşağını ehtiva edir. Dil və region ayarları `cove.device.locale.get_all()` daxilindədir. Cihazın öz adı mövcud deyil.

## Hələ Cove-da olmayanlar

- `DocumentPicker.openFolder` ilə qovluq seçmək: faylları `data.fileImport.pick` ilə seçin və ya qovluğu Cove-da açın.
- `ContactsContainer`, təkrarlanan xatırlatmalar, kitabxanadan fotoları silmək.

## Cove-un əlavə etdikləri

Scriptable-da olmayanlar: paylaşma vərəqi skriptləri ilə yanaşı avtomatik Safari istifadəçi skriptləri (`*.user.js`) ([Safari və Paylaşma Vərəqi](guides/safari-and-share.md)), cihazdaxili model və oflayn tərcümə (`ai.*`), Canlı Fəaliyyətlər, Spotlight elementləri, zəngli saatlar və taymerlər, Sağlamlıq, hava, xəritələr və istiqamətlər, Bluetooth, NFC, hərəkət və kompas, barkod və sənəd skan edilməsi, audio oxutma və yazma, skriptləri işə salan vidcet düymələri və bütün bunların ətrafında tam Python, Node və Linux terminalı. [İstinad](reference/index.md) bütün metodları sadalayır.

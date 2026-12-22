# Scriptable’dan oʻtish

Deyarli har bir Scriptable API’si uchun xuddi shu vazifani bajaradigan Cove SDK metodi mavjud, shuning uchun koʻpchilik skriptlar chaqiruvlar nomini oʻzgartirish orqali koʻchiriladi; siz JavaScript’da (Cove Node) qolishingiz yoki Python’ga oʻtishingiz mumkin, shuningdek toʻliq terminal, npm va pip’ga ham ega boʻlasiz.

## Asosiy farqlar

- **Ikki xil til.** Python chaqiruvlari javobni kutadi: `events = cove.pim.calendar.get_events()`. Node chaqiruvlari Scriptable’dagidek Promise qaytaradi: `await pim.calendar.getEvents()`.
- **Obyektlar emas, oddiy funksiyalar.** `let a = new Alert(); a.title = ...; await a.presentAlert()` oʻrniga barcha qiymatlar bilan bitta metodni chaqirasiz: `cove.ui.alert(title=..., actions=[...])`.
- **Bekor qilish xato emas.** Yopilgan muloqot oynasi yoki tanlagich `None` (Python) yoki `null` (Node) qaytaradi. Scriptable’dagi ogohlantirishlar -1 qaytaradi.
- **Vidjetlar — bu maketlar.** Scriptable vidjetni chizish uchun skriptingizni ishga tushiradi. Cove’da skript `extension.widget.set` orqali maketni bir marta yuboradi va vidjet uni keyingi `set` chaqiruvigacha koʻrsatib turadi. Yangilash skripti yoki tugma skripti yangi maket yuboradi. `DrawContext` yoʻq; rasmlarni Pillow yoki Matplotlib yordamida yarating va ularni maketga rasm fayllari sifatida joylashtiring.
- **Fayllar — oddiy fayllar.** `FileManager` yoʻq: `open()`, `pathlib`, `fs` ishlating. Cove papkasi Fayllar ilovasida iPhone’imda › Cove manzilida joylashgan; iCloud Drive › Cove ham ishlaydi.
- **Xatolarda kodlar bor.** Muvaffaqiyatsiz chaqiruv `permission-denied` yoki `needs-foreground` kabi `code` bilan `cove.CoveError` (Node: `CoveError`) xatosini chiqaradi. [Tushunchalar](concepts.md) boʻlimiga qarang.

## Barcha API’lar

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (tugmalar, amallar varagʻi) | [ui.alert](reference/ui.md#ui.alert) |
| Matn maydonli `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (`date`, `time`, `dateAndTime`, `countdown` rejimlari) |
| `UITable` | Qatorlarni tanlash uchun [ui.pickFromList](reference/ui.md#ui.pickFromList); boyroq interfeys uchun [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (koʻrsatilgan) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (koʻrinmas holda yuklangan, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; qisqacha `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); fayllar: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), qisqacha `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` va `updateEvent` ning `recurrence` qiymati: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), va `getContacts` ichida `group` |
| `ContactsContainer` | mavjud emas: kontaktlar barcha hisoblardan olinadi |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): tugunlar `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; ranglar va shriftlar maketdagi qiymatlardir |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` havolalari va `cove.context` ([Tezkor buyruqlar va havolalardan skriptlarni ishga tushirish](guides/shortcuts.md) boʻlimiga qarang) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) va `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` yoki `widget`; oʻzingiz ishga tushirganingizda `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | skript shunchaki tugaydi; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove ichidagi oddiy fayllar, shuningdek [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Cove’da kerak emas, chunki Python va Node’da ular mavjud: `Request` (Requests, `fetch`), `FileManager` (fayllar), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` va `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` va `Size`: Python’da Pillow yoki Matplotlib bilan chizing.

## Ogohlantirishlar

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

Matn maydoni: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` matnni yoki Bekor qilish bosilganda `None` qaytaradi.

## Taqvim va eslatmalar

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

Sanalarsiz `getEvents` bugungi kun boshidan keyingi yetti kunni qaytaradi. Sanalar ikkala yoʻnalishda ham ISO 8601 matni koʻrinishida boʻladi. Takrorlanuvchi eslatmalarni hali yaratib boʻlmaydi; takrorlanuvchi tadbirlarni esa yaratish mumkin (`recurrence`).

## Bildirishnomalar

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

`actions` toʻrttagacha tugma qoʻshadi; `run` bildirishnoma bosilganda ishga tushadigan skript nomini belgilaydi va oʻsha skript `cove.context` ichida `{"source": "notification", "notification": {"id", "action"}}` ni topadi. `url` esa buning oʻrniga havolani ochadi.

## Vidjetlar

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

Soʻngra bosh ekranga "Cove Script" vidjetini qoʻshing, uni tahrirlang va `water` ni tanlang. Scriptable vidjet parametrini uzatadigan joyda, har bir vidjet uchun boshqa vidjet identifikatorini tanlang. Cove’dagi vidjetlarda ilovani ochmasdan skriptni ishga tushiradigan tugmalar ham boʻlishi mumkin: [Tugmali suv vidjeti](guides/water-widget.md) boʻlimiga qarang.

## Tezkor buyruqlar va havolalar

- Scriptable’ning "Run Script" amali Cove’da **Run Python Script**, **Run Python Code** yoki **Run Shell Command** (`node`, bash va boshqalar uchun) boʻladi.
- `args.shortcutParameter` esa `cove.shortcuts.get_input()`, yaʼni **Run Shell Command** ning kirish qiymati boʻladi; Python amallari argumentlarni `sys.argv` sifatida uzatadi.
- `Script.setShortcutOutput(value)` esa `cove.shortcuts.set_output(value=value)` boʻladi.
- `scriptable:///run/Name?x=1` esa `cove://run?script=Scripts/name.py&arg=1` boʻladi.
- `CallbackURL` esa `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` boʻlib, `{status, params}` qaytaradi.

Batafsil maʼlumot [Tezkor buyruqlar va havolalardan skriptlarni ishga tushirish](guides/shortcuts.md) boʻlimida.

## Qurilma

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` tarkibida `isDarkMode`, `isLowPowerMode`, `batteryState`, ekran oʻlchami va vaqt mintaqasi ham bor. Til va mintaqa sozlamalari `cove.device.locale.get_all()` ichida. Qurilmaning oʻz nomi mavjud emas.

## Hali Cove’da yoʻq

- `DocumentPicker.openFolder` bilan papka tanlash: fayllarni `data.fileImport.pick` bilan tanlang yoki papkani Cove’da oching.
- `ContactsContainer`, takrorlanuvchi eslatmalar, kutubxonadan suratlarni oʻchirish.

## Cove nimalarni qoʻshadi

Scriptable’da yoʻq narsalar: ulashish varagʻi skriptlari bilan birga avtomatik Safari foydalanuvchi skriptlari (`*.user.js`) ([Safari va Ulashish varagʻi](guides/safari-and-share.md)), qurilmadagi model va oflayn tarjima (`ai.*`), Live Activities, Spotlight elementlari, budilniklar va taymerlar, Salomatlik, ob-havo, xaritalar va yoʻnalishlar, Bluetooth, NFC, harakat va kompas, shtrix-kod va hujjatlarni skanerlash, audio ijro etish va yozib olish, skriptlarni ishga tushiradigan vidjet tugmalari va bularning barchasini oʻrab turgan toʻliq Python, Node va Linux terminali. [Maʼlumotnoma](reference/index.md) har bir metodni sanab oʻtadi.

# Beralih daripada Scriptable

Hampir setiap API Scriptable mempunyai kaedah Cove SDK dengan tugas yang sama, jadi kebanyakan skrip boleh dipindahkan dengan menamakan semula panggilan; anda boleh mengekalkan JavaScript (Cove Node) atau bertukar kepada Python, dan anda juga mendapat terminal penuh, npm dan pip.

## Perbezaan utama

- **Dua bahasa.** Panggilan Python menunggu jawapannya: `events = cove.pim.calendar.get_events()`. Panggilan Node mengembalikan Promise, seperti dalam Scriptable: `await pim.calendar.getEvents()`.
- **Fungsi biasa, bukan objek.** Daripada `let a = new Alert(); a.title = ...; await a.presentAlert()`, anda memanggil satu kaedah dengan semua nilainya: `cove.ui.alert(title=..., actions=[...])`.
- **Batal bukanlah ralat.** Dialog atau pemilih yang ditutup mengembalikan `None` (Python) atau `null` (Node). Makluman Scriptable mengembalikan -1.
- **Widget ialah reka letak.** Scriptable menjalankan skrip anda untuk melukis widget. Dalam Cove, skrip menghantar reka letak sekali dengan `extension.widget.set`, dan widget memaparkannya sehingga `set` seterusnya. Skrip segar semula atau skrip butang menghantar yang baharu. Tiada `DrawContext`; hasilkan gambar dengan Pillow atau Matplotlib dan letakkannya dalam reka letak sebagai fail imej.
- **Fail ialah fail biasa.** Tiada `FileManager`: gunakan `open()`, `pathlib`, `fs`. Folder Cove ialah Pada iPhone Saya › Cove dalam app Fail; iCloud Drive › Cove juga berfungsi.
- **Ralat mempunyai kod.** Panggilan yang gagal membangkitkan `cove.CoveError` (Node: `CoveError`) dengan `code`, seperti `permission-denied` atau `needs-foreground`. Lihat [Konsep](concepts.md).

## Setiap API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (butang, helaian tindakan) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` dengan medan teks, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (mod `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) untuk memilih baris; [ui.showWebPage](reference/ui.md#ui.showWebPage) untuk apa-apa yang lebih kaya |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (dipaparkan) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (dimuatkan di luar pandangan, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; ringkasnya `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); fail: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), ringkasnya `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | nilai `recurrence` bagi `createEvent` dan `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), dan `group` dalam `getContacts` |
| `ContactsContainer` | tidak tersedia: kenalan datang daripada semua akaun |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): nod `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; warna dan fon ialah nilai dalam reka letak |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | pautan `cove://run?script=...` dan `cove.context` (lihat [Jalankan skrip daripada Pintasan dan pautan](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) dan `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` atau `widget`; `{}` apabila anda menjalankannya sendiri |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | skrip tamat begitu sahaja; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | fail biasa dalam iCloud Drive › Cove, serta [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Tidak diperlukan dalam Cove, kerana Python dan Node sudah menyediakannya: `Request` (Requests, `fetch`), `FileManager` (fail), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` dan `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` dan `Size`: lukis dengan Pillow atau Matplotlib dalam Python.

## Makluman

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

Medan teks: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` mengembalikan teks, atau `None` apabila dibatalkan.

## Kalendar dan peringatan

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

`getEvents` tanpa tarikh mengembalikan tujuh hari berikutnya dari awal hari ini. Tarikh ialah teks ISO 8601, kedua-dua arah. Peringatan berulang belum boleh dibuat lagi; acara berulang boleh (`recurrence`).

## Pemberitahuan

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

`actions` menambah sehingga empat butang; `run` menamakan skrip untuk dijalankan apabila pemberitahuan diketik, dan skrip itu mendapati `{"source": "notification", "notification": {"id", "action"}}` dalam `cove.context`. `url` pula membuka pautan.

## Widget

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

Kemudian tambahkan widget "Cove Script" ke skrin utama, edit dan pilih `water`. Di tempat Scriptable menghantar parameter widget, pilih id widget yang berbeza bagi setiap widget. Widget dalam Cove juga boleh mempunyai butang yang menjalankan skrip tanpa membuka app: lihat [Widget air dengan butang](guides/water-widget.md).

## Pintasan dan pautan

- Tindakan "Run Script" Scriptable menjadi **Run Python Script**, **Run Python Code** atau **Run Shell Command** milik Cove (untuk `node`, bash dan lain-lain).
- `args.shortcutParameter` menjadi `cove.shortcuts.get_input()`, iaitu Input bagi **Run Shell Command**; tindakan Python menghantar Arguments sebagai `sys.argv`.
- `Script.setShortcutOutput(value)` menjadi `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` menjadi `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` menjadi `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, yang mengembalikan `{status, params}`.

Butiran lanjut dalam [Jalankan skrip daripada Pintasan dan pautan](guides/shortcuts.md).

## Peranti

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` juga mempunyai `isDarkMode`, `isLowPowerMode`, `batteryState`, saiz skrin dan zon waktu. Tetapan bahasa dan rantau ada dalam `cove.device.locale.get_all()`. Nama peranti itu sendiri tidak tersedia.

## Belum ada dalam Cove lagi

- Memilih folder dengan `DocumentPicker.openFolder`: pilih fail dengan `data.fileImport.pick`, atau buka folder dalam Cove.
- `ContactsContainer`, peringatan berulang, membuang foto daripada pustaka.

## Apa yang ditambah oleh Cove

Perkara yang tiada pada Scriptable: skrip pengguna Safari automatik (`*.user.js`) bersama skrip helaian kongsi ([Safari dan Helaian Kongsi](guides/safari-and-share.md)), model pada peranti dan terjemahan luar talian (`ai.*`), Aktiviti Langsung, item Spotlight, penggera dan pemasa, Kesihatan, cuaca, peta dan arah, Bluetooth, NFC, gerakan dan kompas, pengimbasan kod bar dan dokumen, main balik dan rakaman audio, butang widget yang menjalankan skrip, serta terminal Python, Node dan Linux penuh di sekelilingnya. [Rujukan](reference/index.md) menyenaraikan setiap kaedah.

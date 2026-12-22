# Beralih dari Scriptable

Hampir setiap API Scriptable memiliki metode Cove SDK dengan fungsi yang sama, sehingga sebagian besar skrip dapat dipindahkan hanya dengan mengganti nama panggilan; Anda dapat tetap menggunakan JavaScript (Cove Node) atau beralih ke Python, serta mendapatkan terminal lengkap, npm, dan pip.

## Perbedaan utama

- **Dua bahasa.** Panggilan Python menunggu jawabannya: `events = cove.pim.calendar.get_events()`. Panggilan Node mengembalikan Promise, seperti di Scriptable: `await pim.calendar.getEvents()`.
- **Fungsi biasa, bukan objek.** Alih-alih `let a = new Alert(); a.title = ...; await a.presentAlert()`, Anda memanggil satu metode dengan semua nilainya: `cove.ui.alert(title=..., actions=[...])`.
- **Batal bukanlah kesalahan.** Dialog atau pemilih yang ditutup mengembalikan `None` (Python) atau `null` (Node). Peringatan Scriptable mengembalikan -1.
- **Widget adalah tata letak.** Scriptable menjalankan skrip Anda untuk menggambar widget. Di Cove, skrip mengirimkan tata letak sekali dengan `extension.widget.set`, dan widget menampilkannya hingga `set` berikutnya. Skrip penyegaran atau skrip tombol mengirimkan tata letak baru. Tidak ada `DrawContext`; buat gambar dengan Pillow atau Matplotlib dan masukkan ke dalam tata letak sebagai file gambar.
- **File adalah file biasa.** Tidak ada `FileManager`: gunakan `open()`, `pathlib`, `fs`. Folder Cove adalah Di iPhone Saya › Cove di aplikasi File; iCloud Drive › Cove juga berfungsi.
- **Kesalahan memiliki kode.** Panggilan yang gagal memunculkan `cove.CoveError` (Node: `CoveError`) dengan `code`, seperti `permission-denied` atau `needs-foreground`. Lihat [Konsep](concepts.md).

## Setiap API

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (tombol, lembar tindakan) | [ui.alert](reference/ui.md#ui.alert) |
| `Alert` dengan bidang teks, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (mode `date`, `time`, `dateAndTime`, `countdown`) |
| `UITable` | [ui.pickFromList](reference/ui.md#ui.pickFromList) untuk memilih baris; [ui.showWebPage](reference/ui.md#ui.showWebPage) untuk yang lebih kaya |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (ditampilkan) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (dimuat di luar layar, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; singkat `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); file: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), singkat `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | nilai `recurrence` dari `createEvent` dan `updateEvent`: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups), dan `group` di `getContacts` |
| `ContactsContainer` | tidak tersedia: kontak berasal dari semua akun |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): node `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol`; warna dan font adalah nilai dalam tata letak |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | tautan `cove://run?script=...` dan `cove.context` (lihat [Jalankan skrip dari Pintasan dan tautan](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) dan `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` atau `widget`; `{}` saat Anda menjalankannya sendiri |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | skrip langsung berakhir; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | file biasa di iCloud Drive › Cove, plus [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Tidak diperlukan di Cove, karena Python dan Node sudah memilikinya: `Request` (Requests, `fetch`), `FileManager` (file), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule`, dan `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point`, dan `Size`: gambar dengan Pillow atau Matplotlib di Python.

## Peringatan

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

Bidang teks: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` mengembalikan teks, atau `None` saat Batal.

## Kalender dan pengingat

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

`getEvents` tanpa tanggal mengembalikan tujuh hari ke depan mulai dari awal hari ini. Tanggal berupa teks ISO 8601, dua arah. Pengingat berulang belum dapat dibuat; acara berulang sudah bisa (`recurrence`).

## Notifikasi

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

`actions` menambahkan hingga empat tombol; `run` menamai skrip yang akan dijalankan saat notifikasi diketuk, dan skrip tersebut menemukan `{"source": "notification", "notification": {"id", "action"}}` di `cove.context`. `url` membuka tautan sebagai gantinya.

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

Lalu tambahkan widget "Cove Script" ke layar utama, edit, dan pilih `water`. Di tempat Scriptable meneruskan parameter widget, pilih id widget yang berbeda per widget. Widget di Cove juga dapat memiliki tombol yang menjalankan skrip tanpa membuka aplikasi: lihat [Widget air dengan tombol](guides/water-widget.md).

## Pintasan dan tautan

- Tindakan "Run Script" Scriptable menjadi **Run Python Script**, **Run Python Code**, atau **Run Shell Command** milik Cove (untuk `node`, bash, dan lainnya).
- `args.shortcutParameter` menjadi `cove.shortcuts.get_input()`, Input dari **Run Shell Command**; tindakan Python meneruskan Argumen sebagai `sys.argv`.
- `Script.setShortcutOutput(value)` menjadi `cove.shortcuts.set_output(value=value)`.
- `scriptable:///run/Name?x=1` menjadi `cove://run?script=Scripts/name.py&arg=1`.
- `CallbackURL` menjadi `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})`, yang mengembalikan `{status, params}`.

Detailnya ada di [Jalankan skrip dari Pintasan dan tautan](guides/shortcuts.md).

## Perangkat

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` juga memiliki `isDarkMode`, `isLowPowerMode`, `batteryState`, ukuran layar, dan zona waktu. Pengaturan bahasa dan wilayah ada di `cove.device.locale.get_all()`. Nama perangkat itu sendiri tidak tersedia.

## Belum ada di Cove

- Memilih folder dengan `DocumentPicker.openFolder`: pilih file dengan `data.fileImport.pick`, atau buka folder di Cove.
- `ContactsContainer`, pengingat berulang, menghapus foto dari perpustakaan.

## Apa yang ditambahkan Cove

Hal-hal yang tidak dimiliki Scriptable: skrip pengguna Safari otomatis (`*.user.js`) bersama skrip lembar berbagi ([Safari dan Lembar Berbagi](guides/safari-and-share.md)), model di perangkat dan terjemahan offline (`ai.*`), Aktivitas Langsung, item Spotlight, alarm dan pengatur waktu, Kesehatan, cuaca, peta dan petunjuk arah, Bluetooth, NFC, gerakan dan kompas, pemindaian kode batang dan dokumen, pemutaran dan perekaman audio, tombol widget yang menjalankan skrip, serta terminal Python, Node, dan Linux lengkap di sekitarnya. [Referensi](reference/index.md) mencantumkan setiap metode.

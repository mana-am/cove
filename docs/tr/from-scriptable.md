# Scriptable'dan geçiş

Neredeyse her Scriptable API'sinin aynı işi yapan bir Cove SDK yöntemi vardır; bu nedenle çoğu betik yalnızca çağrı adları değiştirilerek taşınabilir. JavaScript'i (Cove Node) kullanmaya devam edebilir veya Python'a geçebilirsiniz; ayrıca tam bir terminal, npm ve pip de elde edersiniz.

## Temel farklar

- **İki dil.** Python çağrıları yanıtlarını bekler: `events = cove.pim.calendar.get_events()`. Node çağrıları ise Scriptable'da olduğu gibi Promise döndürür: `await pim.calendar.getEvents()`.
- **Nesneler yerine yalın işlevler.** `let a = new Alert(); a.title = ...; await a.presentAlert()` yerine tüm değerleriyle tek bir yöntem çağırırsınız: `cove.ui.alert(title=..., actions=[...])`.
- **İptal bir hata değildir.** Kapatılan bir iletişim kutusu veya seçici `None` (Python) ya da `null` (Node) döndürür. Scriptable uyarıları -1 döndürür.
- **Araç takımları düzenlerden oluşur.** Scriptable bir araç takımı çizmek için betiğinizi çalıştırır. Cove'da ise bir betik `extension.widget.set` ile bir düzeni tek seferde gönderir ve araç takımı bir sonraki `set` çağrısına kadar bunu gösterir. Yenileme betiği veya düğme betiği yeni bir düzen gönderir. `DrawContext` yoktur; görselleri Pillow veya Matplotlib ile oluşturup düzene görüntü dosyası olarak eklersiniz.
- **Dosyalar normal dosyalardır.** `FileManager` yoktur: `open()`, `pathlib`, `fs` kullanın. Cove'un klasörü Dosyalar uygulamasında iPhone'umda › Cove konumundadır; iCloud Drive › Cove da çalışır.
- **Hataların kodları vardır.** Başarısız bir çağrı, `permission-denied` veya `needs-foreground` gibi bir `code` içeren `cove.CoveError` (Node: `CoveError`) hatası fırlatır. Bkz. [Kavramlar](concepts.md).

## Tüm API'ler

| Scriptable | Cove SDK |
| --- | --- |
| `Alert` (düğmeler, işlem sayfası) | [ui.alert](reference/ui.md#ui.alert) |
| Metin alanlı `Alert`, `TextField` | [ui.prompt](reference/ui.md#ui.prompt) |
| `DatePicker` | [ui.pickDate](reference/ui.md#ui.pickDate) (`date`, `time`, `dateAndTime`, `countdown` modları) |
| `UITable` | Satır seçmek için [ui.pickFromList](reference/ui.md#ui.pickFromList); daha zengin içerik için [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `QuickLook` | [ui.quickLook](reference/ui.md#ui.quickLook) |
| `WebView` (gösterilen) | [ui.showWebPage](reference/ui.md#ui.showWebPage) |
| `WebView` (arka planda yüklenen, `evaluateJavaScript`, `getHTML`) | [web.evaluate](reference/web.md#web.evaluate), [web.getHTML](reference/web.md#web.getHTML), [web.screenshot](reference/web.md#web.screenshot) |
| `Safari.open` | [device.linking.openURL](reference/device.md#device.linking.openURL) |
| `Safari.openInApp` | [device.linking.openInApp](reference/device.md#device.linking.openInApp) |
| `ShareSheet` | [device.shareSheet.share](reference/device.md#device.shareSheet.share) |
| `DocumentPicker.open`, `openFile` | [data.fileImport.pick](reference/data.md#data.fileImport.pick) |
| `DocumentPicker.export` | [data.fileExport.save](reference/data.md#data.fileExport.save) |
| `Pasteboard` | [data.clipboard](reference/data.md#data.clipboard.read): `read`, `write`, `readImage`, `writeImage`; kısa yollar `cove.paste`, `cove.copy` |
| `Keychain` | [data.keychain](reference/data.md#data.keychain.get): `get`, `set`, `remove`, `has`, `getKeys` |
| `Photos.fromLibrary` | [media.photoPicker.pickSingle](reference/media.md#media.photoPicker.pickSingle), [media.photoPicker.pick](reference/media.md#media.photoPicker.pick) |
| `Photos.fromCamera` | [media.camera.takePhoto](reference/media.md#media.camera.takePhoto) |
| `Photos.latestPhoto`, `latestScreenshot`, `latestPhotos` | [media.photoLibrary.getLatest](reference/media.md#media.photoLibrary.getLatest) |
| `Photos.save` | [media.photoLibrary.save](reference/media.md#media.photoLibrary.save) |
| `Dictation` | [media.speech.listen](reference/media.md#media.speech.listen); dosyalar: [media.speech.transcribe](reference/media.md#media.speech.transcribe) |
| `Speech` | [media.tts.speak](reference/media.md#media.tts.speak), kısa yol `cove.speak` |
| `Calendar` | [pim.calendar.getCalendars](reference/pim.md#pim.calendar.getCalendars) |
| `CalendarEvent` | [pim.calendar.getEvents](reference/pim.md#pim.calendar.getEvents), `createEvent`, `updateEvent`, `deleteEvent` |
| `Reminder` | [pim.reminders.getReminders](reference/pim.md#pim.reminders.getReminders), `createReminder`, `updateReminder`, `deleteReminder`, `getLists` |
| `RecurrenceRule` | `createEvent` ve `updateEvent` yöntemlerinin `recurrence` değeri: `{frequency, interval, daysOfWeek, endDate or occurrenceCount}` |
| `Contact` | [pim.contacts.getContacts](reference/pim.md#pim.contacts.getContacts), `getContact`, `createContact`, `updateContact`, `deleteContact` |
| `ContactsGroup` | [pim.contacts.getGroups](reference/pim.md#pim.contacts.getGroups) ve `getContacts` içinde `group` |
| `ContactsContainer` | kullanılamaz: kişiler tüm hesaplardan gelir |
| `Location.current` | [pim.location.getCurrent](reference/pim.md#pim.location.getCurrent) |
| `Location.reverseGeocode`, `geocode` | [pim.location.reverseGeocode](reference/pim.md#pim.location.reverseGeocode), [pim.location.geocode](reference/pim.md#pim.location.geocode) |
| `Mail` | [communication.email.compose](reference/communication.md#communication.email.compose) |
| `Message` | [communication.sms.compose](reference/communication.md#communication.sms.compose) |
| `Notification` | [extension.notification.send](reference/extension.md#extension.notification.send), `getPending`, `getDelivered`, `remove`, `removeAll`, `getResponses` |
| `ListWidget`, `WidgetStack`, `WidgetText`, `WidgetImage`, `WidgetDate`, `WidgetSpacer`, `SFSymbol`, `Color`, `Font`, `LinearGradient` | [extension.widget.set](reference/extension.md#extension.widget.set): `vstack`, `hstack`, `text`, `image`, `date`, `spacer`, `symbol` düğümleri; renkler ve fontlar düzen içindeki değerlerdir |
| `Script.setWidget` | [extension.widget.set](reference/extension.md#extension.widget.set) |
| `Device` | [device.deviceInfo.getInfo](reference/device.md#device.deviceInfo.getInfo), [device.locale.getAll](reference/device.md#device.locale.getAll), [device.screen.getBrightness](reference/device.md#device.screen.getBrightness), `setBrightness` |
| `CallbackURL` | [device.linking.callback](reference/device.md#device.linking.callback) |
| `URLScheme` | `cove://run?script=...` bağlantıları ve `cove.context` (bkz. [Kestirmeler ve bağlantılardan betik çalıştırma](guides/shortcuts.md)) |
| `args` | `sys.argv` / `process.argv`, [shortcuts.getInput](reference/shortcuts.md#shortcuts.getInput) ve `cove.context` (Node: `context`) |
| `config` (`runsInWidget`, `runsWithSiri` ...) | `cove.context["source"]`: `link`, `x-callback-url`, `notification` veya `widget`; kendiniz çalıştırdığınızda `{}` |
| `Script.setShortcutOutput` | [shortcuts.setOutput](reference/shortcuts.md#shortcuts.setOutput) |
| `Script.complete`, `Script.name` | betik kendiliğinden sona erer; `Path(__file__).name` / `import.meta.url` |
| `FileManager.iCloud` | iCloud Drive › Cove içindeki normal dosyalar, ayrıca [data.icloud.getFolder](reference/data.md#data.icloud.getFolder), `download`, `isDownloaded` |

Python ve Node'da zaten bulunduğu için Cove'da gerek olmayanlar: `Request` (Requests, `fetch`), `FileManager` (dosyalar), `Data`, `UUID`, `DateFormatter`, `RelativeDateTimeFormatter`, `Timer`, `console`, `XMLParser`, `importModule` ve `module` (`import`, pip, npm). `DrawContext`, `Image`, `Path`, `Rect`, `Point` ve `Size`: Python'da Pillow veya Matplotlib ile çizin.

## Uyarılar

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

Bir metin alanı: `cove.ui.prompt(title="Your name?", fields=[{"placeholder": "Name"}])` metni, İptal'e basılırsa `None` döndürür.

## Takvim ve anımsatıcılar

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

Tarih belirtilmeden çağrılan `getEvents`, bugünün başlangıcından itibaren sonraki yedi günü döndürür. Tarihler her iki yönde de ISO 8601 metnidir. Yinelenen anımsatıcılar henüz oluşturulamaz; yinelenen etkinlikler oluşturulabilir (`recurrence`).

## Bildirimler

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

`actions` en fazla dört düğme ekler; `run` bildirime dokunulduğunda çalıştırılacak betiği belirtir ve bu betik `cove.context` içinde `{"source": "notification", "notification": {"id", "action"}}` bilgisini bulur. `url` ise bunun yerine bir bağlantı açar.

## Araç takımları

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

Ardından ana ekrana "Cove Script" araç takımını ekleyin, düzenleyin ve `water` öğesini seçin. Scriptable'ın araç takımı parametresi geçirdiği yerlerde, her araç takımı için farklı bir araç takımı kimliği seçin. Cove'daki araç takımlarında uygulamayı açmadan betik çalıştıran düğmeler de bulunabilir: bkz. [Düğmeli bir su araç takımı](guides/water-widget.md).

## Kestirmeler ve bağlantılar

- Scriptable'ın "Run Script" işlemi, Cove'un **Run Python Script**, **Run Python Code** veya **Run Shell Command** (`node`, bash ve diğerleri için) işlemine dönüşür.
- `args.shortcutParameter`, **Run Shell Command** işleminin Giriş'i olan `cove.shortcuts.get_input()` olur; Python işlemleri Argümanları `sys.argv` olarak geçirir.
- `Script.setShortcutOutput(value)`, `cove.shortcuts.set_output(value=value)` olur.
- `scriptable:///run/Name?x=1`, `cove://run?script=Scripts/name.py&arg=1` olur.
- `CallbackURL`, `{status, params}` döndüren `cove.device.linking.callback(url="drafts://x-callback-url/create", params={"text": "Hello"})` olur.

Ayrıntılar için bkz. [Kestirmeler ve bağlantılardan betik çalıştırma](guides/shortcuts.md).

## Aygıt

Scriptable:

```js
console.log(Device.model(), Device.systemVersion(), Device.batteryLevel());
```

Cove:

```python
info = cove.device.device_info.get_info()
print(info["model"], info["systemVersion"], info["batteryLevel"])
```

`get_info` ayrıca `isDarkMode`, `isLowPowerMode`, `batteryState`, ekran boyutunu ve saat dilimini de içerir. Dil ve bölge ayarları `cove.device.locale.get_all()` içindedir. Aygıtın kendi adı kullanılamaz.

## Henüz Cove'da olmayanlar

- `DocumentPicker.openFolder` ile klasör seçme: `data.fileImport.pick` ile dosya seçin veya klasörü Cove'da açın.
- `ContactsContainer`, yinelenen anımsatıcılar, arşivden fotoğraf kaldırma.

## Cove'un ekledikleri

Scriptable'da bulunmayan özellikler: paylaşma sayfası betiklerinin yanında otomatik Safari kullanıcı betikleri (`*.user.js`) ([Safari ve Paylaşma Sayfası](guides/safari-and-share.md)), aygıt içi model ve çevrimdışı çeviri (`ai.*`), Canlı Etkinlikler, Spotlight öğeleri, alarmlar ve sayaçlar, Sağlık, hava durumu, haritalar ve yol tarifleri, Bluetooth, NFC, hareket ve pusula, barkod ve belge tarama, ses çalma ve kaydetme, betik çalıştıran araç takımı düğmeleri ve tüm bunların etrafında tam bir Python, Node ve Linux terminali. [Başvuru](reference/index.md) sayfasında her yöntem listelenmiştir.

# Gününüz tek bir sabah bildiriminde

Yaklaşık 20 satırlık bir betik, Takvim uygulamasından o günün etkinliklerini alıp tek bildirimde gönderir. Bir Kestirmeler otomasyonu da betiği her sabah Cove’u açmadan çalıştırır.

## Ne yapacaksınız?

Saat 07.00’de “Bugün 3 etkinlik var” başlıklı bir bildirim görünür. Her etkinlik ayrı bir satırda yer alır (“09.30 Ekip toplantısı”, “13.00 Sam ile öğle yemeği”). O gün bir planınız yoksa bildirim bunu da söyler.

## Gerekenler

- iPhone veya iPad’de Cove ve Dosyalar uygulamasında Cove klasörü (iPhone’umda › Cove).
- Takvimlere erişim ve bildirim gösterme izni. Cove her ikisini de ilk seferde ister. Otomasyonu kurmadan önce betiği Cove’da bir kez çalıştırın.
- Betiği her gün çalıştırmak için Kestirmeler uygulaması.

<a id="in-python"></a>

## Python betiği

Dosyayı Cove klasörüne `Scripts/agenda.py` adıyla kaydedin.

```python
from datetime import date, datetime, timedelta

import cove

today = date.today()
events = cove.pim.calendar.get_events(
    start_date=today.isoformat(),
    end_date=(today + timedelta(days=1)).isoformat(),
)

lines = []
for event in events:
    if event["allDay"]:
        lines.append(f"All day  {event['title']}")
    else:
        start = datetime.fromisoformat(event["startDate"]).astimezone()
        lines.append(f"{start:%H:%M}  {event['title']}")

if lines:
    title = f"{len(lines)} event{'s' if len(lines) > 1 else ''} today"
    body = "\n".join(lines)
else:
    title, body = "Nothing planned today", "Enjoy the free day."

cove.notify(title=title, body=body, id="morning-agenda")
print(title)
print(body)
```

`get_events` iki tarih arasındaki tüm etkinlikleri en erkenden başlayarak döndürür. Yinelenen etkinlikler, gerçekleştiği her gün için bir kez görünür. Tarihler ISO 8601 biçiminde metin olarak döner. `astimezone()` bunları yerel saatinize çevirir.

`id` sayesinde yeni bildirim dünkü bildirimin yerini alır ve Bildirim Merkezi’nde tek bildirim kalır.

<a id="in-node"></a>

## Node betiği

`Scripts/agenda.mjs` adıyla kaydedin.

```js
import { pim, extension } from 'cove';

const today = new Date();
const day = (d) => d.toLocaleDateString('en-CA'); // YYYY-MM-DD, local time
const tomorrow = new Date(today.getTime() + 24 * 60 * 60 * 1000);

const events = await pim.calendar.getEvents({ startDate: day(today), endDate: day(tomorrow) });

const lines = events.map((e) => {
  if (e.allDay) return `All day  ${e.title}`;
  const time = new Date(e.startDate).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  return `${time}  ${e.title}`;
});

const title = lines.length ? `${lines.length} event${lines.length > 1 ? 's' : ''} today` : 'Nothing planned today';
const body = lines.length ? lines.join('\n') : 'Enjoy the free day.';

await extension.notification.send({ title, body, id: 'morning-agenda' });
console.log(title);
console.log(body);
```

## Cove’da bir kez çalıştırın

Dosyayı açıp Çalıştır’a dokunun veya terminalde şu komutu girin.

```sh
python3 Scripts/agenda.py
```

Cove önce takvimlerinize erişmek, sonra bildirim göstermek için izin ister. İkisinde de İzin Ver’e dokunun. Bildirim, Cove açıkken de hemen görünür.

İşlemleri terminalden ayrı ayrı da deneyebilirsiniz.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Bir terminal programı takviminizi ilk kez okuduğunda Cove, terminal programlarının bunu yapmasına izin verip vermediğinizi bir kez sorar.

## Her sabah çalıştırın

1. Kestirmeler uygulamasını açıp Otomasyon’a dokunun.
2. Artı düğmesine dokunun ve Günün Saati’ni seçin. Saati 07.00, sıklığı Her Gün olarak ayarlayın ve Hemen Çalıştır’ı seçin.
3. Cove’un **Python Betiği Çalıştır** eylemini ekleyin. Betik alanını `Scripts/agenda.py` olarak ayarlayın.
4. Node sürümü için bunun yerine **Kabuk Komutu Çalıştır** eylemini ekleyin ve `node Scripts/agenda.mjs` komutunu girin.

Eylem, betiği Cove’u açmadan çalıştırır ve betiğin yazdırdığı çıktıyı döndürür. Takvim ve bildirim çağrıları pencere gerektirmediği için bu şekilde çalışır. İletişim kutuları için pencere gerekir. [Kavramlar](../concepts.md)

## Karşılaşabileceğiniz sorunlar

- `permission-denied`, takvim erişimi veya bildirim izni kapatıldığında görülür. Ayarlar › Uygulamalar › Cove bölümünden ilgili izni açın.
- `needs-foreground`, izin sorusu henüz yanıtlanmadığında görülür. Betiği Cove’da bir kez çalıştırın.
- Bildirim görünmüyorsa Odak modlarını ve Ayarlar › Bildirimler › Cove bölümünü kontrol edin.

Hataları betiğinizde şöyle ele alabilirsiniz.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Sonraki adımlar

- Cove’un Örnekler bölümündeki `cove-sdk` klasöründe çalıştırmaya hazır `calendar_today.mjs` (günün etkinlikleri) ve `notifications.py` (düğmeleri betik çalıştıran bir bildirim) dosyalarını bulabilirsiniz.
- Bugünün anımsatıcılarını [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) ve `due_before` ile ekleyin.
- Hava durumunu [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) ile ekleyin. [Konum ve hava durumu](location-weather.md)
- Bildirimi doğrudan Cove’dan da zamanlayabilirsiniz. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` aynı metni tekrar gönderir. Yukarıdaki otomasyon her gün yeni bir metin oluşturur.

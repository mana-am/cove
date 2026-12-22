# Jadual hari ini dalam satu pemberitahuan pagi

Skrip sekitar 20 baris membaca acara hari ini daripada app Kalendar dan menghantarnya dalam satu pemberitahuan. Automasi Pintasan menjalankan skrip setiap pagi tanpa membuka Cove.

## Apa yang akan anda bina

Pada pukul 7:00, pemberitahuan “3 acara hari ini” muncul dengan satu baris bagi setiap acara, seperti “09:30 Mesyuarat ringkas” dan “13:00 Makan tengah hari dengan Sam”. Jika jadual kosong, pemberitahuan akan menyatakannya.

## Apa yang anda perlukan

- Cove pada iPhone atau iPad, dengan folder Cove dalam app Fail (Pada iPhone Saya › Cove).
- Akses kepada kalendar anda dan kebenaran untuk memaparkan pemberitahuan. Kedua-duanya diminta pada kali pertama, jadi jalankan skrip sekali dalam Cove sebelum mengautomasikannya.
- App Pintasan untuk menjalankan skrip setiap hari.

<a id="in-python"></a>

## Skrip dalam Python

Simpan sebagai `Scripts/agenda.py` dalam folder Cove.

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

`get_events` mengembalikan semua acara antara dua tarikh, bermula dengan yang paling awal. Acara berulang muncul sekali pada setiap hari ia berlangsung. Tarikh dikembalikan sebagai teks ISO 8601 dan `astimezone()` menukarkannya kepada waktu tempatan anda.

`id` membolehkan pemberitahuan baharu menggantikan pemberitahuan semalam, jadi Pusat Pemberitahuan hanya menyimpan satu.

<a id="in-node"></a>

## Skrip dalam Node

Simpan sebagai `Scripts/agenda.mjs`.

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

## Jalankan sekali dalam Cove

Buka fail dan ketik Jalankan, atau taip arahan berikut dalam terminal.

```sh
python3 Scripts/agenda.py
```

Cove meminta akses kepada kalendar anda, kemudian meminta kebenaran untuk memaparkan pemberitahuan. Ketik Benarkan untuk kedua-duanya. Pemberitahuan muncul serta-merta, termasuk ketika Cove masih terbuka.

Anda juga boleh mencuba setiap bahagian dari terminal.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Pada kali pertama program terminal membaca kalendar, Cove bertanya sekali sama ada program terminal dibenarkan berbuat demikian.

## Jalankan setiap pagi

1. Buka app Pintasan dan ketik Automasi.
2. Ketik butang tambah, pilih Waktu, tetapkan 7:00 dan Harian, kemudian pilih Jalankan Serta-merta.
3. Tambah tindakan **Jalankan Skrip Python** daripada Cove. Tetapkan Skrip kepada `Scripts/agenda.py`.
4. Untuk versi Node, gunakan tindakan **Jalankan Perintah Shell** dengan perintah `node Scripts/agenda.mjs`.

Tindakan ini menjalankan skrip tanpa membuka Cove dan mengembalikan apa yang dicetak oleh skrip. Panggilan kalendar dan pemberitahuan boleh berjalan tanpa tetingkap. Dialog memerlukan tetingkap. [Konsep](../concepts.md).

## Masalah yang mungkin berlaku

- `permission-denied` bermakna akses kalendar atau pemberitahuan telah dimatikan. Hidupkannya dalam Seting › App › Cove.
- `needs-foreground` bermakna permintaan kebenaran belum dijawab. Jalankan skrip sekali dalam Cove.
- Jika pemberitahuan tidak muncul, semak mod Fokus dan Seting › Pemberitahuan › Cove.

Anda juga boleh mengendalikan ralat dalam skrip.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Langkah seterusnya

- Dalam folder `cove-sdk` dalam Contoh Cove, anda boleh terus menjalankan `calendar_today.mjs` (acara hari ini) dan `notifications.py` (pemberitahuan dengan butang yang menjalankan skrip).
- Tambahkan peringatan hari ini dengan [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) dan `due_before`.
- Tambahkan cuaca dengan [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Lihat [Lokasi dan cuaca](location-weather.md).
- Jika anda mahu menjadualkan pemberitahuan dalam Cove, `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` mengulang teks yang sama. Automasi di atas membina teks baharu setiap hari.

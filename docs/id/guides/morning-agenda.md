# Agenda harian dalam satu notifikasi pagi

Skrip sekitar 20 baris membaca acara hari ini dari app Kalender dan mengirimkannya dalam satu notifikasi. Otomasi Pintasan menjalankannya setiap pagi tanpa membuka Cove.

## Yang akan Anda buat

Pada pukul 07.00, muncul notifikasi “3 acara hari ini” dengan satu baris untuk setiap acara (“09:30 Rapat singkat”, “13:00 Makan siang dengan Sam”). Jika jadwal kosong, notifikasi akan memberi tahu Anda.

## Yang Anda perlukan

- Cove di iPhone atau iPad, dengan folder Cove di app File (Di iPhone Saya › Cove).
- Akses ke kalender dan izin menampilkan notifikasi. Kedua izin diminta saat pertama kali diperlukan, jadi jalankan skrip sekali di Cove sebelum mengotomasikannya.
- App Pintasan untuk menjalankan skrip setiap hari.

<a id="in-python"></a>

## Skrip Python

Simpan sebagai `Scripts/agenda.py` di folder Cove.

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

`get_events` mengembalikan semua acara di antara kedua tanggal, dimulai dari yang paling awal. Acara berulang muncul sekali pada setiap tanggal pelaksanaannya. Tanggal dikembalikan sebagai teks ISO 8601 dan `astimezone()` mengonversinya ke waktu setempat.

Dengan `id`, notifikasi baru menggantikan notifikasi kemarin sehingga hanya satu yang tersimpan di Pusat Notifikasi.

<a id="in-node"></a>

## Skrip Node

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

## Jalankan sekali di Cove

Buka file dan ketuk Run atau ketik perintah berikut di terminal.

```sh
python3 Scripts/agenda.py
```

Cove meminta akses ke kalender, lalu meminta izin untuk menampilkan notifikasi. Ketuk Izinkan pada kedua permintaan. Notifikasi langsung muncul, termasuk saat Cove sedang terbuka.

Anda juga bisa mencoba tiap bagian dari terminal.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Saat program terminal pertama kali membaca kalender, Cove meminta izin satu kali agar program terminal dapat mengaksesnya.

## Jalankan setiap pagi

1. Buka app Pintasan dan ketuk Otomasi.
2. Ketuk tombol tambah, pilih Waktu, atur pukul 07.00 dan Harian, lalu pilih Jalankan Segera.
3. Tambahkan tindakan **Jalankan Skrip Python** dari Cove. Atur Skrip ke `Scripts/agenda.py`.
4. Untuk versi Node, gunakan tindakan **Jalankan Perintah Shell** dengan perintah `node Scripts/agenda.mjs`.

Tindakan ini menjalankan skrip tanpa membuka Cove dan mengembalikan hasil cetaknya. Pemanggilan kalender dan notifikasi bisa berjalan tanpa jendela. Dialog memerlukan jendela, seperti dijelaskan di [Konsep](../concepts.md).

## Jika terjadi masalah

- `permission-denied` berarti akses kalender atau notifikasi dinonaktifkan. Aktifkan di Pengaturan › App › Cove.
- `needs-foreground` berarti permintaan izin belum dijawab. Jalankan skrip sekali di Cove.
- Jika notifikasi tidak muncul, periksa mode Fokus dan Pengaturan › Pemberitahuan › Cove.

Untuk menangani kesalahan di dalam skrip, gunakan kode berikut.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Langkah berikutnya

- Coba contoh siap pakai di folder `cove-sdk` dalam Contoh Cove. `calendar_today.mjs` menampilkan acara hari ini dan `notifications.py` menampilkan notifikasi dengan tombol yang menjalankan skrip.
- Tambahkan pengingat hari ini dengan [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) dan `due_before`.
- Tambahkan cuaca dengan [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (lihat [Lokasi dan cuaca](location-weather.md)).
- Untuk menjadwalkan notifikasi langsung dari Cove, gunakan `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")`. Cara ini mengulang teks yang sama setiap hari, sedangkan otomasi di atas menyusun teks baru setiap hari.

# Lokasi, cuaca, dan tempat terdekat

`pim.location.getCurrent` membaca lokasi perangkat, `pim.location.reverseGeocode` mengubahnya menjadi alamat, `pim.weather.getCurrent` dan `pim.weather.getDaily` mengambil data Cuaca Apple untuk lokasi itu, dan `pim.map.search` mencari tempat di sekitarnya.

## Yang akan Anda buat

Skrip yang mencetak “Hujan, 12 °C di Hangzhou”, prakiraan tiga hari ke depan, dan tiga kedai kopi terdekat, lalu menawarkan untuk membuka kedai pertama di Peta.

## Yang Anda perlukan

- Cove terbuka di layar agar lokasi saat ini bisa dibaca.
- Izin akses lokasi. Cove memintanya saat pertama kali diperlukan.
- Koneksi internet untuk mencari alamat, cuaca, dan tempat.

<a id="in-python"></a>

## Skrip Python

Simpan sebagai `Scripts/weather.py`.

```python
from datetime import datetime

import cove

here = cove.pim.location.get_current(accuracy="hundredMeters")
lat, lon = here["latitude"], here["longitude"]

place = cove.pim.location.reverse_geocode(latitude=lat, longitude=lon)
city = place["city"] if place else "your location"

now = cove.pim.weather.get_current(latitude=lat, longitude=lon)
print(f"{now['description']}, {now['temperature']:.0f} °C in {city}")

forecast = cove.pim.weather.get_daily(latitude=lat, longitude=lon, days=3)
for day in forecast["days"]:
    print(f"{datetime.fromisoformat(day['date']).astimezone():%Y-%m-%d}  {day['lowTemperature']:.0f} to {day['highTemperature']:.0f} °C, "
          f"{day['precipitationChance']:.0%} rain")
print("Weather:", now["attribution"]["serviceName"], now["attribution"]["legalPageURL"])

shops = cove.pim.map.search(query="coffee", latitude=lat, longitude=lon, radius=1500, limit=3)
for shop in shops:
    print(f"{shop['name']}  {shop['distance']:.0f} m  {shop['address']}")

if shops and cove.ui.alert(title=shops[0]["name"], message="Open in Maps?", actions=["Open", "Not now"]) == 0:
    cove.pim.map.open(latitude=shops[0]["latitude"], longitude=shops[0]["longitude"], name=shops[0]["name"])
```

- `get_current` mengembalikan `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Nilai `precise` adalah false jika Anda hanya mengizinkan perkiraan lokasi.
- `accuracy="hundredMeters"` lebih cepat daripada pengaturan bawaan `best` dan cukup akurat untuk mencari cuaca.
- Suhu dinyatakan dalam °C dan kecepatan angin dalam km/jam. Jika perlu satuan lain, konversikan nilainya sendiri. `cove.device.locale.get_all()["measurementSystem"]` memberi tahu sistem pengukuran pilihan pengguna.

<a id="in-node"></a>

## Skrip Node

Simpan sebagai `Scripts/weather.mjs`.

```js
import { pim, ui } from 'cove';

const here = await pim.location.getCurrent({ accuracy: 'hundredMeters' });
const { latitude, longitude } = here;

const place = await pim.location.reverseGeocode({ latitude, longitude });
const city = place?.city ?? 'your location';

const now = await pim.weather.getCurrent({ latitude, longitude });
console.log(`${now.description}, ${Math.round(now.temperature)} °C in ${city}`);

const forecast = await pim.weather.getDaily({ latitude, longitude, days: 3 });
for (const day of forecast.days) {
  console.log(`${new Date(day.date).toLocaleDateString('en-CA')}  ${Math.round(day.lowTemperature)} to ${Math.round(day.highTemperature)} °C, ${Math.round(day.precipitationChance * 100)}% rain`);
}
console.log('Weather:', now.attribution.serviceName, now.attribution.legalPageURL);

const shops = await pim.map.search({ query: 'coffee', latitude, longitude, radius: 1500, limit: 3 });
for (const shop of shops) console.log(`${shop.name}  ${Math.round(shop.distance)} m  ${shop.address}`);

if (shops.length && (await ui.alert({ title: shops[0].name, message: 'Open in Maps?', actions: ['Open', 'Not now'] })) === 0) {
  await pim.map.open({ latitude: shops[0].latitude, longitude: shops[0].longitude, name: shops[0].name });
}
```

## Jalankan skrip

Ketuk Run atau ketik perintah berikut di terminal.

```sh
python3 Scripts/weather.py
```

Cove meminta izin untuk menggunakan lokasi saat aplikasi terbuka. Di terminal, `cove call` juga meminta izin satu kali agar program terminal dapat menggunakan lokasi Anda.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Cuaca untuk lokasi tetap

Dengan `latitude` dan `longitude`, metode cuaca bisa dipakai oleh skrip pembaruan widget atau pintasan di latar belakang karena cukup memakai koordinat tersebut. Jika koordinat tidak diberikan, metode memakai lokasi saat ini dan Cove harus terbuka di layar.

Cari koordinat sebuah tempat sekali saja dengan `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Cantumkan sumber

Apple mewajibkan app mencantumkan sumber data cuaca. Setiap kali menampilkan data cuaca di widget, notifikasi, atau halaman, tampilkan `attribution.serviceName` dan tautkan ke `attribution.legalPageURL`.

## Petunjuk arah

`pim.map.getDirections` mengembalikan rute yang memuat jarak dalam meter, waktu tempuh dalam detik, dan langkah-langkah perjalanan.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Jika `origin` tidak diberikan, rute dimulai dari lokasi saat ini, jadi Cove harus terbuka. Rute angkutan umum sering kali hanya menyertakan waktu tempuh tanpa langkah-langkah perjalanan.

## Jika terjadi masalah

- `needs-foreground` muncul saat lokasi diminta ketika Cove tidak tampil di layar, misalnya dari widget atau pintasan di latar belakang. Berikan `latitude` dan `longitude` sebagai gantinya.
- `permission-denied` berarti akses lokasi dinonaktifkan. Aktifkan di Pengaturan › App › Cove › Lokasi.
- `capability-unavailable` berarti layanan cuaca tidak dapat dijangkau dari versi aplikasi atau perangkat ini.
- `native-error` atau `timeout` berarti koneksi internet terputus atau layanan Apple tidak merespons. Coba lagi nanti.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Langkah berikutnya

- Coba `where_am_i.py` di folder `cove-sdk` dalam Contoh Cove. Skrip ini menangani kegagalan saat mengambil lokasi, alamat, tempat terdekat, dan cuaca.
- Tampilkan suhu di widget. Panduan [Widget pencatat minum dengan tombol](water-widget.md) menjelaskan tata letak dan skrip pembaruan.
- Tambahkan cuaca ke [Agenda harian dalam satu notifikasi pagi](morning-agenda.md).
- Lihat semua metode lokasi dan peta di [referensi pim](../reference/pim.md#pim.location.getCurrent).

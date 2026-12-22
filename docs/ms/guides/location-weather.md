# Lokasi, cuaca dan tempat berdekatan

`pim.location.getCurrent` mendapatkan lokasi peranti dan `pim.location.reverseGeocode` menukarkannya kepada alamat. `pim.weather.getCurrent` dan `pim.weather.getDaily` mendapatkan cuaca daripada Apple bagi lokasi itu, manakala `pim.map.search` mencari tempat berdekatan.

## Apa yang akan anda bina

Skrip ini mencetak maklumat seperti “Hujan, 12 °C di Hangzhou”, ramalan tiga hari akan datang dan tiga kedai kopi terdekat. Kemudian, skrip menawarkan untuk membuka kedai pertama dalam Peta.

## Apa yang anda perlukan

- Cove terbuka pada skrin. Lokasi semasa hanya boleh dibaca semasa Cove terbuka.
- Akses lokasi. Cove memintanya pada kali pertama.
- Sambungan rangkaian untuk mendapatkan alamat, cuaca dan tempat.

<a id="in-python"></a>

## Skrip dalam Python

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

- `get_current` mengembalikan `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. `precise` bernilai palsu jika anda hanya membenarkan lokasi anggaran.
- `accuracy="hundredMeters"` lebih pantas daripada tetapan lalai `best` dan cukup tepat untuk cuaca.
- Suhu diberikan dalam °C dan kelajuan angin dalam km/j. Tukar unit sendiri jika perlu. `cove.device.locale.get_all()["measurementSystem"]` menunjukkan sistem ukuran pilihan pengguna.

<a id="in-node"></a>

## Skrip dalam Node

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

Ketik Jalankan atau taip arahan berikut dalam terminal.

```sh
python3 Scripts/weather.py
```

Cove bertanya sama ada ia boleh menggunakan lokasi anda semasa app dibuka. Jika dijalankan dari terminal, `cove call` turut bertanya sekali sama ada program terminal boleh menggunakan lokasi anda.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Cuaca untuk lokasi tetap

Apabila diberikan `latitude` dan `longitude`, panggilan cuaca boleh digunakan oleh skrip segar semula widget atau pintasan latar belakang. Jika koordinat tiada, panggilan menggunakan lokasi semasa dan memerlukan Cove terbuka pada skrin.

Dapatkan koordinat sesuatu tempat sekali dengan `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Paparkan sumber

Apple mewajibkan app memaparkan sumber cuaca. Di mana-mana anda memaparkan data cuaca, seperti dalam widget, pemberitahuan atau halaman, paparkan `attribution.serviceName` dan pautkan ke `attribution.legalPageURL`.

## Arah perjalanan

`pim.map.getDirections` mengembalikan laluan yang merangkumi jarak dalam meter, tempoh perjalanan dalam saat dan langkah perjalanan.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Jika `origin` tidak diberikan, laluan bermula di lokasi semasa dan Cove perlu dibuka. Laluan pengangkutan awam selalunya memberikan waktu sahaja, tanpa langkah perjalanan.

## Masalah yang mungkin berlaku

- `needs-foreground` bermakna lokasi semasa diminta ketika Cove tiada pada skrin, seperti daripada widget atau pintasan latar belakang. Berikan `latitude` dan `longitude`.
- `permission-denied` bermakna akses lokasi dimatikan. Hidupkannya dalam Seting › App › Cove › Lokasi.
- `capability-unavailable` bermakna perkhidmatan cuaca tidak dapat dicapai daripada binaan app atau peranti ini.
- `native-error` atau `timeout` bermakna tiada sambungan rangkaian atau perkhidmatan Apple tidak menjawab. Cuba lagi kemudian.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Langkah seterusnya

- Jalankan `where_am_i.py` dalam folder `cove-sdk` dalam Contoh Cove. Skrip ini mendapatkan lokasi, alamat, tempat berdekatan dan cuaca serta mengendalikan kegagalan bagi setiap bahagian.
- Paparkan suhu dalam widget. Panduan ini menunjukkan cara reka letak dan skrip segar semula berfungsi. [Widget air dengan butang](water-widget.md).
- Tambahkan cuaca pada [Jadual hari ini dalam satu pemberitahuan pagi](morning-agenda.md).
- Lihat semua kaedah lokasi dan peta. [Rujukan pim](../reference/pim.md#pim.location.getCurrent).

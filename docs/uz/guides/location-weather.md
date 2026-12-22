# Joylashuv, ob-havo va yaqin atrofdagi joylar

`pim.location.getCurrent` qurilma qayerdaligini aniqlaydi, `pim.location.reverseGeocode` koordinatalarni manzilga aylantiradi, `pim.weather.getCurrent` va `pim.weather.getDaily` shu joy uchun Apple Weather ma’lumotini beradi, `pim.map.search` esa atrofdagi joylarni topadi.

## Nima yaratasiz

Skript «Xanchjouda yomg‘ir, 12 °C» degan xabarni, keyingi uch kunlik prognozni va eng yaqin uchta qahvaxonani chiqaradi. So‘ng birinchi qahvaxonani Xaritalarda ochishni taklif qiladi.

## Nimalar kerak

- Cove ekranda ochiq bo‘lishi kerak. Joriy joylashuv faqat Cove ochiq paytda aniqlanadi.
- Joylashuvga ruxsat. Cove uni birinchi safar so‘raydi.
- Manzillar, ob-havo va joylarni olish uchun internet.

<a id="in-python"></a>

## Python skripti

`Scripts/weather.py` nomi bilan saqlang.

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

- `get_current` natijasi `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` ko‘rinishida qaytadi. Faqat taxminiy joylashuvga ruxsat bergan bo‘lsangiz, `precise` qiymati false bo‘ladi.
- `accuracy="hundredMeters"` standart `best` rejimidan tezroq va ob-havo uchun yetarlicha aniq.
- Harorat °C, shamol tezligi km/soatda beriladi. Boshqa birliklar kerak bo‘lsa, ularni o‘zingiz hisoblang. `cove.device.locale.get_all()["measurementSystem"]` foydalanuvchi tanlagan o‘lchov tizimini ko‘rsatadi.

<a id="in-node"></a>

## Node skripti

`Scripts/weather.mjs` nomi bilan saqlang.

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

## Ishga tushirish

Run tugmasini bosing yoki terminalda quyidagini bajaring.

```sh
python3 Scripts/weather.py
```

Cove ochiq turganida joylashuvingizdan foydalanishga ruxsat so‘raydi. Terminalda esa `cove call` terminal dasturlariga joylashuvni o‘qish uchun ruxsat berasizmi, deb bir marta alohida so‘raydi.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Muayyan joy ob-havosi

`latitude` va `longitude` berilsa, ob-havo chaqiruvlariga qurilma joylashuvi kerak bo‘lmaydi. Ularni vidjetni yangilash skriptida yoki fonda ishlaydigan yorliqda ishlatish mumkin. Koordinatalar berilmasa, joriy joylashuv olinadi va Cove ekranda ochiq bo‘lishi kerak.

Joy koordinatalarini `pim.location.geocode` yordamida bir marta aniqlab oling.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Manbani ko‘rsatish

Apple ilovalardan ob-havo ma’lumotlari manbasini ko‘rsatishni talab qiladi. Ob-havoni vidjetda, bildirishnomada yoki sahifada ko‘rsatsangiz, `attribution.serviceName` nomini va `attribution.legalPageURL` manziliga havolani ham chiqaring.

## Yo‘nalishlar

`pim.map.getDirections` marshrutni qaytaradi. Unda masofa metrlarda, yo‘l vaqti soniyalarda va qadamlari tartib bilan beriladi.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` berilmasa, marshrut joriy joylashuvdan boshlanadi, shuning uchun Cove ochiq bo‘lishi kerak. Jamoat transporti yo‘nalishlarida ko‘pincha vaqtlar beriladi, qadamlar esa bo‘lmasligi mumkin.

## Qanday muammolar chiqishi mumkin

- `needs-foreground` — joriy joylashuv Cove ekranda ochiq bo‘lmaganida so‘ralgan (masalan, vidjet yoki fondagi yorliqdan). `latitude` va `longitude` qiymatlarini uzating.
- `permission-denied` — joylashuvga ruxsat o‘chirilgan. Uni Settings › Apps › Cove › Location bo‘limida yoqing.
- `capability-unavailable` — ob-havo xizmatiga ushbu ilova versiyasi yoki qurilmadan ulanib bo‘lmaydi.
- `native-error` yoki `timeout` — internetga ulanish yo‘q yoki Apple xizmati javob bermadi. Keyinroq qayta urinib ko‘ring.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Keyingi qadamlar

- Ishga tayyor `where_am_i.py` skripti Cove misollaridagi `cove-sdk` jildida. U joylashuv, manzil, yaqin joylar va ob-havoni oladi hamda har birida xatolarni boshqaradi.
- Haroratni vidjetda ko‘rsating. [Tugmali suv ichish vidjeti](water-widget.md) qo‘llanmasi vidjet tuzilmasi va yangilash skriptlari bilan ishlashni tushuntiradi.
- Ob-havoni [ertalabki kun tartibingizga](morning-agenda.md) qo‘shing.
- Joylashuv va xaritaga oid barcha metodlar [pim ma’lumotnomasida](../reference/pim.md#pim.location.getCurrent).

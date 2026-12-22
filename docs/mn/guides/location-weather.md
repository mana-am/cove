# Байршил, цаг агаар, ойролцоох газрууд

`pim.location.getCurrent` төхөөрөмжийн байршлыг өгнө. `pim.location.reverseGeocode` түүнийг хаяг болгон хөрвүүлнэ. `pim.weather.getCurrent` болон `pim.weather.getDaily` тухайн газрын цаг агаарыг Apple Weather-ээс авна. `pim.map.search` ойр орчмын газруудыг олно.

## Юу хийх вэ

Скрипт «Ханжөүд бороотой, 12 °C» гэх мэт одоогийн цаг агаар, дараагийн гурван өдрийн төлөв болон хамгийн ойрын гурван кофе шопыг хэвлээд эхнийхийг Maps-д нээх эсэхийг асууна.

## Юу хэрэгтэй вэ

- Одоогийн байршлыг уншихын тулд Cove дэлгэцэд нээлттэй байх ёстой.
- Байршил ашиглах зөвшөөрлийг Cove эхний удаа асууна.
- Хаяг, цаг агаар, ойролцоох газрын мэдээлэл авахад интернэт хэрэгтэй.

<a id="in-python"></a>

## Python скрипт

`Scripts/weather.py` нэрээр хадгалаарай.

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

- `get_current` нь `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` буцаана. Зөвхөн ойролцоо байршил ашиглахыг зөвшөөрсөн бол `precise` нь худал утгатай байна.
- `accuracy="hundredMeters"` нь үндсэн `best` тохиргооноос хурдан бөгөөд цаг агаар авахад хангалттай.
- Температурыг °C-ээр, салхины хурдыг км/цагаар өгнө. Өөр нэгж хэрэгтэй бол өөрөө хөрвүүлээрэй. Хэрэглэгчийн сонгосон хэмжих нэгжийн системийг `cove.device.locale.get_all()["measurementSystem"]`-аас харна.

<a id="in-node"></a>

## Node скрипт

`Scripts/weather.mjs` нэрээр хадгалаарай.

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

## Ажиллуулах

Run товчийг дарна уу. Эсвэл терминалд дараах командыг бичээрэй.

```sh
python3 Scripts/weather.py
```

Cove нээлттэй байхдаа байршил ашиглаж болох эсэхийг асууна. Терминалаас `cove call` ашиглахад терминалын програмууд байршилд хандаж болох эсэхийг мөн нэг удаа асууна.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Тодорхой газрын цаг агаар

`latitude`, `longitude` өгвөл цаг агаарын дуудлага төхөөрөмжийн байршлыг унших шаардлагагүй. Тиймээс виджет шинэчлэх скрипт эсвэл арын горимд ажиллах товчлолоос ашиглаж болно. Координат өгөөгүй бол одоогийн байршлыг ашиглана. Энэ үед Cove дэлгэцэд нээлттэй байх ёстой.

Газрын координатыг `pim.location.geocode`-оор нэг удаа олоорой.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Эх сурвалжийг харуулах

Apple нь аппуудад цаг агаарын мэдээллийн эх сурвалжийг харуулахыг шаарддаг. Цаг агаарын мэдээг виджет, мэдэгдэл, хуудас гээд хаана ч харуулсан `attribution.serviceName`-ийг бичиж, `attribution.legalPageURL` руу холбоос тавиарай.

## Замын чиглэл

`pim.map.getDirections` маршрутын зайг метрээр, явах хугацааг секундээр, замын зааврыг алхам бүрээр буцаана.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` өгөөгүй бол одоогийн байршлаас эхлэх тул Cove нээлттэй байх ёстой. Нийтийн тээврийн маршрутад ихэвчлэн цагийн мэдээлэл ирдэг ч алхамчилсан заавар ирдэггүй.

## Алдаа гарвал

- `needs-foreground` — Cove дэлгэцэд нээлтгүй байхад одоогийн байршлыг хүссэн байна. Энэ нь виджет эсвэл арын горимд ажиллах товчлолд тохиолдож болно. `latitude`, `longitude` өгнө үү.
- `permission-denied` — байршлын хандалт хаалттай. Settings › Apps › Cove › Location хэсгээс асаагаарай.
- `capability-unavailable` — энэ хувилбар эсвэл төхөөрөмжөөс цаг агаарын үйлчилгээнд хандах боломжгүй байна.
- `native-error` эсвэл `timeout` — сүлжээгүй эсвэл Apple-ийн үйлчилгээ хариу өгөөгүй байна. Дараа дахин оролдоорой.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Дараагийн алхам

- Cove-ийн Examples доторх `cove-sdk` хавтаст шууд ажиллуулах `where_am_i.py` жишээ бий. Байршил, хаяг, ойролцоох газар, цаг агаарын мэдээллийг авч, аль нэг нь бүтэлгүйтвэл зохицуулна.
- Температурыг виджетэд харуулаарай. Байрлалын бүтэц болон шинэчлэх скрипт хэрхэн ажилладгийг эндээс үзнэ үү. [Товчтой усны виджет](water-widget.md)
- Өглөөний мэдэгдэлдээ цаг агаар нэмээрэй. [Өдрийн хуваарь нэг мэдэгдлээр](morning-agenda.md)
- Байршил, газрын зургийн бүх метод. [pim лавлах](../reference/pim.md#pim.location.getCurrent)

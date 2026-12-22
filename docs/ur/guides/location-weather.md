# مقام، موسم اور قریبی جگہیں

`pim.location.getCurrent` ڈیوائس کا مقام بتاتا ہے اور `pim.location.reverseGeocode` اسے پتے میں بدلتا ہے۔ `pim.weather.getCurrent` اور `pim.weather.getDaily` اس مقام کے لیے Apple Weather کی معلومات دیتے ہیں اور `pim.map.search` آس پاس کی جگہیں تلاش کرتا ہے۔

## آپ کیا بنائیں گے

ایک اسکرپٹ جو ”ہانگژو میں بارش، 12 °C“، اگلے تین دن کی پیش گوئی اور تین قریب ترین کافی شاپس پرنٹ کرے گی۔ پھر یہ پوچھے گی کہ پہلی کافی شاپ Maps میں کھولنی ہے یا نہیں۔

## آپ کو کیا چاہیے

- Cove اسکرین پر کھلا ہو۔ موجودہ مقام اسی وقت پڑھا جا سکتا ہے۔
- مقام تک رسائی۔ Cove پہلی بار اجازت مانگتا ہے۔
- پتے، موسم اور جگہیں معلوم کرنے کے لیے نیٹ ورک۔

<a id="in-python"></a>

## Python میں اسکرپٹ

اسے `Scripts/weather.py` کے نام سے محفوظ کریں۔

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

- `get_current` سے `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` ملتا ہے۔ اگر آپ صرف اندازاً مقام کی اجازت دیں تو `precise` کی ویلیو false ہوتی ہے۔
- `accuracy="hundredMeters"` ڈیفالٹ `best` سے تیز ہے اور موسم معلوم کرنے کے لیے کافی ہے۔
- درجہ حرارت °C میں اور ہوا کی رفتار km/h میں ملتی ہے۔ اگر دوسری اکائیاں چاہییں تو خود تبدیل کریں۔ صارف کی ترجیح `cove.device.locale.get_all()["measurementSystem"]` سے معلوم ہوتی ہے۔

<a id="in-node"></a>

## Node میں اسکرپٹ

اسے `Scripts/weather.mjs` کے نام سے محفوظ کریں۔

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

## اسکرپٹ چلائیں

Run پر ٹیپ کریں یا ٹرمینل میں یہ کمانڈ چلائیں۔

```sh
python3 Scripts/weather.py
```

Cove پوچھتا ہے کہ کیا یہ کھلے ہونے کے دوران آپ کا مقام استعمال کر سکتا ہے۔ ٹرمینل میں `cove call` بھی ایک بار پوچھتا ہے کہ کیا ٹرمینل کے پروگرام آپ کا مقام استعمال کر سکتے ہیں۔

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## کسی مقررہ جگہ کا موسم

`latitude` اور `longitude` دینے پر موسم کی کالز ڈیوائس کے مقام کے بغیر کام کرتی ہیں، اس لیے ویجٹ کی ریفریش اسکرپٹ یا بیک گراؤنڈ شارٹ کٹ انہیں استعمال کر سکتا ہے۔ یہ پیرامیٹرز نہ دیں تو موجودہ مقام استعمال ہوتا ہے، جس کے لیے Cove اسکرین پر کھلا ہونا چاہیے۔

`pim.location.geocode` سے کسی جگہ کا عرض بلد اور طول بلد ایک بار معلوم کر لیں۔

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## موسم کا ماخذ دکھائیں

Apple کی شرط ہے کہ ایپس موسم کی معلومات کا ماخذ دکھائیں۔ ویجٹ، نوٹیفکیشن یا صفحے پر جہاں بھی موسم دکھائیں، وہاں `attribution.serviceName` دکھائیں اور `attribution.legalPageURL` کا لنک دیں۔

## راستے

`pim.map.getDirections` راستہ بتاتا ہے، جس میں میٹر میں فاصلہ، سیکنڈ میں سفر کا وقت اور راستے کی ہدایات شامل ہیں۔

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` نہ دیں تو راستہ موجودہ مقام سے شروع ہوتا ہے، اس لیے Cove کھلا ہونا چاہیے۔ پبلک ٹرانسپورٹ کے راستوں میں اکثر اوقات ملتے ہیں اور تفصیلی ہدایات دستیاب نہیں ہوتیں۔

## ممکنہ مسائل

- `needs-foreground` تب آتا ہے جب اسکرین پر Cove کھلا نہ ہو اور کوئی ویجٹ یا بیک گراؤنڈ شارٹ کٹ موجودہ مقام مانگے۔ ایسے میں `latitude` اور `longitude` دیں۔
- `permission-denied` کا مطلب ہے مقام تک رسائی بند ہے۔ اسے Settings › Apps › Cove › Location میں آن کریں۔
- `capability-unavailable` کا مطلب ہے اس بلڈ یا ڈیوائس سے موسم کی سروس تک رسائی ممکن نہیں۔
- `native-error` یا `timeout` تب آتا ہے جب نیٹ ورک دستیاب نہ ہو یا Apple کی سروس جواب نہ دے۔ بعد میں دوبارہ کوشش کریں۔

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## اگلے مرحلے

- چلانے کے لیے تیار `where_am_i.py`، Cove کے Examples میں `cove-sdk` فولڈر میں ہے۔ یہ مقام، پتہ، قریبی جگہیں اور موسم بتاتی ہے اور ہر حصے میں خرابی سنبھالتی ہے۔
- ویجٹ میں درجہ حرارت دکھائیں۔ [بٹن والا پانی کا ویجٹ](water-widget.md) لے آؤٹ اور ریفریش اسکرپٹ کا طریقہ دکھاتا ہے۔
- [اپنے دن کی تفصیل صبح کے ایک نوٹیفکیشن میں](morning-agenda.md) موسم بھی شامل کریں۔
- مقام اور نقشے کے تمام میتھڈز [pim ریفرنس](../reference/pim.md#pim.location.getCurrent) میں دیکھیں۔

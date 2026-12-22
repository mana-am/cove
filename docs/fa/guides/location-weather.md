# موقعیت مکانی، آب‌وهوا و جاهای نزدیک

`pim.location.getCurrent` موقعیت دستگاه را می‌دهد، `pim.location.reverseGeocode` آن را به نشانی تبدیل می‌کند، `pim.weather.getCurrent` و `pim.weather.getDaily` آب‌وهوای آنجا را از Apple Weather می‌گیرند و `pim.map.search` جاهای نزدیک را پیدا می‌کند.

## چه می‌سازید

اسکریپتی که «بارانی، ۱۲ درجهٔ سانتی‌گراد در هانگژو»، پیش‌بینی سه روز آینده و سه کافهٔ نزدیک را چاپ می‌کند و بعد پیشنهاد می‌دهد اولین کافه را در Maps باز کنید.

## چه نیاز دارید

- Cove روی صفحه باز باشد. موقعیت فعلی فقط در این حالت خوانده می‌شود.
- مجوز دسترسی به موقعیت مکانی. Cove بار اول آن را درخواست می‌کند.
- اتصال به شبکه برای دریافت نشانی، آب‌وهوا و مکان‌ها.

<a id="in-python"></a>

## اسکریپت Python

فایل را با نام `Scripts/weather.py` ذخیره کنید.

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

- `get_current` مقدار `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` را برمی‌گرداند. اگر فقط اجازهٔ دسترسی به موقعیت تقریبی را داده باشید، `precise` برابر false است.
- `accuracy="hundredMeters"` از حالت پیش‌فرض `best` سریع‌تر است و برای آب‌وهوا دقت کافی دارد.
- دما بر حسب درجهٔ سانتی‌گراد و سرعت باد بر حسب کیلومتر بر ساعت است. اگر واحد دیگری لازم دارید، آن را تبدیل کنید. `cove.device.locale.get_all()["measurementSystem"]` سیستم اندازه‌گیری دلخواه کاربر را نشان می‌دهد.

<a id="in-node"></a>

## اسکریپت Node

فایل را با نام `Scripts/weather.mjs` ذخیره کنید.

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

## اجرا

روی Run بزنید یا این فرمان را در ترمینال وارد کنید.

```sh
python3 Scripts/weather.py
```

Cove می‌پرسد آیا وقتی باز است می‌تواند از موقعیت شما استفاده کند. در ترمینال، `cove call` هم یک بار می‌پرسد آیا برنامه‌های ترمینال می‌توانند به موقعیت شما دسترسی داشته باشند.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## آب‌وهوای یک مکان ثابت

با دادن `latitude` و `longitude`، فراخوانی‌های آب‌وهوا به موقعیت دستگاه نیاز ندارند. بنابراین می‌توانید در اسکریپت به‌روزرسانی ویجت یا میان‌بری که در پس‌زمینه اجرا می‌شود از آن‌ها استفاده کنید. اگر مختصات را ندهید، موقعیت فعلی به کار می‌رود و Cove باید روی صفحه باز باشد.

مختصات مکان را یک بار با `pim.location.geocode` پیدا کنید.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## نمایش منبع

Apple از برنامه‌ها می‌خواهد منبع داده‌های آب‌وهوا را نمایش دهند. هرجا داده‌های آب‌وهوا را نشان می‌دهید (در ویجت، اعلان یا صفحه)، `attribution.serviceName` را نمایش دهید و به `attribution.legalPageURL` پیوند بدهید.

## مسیریابی

`pim.map.getDirections` مسیر را همراه با مسافت بر حسب متر، زمان سفر بر حسب ثانیه و مراحل مسیر برمی‌گرداند.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

اگر `origin` را ندهید، مسیر از موقعیت فعلی شروع می‌شود و Cove باید باز باشد. مسیرهای حمل‌ونقل عمومی اغلب فقط زمان‌ها را دارند.

## مشکلات احتمالی

- `needs-foreground` یعنی موقعیت فعلی زمانی درخواست شده که Cove روی صفحه باز نبوده (مثلاً از ویجت یا میان‌بر پس‌زمینه). در عوض `latitude` و `longitude` را بدهید.
- `permission-denied` یعنی دسترسی به موقعیت خاموش است. آن را در Settings › Apps › Cove › Location فعال کنید.
- `capability-unavailable` یعنی سرویس آب‌وهوا از این نسخه یا دستگاه در دسترس نیست.
- `native-error` یا `timeout` یعنی اتصال به شبکه برقرار نیست یا سرویس Apple پاسخ نداده است. بعداً دوباره امتحان کنید.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## گام‌های بعدی

- نسخهٔ آمادهٔ اجرا، `where_am_i.py`، در پوشهٔ `cove-sdk` بخش نمونه‌های Cove است. موقعیت، نشانی، جاهای نزدیک و آب‌وهوا را می‌گیرد و خطای هر بخش را جداگانه مدیریت می‌کند.
- برای نمایش دما در ویجت، چیدمان و اسکریپت به‌روزرسانی را در [ویجت ثبت مصرف آب با یک دکمه](water-widget.md) ببینید.
- آب‌وهوا را به [برنامهٔ روزتان در یک اعلان صبحگاهی](morning-agenda.md) اضافه کنید.
- همهٔ متدهای موقعیت و نقشه را در [مرجع pim](../reference/pim.md#pim.location.getCurrent) ببینید.

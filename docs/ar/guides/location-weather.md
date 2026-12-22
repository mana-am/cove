# الموقع والطقس والأماكن القريبة

تحدّد `pim.location.getCurrent` موقع الجهاز، وتحوّل `pim.location.reverseGeocode` الإحداثيات إلى عنوان. وتعرض `pim.weather.getCurrent` و`pim.weather.getDaily` بيانات طقس Apple لذلك الموقع، فيما تبحث `pim.map.search` عن الأماكن القريبة منه.

## ما الذي ستنشئه؟

سكربت يطبع حالة الطقس، مثل «ممطر، 12 °C في هانغتشو»، وتوقعات الأيام الثلاثة المقبلة وأقرب ثلاثة مقاهٍ، ثم يعرض فتح أول مقهى في تطبيق «الخرائط».

## ما تحتاج إليه

- أن يكون Cove مفتوحًا على الشاشة، فهذا شرط لقراءة الموقع الحالي.
- إذن الوصول إلى الموقع. يطلبه Cove في المرة الأولى.
- اتصال بالشبكة لجلب العناوين والطقس والأماكن.

<a id="in-python"></a>

## السكربت بلغة Python

احفظه باسم `Scripts/weather.py`.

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

- تعيد `get_current` الكائن `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. تكون قيمة `precise` هي false إذا سمحت بالوصول إلى الموقع التقريبي فقط.
- الخيار `accuracy="hundredMeters"` أسرع من الخيار الافتراضي `best`، ودقّته كافية للطقس.
- درجات الحرارة بوحدة °C وسرعة الرياح بوحدة كم/س. حوّلها إذا احتجت إلى وحدات أخرى. تخبرك `cove.device.locale.get_all()["measurementSystem"]` بنظام القياس الذي يفضّله المستخدم.

<a id="in-node"></a>

## السكربت في Node

احفظه باسم `Scripts/weather.mjs`.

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

## تشغيل السكربت

اضغط على «تشغيل» أو نفّذ الأمر التالي في الطرفية:

```sh
python3 Scripts/weather.py
```

يسألك Cove إن كنت تسمح له باستخدام موقعك أثناء فتحه. وعند استخدام `cove call` من الطرفية، يطلب أيضًا إذنًا لمرة واحدة للسماح لبرامج الطرفية باستخدام موقعك:

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## طقس مكان ثابت

إذا مرّرت `latitude` و`longitude`، تستغني استدعاءات الطقس عن موقع الجهاز، فيمكن استخدامها في سكربت تحديث أداة أو اختصار يعمل في الخلفية. عند عدم تمريرهما، تستخدم الدوال الموقع الحالي، وهو يتطلب فتح Cove على الشاشة.

اعثر على إحداثيات المكان مرة واحدة باستخدام `pim.location.geocode`:

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## عرض المصدر

تشترط Apple أن تعرض التطبيقات مصدر بيانات الطقس. أينما عرضت هذه البيانات، سواء في أداة أو إشعار أو صفحة، اعرض `attribution.serviceName` وأضف رابطًا إلى `attribution.legalPageURL`.

## الاتجاهات

تعيد `pim.map.getDirections` مسارًا يتضمن المسافة بالأمتار ومدة الرحلة بالثواني وخطوات الوصول.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

إذا لم تمرّر `origin`، يبدأ المسار من موقعك الحالي، لذا يجب أن يكون Cove مفتوحًا. غالبًا ما تتضمن مسارات النقل العام أوقاتًا دون خطوات تفصيلية.

## المشكلات المحتملة

- `needs-foreground` يظهر عند طلب الموقع الحالي وCove غير ظاهر على الشاشة، مثلًا من أداة أو اختصار في الخلفية. مرّر `latitude` و`longitude`.
- `permission-denied` يعني أن الوصول إلى الموقع متوقف. فعّله في الإعدادات › التطبيقات › Cove › الموقع.
- `capability-unavailable` يعني أن خدمة الطقس غير متاحة على هذه النسخة أو هذا الجهاز.
- `native-error` أو `timeout` يعني أن الاتصال بالشبكة منقطع أو أن خدمة Apple لم تستجب. جرّب مجددًا لاحقًا.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## الخطوات التالية

- جرّب النسخة الجاهزة `where_am_i.py` في مجلد `cove-sdk` ضمن أمثلة Cove. تعرض الموقع والعنوان والأماكن القريبة والطقس، وتتعامل مع تعذّر كل خطوة على حدة.
- اعرض درجة الحرارة في أداة. يوضّح دليل [أداة لتتبّع شرب الماء بزر](water-widget.md) كيف تعمل التخطيطات وسكربتات التحديث.
- أضف الطقس إلى [يومك في إشعار صباحي واحد](morning-agenda.md).
- اطّلع على جميع دوال الموقع والخرائط في [مرجع pim](../reference/pim.md#pim.location.getCurrent).

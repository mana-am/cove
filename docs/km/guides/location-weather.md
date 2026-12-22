# ទីតាំង អាកាសធាតុ និងកន្លែងក្បែរៗ

`pim.location.getCurrent` ប្រាប់ទីតាំងឧបករណ៍។ `pim.location.reverseGeocode` បម្លែងទីតាំងនោះជាអាសយដ្ឋាន។ `pim.weather.getCurrent` និង `pim.weather.getDaily` ផ្តល់អាកាសធាតុពី Apple សម្រាប់ទីតាំងនោះ ហើយ `pim.map.search` ស្វែងរកកន្លែងនៅជុំវិញ។

## អ្វីដែលអ្នកនឹងបង្កើត

ស្គ្រីបដែលបង្ហាញ «មានភ្លៀង 12 °C នៅហាងចូវ» ការព្យាករណ៍បីថ្ងៃបន្ទាប់ និងហាងកាហ្វេបីដែលនៅជិតបំផុត រួចសួរថាតើអ្នកចង់បើកហាងទីមួយក្នុងកម្មវិធីផែនទីឬទេ។

## អ្វីដែលអ្នកត្រូវការ

- បើក Cove លើអេក្រង់។ វាអានទីតាំងបច្ចុប្បន្នបានតែពេលបើក។
- សិទ្ធិប្រើទីតាំង។ Cove សុំនៅលើកដំបូង។
- ការតភ្ជាប់អ៊ីនធឺណិតសម្រាប់អាសយដ្ឋាន អាកាសធាតុ និងកន្លែងក្បែរៗ។

<a id="in-python"></a>

## ស្គ្រីបក្នុង Python

រក្សាទុកជា `Scripts/weather.py`។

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

- `get_current` បញ្ជូន `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` មកវិញ។ `precise` មានតម្លៃ false បើអ្នកអនុញ្ញាតតែទីតាំងប្រហាក់ប្រហែល។
- `accuracy="hundredMeters"` លឿនជាងលំនាំដើម `best` ហើយមានភាពត្រឹមត្រូវគ្រប់គ្រាន់សម្រាប់អាកាសធាតុ។
- សីតុណ្ហភាពគិតជា °C ហើយល្បឿនខ្យល់គិតជា km/h។ បើត្រូវការឯកតាផ្សេង សូមបម្លែងដោយខ្លួនឯង។ `cove.device.locale.get_all()["measurementSystem"]` ប្រាប់ថាអ្នកប្រើចូលចិត្តប្រព័ន្ធរង្វាស់មួយណា។

<a id="in-node"></a>

## ស្គ្រីបក្នុង Node

រក្សាទុកជា `Scripts/weather.mjs`។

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

## ដំណើរការស្គ្រីប

ចុច Run ឬវាយក្នុងស្ថានីយ៖

```sh
python3 Scripts/weather.py
```

Cove សួរថាតើអាចប្រើទីតាំងរបស់អ្នកពេលវាកំពុងបើកឬទេ។ ពីស្ថានីយ `cove call` ក៏សួរម្តងដែរថាតើកម្មវិធីស្ថានីយអាចប្រើទីតាំងរបស់អ្នកឬទេ៖

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## អាកាសធាតុសម្រាប់ទីតាំងថេរ

ពេលផ្តល់ `latitude` និង `longitude` មេតូដអាកាសធាតុប្រើកូអរដោនេទាំងនោះ ដូច្នេះស្គ្រីបធ្វើបច្ចុប្បន្នភាពធាតុក្រាហ្វិក ឬផ្លូវកាត់ដែលដំណើរការក្នុងផ្ទៃខាងក្រោយក៏អាចហៅវាបាន។ បើមិនផ្តល់ទេ វាប្រើទីតាំងបច្ចុប្បន្ន ដែលត្រូវការ Cove បើកលើអេក្រង់។

រកកូអរដោនេរបស់ទីតាំងម្តងដោយប្រើ `pim.location.geocode`៖

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## បង្ហាញប្រភព

Apple តម្រូវឱ្យកម្មវិធីបង្ហាញប្រភពទិន្នន័យអាកាសធាតុ។ គ្រប់កន្លែងដែលអ្នកបង្ហាញទិន្នន័យនេះ (ធាតុក្រាហ្វិក ការជូនដំណឹង ឬទំព័រ) សូមបង្ហាញ `attribution.serviceName` និងភ្ជាប់តំណទៅ `attribution.legalPageURL`។

## ទិសដៅធ្វើដំណើរ

`pim.map.getDirections` បញ្ជូនផ្លូវធ្វើដំណើរ រួមមានចម្ងាយគិតជាម៉ែត្រ រយៈពេលគិតជាវិនាទី និងជំហានតាមផ្លូវ។

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

បើមិនផ្តល់ `origin` វាចាប់ផ្តើមពីទីតាំងបច្ចុប្បន្ន ដូច្នេះត្រូវបើក Cove។ ផ្លូវដឹកជញ្ជូនសាធារណៈច្រើនតែមានព័ត៌មានម៉ោង តែគ្មានជំហានតាមផ្លូវ។

## បញ្ហាដែលអាចកើតឡើង

- `needs-foreground`៖ ស្គ្រីបស្នើទីតាំងបច្ចុប្បន្នពេល Cove មិនបើកលើអេក្រង់ (ពីធាតុក្រាហ្វិក ឬផ្លូវកាត់ក្នុងផ្ទៃខាងក្រោយ)។ សូមផ្តល់ `latitude` និង `longitude`។
- `permission-denied`៖ សិទ្ធិប្រើទីតាំងត្រូវបានបិទ។ បើកវិញនៅ ការកំណត់ › កម្មវិធី › Cove › ទីតាំង។
- `capability-unavailable`៖ កំណែកម្មវិធី ឬឧបករណ៍នេះមិនអាចភ្ជាប់ទៅសេវាអាកាសធាតុបាន។
- `native-error` ឬ `timeout`៖ គ្មានអ៊ីនធឺណិត ឬសេវារបស់ Apple មិនឆ្លើយតប។ សាកម្តងទៀតនៅពេលក្រោយ។

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## ជំហានបន្ទាប់

- សាក `where_am_i.py` ក្នុងថត `cove-sdk` នៃឧទាហរណ៍របស់ Cove។ វាយកទីតាំង អាសយដ្ឋាន កន្លែងក្បែរៗ និងអាកាសធាតុ ហើយដោះស្រាយកំហុសនៃផ្នែកនីមួយៗ។
- ដាក់សីតុណ្ហភាពក្នុងធាតុក្រាហ្វិក។ [ធាតុក្រាហ្វិកកត់ត្រាការផឹកទឹកដែលមានប៊ូតុង](water-widget.md) បង្ហាញពីរបៀបរៀបចំប្លង់ និងស្គ្រីបធ្វើបច្ចុប្បន្នភាព។
- បន្ថែមអាកាសធាតុទៅ [របៀបវារៈថ្ងៃនេះក្នុងការជូនដំណឹងពេលព្រឹក](morning-agenda.md)។
- មើលគ្រប់មេតូដសម្រាប់ទីតាំង និងផែនទី។ [ឯកសារយោង pim](../reference/pim.md#pim.location.getCurrent)

# Орналасқан жер, ауа райы және маңайдағы орындар

`pim.location.getCurrent` құрылғының тұрған жерін анықтайды, ал `pim.location.reverseGeocode` сол координаттардан мекенжайды табады. `pim.weather.getCurrent` және `pim.weather.getDaily` сол жердің ауа райын Apple қызметінен алады. `pim.map.search` маңайдағы орындарды іздейді.

## Не жасайсыз

Скрипт «Ханчжоуда жаңбыр, 12 °C» деген мәліметті, алдағы үш күннің болжамын және ең жақын үш кофехананы шығарады. Содан кейін бірінші кофехананы «Карталар» қолданбасында ашуды ұсынады.

## Не қажет

- Cove экранда ашық тұруы керек. Ағымдағы орын Cove ашық кезде ғана анықталады.
- Орналасқан жерді анықтауға рұқсат. Cove оны алғаш рет сұрайды.
- Мекенжай, ауа райы және жақын жерлер туралы дерек алу үшін интернет қажет.

<a id="in-python"></a>

## Python скрипті

`Scripts/weather.py` деп сақтаңыз.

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

- `get_current` нәтижесі — `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Тек шамамен тұрған жерді анықтауға рұқсат берсеңіз, `precise` мәні false болады.
- `accuracy="hundredMeters"` әдепкі `best` режимінен жылдам және ауа райын білуге жеткілікті.
- Температура °C-пен, жел жылдамдығы км/сағ-пен беріледі. Қажет болса, мәндерді өзіңіз түрлендіріңіз. `cove.device.locale.get_all()["measurementSystem"]` пайдаланушы таңдаған өлшем жүйесін көрсетеді.

<a id="in-node"></a>

## Node скрипті

`Scripts/weather.mjs` деп сақтаңыз.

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

## Іске қосу

«Іске қосу» түймесін түртіңіз немесе терминалға мына пәрменді енгізіңіз:

```sh
python3 Scripts/weather.py
```

Cove ашық тұрған кезде орналасқан жеріңізді анықтауға рұқсат сұрайды. Терминалда `cove call` терминал бағдарламаларына орныңызды анықтауға рұқсат беруді де бір рет сұрайды:

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Белгілі бір жердің ауа райы

`latitude` және `longitude` берілсе, ауа райы әдістеріне құрылғының тұрған жері қажет болмайды. Сондықтан оларды виджетті жаңарту скриптінен немесе фондық пәрменнен шақыруға болады. Координаттар берілмесе, ағымдағы орын пайдаланылады және Cove экранда ашық тұруы керек.

Қажетті жердің координаттарын `pim.location.geocode` арқылы бір рет анықтап алыңыз:

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Дереккөзді көрсету

Apple қолданбалардан ауа райының дереккөзін көрсетуді талап етеді. Ауа райын виджетте, хабарландыруда немесе бетте көрсетсеңіз, `attribution.serviceName` атауын беріп, `attribution.legalPageURL` мекенжайына сілтеме жасаңыз.

## Бағыттар

`pim.map.getDirections` маршрутты қайтарады. Онда қашықтық метрмен, жолға кететін уақыт секундпен және жүру қадамдары беріледі.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` берілмесе, маршрут ағымдағы орыннан басталады, сондықтан Cove ашық тұруы керек. Қоғамдық көлік маршруттарында көбіне уақыт көрсетіліп, жүру қадамдары берілмейді.

## Қате шықса

- `needs-foreground` — ағымдағы орынды Cove экранда тұрмаған кезде, мысалы, виджеттен немесе фондық пәрменнен сұрадыңыз. `latitude` және `longitude` мәндерін беріңіз.
- `permission-denied` — орынды анықтауға рұқсат өшірулі. Оны «Реттеулер › Қолданбалар › Cove › Орналасқан жер» бөлімінен қосыңыз.
- `capability-unavailable` — ауа райы қызметіне осы құрастырылымнан немесе құрылғыдан қосылу мүмкін емес.
- `native-error` немесе `timeout` — интернет байланысы жоқ немесе Apple қызметі жауап бермеді. Кейін қайталап көріңіз.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Келесі қадамдар

- Дайын `where_am_i.py` скриптін Cove мысалдарының `cove-sdk` қалтасынан табасыз. Ол орынды, мекенжайды, маңайдағы орындар мен ауа райын көрсетіп, әр әрекеттің қатесін бөлек өңдейді.
- Температураны виджетке шығарыңыз. Орналасу үлгілері мен жаңарту скрипттерін [Түймесі бар су ішу виджеті](water-widget.md) нұсқаулығынан қараңыз.
- Ауа райын [таңғы хабарландыруға](morning-agenda.md) қосыңыз.
- Орналасқан жер мен картаның барлық әдісін [pim анықтамалығынан](../reference/pim.md#pim.location.getCurrent) қараңыз.

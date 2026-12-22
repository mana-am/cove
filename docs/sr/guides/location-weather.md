# Локација, време и места у близини

Метода `pim.location.getCurrent` очитава локацију уређаја, `pim.location.reverseGeocode` претвара је у адресу, `pim.weather.getCurrent` и `pim.weather.getDaily` дају податке из апликације Време за ту локацију, а `pim.map.search` проналази места у близини.

## Шта ћете направити

Скрипту која исписује „Киша, 12 °C у Хангџоуу“, прогнозу за наредна три дана и три најближа кафића. Затим нуди да први кафић отвори у апликацији Мапе.

## Шта вам је потребно

- Cove отворен на екрану, јер се тренутна локација очитава само док је апликација видљива.
- Дозвола за приступ локацији. Cove је тражи први пут.
- Интернет веза за адресе, временску прогнозу и места.

<a id="in-python"></a>

## Скрипта у Python-у

Сачувајте је као `Scripts/weather.py`.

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

- Метода `get_current` враћа `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Вредност `precise` је нетачна кад сте дозволили само приближну локацију.
- Подешавање `accuracy="hundredMeters"` брже је од подразумеваног `best` и довољно је прецизно за прогнозу.
- Температура је у °C, а брзина ветра у km/h. Ако су вам потребне друге јединице, прерачунајте вредности. Израз `cove.device.locale.get_all()["measurementSystem"]` показује који систем мера корисник користи.

<a id="in-node"></a>

## Скрипта у Node-у

Сачувајте је као `Scripts/weather.mjs`.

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

## Покрените скрипту

Додирните „Покрени“ или унесите у терминал:

```sh
python3 Scripts/weather.py
```

Cove пита да ли сме да користи вашу локацију док је отворен. При употреби команде `cove call` у терминалу, Cove ће вас једном питати и да ли терминалски програми смеју да користе локацију:

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Временска прогноза за одређено место

Кад задате `latitude` и `longitude`, методама за временску прогнозу није потребна локација уређаја. Зато можете да их користите у скрипти за освежавање виџета или у пречици која ради у позадини. Без координата користе тренутну локацију, за шта Cove мора да буде на екрану.

Координате места довољно је да једном пронађете помоћу `pim.location.geocode`:

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Наведите извор

Apple захтева да апликације наведу извор временских података. Где год их приказујете, у виџету, обавештењу или на страници, прикажите `attribution.serviceName` и додајте везу до `attribution.legalPageURL`.

## Упутства за пут

Метода `pim.map.getDirections` враћа руту са дужином у метрима, трајањем путовања у секундама и корацима пута:

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Ако изоставите `origin`, рута почиње на тренутној локацији, па Cove мора да буде отворен. Руте јавног превоза често садрже времена, али без појединачних корака.

## Шта може да пође по злу

- `needs-foreground`: тренутна локација је затражена док Cove није био на екрану, рецимо из виџета или пречице у позадини. Проследите `latitude` и `longitude`.
- `permission-denied`: приступ локацији је искључен. Укључите га у Подешавања › Апликације › Cove › Локација.
- `capability-unavailable`: метеоролошка услуга није доступна из ове верзије апликације или са овог уређаја.
- `native-error` или `timeout`: нема мреже или Apple сервис није одговорио. Покушајте касније.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Следећи кораци

- Покрените готов пример `where_am_i.py` из фасцикле `cove-sdk` међу Cove примерима. Приказује локацију, адресу, места у близини и прогнозу, а грешке обрађује за сваки податак засебно.
- Прикажите температуру у виџету. Водич [Виџет за праћење уноса воде са дугметом](water-widget.md) показује како раде распореди и скрипте за освежавање.
- Додајте временску прогнозу у [Ваш дан у једном јутарњем обавештењу](morning-agenda.md).
- Све методе за локацију и мапе потражите у [референтном приручнику за pim](../reference/pim.md#pim.location.getCurrent).

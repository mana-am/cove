# Локација, временска прогноза и места во близина

`pim.location.getCurrent` ја чита локацијата на уредот, а `pim.location.reverseGeocode` ја претвора во адреса. `pim.weather.getCurrent` и `pim.weather.getDaily` даваат податоци од Apple Weather за таа локација, а `pim.map.search` наоѓа места во близина.

## Што ќе направите

Скрипта што печати „Дождливо, 12 °C во Хангџоу“, прогноза за следните три дена и список со трите најблиски кафулиња, па нуди да го отвори првото во Maps.

## Што ви треба

- Cove отворен на екранот. Тековната локација се чита само додека е отворен.
- Дозвола за пристап до локацијата. Cove ја бара при првото извршување.
- Мрежна врска за адреси, временска прогноза и места.

<a id="in-python"></a>

## Скриптата во Python

Зачувајте ја како `Scripts/weather.py`.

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

- `get_current` враќа `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. `precise` има вредност false ако сте дозволиле само приближна локација.
- `accuracy="hundredMeters"` е побрзо од стандардното `best` и е доволно за временска прогноза.
- Температурите се во °C, а брзината на ветерот во km/h. Ако ви требаат други единици, претворете ги сами. `cove.device.locale.get_all()["measurementSystem"]` покажува кој систем на мерни единици го претпочита корисникот.

<a id="in-node"></a>

## Скриптата во Node

Зачувајте ја како `Scripts/weather.mjs`.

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

## Стартувајте ја скриптата

Допрете Run или внесете ја командата во терминалот.

```sh
python3 Scripts/weather.py
```

Cove прашува дали може да ја користи вашата локација додека е отворен. Кога користите `cove call` од терминалот, Cove уште еднаш прашува дали терминалските програми смеат да ја користат локацијата. Одговорот се памети.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Временска прогноза за зададено место

Со `latitude` и `longitude`, повиците за временска прогноза работат и од скрипта за освежување виџет или од кратенка во заднина, бидејќи координатите се веќе зададени. Ако ги изоставите, се користи тековната локација, за што Cove мора да е на екранот.

Најдете ги координатите на местото еднаш со `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Прикажете го изворот

Apple бара апликациите да го прикажуваат изворот на временските податоци. Каде и да ги прикажувате, во виџет, известување или страница, прикажете го `attribution.serviceName` и додајте врска до `attribution.legalPageURL`.

## Насоки

`pim.map.getDirections` враќа маршрута со растојание во метри, време на патување во секунди и чекори.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Ако го изоставите `origin`, маршрутата почнува од тековната локација, па Cove мора да е отворен. Маршрутите со јавен превоз често содржат само времиња.

## Што може да тргне наопаку

- `needs-foreground`. Побарана е тековната локација додека Cove е надвор од екранот, на пример од виџет или кратенка во заднина. Задајте ги `latitude` и `longitude`.
- `permission-denied`. Пристапот до локацијата е исклучен. Вклучете го во Settings › Apps › Cove › Location.
- `capability-unavailable`. Услугата за временска прогноза е недостапна од оваа верзија или уред.
- `native-error` или `timeout`. Нема мрежна врска или услугата на Apple не одговорила. Обидете се повторно подоцна.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Следни чекори

- Готов пример е `where_am_i.py` во папката `cove-sdk` во Examples во Cove. Прикажува локација, адреса, места во близина и временска прогноза и ги обработува грешките за секој дел.
- Прикажете ја температурата во виџет. [Виџет за вода со копче](water-widget.md) покажува како работат распоредите и скриптите за освежување.
- Додајте ја прогнозата во [Вашиот ден во едно утринско известување](morning-agenda.md).
- Сите методи за локација и карти се во [референцата за pim](../reference/pim.md#pim.location.getCurrent).

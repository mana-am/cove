# Местоположение, прогноза и места наблизо

`pim.location.getCurrent` връща местоположението на устройството, `pim.location.reverseGeocode` намира адреса по координатите, `pim.weather.getCurrent` и `pim.weather.getDaily` дават прогнозата на Apple за мястото, а `pim.map.search` намира обекти наблизо.

## Какво ще направите

Скриптът извежда „Дъжд, 12 °C в Ханджоу“, прогнозата за следващите три дни и трите най-близки кафенета. После предлага да отвори първото в „Карти“.

## Какво ви трябва

- Cove трябва да е отворен на екрана, за да прочете текущото местоположение.
- Достъп до местоположението. Cove ще поиска разрешение при първото изпълнение.
- Мрежова връзка за адресите, прогнозата и местата.

<a id="in-python"></a>

## Скриптът в Python

Запазете го като `Scripts/weather.py`.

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

- `get_current` връща `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. `precise` е false, когато сте разрешили достъп само до приблизителното местоположение.
- `accuracy="hundredMeters"` е по-бърза настройка от `best` по подразбиране и е достатъчна за прогнозата.
- Температурите са в °C, а скоростта на вятъра — в км/ч. При нужда ги преобразувайте сами. `cove.device.locale.get_all()["measurementSystem"]` показва предпочитаната от потребителя система за измерване.

<a id="in-node"></a>

## Скриптът в Node

Запазете го като `Scripts/weather.mjs`.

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

## Как да го стартирате

Докоснете Run или въведете в терминала следната команда.

```sh
python3 Scripts/weather.py
```

Cove пита дали може да използва местоположението ви, докато е отворен. При изпълнение от терминала `cove call` също пита веднъж дали терминалните програми могат да използват местоположението ви.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Прогноза за определено място

С `latitude` и `longitude` извикванията за прогноза работят без местоположението на устройството, затова можете да ги използвате в скрипт за обновяване на уиджет или команда във фонов режим. Ако пропуснете координатите, се използва текущото местоположение, за което Cove трябва да е на екрана.

Намерете координатите на мястото веднъж с `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Посочете източника

Apple изисква приложенията да посочват откъде идва прогнозата. Навсякъде, където показвате данни за времето (уиджет, известие или страница), покажете `attribution.serviceName` и добавете връзка към `attribution.legalPageURL`.

## Упътвания

`pim.map.getDirections` връща маршрут с разстояние в метри, време за пътуване в секунди и указания по стъпки.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Ако пропуснете `origin`, маршрутът започва от текущото местоположение и Cove трябва да е отворен. Маршрутите с обществен транспорт често съдържат само часове, без указания по стъпки.

## Какво може да се обърка

- `needs-foreground` — поискано е текущото местоположение, докато Cove е извън екрана (от уиджет или команда във фонов режим). Подайте `latitude` и `longitude`.
- `permission-denied` — достъпът до местоположението е изключен. Включете го в Настройки › Приложения › Cove › Местоположение.
- `capability-unavailable` — услугата за прогноза е недостъпна от тази версия или устройство.
- `native-error` или `timeout` — няма мрежова връзка или услугата на Apple не е отговорила. Опитайте отново по-късно.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Следващи стъпки

- Готов скрипт е `where_am_i.py` в папката `cove-sdk` на примерите на Cove. Той обработва поотделно грешките при извличане на местоположение, адрес, места наблизо и прогноза.
- Покажете температурата в уиджет. [Уиджет за вода с бутон](water-widget.md) показва как работят оформленията и скриптовете за обновяване.
- Добавете прогнозата към [Денят ви в едно сутрешно известие](morning-agenda.md).
- Вижте всички методи за местоположение и карти в [Справочник за pim](../reference/pim.md#pim.location.getCurrent).

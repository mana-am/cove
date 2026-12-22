# Геопозиція, погода й місця поблизу

Метод `pim.location.getCurrent` визначає геопозицію пристрою, а `pim.location.reverseGeocode` знаходить адресу за координатами. Методи `pim.weather.getCurrent` і `pim.weather.getDaily` отримують дані для цієї місцевості з програми «Погода» від Apple, а `pim.map.search` знаходить місця поблизу.

## Що ви створите

Скрипт виведе «Дощ, 12 °C у Ханчжоу», прогноз на найближчі три дні й список трьох найближчих кав’ярень. Потім він запропонує відкрити першу в програмі «Карти».

## Що знадобиться

- Cove має бути відкрито на екрані, щоб отримати поточну геопозицію.
- Доступ до геопозиції. Cove запитає його під час першого виклику.
- Підключення до мережі для пошуку адрес і місць та отримання погоди.

<a id="in-python"></a>

## Скрипт на Python

Збережіть його як `Scripts/weather.py`.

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

- Метод `get_current` повертає `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Якщо ви дозволили доступ лише до приблизної геопозиції, `precise` має значення false.
- З параметром `accuracy="hundredMeters"` виклик працює швидше, ніж із типовим `best`, а точності достатньо для прогнозу погоди.
- Температура подається в °C, а швидкість вітру — у км/год. Якщо потрібні інші одиниці, перетворіть їх самостійно. Виклик `cove.device.locale.get_all()["measurementSystem"]` підкаже, яку систему одиниць вибрав користувач.

<a id="in-node"></a>

## Скрипт на Node

Збережіть його як `Scripts/weather.mjs`.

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

## Запустіть скрипт

Торкніть «Запустити» або введіть команду в терміналі.

```sh
python3 Scripts/weather.py
```

Cove запитає, чи можна використовувати вашу геопозицію, коли програму відкрито. Під час виклику `cove call` із термінала Cove також один раз запитає, чи можуть програми термінала використовувати вашу геопозицію.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Погода для заданого місця

З параметрами `latitude` і `longitude` методам прогнозу погоди не потрібна геопозиція пристрою, тож їх можна викликати зі скрипту оновлення віджета або фонової швидкої команди. Без цих параметрів вони використовують поточну геопозицію, для чого Cove має бути відкрито на екрані.

Достатньо один раз знайти координати місця за допомогою `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Укажіть джерело

Apple вимагає вказувати джерело даних про погоду. Щоразу, коли показуєте такі дані у віджеті, сповіщенні чи на сторінці, виводьте `attribution.serviceName` і додавайте посилання на `attribution.legalPageURL`.

## Маршрути

Метод `pim.map.getDirections` повертає маршрут із відстанню в метрах, часом у дорозі в секундах і покроковими вказівками.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Без параметра `origin` маршрут починається з поточної геопозиції, тож Cove має бути відкрито. Для маршрутів громадським транспортом часто доступний час у дорозі, а покрокових вказівок може не бути.

## Що може піти не так

- `needs-foreground` означає, що поточну геопозицію запитали, коли Cove не було відкрито на екрані, наприклад із віджета чи фонової швидкої команди. Передайте `latitude` і `longitude`.
- `permission-denied` означає, що доступ до геопозиції вимкнено. Увімкніть його в меню «Параметри › Програми › Cove › Геопозиція».
- `capability-unavailable` означає, що служба погоди недоступна в цій збірці чи на цьому пристрої.
- `native-error` або `timeout` означає, що немає підключення до мережі або служба Apple не відповіла. Спробуйте пізніше.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Що далі

- Готовий скрипт `where_am_i.py` є в папці `cove-sdk` у прикладах Cove. Він визначає геопозицію, адресу, місця поблизу й погоду та обробляє помилки кожної операції.
- Покажіть температуру у віджеті. У посібнику [Віджет обліку води з кнопкою](water-widget.md) описано макети й скрипти оновлення.
- Додайте прогноз до [ранкового сповіщення з планом на день](morning-agenda.md).
- Усі методи геопозиції та карт наведено в [довіднику з pim](../reference/pim.md#pim.location.getCurrent).

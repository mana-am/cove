# Геопозиция, погода и места поблизости

Метод `pim.location.getCurrent` определяет геопозицию устройства, `pim.location.reverseGeocode` находит адрес по координатам, `pim.weather.getCurrent` и `pim.weather.getDaily` получают данные о погоде от Apple, а `pim.map.search` ищет места поблизости.

## Что получится

Скрипт выведет текущую погоду, например «Дождь, 12 °C в Ханчжоу», прогноз на ближайшие три дня и три ближайшие кофейни. Затем он предложит открыть первую кофейню в приложении «Карты».

## Что понадобится

- Открытое на экране приложение Cove. Текущая геопозиция определяется только в этом режиме.
- Доступ к геопозиции. Cove запросит его при первом вызове.
- Подключение к сети для поиска адресов и мест и получения прогноза.

<a id="in-python"></a>

## Скрипт на Python

Сохраните его как `Scripts/weather.py`.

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

- Метод `get_current` возвращает `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Если вы разрешили определять только приблизительную геопозицию, `precise` имеет значение false.
- С параметром `accuracy="hundredMeters"` геопозиция определяется быстрее, чем со значением по умолчанию `best`. Для прогноза погоды такой точности достаточно.
- Температура указана в °C, скорость ветра — в км/ч. При необходимости преобразуйте значения в нужные единицы. Система измерения пользователя доступна через `cove.device.locale.get_all()["measurementSystem"]`.

<a id="in-node"></a>

## Скрипт на Node

Сохраните его как `Scripts/weather.mjs`.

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

## Запуск

Нажмите «Выполнить» или введите в терминале следующую команду.

```sh
python3 Scripts/weather.py
```

Cove спросит, можно ли использовать геопозицию, пока приложение открыто. При использовании `cove call` в терминале Cove также один раз спросит, разрешено ли программам терминала использовать геопозицию.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Погода в заданном месте

Если передать `latitude` и `longitude`, методы погоды смогут работать без доступа к геопозиции устройства. Их можно вызывать из скрипта обновления виджета или фоновой быстрой команды. Если координаты не переданы, методы используют текущую геопозицию, для определения которой Cove должен быть открыт на экране.

Координаты места достаточно один раз узнать через `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Укажите источник прогноза

Apple требует указывать источник данных о погоде. Везде, где вы показываете погоду, будь то виджет, уведомление или страница, выводите `attribution.serviceName` и ссылку на `attribution.legalPageURL`.

## Маршруты

Метод `pim.map.getDirections` возвращает маршрут с расстоянием в метрах, временем в пути в секундах и списком указаний.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Без параметра `origin` маршрут строится от текущей геопозиции, поэтому Cove должен быть открыт. Для маршрутов на общественном транспорте часто доступно только время в пути, без пошаговых указаний.

## Возможные ошибки

- `needs-foreground` — текущая геопозиция запрошена, когда Cove не был открыт на экране, например из виджета или фоновой быстрой команды. Передайте `latitude` и `longitude`.
- `permission-denied` — доступ к геопозиции отключён. Включите его в разделе «Настройки › Приложения › Cove › Геопозиция».
- `capability-unavailable` — служба погоды недоступна для этой сборки или устройства.
- `native-error` или `timeout` — сеть недоступна или служба Apple не ответила. Повторите попытку позже.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Что дальше

- Готовый скрипт `where_am_i.py` находится в папке `cove-sdk` в примерах Cove. Он определяет геопозицию, находит адрес и места поблизости, получает погоду и корректно обрабатывает сбои на каждом шаге.
- Выведите температуру в виджете. В руководстве [«Виджет учёта воды с кнопкой»](water-widget.md) объясняется работа макетов и скриптов обновления.
- Добавьте прогноз в [«Ваш день в одном утреннем уведомлении»](morning-agenda.md).
- Все методы геопозиции и карт описаны в [справочнике pim](../reference/pim.md#pim.location.getCurrent).

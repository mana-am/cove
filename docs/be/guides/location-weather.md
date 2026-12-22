# Геапазіцыя, надвор’е і месцы паблізу

`pim.location.getCurrent` вызначае, дзе знаходзіцца прылада, а `pim.location.reverseGeocode` знаходзіць адрас па каардынатах. `pim.weather.getCurrent` і `pim.weather.getDaily` атрымліваюць звесткі Apple Weather для гэтага месца, а `pim.map.search` знаходзіць месцы паблізу.

## Што атрымаецца

Скрыпт выводзіць паведамленне кшталту «У Ханчжоу дождж, 12 °C», прагноз на тры бліжэйшыя дні і тры найбліжэйшыя кавярні. Потым ён прапануе адкрыць першую кавярню ў «Картах».

## Што спатрэбіцца

- Cove, адкрыты на экране. Толькі тады можна атрымаць бягучую геапазіцыю.
- Дазвол на доступ да геапазіцыі. Cove запытае яго пры першым выкліку.
- Інтэрнэт для пошуку адрасоў, надвор’я і месцаў.

<a id="in-python"></a>

## Скрыпт на Python

Захавайце яго як `Scripts/weather.py`.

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

- `get_current` вяртае `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Калі вы дазволілі толькі прыблізную геапазіцыю, `precise` мае значэнне false.
- `accuracy="hundredMeters"` працуе хутчэй за стандартнае `best`. Для надвор’я такой дакладнасці дастаткова.
- Тэмпература падаецца ў °C, а хуткасць ветру — у км/г. Пры патрэбе пералічыце іх у іншыя адзінкі. `cove.device.locale.get_all()["measurementSystem"]` паказвае, якую сістэму вымярэння выбраў карыстальнік.

<a id="in-node"></a>

## Скрыпт на Node

Захавайце яго як `Scripts/weather.mjs`.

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

Націсніце Run або ўвядзіце ў тэрмінале:

```sh
python3 Scripts/weather.py
```

Cove запытае, ці можна карыстацца вашай геапазіцыяй, пакуль праграма адкрытая. Пры запуску з тэрмінала `cove call` таксама адзін раз запытае, ці дазволены такі доступ праграмам тэрмінала:

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Надвор’е для зададзенага месца

Калі перадаць `latitude` і `longitude`, метадам надвор’я не спатрэбіцца геапазіцыя прылады. Іх можна выклікаць са скрыпта абнаўлення віджэта або з фонавай каманды. Без гэтых параметраў метады выкарыстоўваюць бягучую геапазіцыю і патрабуюць, каб Cove быў адкрыты на экране.

Каардынаты месца можна адзін раз знайсці праз `pim.location.geocode`:

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Пазначце крыніцу

Apple патрабуе пазначаць крыніцу звестак пра надвор’е. Усюды, дзе вы паказваеце гэтыя звесткі (у віджэце, апавяшчэнні ці на старонцы), пакажыце `attribution.serviceName` і дайце спасылку на `attribution.legalPageURL`.

## Маршруты

`pim.map.getDirections` вяртае маршрут з адлегласцю ў метрах, часам у дарозе ў секундах і асобнымі крокамі.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Без `origin` маршрут пачынаецца ад бягучай геапазіцыі, таму Cove мусіць быць адкрыты. Для маршрутаў грамадскім транспартам часта ёсць час у дарозе, але няма асобных крокаў.

## Што можа пайсці не так

- `needs-foreground` — запыт бягучай геапазіцыі прыйшоў, калі Cove не быў на экране (з віджэта або фонавай каманды). Перадайце `latitude` і `longitude`.
- `permission-denied` — доступ да геапазіцыі адключаны. Уключыце яго ў раздзеле «Налады › Праграмы › Cove › Геапазіцыя».
- `capability-unavailable` — служба надвор’я недаступная з гэтай зборкі або прылады.
- `native-error` або `timeout` — няма інтэрнэту або служба Apple не адказала. Паспрабуйце пазней.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Што далей

- Гатовы скрыпт `where_am_i.py` ёсць у папцы `cove-sdk` у прыкладах Cove. Ён атрымлівае геапазіцыю, адрас, месцы паблізу і надвор’е, апрацоўваючы памылкі кожнага запыту.
- Пакажыце тэмпературу ў віджэце. У кіраўніцтве [Віджэт для вады з кнопкай](water-widget.md) апісаны макеты і скрыпты абнаўлення.
- Дадайце надвор’е ў [ранішняе апавяшчэнне з планам на дзень](morning-agenda.md).
- Усе метады геапазіцыі і карт ёсць у [даведніку па pim](../reference/pim.md#pim.location.getCurrent).

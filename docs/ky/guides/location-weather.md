# Жайгашкан жер, аба ырайы жана жакын жайлар

`pim.location.getCurrent` түзмөктүн турган жерин аныктайт, `pim.location.reverseGeocode` координаталарды дарекке айлантат, `pim.weather.getCurrent` жана `pim.weather.getDaily` ал жердин аба ырайын Apple Weather аркылуу берет, ал эми `pim.map.search` жакын жердеги жайларды табат.

## Эмне жасайсыз

Скрипт «Ханчжоуда жамгыр, 12 °C» деген маалыматты, кийинки үч күндүн божомолун жана эң жакын үч кофекананы чыгарат. Андан соң биринчи кофекананы Maps колдонмосунан ачууну сунуштайт.

## Эмне керек

- Cove экранда ачык турушу керек. Учурдагы жайгашкан жер ошондо гана аныкталат.
- Жайгашкан жерге уруксат. Cove аны биринчи жолу сурайт.
- Даректерди, аба ырайын жана жакын жайларды издөө үчүн интернет байланышы.

<a id="in-python"></a>

## Python скрипти

`Scripts/weather.py` деген ат менен сактаңыз.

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

- `get_current` `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` кайтарат. Болжолдуу жайгашкан жерди гана бөлүшүүгө уруксат берсеңиз, `precise` жалган маанисин алат.
- `accuracy="hundredMeters"` демейки `best` режиминен тезирээк иштейт жана аба ырайы үчүн жетиштүү.
- Температура °C, шамалдын ылдамдыгы км/саат менен берилет. Башка бирдиктер керек болсо, өзүңүз которуңуз. `cove.device.locale.get_all()["measurementSystem"]` колдонуучу тандаган өлчөө тутумун көрсөтөт.

<a id="in-node"></a>

## Node скрипти

`Scripts/weather.mjs` деген ат менен сактаңыз.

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

## Иштетүү

Run баскычын басыңыз же терминалга төмөнкүнү жазыңыз:

```sh
python3 Scripts/weather.py
```

Cove ачык турганда жайгашкан жериңизди колдонууга уруксат сурайт. Терминалда `cove call` терминал программаларына жайгашкан жериңизди колдонууга уруксат бересизби деп кошумча бир жолу сурайт:

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Белгилүү бир жердин аба ырайы

`latitude` жана `longitude` берилсе, аба ырайы методдоруна түзмөктүн жайгашкан жери кереги жок. Ошондуктан аларды виджеттин жаңыртуу скрипти же фондо иштеген жарлык колдоно алат. Координаталар берилбесе, методдор учурдагы жайгашкан жерди колдонушат, ал үчүн Cove экранда ачык турушу керек.

Керектүү жердин координаталарын `pim.location.geocode` менен бир жолу таап алыңыз:

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Маалымат булагын көрсөтүү

Apple колдонмолордон аба ырайы маалыматынын булагын көрсөтүүнү талап кылат. Аба ырайын виджетте, билдирмеде же баракта көрсөтсөңүз, `attribution.serviceName` маанисин жана `attribution.legalPageURL` дарегине шилтемени кошуңуз.

## Маршрут

`pim.map.getDirections` маршрутту кайтарат. Анда аралык метр менен, жолго кеткен убакыт секунд менен жана багыттар кадам сайын берилет.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` берилбесе, маршрут учурдагы жайгашкан жерден башталат. Бул үчүн Cove ачык болушу керек. Коомдук транспорт маршруттарында көбүнчө убакыт көрсөтүлүп, кадамдар берилбейт.

## Кандай көйгөйлөр чыгышы мүмкүн

- `needs-foreground` — учурдагы жайгашкан жер Cove экранда жок кезде суралган, мисалы, виджеттен же фондо иштеген жарлыктан. Мындай учурда `latitude` жана `longitude` бериңиз.
- `permission-denied` — жайгашкан жерди колдонууга уруксат өчүрүлгөн. Аны Settings › Apps › Cove › Location бөлүмүнөн күйгүзүңүз.
- `capability-unavailable` — колдонмонун бул нускасынан же ушул түзмөктөн аба ырайы кызматына туташуу мүмкүн эмес.
- `native-error` же `timeout` — интернет жок же Apple кызматы жооп берген жок. Кийинчерээк кайра аракет кылыңыз.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Кийинки кадамдар

- Даяр нуска Cove'дун мисалдарындагы `cove-sdk` папкасында: `where_am_i.py`. Ал жайгашкан жерди, даректи, жакын жайларды жана аба ырайын көрсөтөт. Ар бир бөлүк ката чыкса да, аны өзүнчө иштетет.
- Температураны виджетке чыгарыңыз. [Баскычы бар суу виджети](water-widget.md) жайгашуу схемалары жана жаңыртуу скрипттери кандай иштээрин көрсөтөт.
- Аба ырайын [Бүгүнкү күн тартиби бир таңкы билдирмеде](morning-agenda.md) колдонмосундагы скриптке кошуңуз.
- Жайгашкан жер жана карта боюнча бардык методдор [pim маалымдамасында](../reference/pim.md#pim.location.getCurrent).

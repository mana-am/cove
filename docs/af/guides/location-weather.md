# Ligging, weer en plekke naby jou

`pim.location.getCurrent` sê waar die toestel is en `pim.location.reverseGeocode` skakel dié ligging na ’n adres om. `pim.weather.getCurrent` en `pim.weather.getDaily` kry die weer vir daardie plek by Apple, en `pim.map.search` vind plekke in die omgewing.

## Wat jy bou

’n Skrip wat iets soos “Reënerig, 12 °C in Hangzhou” uitdruk, die voorspelling vir die volgende drie dae en die drie naaste koffiewinkels wys, en dan aanbied om die eerste een in Maps oop te maak.

## Wat jy nodig het

- Cove wat op die skerm oop is. Die huidige ligging is slegs dan beskikbaar.
- Liggingstoegang. Cove vra die eerste keer daarvoor.
- ’n Netwerkverbinding om adresse, weerdata en plekke op te soek.

<a id="in-python"></a>

## Die skrip in Python

Stoor dit as `Scripts/weather.py`.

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

- `get_current` gee `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` terug. `precise` is false wanneer jy slegs ’n benaderde ligging toegelaat het.
- `accuracy="hundredMeters"` is vinniger as die verstekwaarde `best` en noukeurig genoeg vir die weer.
- Temperature is in °C en windspoed is in km/h. Skakel dit self om as jy ander eenhede nodig het. `cove.device.locale.get_all()["measurementSystem"]` wys watter stelsel die gebruiker verkies.

<a id="in-node"></a>

## Die skrip in Node

Stoor dit as `Scripts/weather.mjs`.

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

## Laat die skrip loop

Tik Run of gebruik dié opdrag in die terminaal.

```sh
python3 Scripts/weather.py
```

Cove vra of dit jou ligging mag gebruik terwyl dit oop is. Vanuit die terminaal vra `cove call` ook een keer of terminaalprogramme jou ligging mag gebruik.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Weer vir ’n vaste plek

As jy `latitude` en `longitude` aangee, kan die weermetodes sonder die toestel se ligging werk. ’n Legstuk se herlaaiskrip of ’n kortpad wat in die agtergrond loop, kan hulle dan ook gebruik. Sonder dié waardes gebruik hulle die huidige ligging, waarvoor Cove op die skerm oop moet wees.

Soek ’n plek se koördinate een keer met `pim.location.geocode` op.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Wys die bron

Apple vereis dat apps wys waar hul weerdata vandaan kom. Wys `attribution.serviceName` en skakel na `attribution.legalPageURL` oral waar jy weerdata vertoon, ook in ’n legstuk, kennisgewing of bladsy.

## Roeteaanwysings

`pim.map.getDirections` gee ’n roete terug met die afstand in meter, reistyd in sekondes en die stappe.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Sonder `origin` begin die roete by jou huidige ligging, dus moet Cove oop wees. Roetes vir openbare vervoer bevat dikwels net tye, sonder stappe.

## Wat verkeerd kan loop

- `needs-foreground` kom voor as die huidige ligging aangevra is terwyl Cove nie op die skerm was nie, byvoorbeeld deur ’n legstuk of ’n kortpad in die agtergrond. Gee eerder `latitude` en `longitude` aan.
- `permission-denied` beteken liggingstoegang is af. Skakel dit onder Settings › Apps › Cove › Location aan.
- `capability-unavailable` beteken die weerdiens is onbereikbaar vanaf dié weergawe of toestel.
- `native-error` of `timeout` beteken daar is geen netwerkverbinding nie of Apple se diens het nie geantwoord nie. Probeer later weer.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Volgende stappe

- Laat die klaargemaakte `where_am_i.py` in die `cove-sdk`-vouer van Cove se voorbeelde loop. Dit kry die ligging, adres, plekke naby jou en die weer, en hanteer foute vir elkeen.
- Sit die temperatuur in ’n legstuk. [’n Waterlegstuk met ’n knoppie](water-widget.md) wys hoe uitlegte en herlaaiskripte werk.
- Voeg die weer by [Jou dag in een oggendkennisgewing](morning-agenda.md).
- Kry al die ligging- en kaartmetodes in die [pim-naslaanwerk](../reference/pim.md#pim.location.getCurrent).

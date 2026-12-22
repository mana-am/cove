# Locatie, weer en plekken in de buurt

`pim.location.getCurrent` geeft aan waar het apparaat is. `pim.location.reverseGeocode` zoekt het bijbehorende adres op, `pim.weather.getCurrent` en `pim.weather.getDaily` halen het weer van Apple voor die locatie op en `pim.map.search` vindt plekken in de buurt.

## Wat je maakt

Een script dat ‘Regen, 12 °C in Hangzhou’ toont, met de verwachting voor de komende drie dagen en de drie dichtstbijzijnde koffiezaken. Daarna vraagt het of je de eerste wilt openen in Kaarten.

## Wat je nodig hebt

- Cove geopend op het scherm. De huidige locatie wordt alleen uitgelezen terwijl Cove open is.
- Toegang tot je locatie. Cove vraagt de eerste keer om toestemming.
- Een netwerkverbinding om adressen, het weer en plekken op te zoeken.

<a id="in-python"></a>

## Het script in Python

Sla het op als `Scripts/weather.py`.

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

- `get_current` geeft `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` terug. `precise` is false als je alleen toegang tot je geschatte locatie hebt gegeven.
- `accuracy="hundredMeters"` is sneller dan de standaardinstelling `best` en nauwkeurig genoeg voor het weer.
- Temperaturen zijn in °C en windsnelheden in km/u. Reken ze zelf om als je andere eenheden nodig hebt. `cove.device.locale.get_all()["measurementSystem"]` geeft aan welke eenheden de gebruiker verkiest.

<a id="in-node"></a>

## Het script in Node

Sla het op als `Scripts/weather.mjs`.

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

## Voer het uit

Tik op Uitvoeren of typ dit in de terminal:

```sh
python3 Scripts/weather.py
```

Cove vraagt of het je locatie mag gebruiken terwijl de app geopend is. Bij `cove call` vraagt Cove ook eenmalig of terminalprogramma’s je locatie mogen gebruiken:

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Weer voor een vaste locatie

Met `latitude` en `longitude` werken de weermethoden zonder toegang tot de apparaatlocatie. Je kunt ze dan ook gebruiken in een script dat een widget vernieuwt of in een opdracht op de achtergrond. Zonder coördinaten gebruiken de methoden de huidige locatie. Daarvoor moet Cove op het scherm geopend zijn.

Zoek de coördinaten van een plek eenmalig op met `pim.location.geocode`:

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Vermeld de bron

Apple vereist dat apps de bron van het weer vermelden. Toon overal waar je weergegevens weergeeft (in een widget, melding of op een pagina) `attribution.serviceName` en plaats een link naar `attribution.legalPageURL`.

## Routebeschrijving

`pim.map.getDirections` geeft een route terug met de afstand in meters, de reistijd in seconden en de stappen.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Zonder `origin` begint de route op je huidige locatie. Cove moet dan open zijn. Routes met het openbaar vervoer hebben vaak alleen tijden.

## Wat kan er misgaan?

- Bij `needs-foreground` is de locatie opgevraagd terwijl Cove niet op het scherm stond, bijvoorbeeld vanuit een widget of een opdracht op de achtergrond. Geef `latitude` en `longitude` mee.
- Bij `permission-denied` is locatietoegang uitgeschakeld. Zet die aan via Instellingen › Apps › Cove › Locatie.
- Bij `capability-unavailable` is de weerdienst onbereikbaar vanuit deze build of vanaf dit apparaat.
- Bij `native-error` of `timeout` ontbreekt een netwerkverbinding of reageert de dienst van Apple niet. Probeer het later opnieuw.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Volgende stappen

- Voer `where_am_i.py` meteen uit vanuit de map `cove-sdk` in de voorbeelden van Cove. Het script zoekt de locatie, het adres, plekken in de buurt en het weer op en vangt fouten per onderdeel op.
- Toon de temperatuur in een widget. [Een waterwidget met een knop](water-widget.md) laat zien hoe lay-outs en vernieuwingsscripts werken.
- Voeg het weer toe aan [Je dag in één ochtendmelding](morning-agenda.md).
- Bekijk alle locatie- en kaartmethoden in het [naslagwerk voor pim](../reference/pim.md#pim.location.getCurrent).

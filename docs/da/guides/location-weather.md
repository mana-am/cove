# Lokalitet, vejr og steder i nærheden

`pim.location.getCurrent` finder enhedens lokalitet, og `pim.location.reverseGeocode` omsætter den til en adresse. `pim.weather.getCurrent` og `pim.weather.getDaily` henter vejrdata fra Apple for stedet, og `pim.map.search` finder steder i nærheden.

## Det laver du

Et script, der skriver f.eks. »Regn, 12 °C i Hangzhou«, viser vejrudsigten for de næste tre dage og finder de tre nærmeste kaffebarer. Til sidst tilbyder det at åbne den første i Kort.

## Det skal du bruge

- Cove åben på skærmen. Scriptet kan kun læse den aktuelle lokalitet, mens Cove er synlig.
- Adgang til lokalitet. Cove spørger første gang.
- Netværksforbindelse til at slå adresser, vejr og steder op.

<a id="in-python"></a>

## Scriptet i Python

Gem det som `Scripts/weather.py`.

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

- `get_current` returnerer `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. `precise` er falsk, hvis du kun har givet adgang til omtrentlig lokalitet.
- `accuracy="hundredMeters"` er hurtigere end standardværdien `best` og præcis nok til vejrudsigter.
- Temperaturer angives i °C og vindhastigheder i km/t. Omregn selv, hvis du skal bruge andre enheder. `cove.device.locale.get_all()["measurementSystem"]` fortæller, hvilket målesystem brugeren foretrækker.

<a id="in-node"></a>

## Scriptet i Node

Gem det som `Scripts/weather.mjs`.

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

## Kør scriptet

Tryk på Kør, eller skriv følgende i terminalen.

```sh
python3 Scripts/weather.py
```

Cove spørger, om appen må bruge din lokalitet, mens den er åben. Hvis du bruger `cove call` fra terminalen, spørger Cove også én gang, om terminalprogrammer må bruge din lokalitet.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Vejret for et fast sted

Med `latitude` og `longitude` kan vejrfunktionerne slå vejret op direkte på koordinaterne. Det virker også fra en widgets opdateringsscript eller en genvej i baggrunden. Hvis du udelader dem, bruges den aktuelle lokalitet, og Cove skal være synlig på skærmen.

Du kan slå stedets koordinater op én gang med `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Vis kilden til vejret

Apple kræver, at apps viser kilden til vejrdata. Vis `attribution.serviceName`, og link til `attribution.legalPageURL`, hver gang du viser vejrdata i en widget, en notifikation eller på en side.

## Rutevejledning

`pim.map.getDirections` returnerer en rute med afstanden i meter, rejsetiden i sekunder og rutens trin.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Hvis du udelader `origin`, starter ruten ved din aktuelle lokalitet, så Cove skal være åben. Ruter med offentlig transport har ofte tider uden trinvise anvisninger.

## Hvad kan gå galt?

- `needs-foreground`: Scriptet bad om den aktuelle lokalitet, mens Cove ikke var synlig, f.eks. fra en widget eller en genvej i baggrunden. Angiv `latitude` og `longitude`.
- `permission-denied`: Adgang til lokalitet er slået fra. Slå den til under Indstillinger › Apps › Cove › Lokalitet.
- `capability-unavailable`: Vejrtjenesten kan ikke nås fra denne version eller enhed.
- `native-error` eller `timeout`: Der er ingen netværksforbindelse, eller Apples tjeneste svarede ikke. Prøv igen senere.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Næste skridt

- Prøv `where_am_i.py` i mappen `cove-sdk` under Coves eksempler. Scriptet viser lokalitet, adresse, steder i nærheden og vejret og håndterer fejl for hver del.
- Vis temperaturen i en widget. Guiden [En vandwidget med en knap](water-widget.md) viser, hvordan layout og opdateringsscripts fungerer.
- Føj vejret til [Din dag i én morgennotifikation](morning-agenda.md).
- Find alle metoder til lokalitet og kort. [Reference for pim](../reference/pim.md#pim.location.getCurrent).

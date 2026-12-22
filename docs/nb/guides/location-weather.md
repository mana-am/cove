# Posisjon, vær og steder i nærheten

`pim.location.getCurrent` finner enhetens posisjon, og `pim.location.reverseGeocode` gjør posisjonen om til en adresse. `pim.weather.getCurrent` og `pim.weather.getDaily` henter værdata fra Apple, mens `pim.map.search` finner steder i nærheten.

## Dette skal du lage

Skriptet skriver ut «Regn, 12 °C i Hangzhou», værmeldingen for de neste tre dagene og de tre nærmeste kafeene. Så spør det om du vil åpne den første i Kart.

## Dette trenger du

- Cove åpen på skjermen. Gjeldende posisjon kan bare leses mens Cove er åpen.
- Tilgang til posisjon. Cove spør første gang.
- Nettforbindelse for adresser, vær og steder.

<a id="in-python"></a>

## Skriptet i Python

Lagre det som `Scripts/weather.py`.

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

- `get_current` returnerer `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. `precise` er false hvis du bare har gitt tilgang til omtrentlig posisjon.
- `accuracy="hundredMeters"` er raskere enn standardverdien `best`, og nøyaktigheten er god nok for værmeldinger.
- Temperaturer oppgis i °C og vindhastighet i km/t. Regn om hvis du trenger andre enheter. Du finner brukerens foretrukne målesystem med `cove.device.locale.get_all()["measurementSystem"]`.

<a id="in-node"></a>

## Skriptet i Node

Lagre det som `Scripts/weather.mjs`.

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

## Kjør skriptet

Trykk på Kjør eller skriv følgende i terminalen.

```sh
python3 Scripts/weather.py
```

Cove spør om appen kan bruke posisjonen din mens den er åpen. I terminalen spør `cove call` også én gang om terminalprogrammer kan bruke posisjonen din.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Været for et fast sted

Med `latitude` og `longitude` kan værkall hente data uten enhetens posisjon. Da fungerer de også i et oppdateringsskript for en widget eller en snarvei i bakgrunnen. Hvis du utelater koordinatene, bruker kallene gjeldende posisjon, og da må Cove være åpen på skjermen.

Finn koordinatene til stedet én gang med `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Vis kilden

Apple krever at apper viser hvor værdataene kommer fra. Vis `attribution.serviceName` og lenk til `attribution.legalPageURL` overalt der du viser værdata, enten det er i en widget, et varsel eller på en side.

## Veibeskrivelse

`pim.map.getDirections` returnerer en rute med avstand i meter, reisetid i sekunder og trinnene i veibeskrivelsen.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Hvis du utelater `origin`, starter ruten ved gjeldende posisjon, så Cove må være åpen. Kollektivruter har ofte tider uten trinnvise veibeskrivelser.

## Hva kan gå galt?

- `needs-foreground` – skriptet ba om gjeldende posisjon mens Cove kjørte uten å vises på skjermen, for eksempel fra en widget eller en snarvei i bakgrunnen. Oppgi `latitude` og `longitude`.
- `permission-denied` – posisjonstilgang er slått av. Slå den på under Innstillinger › Apper › Cove › Sted.
- `capability-unavailable` – denne appversjonen eller enheten får ikke tilgang til værtjenesten.
- `native-error` eller `timeout` – nettforbindelsen mangler, eller Apples tjeneste svarte ikke. Prøv igjen senere.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Neste steg

- Kjør `where_am_i.py` fra mappen `cove-sdk` i Coves eksempelsamling. Skriptet henter posisjon, adresse, steder i nærheten og værdata, og håndterer feil for hvert oppslag.
- Vis temperaturen i en widget. [En vannwidget med en knapp](water-widget.md) viser hvordan oppsett og oppdateringsskript fungerer.
- Legg til været i [Dagen din i ett morgenvarsel](morning-agenda.md).
- Se alle posisjons- og kartmetodene i [pim-referansen](../reference/pim.md#pim.location.getCurrent).

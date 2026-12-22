# Plats, väder och ställen i närheten

`pim.location.getCurrent` hämtar enhetens plats och `pim.location.reverseGeocode` omvandlar den till en adress. `pim.weather.getCurrent` och `pim.weather.getDaily` hämtar väder för platsen från Apple, och `pim.map.search` hittar ställen i närheten.

## Det här bygger du

Ett skript som skriver ut ”Regn, 12 °C i Hangzhou”, prognosen för de kommande tre dagarna och de tre närmaste kaféerna. Du får sedan välja om det första kaféet ska öppnas i Kartor.

## Det här behöver du

- Cove öppet på skärmen för att kunna läsa av den aktuella platsen.
- Tillgång till din plats. Cove frågar första gången.
- Nätverksanslutning för att hämta adresser, väder och platser.

<a id="in-python"></a>

## Skriptet i Python

Spara det som `Scripts/weather.py`.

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

- `get_current` returnerar `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. `precise` är falskt om du bara har tillåtit en ungefärlig plats.
- `accuracy="hundredMeters"` går snabbare än standardvärdet `best` och räcker för väder.
- Temperaturen anges i °C och vindhastigheten i km/h. Räkna om dem om du behöver andra enheter. `cove.device.locale.get_all()["measurementSystem"]` visar vilket måttsystem användaren föredrar.

<a id="in-node"></a>

## Skriptet i Node

Spara det som `Scripts/weather.mjs`.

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

## Kör skriptet

Tryck på Kör eller skriv följande i terminalen:

```sh
python3 Scripts/weather.py
```

Cove frågar om appen får använda din plats när den är öppen. Om du kör `cove call` i terminalen frågar Cove också en gång om terminalprogram får använda din plats:

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Väder för en bestämd plats

Med `latitude` och `longitude` kan väderanropen köras oberoende av enhetens plats, till exempel i ett uppdateringsskript för en widget eller en genväg som körs i bakgrunden. Utan koordinater används den aktuella platsen, vilket kräver att Cove är öppet på skärmen.

Slå upp koordinaterna för en plats en gång med `pim.location.geocode`:

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Visa källan

Apple kräver att appar visar varifrån väderuppgifterna kommer. När du visar väderdata i en widget, en notis eller på en sida ska du visa `attribution.serviceName` och länka till `attribution.legalPageURL`.

## Färdbeskrivningar

`pim.map.getDirections` returnerar en rutt med avstånd i meter, restid i sekunder och anvisningar för varje etapp.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Utan `origin` börjar rutten vid den aktuella platsen, så Cove måste vara öppet. Rutter med kollektivtrafik har ofta tider men saknar anvisningar för etapperna.

## När något går fel

- `needs-foreground` betyder att den aktuella platsen efterfrågades när Cove var i bakgrunden, till exempel från en widget eller genväg. Skicka `latitude` och `longitude` i anropet.
- `permission-denied` betyder att platsåtkomst är avstängd. Slå på den i Inställningar › Appar › Cove › Plats.
- `capability-unavailable` betyder att vädertjänsten inte går att nå från den här versionen eller enheten.
- `native-error` eller `timeout` kan betyda att nätverket saknas eller att Apples tjänst inte svarar. Försök igen senare.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Nästa steg

- Kör `where_am_i.py` direkt från mappen `cove-sdk` bland Coves exempel. Det hämtar plats, adress, ställen i närheten och väder och hanterar fel i varje del.
- Visa temperaturen i en widget. [En vattenwidget med en knapp](water-widget.md) visar hur layouter och uppdateringsskript fungerar.
- Lägg till vädret i [Få koll på dagen med en morgonnotis](morning-agenda.md).
- Hitta alla plats- och kartmetoder i [referensen för pim](../reference/pim.md#pim.location.getCurrent).

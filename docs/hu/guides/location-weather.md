# Helyzet, időjárás és közeli helyek

A `pim.location.getCurrent` megadja a készülék helyzetét, a `pim.location.reverseGeocode` címet keres hozzá, a `pim.weather.getCurrent` és a `pim.weather.getDaily` lekéri az Apple időjárásadatait, a `pim.map.search` pedig helyeket keres a közelben.

## Mit készítesz?

Egy szkriptet, amely kiírja, hogy „Esős idő, 12 °C Hangcsouban”, megmutatja a következő három nap előrejelzését és a három legközelebbi kávézót, majd felajánlja, hogy megnyitja az elsőt a Térképekben.

## Mire lesz szükséged?

- A Cove legyen nyitva a képernyőn, mert az aktuális helyzetet csak ilyenkor lehet lekérni.
- Hozzáférés a helyzetedhez. A Cove az első alkalommal engedélyt kér.
- Hálózati kapcsolat a címek, az időjárás és a közeli helyek lekéréséhez.

<a id="in-python"></a>

## A szkript Pythonban

Mentsd el `Scripts/weather.py` néven.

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

- A `get_current` visszatérési értéke `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. A `precise` értéke hamis, ha csak a hozzávetőleges helyzet megadását engedélyezted.
- Az `accuracy="hundredMeters"` gyorsabb az alapértelmezett `best` beállításnál, és elég pontos az időjáráshoz.
- A hőmérséklet °C-ban, a szélsebesség km/h-ban érkezik. Ha más egységre van szükséged, váltsd át az értékeket. A `cove.device.locale.get_all()["measurementSystem"]` megadja, melyik mértékegységrendszert használja a felhasználó.

<a id="in-node"></a>

## A szkript Node-ban

Mentsd el `Scripts/weather.mjs` néven.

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

## Futtatás

Koppints a Futtatás gombra, vagy írd be a terminálba a következő parancsot.

```sh
python3 Scripts/weather.py
```

A Cove megkérdezi, hogy használhatja-e a helyzetedet, amíg nyitva van. A terminálban a `cove call` egyszer külön is rákérdez, hogy a terminálprogramok hozzáférhetnek-e a helyzetedhez.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Időjárás egy megadott helyen

Ha megadod a `latitude` és a `longitude` értékét, az időjárás lekéréséhez nincs szükség a készülék helyzetére. Így widgetfrissítő szkriptből vagy háttérben futó parancsból is működik. Ha nem adod meg őket, a lekérés az aktuális helyzetet használja, amihez a Cove-nak nyitva kell lennie a képernyőn.

Egy hely koordinátáit elég egyszer megkeresni a `pim.location.geocode` metódussal.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## A forrás feltüntetése

Az Apple előírja, hogy az appok feltüntessék az időjárásadatok forrását. Bárhol jeleníted meg az adatokat, legyen az widget, értesítés vagy oldal, tüntesd fel az `attribution.serviceName` értékét, és helyezz el egy hivatkozást az `attribution.legalPageURL` címre.

## Útvonaltervezés

A `pim.map.getDirections` visszaadja az útvonalat, a távolságot méterben, az utazási időt másodpercben és az útvonal lépéseit.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Ha nem adsz meg `origin` értéket, az útvonal az aktuális helyzetből indul, így a Cove-nak nyitva kell lennie. Tömegközlekedésnél gyakran csak az időadatok érhetők el, az egyes lépések nem.

## Mi okozhat gondot?

- `needs-foreground` – A szkript akkor kérte le az aktuális helyzetet, amikor a Cove nem volt a képernyőn, például widgetből vagy háttérben futó parancsból. Add meg a `latitude` és a `longitude` értékét.
- `permission-denied` – A helyzethez való hozzáférés ki van kapcsolva. Kapcsold be itt: Beállítások › Appok › Cove › Helyzet.
- `capability-unavailable` – Ebből a verzióból vagy erről a készülékről nem érhető el az időjárási szolgáltatás.
- `native-error` vagy `timeout` – Nincs hálózati kapcsolat, vagy az Apple szolgáltatása nem válaszolt. Próbáld újra később.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Következő lépések

- Futtatásra kész változat a Cove példái között, a `cove-sdk` mappában: `where_am_i.py`. Lekéri a helyzetet, a címet, a közeli helyeket és az időjárást, és mindegyiknél kezeli a hibákat.
- Jelenítsd meg a hőmérsékletet widgetben. Az [Ivóvíznapló gombos widgettel](water-widget.md) bemutatja az elrendezéseket és a frissítő szkripteket.
- Add hozzá az időjárást [A napi program egyetlen reggeli értesítésben](morning-agenda.md) útmutató szkriptjéhez.
- A helyzet- és térképmetódusok teljes listája a [pim referenciájában](../reference/pim.md#pim.location.getCurrent) található.

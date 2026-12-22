# Vendndodhja, moti dhe vendet pranë

Metoda `pim.location.getCurrent` gjen vendndodhjen e pajisjes dhe `pim.location.reverseGeocode` e kthen në adresë. Me `pim.weather.getCurrent` dhe `pim.weather.getDaily` merr motin për atë vend nga Apple Weather, ndërsa `pim.map.search` gjen vende pranë.

## Çfarë do të krijosh

Një skript që afishon «Me shi, 12 °C në Hangzhou», parashikimin për tri ditët e ardhshme dhe tri kafenetë më të afërta. Pastaj të pyet nëse do ta hapësh të parën në Maps.

## Çfarë të duhet

- Cove i hapur në ekran, sepse vetëm kështu mund të lexohet vendndodhja aktuale.
- Leja për vendndodhjen. Cove e kërkon herën e parë.
- Lidhje me rrjetin për adresat, motin dhe vendet.

<a id="in-python"></a>

## Skripti në Python

Ruaje si `Scripts/weather.py`.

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

- `get_current` kthen `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Fusha `precise` ka vlerën false kur ke lejuar vetëm vendndodhjen e përafërt.
- `accuracy="hundredMeters"` jep përgjigje më shpejt se vlera e parazgjedhur `best` dhe ka saktësi të mjaftueshme për motin.
- Temperaturat jepen në °C dhe shpejtësia e erës në km/h. Nëse të duhen njësi të tjera, bëje vetë konvertimin. Me `cove.device.locale.get_all()["measurementSystem"]` mëson cilat njësi parapëlqen përdoruesi.

<a id="in-node"></a>

## Skripti në Node

Ruaje si `Scripts/weather.mjs`.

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

## Ekzekutoje

Prek Run ose përdor komandën në terminal.

```sh
python3 Scripts/weather.py
```

Cove të pyet nëse mund ta përdorë vendndodhjen tënde ndërsa është i hapur. Në terminal, `cove call` të pyet gjithashtu një herë nëse ua lejon vendndodhjen programeve të terminalit.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Moti për një vend të caktuar

Kur jep `latitude` dhe `longitude`, thirrjet e motit përdorin ato koordinata. Kështu mund t'i përdorë edhe një skript që rifreskon një widget ose një shkurtore në sfond. Kur parametrat mungojnë, përdoret vendndodhja aktuale dhe Cove duhet të jetë në ekran.

Gjej koordinatat e një vendi një herë me `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Shfaq burimin

Apple u kërkon aplikacioneve të tregojnë burimin e të dhënave të motit. Kudo që i shfaq këto të dhëna, në një widget, njoftim ose faqe, shfaq `attribution.serviceName` dhe vendos një lidhje te `attribution.legalPageURL`.

## Udhëzimet e rrugës

Metoda `pim.map.getDirections` kthen itinerarin me largësinë në metra, kohën e udhëtimit në sekonda dhe udhëzimet hap pas hapi.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Kur nuk jep `origin`, itinerari nis nga vendndodhja aktuale dhe Cove duhet të jetë i hapur. Itineraret e transportit publik shpesh japin vetëm oraret.

## Kur diçka nuk shkon

- `needs-foreground` shfaqet kur kërkohet vendndodhja aktuale ndërsa Cove nuk është në ekran, për shembull nga një widget ose një shkurtore në sfond. Jep `latitude` dhe `longitude`.
- `permission-denied` tregon se qasja te vendndodhja është çaktivizuar. Aktivizoje te Settings › Apps › Cove › Location.
- `capability-unavailable` tregon se shërbimi i motit nuk është i arritshëm nga ky version i aplikacionit ose nga kjo pajisje.
- `native-error` ose `timeout` tregon se mungon lidhja me rrjetin ose shërbimi i Apple nuk u përgjigj. Provo përsëri më vonë.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Hapat e radhës

- Provo `where_am_i.py`, gati për ekzekutim në dosjen `cove-sdk` te Examples në Cove. Skripti merr vendndodhjen, adresën, vendet pranë dhe motin, dhe trajton dështimet e secilit hap.
- Shfaq temperaturën në një widget. Udhëzuesi [Një widget me buton për gotat e ujit](water-widget.md) tregon si funksionojnë struktura dhe skriptet e rifreskimit.
- Shto motin te [Dita jote në një njoftim mëngjesi](morning-agenda.md).
- Shiko të gjitha metodat për vendndodhjen dhe hartat te [referenca e pim](../reference/pim.md#pim.location.getCurrent).

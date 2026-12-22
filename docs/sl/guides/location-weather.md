# Lokacija, vreme in kraji v bližini

`pim.location.getCurrent` ugotovi, kje je naprava, `pim.location.reverseGeocode` pretvori lokacijo v naslov, `pim.weather.getCurrent` in `pim.weather.getDaily` pridobita podatke iz Apple Weather za to lokacijo, `pim.map.search` pa najde kraje v bližini.

## Kaj boste izdelali

Skript izpiše »Deževno, 12 °C v Hangzhouju«, napoved za naslednje tri dni in tri najbližje kavarne. Nato ponudi prikaz prve kavarne v aplikaciji Zemljevidi.

## Kaj potrebujete

- Cove mora biti odprt na zaslonu, da lahko prebere trenutno lokacijo.
- Dostop do lokacije. Cove vas zanj vpraša ob prvi uporabi.
- Omrežno povezavo za naslove, vreme in kraje.

<a id="in-python"></a>

## Skript v jeziku Python

Shranite ga kot `Scripts/weather.py`.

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

- `get_current` vrne `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Če ste dovolili samo približno lokacijo, ima `precise` vrednost false.
- `accuracy="hundredMeters"` je hitrejši od privzete možnosti `best` in dovolj natančen za vremenske podatke.
- Temperature so v °C, hitrost vetra pa v km/h. Če potrebujete druge enote, jih pretvorite sami. Z `cove.device.locale.get_all()["measurementSystem"]` izveste, kateri merski sistem ima uporabnik nastavljen.

<a id="in-node"></a>

## Skript v okolju Node

Shranite ga kot `Scripts/weather.mjs`.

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

## Zagon

Tapnite Zaženi ali v terminal vnesite ta ukaz.

```sh
python3 Scripts/weather.py
```

Cove vas vpraša, ali sme uporabljati vašo lokacijo, ko je odprt. V terminalu vas `cove call` enkrat vpraša tudi, ali smejo programi v terminalu uporabljati vašo lokacijo.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Vreme za izbrani kraj

Če podate `latitude` in `longitude`, vremenske metode ne potrebujejo lokacije naprave. Tako jih lahko uporabljata tudi skript za osveževanje pripomočka ali bližnjica v ozadju. Brez teh parametrov metode uporabijo trenutno lokacijo, za kar mora biti Cove na zaslonu.

Koordinate kraja poiščite z metodo `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Navedite vir

Apple zahteva, da aplikacije navedejo vir vremenskih podatkov. Povsod, kjer jih prikažete (v pripomočku, obvestilu ali na strani), navedite `attribution.serviceName` in dodajte povezavo na `attribution.legalPageURL`.

## Navodila za pot

`pim.map.getDirections` vrne pot z razdaljo v metrih, časom potovanja v sekundah in posameznimi koraki.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Brez parametra `origin` se pot začne na trenutni lokaciji, zato mora biti Cove odprt. Za javni prevoz so pogosto na voljo časi voženj brez posameznih korakov.

## Možne težave

- `needs-foreground` pomeni, da je skript zahteval trenutno lokacijo, ko Cove ni bil na zaslonu (na primer v pripomočku ali bližnjici v ozadju). Podajte `latitude` in `longitude`.
- `permission-denied` pomeni, da je dostop do lokacije izklopljen. Vklopite ga v Nastavitve › Aplikacije › Cove › Lokacija.
- `capability-unavailable` pomeni, da vremenska storitev ni dosegljiva iz te različice aplikacije ali naprave.
- `native-error` ali `timeout` pomeni, da ni omrežne povezave ali da se Applova storitev ni odzvala. Poskusite pozneje.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Naslednji koraki

- V mapi `cove-sdk` med primeri v Cove je pripravljen skript `where_am_i.py`. Pridobi lokacijo, naslov, kraje v bližini in vreme. Če kateri podatek ni dosegljiv, to ustrezno obravnava.
- Prikažite temperaturo v pripomočku. Vodnik [Pripomoček za beleženje pitja vode z gumbom](water-widget.md) razloži postavitve in skripte za osveževanje.
- Dodajte vreme v obvestilo iz vodnika [Vaš dan v enem jutranjem obvestilu](morning-agenda.md).
- Vse metode za lokacijo in zemljevide najdete v [referenci za pim](../reference/pim.md#pim.location.getCurrent).

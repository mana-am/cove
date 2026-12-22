# Poloha, počasie a miesta v okolí

Metóda `pim.location.getCurrent` zistí polohu zariadenia a `pim.location.reverseGeocode` ju prevedie na adresu. Metódy `pim.weather.getCurrent` a `pim.weather.getDaily` získajú údaje pre dané miesto z apky Počasie od Apple. Miesta v okolí vyhľadá `pim.map.search`.

## Čo vytvoríte

Skript vypíše „Dážď, 12 °C v Chang-čou“, predpoveď na najbližšie tri dni a tri najbližšie kaviarne. Potom ponúkne otvorenie prvej z nich v Mapách.

## Čo potrebujete

- Cove otvorené na obrazovke. Aktuálnu polohu možno zistiť iba vtedy, keď je Cove otvorené.
- Prístup k polohe. Cove oň požiada pri prvom použití.
- Internetové pripojenie na vyhľadávanie adries a miest a získanie počasia.

<a id="in-python"></a>

## Skript v jazyku Python

Uložte ho ako `Scripts/weather.py`.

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

- Metóda `get_current` vráti `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Ak povolíte iba približnú polohu, `precise` má hodnotu false.
- Nastavenie `accuracy="hundredMeters"` je rýchlejšie ako predvolené `best` a na počasie stačí.
- Teplota je v °C a rýchlosť vetra v km/h. Ak potrebujete iné jednotky, prepočítajte ich podľa preferencií používateľa, ktoré zistíte pomocou `cove.device.locale.get_all()["measurementSystem"]`.

<a id="in-node"></a>

## Skript v prostredí Node

Uložte ho ako `Scripts/weather.mjs`.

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

## Spustenie skriptu

Klepnite na Spustiť alebo v termináli zadajte nasledujúci príkaz.

```sh
python3 Scripts/weather.py
```

Cove sa opýta, či môže používať vašu polohu, kým je otvorené. Pri prvom použití `cove call` v termináli sa Cove opýta aj na to, či môžu vašu polohu používať terminálové programy.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Počasie pre konkrétne miesto

Keď zadáte `latitude` a `longitude`, metódy na získanie počasia nepotrebujú polohu zariadenia. Môže ich teda použiť aj skript na obnovu widgetu alebo skratka na pozadí. Ak súradnice vynecháte, použije sa aktuálna poloha a Cove musí byť otvorené na obrazovke.

Súradnice miesta stačí raz zistiť pomocou `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Uveďte zdroj

Apple vyžaduje, aby apky uvádzali zdroj údajov o počasí. Všade, kde ich zobrazujete (vo widgete, hlásení či na stránke), uveďte `attribution.serviceName` a pridajte odkaz na `attribution.legalPageURL`.

## Trasa

Metóda `pim.map.getDirections` vráti trasu so vzdialenosťou v metroch, časom cesty v sekundách a jednotlivými krokmi.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Ak vynecháte `origin`, trasa sa začne na aktuálnej polohe, takže Cove musí byť otvorené. Trasy verejnou dopravou často obsahujú iba časy, bez jednotlivých krokov.

## Čo sa môže pokaziť

- `needs-foreground` znamená, že skript požiadal o aktuálnu polohu, keď Cove nebolo na obrazovke (napríklad z widgetu či skratky na pozadí). Zadajte priamo `latitude` a `longitude`.
- `permission-denied` znamená, že prístup k polohe je vypnutý. Zapnite ho v Nastavenia › Apky › Cove › Poloha.
- `capability-unavailable` znamená, že služba počasia je v tejto zostave alebo na tomto zariadení nedostupná.
- `native-error` alebo `timeout` znamená, že chýba pripojenie alebo služba Apple neodpovedala. Skúste to neskôr.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Ďalšie kroky

- V príkladoch Cove v priečinku `cove-sdk` nájdete hotový skript `where_am_i.py`. Zistí polohu, adresu, miesta v okolí aj počasie a ošetrí chyby pri každom kroku.
- Zobrazte teplotu vo widgete. Návod [Widget na sledovanie pitného režimu s tlačidlom](water-widget.md) ukazuje, ako funguje rozloženie a skripty na obnovu.
- Pridajte počasie do [ranného prehľadu v jednom hlásení](morning-agenda.md).
- Všetky metódy pre polohu a mapy nájdete v [referenčnej príručke modulu pim](../reference/pim.md#pim.location.getCurrent).

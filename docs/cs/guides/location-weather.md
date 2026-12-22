# Poloha, počasí a místa v okolí

Metoda `pim.location.getCurrent` zjistí polohu zařízení a `pim.location.reverseGeocode` ji převede na adresu. Metody `pim.weather.getCurrent` a `pim.weather.getDaily` načtou pro dané místo počasí od Apple a `pim.map.search` najde místa v okolí.

## Co vytvoříte

Skript vypíše třeba „Déšť, 12 °C v Chang-čou“, předpověď na další tři dny a tři nejbližší kavárny. Nakonec nabídne otevření první kavárny v Mapách.

## Co potřebujete

- Cove otevřenou na obrazovce. Aktuální polohu lze načíst pouze při otevřené aplikaci.
- Přístup k poloze. Cove o něj požádá při prvním použití.
- Připojení k síti pro vyhledávání adres, počasí a míst.

<a id="in-python"></a>

## Skript v jazyce Python

Uložte ho jako `Scripts/weather.py`.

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

- Metoda `get_current` vrací `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Pokud jste povolili jen přibližnou polohu, `precise` má hodnotu false.
- Volba `accuracy="hundredMeters"` je rychlejší než výchozí `best` a pro počasí stačí.
- Teplota je ve °C a rychlost větru v km/h. Pokud potřebujete jiné jednotky, převeďte je sami. Preferovaný systém jednotek zjistíte z `cove.device.locale.get_all()["measurementSystem"]`.

<a id="in-node"></a>

## Skript v Node

Uložte ho jako `Scripts/weather.mjs`.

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

## Spuštění

Klepněte na Spustit nebo zadejte v terminálu:

```sh
python3 Scripts/weather.py
```

Cove se zeptá, zda smí používat vaši polohu, když je otevřená. Při použití `cove call` z terminálu se také jednou zeptá, zda smějí polohu používat terminálové programy:

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Počasí pro konkrétní místo

Pokud zadáte `latitude` a `longitude`, volání metod pro počasí se obejde bez polohy zařízení. Můžete je tak použít i ve skriptu pro aktualizaci widgetu nebo ve zkratce na pozadí. Bez souřadnic se použije aktuální poloha a Cove musí být otevřená na obrazovce.

Souřadnice místa stačí jednou zjistit pomocí `pim.location.geocode`:

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Uveďte zdroj dat

Apple vyžaduje, aby aplikace uváděly zdroj údajů o počasí. Všude, kde údaje zobrazujete (ve widgetu, v oznámení nebo na stránce), zobrazte `attribution.serviceName` a přidejte odkaz na `attribution.legalPageURL`.

## Trasy

Metoda `pim.map.getDirections` vrací trasu se vzdáleností v metrech, dobou cesty v sekundách a jednotlivými kroky.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Bez parametru `origin` trasa začíná v aktuální poloze, takže Cove musí být otevřená. Trasy veřejnou dopravou často obsahují časy bez jednotlivých kroků.

## Co se může pokazit

- `needs-foreground` znamená, že skript požádal o aktuální polohu, když Cove nebyla na obrazovce, například z widgetu nebo zkratky na pozadí. Předejte `latitude` a `longitude`.
- `permission-denied` znamená, že přístup k poloze je vypnutý. Zapněte ho v Nastavení › Aplikace › Cove › Poloha.
- `capability-unavailable` znamená, že služba počasí není pro tuto verzi aplikace nebo zařízení dostupná.
- `native-error` nebo `timeout` znamená, že chybí síťové připojení nebo služba Apple neodpověděla. Zkuste to později.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Co dál

- Hotovou ukázku `where_am_i.py` najdete mezi ukázkami Cove ve složce `cove-sdk`. Zjišťuje polohu, adresu, místa v okolí a počasí a u každého kroku ošetřuje chyby.
- Přidejte teplotu do widgetu. Návod [Widget pro pitný režim s tlačítkem](water-widget.md) ukazuje, jak fungují rozložení a aktualizační skripty.
- Přidejte počasí do [ranního oznámení s přehledem dne](morning-agenda.md).
- Všechny metody pro polohu a mapy najdete v [referenční příručce pim](../reference/pim.md#pim.location.getCurrent).

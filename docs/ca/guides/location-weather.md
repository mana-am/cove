# Ubicació, temps i llocs propers

`pim.location.getCurrent` indica on és el dispositiu, `pim.location.reverseGeocode` converteix les coordenades en una adreça, `pim.weather.getCurrent` i `pim.weather.getDaily` donen el temps d’Apple per a aquest punt i `pim.map.search` troba llocs a prop.

## Què faràs

Un script que imprimeix «Pluja, 12 °C a Hangzhou», la previsió per als tres dies següents i les tres cafeteries més properes. Després t’ofereix obrir la primera a Mapes.

## Què necessites

- Cove obert a la pantalla. Només es pot consultar la ubicació actual mentre Cove és obert.
- Accés a la ubicació. Cove te’l demana la primera vegada.
- Connexió a la xarxa per consultar adreces, el temps i llocs propers.

<a id="in-python"></a>

## L’script en Python

Desa’l com a `Scripts/weather.py`.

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

- `get_current` retorna `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. `precise` és fals si només has autoritzat la ubicació aproximada.
- `accuracy="hundredMeters"` és més ràpid que el valor predeterminat `best` i és prou precís per consultar el temps.
- Les temperatures són en °C i el vent en km/h. Si necessites altres unitats, converteix-les. `cove.device.locale.get_all()["measurementSystem"]` indica quin sistema prefereix l’usuari.

<a id="in-node"></a>

## L’script en Node

Desa’l com a `Scripts/weather.mjs`.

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

## Executa’l

Toca Executa o escriu al terminal:

```sh
python3 Scripts/weather.py
```

Cove et demana si pot accedir a la teva ubicació mentre és obert. Des del terminal, `cove call` també et demana una vegada si els programes del terminal poden accedir-hi:

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## El temps en un lloc fix

Si passes `latitude` i `longitude`, les crides de meteorologia poden funcionar sense la ubicació del dispositiu. Així les pots fer des d’un script d’actualització d’un giny o una drecera en segon pla. Si omets les coordenades, fan servir la ubicació actual i cal tenir Cove obert a la pantalla.

Obtén les coordenades d’un lloc un sol cop amb `pim.location.geocode`:

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Indica la font

Apple exigeix que les apps indiquin d’on provenen les dades meteorològiques. Allà on mostris el temps (en un giny, una notificació o una pàgina), mostra `attribution.serviceName` i inclou un enllaç a `attribution.legalPageURL`.

## Indicacions

`pim.map.getDirections` retorna una ruta amb la distància en metres, el temps de trajecte en segons i les indicacions pas a pas.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Si omets `origin`, la ruta comença a la ubicació actual i Cove ha d’estar obert. Les rutes en transport públic sovint inclouen els temps de trajecte però no les indicacions pas a pas.

## Què pot fallar

- `needs-foreground`: s’ha demanat la ubicació actual amb Cove fora de la pantalla (des d’un giny o una drecera en segon pla). Passa `latitude` i `longitude`.
- `permission-denied`: l’accés a la ubicació està desactivat. Activa’l a Configuració › Apps › Cove › Localització.
- `capability-unavailable`: el servei meteorològic no és accessible des d’aquesta versió o dispositiu.
- `native-error` o `timeout`: no hi ha connexió o el servei d’Apple no ha respost. Torna-ho a provar més tard.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Passos següents

- Prova `where_am_i.py` a la carpeta `cove-sdk` dels exemples de Cove. Consulta la ubicació, l’adreça, els llocs propers i el temps, i gestiona els errors de cada consulta.
- Mostra la temperatura en un giny. A [Un giny amb botó per registrar l’aigua que beus](water-widget.md) veuràs com funcionen els dissenys i els scripts d’actualització.
- Afegeix el temps a [El teu dia en una notificació al matí](morning-agenda.md).
- Consulta tots els mètodes d’ubicació i mapes a la [referència de pim](../reference/pim.md#pim.location.getCurrent).

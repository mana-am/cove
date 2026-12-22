# Ubicación, tiempo y lugares cercanos

`pim.location.getCurrent` indica dónde está el dispositivo, `pim.location.reverseGeocode` convierte las coordenadas en una dirección, `pim.weather.getCurrent` y `pim.weather.getDaily` consultan el tiempo de Apple para ese lugar, y `pim.map.search` busca sitios cercanos.

## Qué vas a crear

Un script que imprime «Lluvia, 12 °C en Hangzhou», la previsión para los próximos tres días y las tres cafeterías más cercanas. Después te ofrece abrir la primera en Mapas.

## Qué necesitas

- Cove abierto en pantalla para consultar la ubicación actual.
- Acceso a la ubicación. Cove te lo pide la primera vez.
- Conexión a internet para consultar direcciones, el tiempo y lugares.

<a id="in-python"></a>

## El script en Python

Guárdalo como `Scripts/weather.py`.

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

- `get_current` devuelve `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. `precise` es falso si solo has permitido el acceso a la ubicación aproximada.
- `accuracy="hundredMeters"` es más rápido que el valor por omisión `best` y basta para consultar el tiempo.
- Las temperaturas se expresan en °C y el viento en km/h. Si necesitas otras unidades, conviértelas en el script. `cove.device.locale.get_all()["measurementSystem"]` indica qué sistema prefiere el usuario.

<a id="in-node"></a>

## El script en Node

Guárdalo como `Scripts/weather.mjs`.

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

## Ejecuta el script

Toca Ejecutar o escribe lo siguiente en la terminal.

```sh
python3 Scripts/weather.py
```

Cove pregunta si puede usar tu ubicación mientras está abierto. Si usas `cove call` desde la terminal, Cove te pregunta también, una sola vez, si los programas de la terminal pueden usar tu ubicación.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## El tiempo en un lugar fijo

Si pasas `latitude` y `longitude`, las consultas del tiempo funcionan desde el script de actualización de un widget o desde un atajo en segundo plano. Si omites las coordenadas, el método consulta la ubicación actual y requiere que Cove esté en pantalla.

Obtén una vez las coordenadas del lugar con `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Indica la fuente

Apple exige que las apps indiquen de dónde proceden los datos meteorológicos. Siempre que los muestres, sea en un widget, una notificación o una página, incluye `attribution.serviceName` y un enlace a `attribution.legalPageURL`.

## Indicaciones para llegar

`pim.map.getDirections` devuelve la ruta con la distancia en metros, la duración en segundos y las indicaciones paso a paso.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Si omites `origin`, la ruta parte de la ubicación actual y Cove debe estar abierto. Las rutas en transporte público suelen incluir los tiempos y pueden venir sin indicaciones paso a paso.

## Si algo falla

- `needs-foreground` indica que se pidió la ubicación actual con Cove fuera de pantalla, por ejemplo desde un widget o un atajo en segundo plano. Pasa `latitude` y `longitude`.
- `permission-denied` indica que el acceso a la ubicación está desactivado. Actívalo en Ajustes › Apps › Cove › Localización.
- `capability-unavailable` indica que el servicio meteorológico no está disponible desde esta versión o dispositivo.
- `native-error` o `timeout` pueden indicar que no hay conexión o que el servicio de Apple no ha respondido. Inténtalo más tarde.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Siguientes pasos

- En la carpeta `cove-sdk` de los ejemplos de Cove tienes `where_am_i.py`, listo para ejecutar. Consulta la ubicación, la dirección, los lugares cercanos y el tiempo, y gestiona los errores de cada consulta.
- Pon la temperatura en un widget. [Un widget de agua con un botón](water-widget.md) explica cómo funcionan los diseños y los scripts de actualización.
- Añade el tiempo a [Tu agenda del día en una notificación matutina](morning-agenda.md).
- Consulta todos los métodos de ubicación y mapas en la [referencia de pim](../reference/pim.md#pim.location.getCurrent).

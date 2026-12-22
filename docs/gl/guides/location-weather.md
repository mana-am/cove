# Localización, tempo e sitios próximos

`pim.location.getCurrent` indica onde está o dispositivo e `pim.location.reverseGeocode` converte esa localización nun enderezo. `pim.weather.getCurrent` e `pim.weather.getDaily` consultan o tempo de Apple para ese lugar e `pim.map.search` busca sitios próximos.

## Que vas crear

Un script que imprime «Chuvia, 12 °C en Hangzhou», a previsión para os tres días seguintes e as tres cafetarías máis próximas. Despois ofréceche abrir a primeira en Mapas.

## Que precisas

- Cove aberto na pantalla, xa que só así pode ler a localización actual.
- Permiso para acceder á localización. Cove pídeo a primeira vez.
- Conexión á rede para consultar enderezos, o tempo e sitios próximos.

<a id="in-python"></a>

## O script en Python

Gárdao como `Scripts/weather.py`.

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

- `get_current` devolve `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. `precise` é falso se só permitiches o acceso á localización aproximada.
- `accuracy="hundredMeters"` é máis rápido ca opción predeterminada `best` e dá precisión suficiente para consultar o tempo.
- As temperaturas van en °C e a velocidade do vento en km/h. Se precisas outras unidades, convérteas no script. `cove.device.locale.get_all()["measurementSystem"]` indica que sistema de medida prefire o usuario.

<a id="in-node"></a>

## O script en Node

Gárdao como `Scripts/weather.mjs`.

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

## Execútao

Toca Executar ou escribe no terminal o seguinte comando.

```sh
python3 Scripts/weather.py
```

Cove pregunta se pode usar a túa localización mentres está aberto. Se usas `cove call` no terminal, Cove tamén pide unha vez permiso para que os programas do terminal usen a túa localización.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## O tempo nun lugar fixo

Con `latitude` e `longitude`, as consultas do tempo funcionan sen acceder á localización do dispositivo. Así podes facelas desde un script de actualización dun widget ou desde un atallo en segundo plano. Se omites eses parámetros, as consultas usan a localización actual e precisan que Cove estea na pantalla.

Abonda con obter unha vez as coordenadas do lugar con `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Indica a fonte

Apple esixe que as apps indiquen de onde veñen os datos meteorolóxicos. Onde queira que os amoses (nun widget, nunha notificación ou nunha páxina), amosa `attribution.serviceName` e inclúe unha ligazón a `attribution.legalPageURL`.

## Indicacións para chegar

`pim.map.getDirections` devolve o itinerario coa distancia en metros, o tempo de viaxe en segundos e os pasos que hai que seguir.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Se omites `origin`, o itinerario parte da localización actual e Cove ten que estar aberto. Os itinerarios en transporte público adoitan incluír os tempos, pero poden vir sen indicacións paso a paso.

## Que pode fallar

- `needs-foreground` indica que se pediu a localización actual sen ter Cove na pantalla, por exemplo desde un widget ou un atallo en segundo plano. Pasa `latitude` e `longitude`.
- `permission-denied` indica que o acceso á localización está desactivado. Actívao en Axustes › Apps › Cove › Localización.
- `capability-unavailable` indica que o servizo meteorolóxico non está dispoñible desde esta versión da app ou este dispositivo.
- `native-error` ou `timeout` indican que falta conexión ou que o servizo de Apple non respondeu. Téntao de novo máis tarde.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Próximos pasos

- Atoparás unha versión lista para executar, `where_am_i.py`, no cartafol `cove-sdk` dos exemplos de Cove. Consulta a localización, o enderezo, os sitios próximos e o tempo, e xestiona os erros de cada consulta.
- Pon a temperatura nun widget. [Un widget de auga cun botón](water-widget.md) explica como funcionan os deseños e os scripts de actualización.
- Engade o tempo a [O teu día nunha notificación pola mañá](morning-agenda.md).
- Consulta todos os métodos de localización e mapas na [referencia de pim](../reference/pim.md#pim.location.getCurrent).

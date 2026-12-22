# Kokapena, eguraldia eta inguruko tokiak

`pim.location.getCurrent` metodoak gailua non dagoen esaten dizu. `pim.location.reverseGeocode` metodoak kokapena helbide bihurtzen du, `pim.weather.getCurrent` eta `pim.weather.getDaily` metodoek toki horretarako Apple-ren eguraldi-datuak ematen dituzte, eta `pim.map.search` metodoak inguruko tokiak bilatzen ditu.

## Zer egingo duzu?

Scriptak «Euria, 12 °C Hangzhoun» moduko mezu bat, hurrengo hiru egunetako iragarpena eta gertueneko hiru kafetegiak inprimatuko ditu. Lehen kafetegia Maps aplikazioan irekitzeko aukera ere emango dizu.

## Zer behar duzu?

- Cove pantailan irekita. Uneko kokapena aplikazioa irekita dagoenean irakur daiteke soilik.
- Kokapena erabiltzeko baimena. Cove-k lehen aldian eskatuko dizu.
- Sareko konexioa, helbideak, eguraldia eta tokiak bilatzeko.

<a id="in-python"></a>

## Scripta Pythonen

Gorde `Scripts/weather.py` izenarekin.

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

- `get_current` metodoak `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` itzultzen du. Gutxi gorabeherako kokapena bakarrik baimendu baduzu, `precise` faltsua da.
- `accuracy="hundredMeters"` aukera lehenetsitako `best` baino azkarragoa da, eta nahikoa da eguraldia jakiteko.
- Tenperaturak °C-tan ematen dira eta haizearen abiadura km/h-tan. Beste unitate batzuk behar badituzu, bihurtu zuk. `cove.device.locale.get_all()["measurementSystem"]` bidez jakin dezakezu erabiltzaileak zein sistema nahiago duen.

<a id="in-node"></a>

## Scripta Node-n

Gorde `Scripts/weather.mjs` izenarekin.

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

## Exekutatu scripta

Sakatu Run, edo idatzi terminalean:

```sh
python3 Scripts/weather.py
```

Cove-k galdetuko dizu irekita dagoen bitartean zure kokapena erabil dezakeen. Terminalean, `cove call` komandoak ere behin galdetuko dizu terminaleko programek zure kokapena erabil dezaketen:

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Toki jakin bateko eguraldia

`latitude` eta `longitude` emanez gero, eguraldia kontsultatzeko deiek ez dute gailuaren kokapena behar. Hala, widgeta eguneratzeko script batetik edo atzeko planoko lasterbide batetik erabil ditzakezu. Koordenaturik eman ezean, uneko kokapena erabiliko dute, eta horretarako Cove pantailan egon behar da.

Bilatu tokiaren koordenatuak behin, `pim.location.geocode` erabiliz:

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Erakutsi datuen iturria

Apple-k eguraldi-datuen iturria erakusteko eskatzen die aplikazioei. Datuak widget, jakinarazpen edo orri batean erakusten dituzunean, erakutsi `attribution.serviceName`, eta jarri `attribution.legalPageURL` helbiderako esteka.

## Ibilbideak

`pim.map.getDirections` metodoak ibilbidea itzultzen du, distantzia metrotan, bidaia-denbora segundotan eta urratsez urratseko jarraibideak emanda.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` zehazten ez baduzu, uneko kokapenetik abiatuko da, eta Cove irekita egon behar da. Garraio publikoko ibilbideek bidaia-denborak eman ohi dituzte, baina urratsez urratseko jarraibiderik gabe.

## Sor daitezkeen arazoak

- `needs-foreground` jaso duzu uneko kokapena Cove pantailan ez zegoela eskatu duzulako, adibidez, widget edo atzeko planoko lasterbide batetik. Eman `latitude` eta `longitude`.
- `permission-denied` jaso duzu kokapena erabiltzeko baimena desgaituta dagoelako. Aktibatu Settings › Apps › Cove › Location atalean.
- `capability-unavailable` jaso duzu bertsio edo gailu honetatik ezin delako eguraldi-zerbitzura iritsi.
- `native-error` edo `timeout` jaso duzu sareko konexiorik ez dagoelako edo Apple-ren zerbitzuak erantzun ez duelako. Saiatu berriro geroago.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Hurrengo urratsak

- Probatu Cove-ren adibideetako `cove-sdk` karpetan dagoen `where_am_i.py` scripta. Kokapena, helbidea, inguruko tokiak eta eguraldia erakusten ditu, eta atal bakoitzeko hutsegiteak kudeatzen ditu.
- Erakutsi tenperatura widget batean. [Ura edateko widgeta, botoi batekin](water-widget.md) gidak diseinuak eta eguneratze-scriptak nola erabili azaltzen du.
- Gehitu eguraldia goizeko jakinarazpenari. [Zure eguna goizeko jakinarazpen bakarrean](morning-agenda.md).
- Ikusi kokapenari eta mapei lotutako metodo guztiak. [pim erreferentzia](../reference/pim.md#pim.location.getCurrent).

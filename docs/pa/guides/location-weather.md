# ਟਿਕਾਣਾ, ਮੌਸਮ ਅਤੇ ਨੇੜਲੀਆਂ ਥਾਵਾਂ

`pim.location.getCurrent` ਡਿਵਾਈਸ ਦਾ ਟਿਕਾਣਾ ਦੱਸਦਾ ਹੈ ਅਤੇ `pim.location.reverseGeocode` ਉਸ ਨੂੰ ਪਤੇ ਵਿੱਚ ਬਦਲਦਾ ਹੈ। `pim.weather.getCurrent` ਅਤੇ `pim.weather.getDaily` ਉਸ ਥਾਂ ਲਈ Apple Weather ਦੀ ਜਾਣਕਾਰੀ ਦਿੰਦੇ ਹਨ ਅਤੇ `pim.map.search` ਨੇੜਲੀਆਂ ਥਾਵਾਂ ਲੱਭਦਾ ਹੈ।

## ਤੁਸੀਂ ਕੀ ਬਣਾਓਗੇ

ਇੱਕ ਸਕ੍ਰਿਪਟ ਜੋ «ਹਾਂਗਝੌ ਵਿੱਚ ਮੀਂਹ, 12 °C», ਅਗਲੇ ਤਿੰਨ ਦਿਨਾਂ ਦਾ ਮੌਸਮ ਅਤੇ ਤਿੰਨ ਸਭ ਤੋਂ ਨੇੜਲੇ ਕੌਫ਼ੀ ਕੈਫ਼ੇ ਪ੍ਰਿੰਟ ਕਰਦੀ ਹੈ। ਫਿਰ ਇਹ ਪਹਿਲਾ ਕੈਫ਼ੇ ਨਕਸ਼ੇ ਵਿੱਚ ਖੋਲ੍ਹਣ ਦੀ ਪੇਸ਼ਕਸ਼ ਕਰਦੀ ਹੈ।

## ਤੁਹਾਨੂੰ ਕੀ ਚਾਹੀਦਾ ਹੈ

- Cove ਸਕ੍ਰੀਨ ’ਤੇ ਖੁੱਲ੍ਹਾ ਹੋਵੇ। ਮੌਜੂਦਾ ਟਿਕਾਣਾ ਸਿਰਫ਼ ਇਸੇ ਵੇਲੇ ਪੜ੍ਹਿਆ ਜਾਂਦਾ ਹੈ।
- ਟਿਕਾਣੇ ਦੀ ਇਜਾਜ਼ਤ। Cove ਪਹਿਲੀ ਵਾਰ ਪੁੱਛਦਾ ਹੈ।
- ਪਤਿਆਂ, ਮੌਸਮ ਅਤੇ ਥਾਵਾਂ ਲਈ ਨੈੱਟਵਰਕ।

<a id="in-python"></a>

## Python ਵਿੱਚ ਸਕ੍ਰਿਪਟ

ਇਸ ਨੂੰ `Scripts/weather.py` ਵਜੋਂ ਸੇਵ ਕਰੋ।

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

- `get_current` ਤੋਂ `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` ਮਿਲਦਾ ਹੈ। ਜੇ ਤੁਸੀਂ ਸਿਰਫ਼ ਅੰਦਾਜ਼ਨ ਟਿਕਾਣੇ ਦੀ ਇਜਾਜ਼ਤ ਦਿੱਤੀ ਹੈ, ਤਾਂ `precise` ਦਾ ਮੁੱਲ false ਹੁੰਦਾ ਹੈ।
- `accuracy="hundredMeters"` ਡਿਫ਼ਾਲਟ `best` ਨਾਲੋਂ ਤੇਜ਼ ਹੈ ਅਤੇ ਮੌਸਮ ਲਈ ਕਾਫ਼ੀ ਹੈ।
- ਤਾਪਮਾਨ °C ਵਿੱਚ ਅਤੇ ਹਵਾ ਦੀ ਰਫ਼ਤਾਰ km/h ਵਿੱਚ ਹੈ। ਹੋਰ ਇਕਾਈਆਂ ਚਾਹੀਦੀਆਂ ਹੋਣ ਤਾਂ ਖ਼ੁਦ ਬਦਲੋ। `cove.device.locale.get_all()["measurementSystem"]` ਵਰਤੋਂਕਾਰ ਦੀ ਪਸੰਦ ਦੱਸਦਾ ਹੈ।

<a id="in-node"></a>

## Node ਵਿੱਚ ਸਕ੍ਰਿਪਟ

ਇਸ ਨੂੰ `Scripts/weather.mjs` ਵਜੋਂ ਸੇਵ ਕਰੋ।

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

## ਸਕ੍ਰਿਪਟ ਚਲਾਓ

ਚਲਾਓ ਦਬਾਓ ਜਾਂ ਟਰਮੀਨਲ ਵਿੱਚ ਲਿਖੋ।

```sh
python3 Scripts/weather.py
```

Cove ਪੁੱਛਦਾ ਹੈ ਕਿ ਕੀ ਐਪ ਖੁੱਲ੍ਹੀ ਹੋਣ ਵੇਲੇ ਤੁਹਾਡਾ ਟਿਕਾਣਾ ਵਰਤ ਸਕਦਾ ਹੈ। ਟਰਮੀਨਲ ਤੋਂ `cove call` ਇੱਕ ਵਾਰ ਇਹ ਵੀ ਪੁੱਛਦਾ ਹੈ ਕਿ ਕੀ ਟਰਮੀਨਲ ਪ੍ਰੋਗਰਾਮ ਤੁਹਾਡਾ ਟਿਕਾਣਾ ਵਰਤ ਸਕਦੇ ਹਨ।

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## ਕਿਸੇ ਤੈਅ ਥਾਂ ਦਾ ਮੌਸਮ

`latitude` ਅਤੇ `longitude` ਦੇਣ ’ਤੇ ਮੌਸਮ ਦੀਆਂ ਕਾਲਾਂ ਨੂੰ ਡਿਵਾਈਸ ਦੇ ਟਿਕਾਣੇ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ। ਇਸ ਲਈ ਵਿਜੇਟ ਦੀ ਰਿਫ਼੍ਰੈਸ਼ ਸਕ੍ਰਿਪਟ ਜਾਂ ਬੈਕਗ੍ਰਾਊਂਡ ਸ਼ਾਰਟਕੱਟ ਇਨ੍ਹਾਂ ਨੂੰ ਵਰਤ ਸਕਦਾ ਹੈ। ਇਹ ਪੈਰਾਮੀਟਰ ਨਾ ਦੇਣ ’ਤੇ ਕਾਲਾਂ ਮੌਜੂਦਾ ਟਿਕਾਣਾ ਵਰਤਦੀਆਂ ਹਨ, ਜਿਸ ਲਈ Cove ਸਕ੍ਰੀਨ ’ਤੇ ਖੁੱਲ੍ਹਾ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ।

ਕਿਸੇ ਥਾਂ ਦੇ ਧੁਰੇ ਇੱਕ ਵਾਰ `pim.location.geocode` ਨਾਲ ਲੱਭੋ।

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## ਸਰੋਤ ਦਿਖਾਓ

Apple ਦੀ ਸ਼ਰਤ ਹੈ ਕਿ ਐਪਾਂ ਮੌਸਮ ਦੀ ਜਾਣਕਾਰੀ ਦਾ ਸਰੋਤ ਦਿਖਾਉਣ। ਜਿੱਥੇ ਵੀ ਮੌਸਮ ਦਿਖਾਓ, ਭਾਵੇਂ ਵਿਜੇਟ, ਸੂਚਨਾ ਜਾਂ ਪੰਨੇ ’ਤੇ, ਉੱਥੇ `attribution.serviceName` ਦਿਖਾਓ ਅਤੇ `attribution.legalPageURL` ਦਾ ਲਿੰਕ ਦਿਓ।

## ਰਸਤਾ ਲੱਭੋ

`pim.map.getDirections` ਰਸਤਾ ਦਿੰਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ ਮੀਟਰਾਂ ਵਿੱਚ ਦੂਰੀ, ਸਕਿੰਟਾਂ ਵਿੱਚ ਸਫ਼ਰ ਦਾ ਸਮਾਂ ਅਤੇ ਰਸਤੇ ਦੀਆਂ ਹਦਾਇਤਾਂ ਹਨ।

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` ਤੋਂ ਬਿਨਾਂ ਰਸਤਾ ਮੌਜੂਦਾ ਟਿਕਾਣੇ ਤੋਂ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ, ਇਸ ਲਈ Cove ਖੁੱਲ੍ਹਾ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਨਤਕ ਆਵਾਜਾਈ ਦੇ ਰਸਤਿਆਂ ਵਿੱਚ ਅਕਸਰ ਸਮੇਂ ਮਿਲਦੇ ਹਨ ਪਰ ਕਦਮਵਾਰ ਹਦਾਇਤਾਂ ਨਹੀਂ ਮਿਲਦੀਆਂ।

## ਕਿਹੜੀਆਂ ਦਿੱਕਤਾਂ ਆ ਸਕਦੀਆਂ ਹਨ

- `needs-foreground` ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਮੌਜੂਦਾ ਟਿਕਾਣਾ ਮੰਗਣ ਵੇਲੇ Cove ਸਕ੍ਰੀਨ ’ਤੇ ਖੁੱਲ੍ਹਾ ਨਹੀਂ ਸੀ, ਜਿਵੇਂ ਵਿਜੇਟ ਜਾਂ ਬੈਕਗ੍ਰਾਊਂਡ ਸ਼ਾਰਟਕੱਟ ਵਿੱਚ। `latitude` ਅਤੇ `longitude` ਦਿਓ।
- `permission-denied` ਆਵੇ ਤਾਂ ਟਿਕਾਣੇ ਦੀ ਪਹੁੰਚ ਬੰਦ ਹੈ। ਸੈਟਿੰਗਾਂ › ਐਪਾਂ › Cove › ਟਿਕਾਣਾ ਵਿੱਚ ਚਾਲੂ ਕਰੋ।
- `capability-unavailable` ਆਵੇ ਤਾਂ ਇਸ ਬਿਲਡ ਜਾਂ ਡਿਵਾਈਸ ਤੋਂ ਮੌਸਮ ਸੇਵਾ ਤੱਕ ਪਹੁੰਚ ਨਹੀਂ ਹੈ।
- `native-error` ਜਾਂ `timeout` ਆਵੇ ਤਾਂ ਨੈੱਟਵਰਕ ਨਹੀਂ ਮਿਲਿਆ ਜਾਂ Apple ਦੀ ਸੇਵਾ ਨੇ ਜਵਾਬ ਨਹੀਂ ਦਿੱਤਾ। ਬਾਅਦ ਵਿੱਚ ਫਿਰ ਕੋਸ਼ਿਸ਼ ਕਰੋ।

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## ਅਗਲੇ ਕਦਮ

- ਚਲਾਉਣ ਲਈ ਤਿਆਰ `where_am_i.py` Cove ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਦੇ `cove-sdk` ਫੋਲਡਰ ਵਿੱਚ ਹੈ। ਇਹ ਟਿਕਾਣਾ, ਪਤਾ, ਨੇੜਲੀਆਂ ਥਾਵਾਂ ਅਤੇ ਮੌਸਮ ਲੱਭਦੀ ਹੈ ਅਤੇ ਹਰ ਹਿੱਸੇ ਦੀ ਗਲਤੀ ਸੰਭਾਲਦੀ ਹੈ।
- ਵਿਜੇਟ ਵਿੱਚ ਤਾਪਮਾਨ ਦਿਖਾਓ। [ਬਟਨ ਵਾਲਾ ਪਾਣੀ ਦਾ ਵਿਜੇਟ](water-widget.md) ਲੇਆਉਟ ਅਤੇ ਰਿਫ਼੍ਰੈਸ਼ ਸਕ੍ਰਿਪਟਾਂ ਦੀ ਵਰਤੋਂ ਦਿਖਾਉਂਦਾ ਹੈ।
- [ਸਵੇਰ ਦੀ ਇੱਕ ਸੂਚਨਾ ਵਿੱਚ ਤੁਹਾਡਾ ਦਿਨ](morning-agenda.md) ਵਿੱਚ ਮੌਸਮ ਜੋੜੋ।
- ਟਿਕਾਣੇ ਅਤੇ ਨਕਸ਼ੇ ਦੇ ਸਾਰੇ ਮੈਥਡ [pim ਹਵਾਲੇ](../reference/pim.md#pim.location.getCurrent) ਵਿੱਚ ਹਨ।

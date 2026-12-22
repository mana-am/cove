# ಸ್ಥಳ, ಹವಾಮಾನ ಮತ್ತು ಹತ್ತಿರದ ತಾಣಗಳು

`pim.location.getCurrent` ಸಾಧನ ಎಲ್ಲಿದೆ ಎಂದು ತಿಳಿಸುತ್ತದೆ. `pim.location.reverseGeocode` ಆ ಸ್ಥಳದ ವಿಳಾಸವನ್ನು ಕೊಡುತ್ತದೆ. `pim.weather.getCurrent` ಮತ್ತು `pim.weather.getDaily` ಅಲ್ಲಿನ Apple Weather ಮಾಹಿತಿ ನೀಡುತ್ತವೆ. `pim.map.search` ಹತ್ತಿರದ ತಾಣಗಳನ್ನು ಹುಡುಕುತ್ತದೆ.

## ನೀವು ರಚಿಸುವುದು

“ಹಾಂಗ್‌ಝೌನಲ್ಲಿ ಮಳೆ, 12 °C” ಎಂಬ ಹವಾಮಾನ ಮಾಹಿತಿ, ಮುಂದಿನ ಮೂರು ದಿನದ ಮುನ್ಸೂಚನೆ ಮತ್ತು ಅತಿ ಹತ್ತಿರದ ಮೂರು ಕಾಫಿ ಅಂಗಡಿಗಳನ್ನು ಮುದ್ರಿಸುವ ಸ್ಕ್ರಿಪ್ಟ್. ನಂತರ ಅದು ಪಟ್ಟಿಯ ಮೊದಲ ಅಂಗಡಿಯನ್ನು Maps‌ನಲ್ಲಿ ತೆರೆಯಲು ಆಯ್ಕೆ ನೀಡುತ್ತದೆ.

## ಬೇಕಾಗಿರುವುದು

- ಪರದೆಯಲ್ಲಿ Cove ತೆರೆದಿರಬೇಕು. ಅದು ತೆರೆದಿರುವಾಗ ಮಾತ್ರ ಪ್ರಸ್ತುತ ಸ್ಥಳವನ್ನು ಓದಬಹುದು.
- ಸ್ಥಳದ ಮಾಹಿತಿ ಪಡೆಯಲು ಅನುಮತಿ. ಮೊದಲ ಬಾರಿ Cove ಅದನ್ನು ಕೇಳುತ್ತದೆ.
- ವಿಳಾಸ, ಹವಾಮಾನ ಮತ್ತು ಹತ್ತಿರದ ತಾಣಗಳನ್ನು ಪಡೆಯಲು ನೆಟ್‌ವರ್ಕ್ ಸಂಪರ್ಕ.

<a id="in-python"></a>

## Python ಸ್ಕ್ರಿಪ್ಟ್

`Scripts/weather.py` ಎಂದು ಉಳಿಸಿ.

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

- `get_current` ಕರೆ `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` ಹಿಂದಿರುಗಿಸುತ್ತದೆ. ಅಂದಾಜು ಸ್ಥಳಕ್ಕೆ ಮಾತ್ರ ಅನುಮತಿ ನೀಡಿದ್ದರೆ `precise` ಮೌಲ್ಯ false ಆಗಿರುತ್ತದೆ.
- `accuracy="hundredMeters"` ಪೂರ್ವನಿಗದಿತ `best` ಆಯ್ಕೆಗಿಂತ ವೇಗವಾಗಿದೆ ಮತ್ತು ಹವಾಮಾನಕ್ಕೆ ಸಾಕು.
- ತಾಪಮಾನ °C ಯಲ್ಲಿ, ಗಾಳಿಯ ವೇಗ km/h ನಲ್ಲಿ ಸಿಗುತ್ತದೆ. ಬೇರೆ ಘಟಕಗಳು ಬೇಕಾದರೆ ನೀವೇ ಪರಿವರ್ತಿಸಿ. ಬಳಕೆದಾರರ ಆದ್ಯತೆಯನ್ನು `cove.device.locale.get_all()["measurementSystem"]` ತಿಳಿಸುತ್ತದೆ.

<a id="in-node"></a>

## Node ಸ್ಕ್ರಿಪ್ಟ್

`Scripts/weather.mjs` ಎಂದು ಉಳಿಸಿ.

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

## ಚಲಾಯಿಸಿ

ಚಲಾಯಿಸಿ ಅನ್ನು ಟ್ಯಾಪ್ ಮಾಡಿ ಅಥವಾ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಈ ಕಮಾಂಡ್ ಬಳಸಿ.

```sh
python3 Scripts/weather.py
```

Cove ತೆರೆದಿರುವಾಗ ನಿಮ್ಮ ಸ್ಥಳವನ್ನು ಬಳಸಬಹುದೇ ಎಂದು ಅದು ಕೇಳುತ್ತದೆ. ಟರ್ಮಿನಲ್‌ನಿಂದ `cove call` ಬಳಸಿದಾಗ, ಟರ್ಮಿನಲ್ ಪ್ರೋಗ್ರಾಂಗಳು ನಿಮ್ಮ ಸ್ಥಳವನ್ನು ಬಳಸಬಹುದೇ ಎಂದೂ ಒಮ್ಮೆ ಕೇಳುತ್ತದೆ.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## ನಿರ್ದಿಷ್ಟ ಸ್ಥಳದ ಹವಾಮಾನ

`latitude` ಮತ್ತು `longitude` ಕೊಟ್ಟರೆ ಆ ಸ್ಥಳದ ಹವಾಮಾನ ಸಿಗುತ್ತದೆ. ಹಾಗಾಗಿ ವಿಜೆಟ್ ನವೀಕರಣದ ಸ್ಕ್ರಿಪ್ಟ್ ಅಥವಾ ಹಿನ್ನೆಲೆಯಲ್ಲಿ ಚಲಿಸುವ ಶಾರ್ಟ್‌ಕಟ್‌ನಿಂದಲೂ ಈ ಕರೆಗಳನ್ನು ಮಾಡಬಹುದು. ಅವುಗಳನ್ನು ಕೊಡದಿದ್ದರೆ ಪ್ರಸ್ತುತ ಸ್ಥಳವನ್ನು ಬಳಸಲಾಗುತ್ತದೆ. ಆಗ Cove ಪರದೆಯಲ್ಲಿ ತೆರೆದಿರಬೇಕು.

ಸ್ಥಳದ ನಿರ್ದೇಶಾಂಕಗಳನ್ನು `pim.location.geocode` ಬಳಸಿ ಒಮ್ಮೆ ಹುಡುಕಿ.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## ಮೂಲವನ್ನು ತೋರಿಸಿ

ಆ್ಯಪ್‌ಗಳು ಹವಾಮಾನ ಮಾಹಿತಿಯ ಮೂಲವನ್ನು ತೋರಿಸಬೇಕು ಎಂದು Apple ಸೂಚಿಸುತ್ತದೆ. ವಿಜೆಟ್, ಅಧಿಸೂಚನೆ ಅಥವಾ ಪುಟ ಹೀಗೆ ಹವಾಮಾನ ತೋರಿಸುವ ಎಲ್ಲೆಡೆ `attribution.serviceName` ತೋರಿಸಿ ಮತ್ತು `attribution.legalPageURL` ಗೆ ಲಿಂಕ್ ಕೊಡಿ.

## ಮಾರ್ಗದರ್ಶನ

`pim.map.getDirections` ಮಾರ್ಗವನ್ನು ಹಿಂದಿರುಗಿಸುತ್ತದೆ. ಅದರಲ್ಲಿ ಮೀಟರ್‌ಗಳಲ್ಲಿ ದೂರ, ಸೆಕೆಂಡುಗಳಲ್ಲಿ ಪ್ರಯಾಣದ ಸಮಯ ಮತ್ತು ಹಂತಗಳಿರುತ್ತವೆ.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` ಕೊಡದಿದ್ದರೆ ಮಾರ್ಗ ಪ್ರಸ್ತುತ ಸ್ಥಳದಿಂದ ಆರಂಭವಾಗುತ್ತದೆ. ಹಾಗಾಗಿ Cove ತೆರೆದಿರಬೇಕು. ಸಾರ್ವಜನಿಕ ಸಾರಿಗೆ ಮಾರ್ಗಗಳಿಗೆ ಸಾಮಾನ್ಯವಾಗಿ ಸಮಯ ಸಿಗುತ್ತದೆ, ಆದರೆ ಹಂತಗಳು ಸಿಗದೇ ಇರಬಹುದು.

## ಎದುರಾಗಬಹುದಾದ ಸಮಸ್ಯೆಗಳು

- `needs-foreground` — Cove ಪರದೆಯಲ್ಲಿ ಇಲ್ಲದಾಗ ಪ್ರಸ್ತುತ ಸ್ಥಳವನ್ನು ಕೇಳಲಾಗಿದೆ (ವಿಜೆಟ್ ಅಥವಾ ಹಿನ್ನೆಲೆಯಲ್ಲಿ ಚಲಿಸುವ ಶಾರ್ಟ್‌ಕಟ್‌ನಿಂದ). ಆ ಸಂದರ್ಭದಲ್ಲಿ `latitude` ಮತ್ತು `longitude` ಕೊಡಿ.
- `permission-denied` — ಸ್ಥಳದ ಪ್ರವೇಶವನ್ನು ಆಫ್ ಮಾಡಲಾಗಿದೆ. ಸೆಟ್ಟಿಂಗ್‌ಗಳು › ಆ್ಯಪ್‌ಗಳು › Cove › ಸ್ಥಳದಲ್ಲಿ ಅದನ್ನು ಆನ್ ಮಾಡಿ.
- `capability-unavailable` — ಈ ಬಿಲ್ಡ್ ಅಥವಾ ಸಾಧನದಿಂದ ಹವಾಮಾನ ಸೇವೆಗೆ ಸಂಪರ್ಕಿಸಲು ಆಗುತ್ತಿಲ್ಲ.
- `native-error` ಅಥವಾ `timeout` — ನೆಟ್‌ವರ್ಕ್ ಸಂಪರ್ಕ ಇಲ್ಲ ಅಥವಾ Apple ಸೇವೆ ಪ್ರತಿಕ್ರಿಯಿಸಿಲ್ಲ. ಸ್ವಲ್ಪ ಹೊತ್ತಿನ ನಂತರ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## ಮುಂದಿನ ಹೆಜ್ಜೆಗಳು

- ನೇರವಾಗಿ ಚಲಾಯಿಸಲು Cove‌ನ ಉದಾಹರಣೆಗಳಲ್ಲಿರುವ `cove-sdk` ಫೋಲ್ಡರ್‌ನ `where_am_i.py` ಬಳಸಿ. ಸ್ಥಳ, ವಿಳಾಸ, ಹತ್ತಿರದ ತಾಣಗಳು ಮತ್ತು ಹವಾಮಾನ ಇವುಗಳಲ್ಲಿ ಯಾವುದಾದರೂ ಸಿಗದಿದ್ದರೆ ಸ್ಕ್ರಿಪ್ಟ್ ಅದನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ.
- ತಾಪಮಾನವನ್ನು ವಿಜೆಟ್‌ನಲ್ಲಿ ತೋರಿಸಿ. ವಿನ್ಯಾಸ ಮತ್ತು ನವೀಕರಣದ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತವೆ ಎಂಬುದನ್ನು ನೋಡಿ. [ಬಟನ್ ಇರುವ ನೀರಿನ ವಿಜೆಟ್](water-widget.md).
- ಬೆಳಗಿನ ಅಧಿಸೂಚನೆಗೆ ಹವಾಮಾನ ಸೇರಿಸಿ. [ಒಂದೇ ಬೆಳಗಿನ ಅಧಿಸೂಚನೆಯಲ್ಲಿ ನಿಮ್ಮ ದಿನ](morning-agenda.md).
- ಸ್ಥಳ ಮತ್ತು ನಕ್ಷೆಯ ಎಲ್ಲ ಮೆಥಡ್‌ಗಳನ್ನು ನೋಡಿ. [pim ಉಲ್ಲೇಖ](../reference/pim.md#pim.location.getCurrent).

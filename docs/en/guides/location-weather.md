# Location, weather and places nearby

`pim.location.getCurrent` says where the device is, `pim.location.reverseGeocode` turns that into an address, `pim.weather.getCurrent` and `pim.weather.getDaily` give Apple Weather for it, and `pim.map.search` finds places around it.

## What you build

A script that prints "Rainy, 12 °C in Hangzhou", the next three days, and the three nearest coffee shops, then offers to open the first one in Maps.

## What you need

- Cove open on screen: the current location is read only while Cove is open.
- Location access. Cove asks the first time.
- The network, for addresses, weather and places.

<a id="in-python"></a>

## The script in Python

Save it as `Scripts/weather.py`.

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

- `get_current` returns `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. `precise` is false when you allowed only an approximate location.
- `accuracy="hundredMeters"` is faster than the default `best`, and enough for weather.
- Temperatures are in °C and wind in km/h. Convert them yourself if you need other units; `cove.device.locale.get_all()["measurementSystem"]` tells you what the user prefers.

<a id="in-node"></a>

## The script in Node

Save it as `Scripts/weather.mjs`.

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

## Run it

Tap Run, or in the terminal:

```sh
python3 Scripts/weather.py
```

Cove asks whether it may use your location while it is open. From the terminal, `cove call` also asks once whether terminal programs may use your location:

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Weather for a fixed place

With `latitude` and `longitude` the weather calls do not need the device's location, so a widget refresh script or a background shortcut can use them. Without them they use the current location, which needs Cove on screen.

Find the coordinates of a place once with `pim.location.geocode`:

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Show the source

Apple requires apps to show where the weather comes from. Wherever you show weather data (a widget, a notification, a page), show `attribution.serviceName` and link to `attribution.legalPageURL`.

## Directions

`pim.map.getDirections` returns a route: distance in meters, travel time in seconds and the steps.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Without `origin` it starts at the current location, so Cove must be open. Transit routes often have times but no steps.

## What can go wrong

- `needs-foreground`: the current location was asked for while Cove was not on screen (a widget, a background shortcut). Pass `latitude` and `longitude` instead.
- `permission-denied`: location access is off. Turn it on in Settings › Apps › Cove › Location.
- `capability-unavailable`: the weather service cannot be reached from this build or device.
- `native-error` or `timeout`: no network, or Apple's service did not answer. Try again later.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Next steps

- A ready-to-run version: `where_am_i.py` in the `cove-sdk` folder of Cove's Examples (location, address, places nearby and the weather, each failing gently).
- Put the temperature in a widget: [A water widget with a button](water-widget.md) shows how layouts and refresh scripts work.
- Add the weather to [Your day in one morning notification](morning-agenda.md).
- All location and map methods: [pim reference](../reference/pim.md#pim.location.getCurrent).

# ස්ථානය, කාලගුණය සහ අවට තැන්

`pim.location.getCurrent` උපාංගය තිබෙන තැන ලබා දෙයි. `pim.location.reverseGeocode` එය ලිපිනයකට හරවයි. `pim.weather.getCurrent` සහ `pim.weather.getDaily` ඒ තැනට අදාළ Apple Weather තොරතුරු ලබා දෙයි. `pim.map.search` අවට තැන් සොයා දෙයි.

## ඔබ සාදන දේ

“Hangzhou හි වැසි, 12 °C” වැනි වත්මන් කාලගුණයත්, ඊළඟ දින තුනේ අනාවැකියත්, ළඟම කෝපිහල් තුනත් මුද්‍රණය කරන ස්ක්‍රිප්ට් එකක්. එය පළමු කෝපිහල Maps තුළ විවෘත කරන්නදැයි අසයි.

## අවශ්‍ය දේ

- Cove තිරයේ විවෘතව තිබිය යුතුයි. වත්මන් ස්ථානය කියවන්නේ Cove විවෘතව ඇති විට පමණයි.
- ස්ථානයට ප්‍රවේශ අවසරය. Cove පළමු වරට එය ඉල්ලයි.
- ලිපින, කාලගුණය සහ අවට තැන් සෙවීමට ජාල සම්බන්ධතාවක්.

<a id="in-python"></a>

## Python ස්ක්‍රිප්ට් එක

`Scripts/weather.py` ලෙස සුරකින්න.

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

- `get_current` වෙතින් `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` ලැබෙයි. ඔබ ආසන්න ස්ථානය පමණක් ලබා දීමට අවසර දී ඇත්නම් `precise` අගය false වෙයි.
- `accuracy="hundredMeters"` පෙරනිමි `best` අගයට වඩා වේගවත් වන අතර කාලගුණ තොරතුරු සඳහා ප්‍රමාණවත්.
- උෂ්ණත්වය °C වලින් ද සුළඟේ වේගය km/h වලින් ද ලැබෙයි. වෙනත් ඒකක අවශ්‍ය නම් ඒවාට හරවන්න. පරිශීලකයා කැමති මිනුම් ක්‍රමය `cove.device.locale.get_all()["measurementSystem"]` වෙතින් දැනගත හැකියි.

<a id="in-node"></a>

## Node ස්ක්‍රිප්ට් එක

`Scripts/weather.mjs` ලෙස සුරකින්න.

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

## ධාවනය කරන්න

Run තට්ටු කරන්න හෝ ටර්මිනලයට පහත විධානය ඇතුළත් කරන්න.

```sh
python3 Scripts/weather.py
```

Cove විවෘතව තිබෙන විට ඔබේ ස්ථානය භාවිත කළ හැකිදැයි Cove අසයි. ටර්මිනලයෙන් `cove call` භාවිත කරන විට ටර්මිනල් වැඩසටහන්වලට ස්ථානය භාවිත කළ හැකිදැයි ද එක් වරක් අසයි.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## නිශ්චිත තැනක කාලගුණය

`latitude` සහ `longitude` දුන් විට කාලගුණ ඇමතුම්වලට උපාංගයේ ස්ථානය අවශ්‍ය නැහැ. ඒ නිසා විජට් යාවත්කාලීන ස්ක්‍රිප්ට් එකකට හෝ පසුබිමේ ධාවනය වන shortcut එකකට ඒවා භාවිත කළ හැකියි. ඛණ්ඩාංක දී නැත්නම් ඇමතුම් වත්මන් ස්ථානය භාවිත කරයි. ඒ සඳහා Cove තිරයේ තිබිය යුතුයි.

තැනක ඛණ්ඩාංක එක් වරක් `pim.location.geocode` හරහා සොයාගන්න.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## මූලාශ්‍රය පෙන්වන්න

කාලගුණ තොරතුරු ලැබෙන මූලාශ්‍රය යෙදුම්වල දැක්විය යුතු බව Apple නියම කරයි. විජට් එකක, දැනුම්දීමක හෝ පිටුවක කාලගුණ දත්ත පෙන්වන සෑම විටම `attribution.serviceName` පෙන්වා `attribution.legalPageURL` වෙත සබැඳියක් දෙන්න.

## මාර්ග උපදෙස්

`pim.map.getDirections` මාර්ගයක් ලබා දෙයි. එහි දුර මීටර්වලින් ද ගමන් කාලය තත්පරවලින් ද එක් එක් පියවර ද දැක්වෙයි.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` දී නැත්නම් මාර්ගය වත්මන් ස්ථානයෙන් ඇරඹෙයි. ඒ සඳහා Cove විවෘතව තිබිය යුතුයි. පොදු ප්‍රවාහන මාර්ගවල බොහෝ විට වේලාවන් ලැබුණත් පියවර ලැබෙන්නේ නැහැ.

## ඇති විය හැකි ගැටලු

- `needs-foreground` — Cove තිරයේ නැති විට වත්මන් ස්ථානය ඉල්ලා තිබේ (විජට් එකකින් හෝ පසුබිම් shortcut එකකින්). ඒ වෙනුවට `latitude` සහ `longitude` දෙන්න.
- `permission-denied` — ස්ථාන ප්‍රවේශය අක්‍රියයි. Settings › Apps › Cove › Location වෙතින් එය සක්‍රිය කරන්න.
- `capability-unavailable` — මේ යෙදුම් අනුවාදයෙන් හෝ උපාංගයෙන් කාලගුණ සේවාවට සම්බන්ධ විය නොහැකියි.
- `native-error` හෝ `timeout` — ජාල සම්බන්ධතාවක් නැහැ හෝ Apple සේවාව පිළිතුරු දුන්නේ නැහැ. පසුව නැවත උත්සාහ කරන්න.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## ඊළඟ පියවර

- Cove හි Examples යටතේ `cove-sdk` ෆෝල්ඩරයේ ධාවනයට සූදානම් `where_am_i.py` තිබේ. එය ස්ථානය, ලිපිනය, අවට තැන් සහ කාලගුණය සොයන අතර එක් එක් කොටස අසාර්ථක වුවහොත් එය හසුරුවයි.
- උෂ්ණත්වය විජට් එකකට එක් කරන්න. [බොත්තමක් සහිත වතුර විජට් එක](water-widget.md) මඟින් පිරිසැලසුම් සහ යාවත්කාලීන ස්ක්‍රිප්ට් ක්‍රියා කරන හැටි පෙන්වයි.
- [ඔබේ දවස එක උදෑසන දැනුම්දීමකින්](morning-agenda.md) වෙත කාලගුණය එක් කරන්න.
- ස්ථාන සහ සිතියම් මෙතඩ් සියල්ල සඳහා [pim යොමුව](../reference/pim.md#pim.location.getCurrent) බලන්න.

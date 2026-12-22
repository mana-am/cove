# አካባቢ፣ የአየር ሁኔታና በአቅራቢያ ያሉ ቦታዎች

`pim.location.getCurrent` መሣሪያው የት እንዳለ ይገልጻል። `pim.location.reverseGeocode` ያንን ወደ አድራሻ ይቀይራል። `pim.weather.getCurrent` እና `pim.weather.getDaily` ለዚያ ቦታ የApple Weather መረጃ ይሰጣሉ፣ `pim.map.search` ደግሞ በዙሪያው ያሉ ቦታዎችን ያገኛል።

## የሚሠሩት

«በሃንግዡ ዝናባማ፣ 12 °C» የሚል የአሁኑን ሁኔታ፣ የቀጣዮቹን ሦስት ቀናት ትንበያና በአቅራቢያ ያሉትን ሦስት ቡና ቤቶች የሚያትም ስክሪፕት ይጽፋሉ። ስክሪፕቱ የመጀመሪያውን ቡና ቤት በMaps ለመክፈትም ይጠይቃል።

## የሚያስፈልግዎት

- Cove በማያ ገጹ ላይ ክፍት መሆን አለበት። የአሁኑ አካባቢ የሚነበበው Cove ክፍት ሲሆን ብቻ ነው።
- የአካባቢ ፈቃድ። Cove ለመጀመሪያ ጊዜ ይጠይቃል።
- ለአድራሻዎች፣ ለአየር ሁኔታና ለቦታዎች የኔትወርክ ግንኙነት።

<a id="in-python"></a>

## ስክሪፕቱ በPython

ፋይሉን በ`Scripts/weather.py` ያስቀምጡ።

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

- `get_current` የሚመልሰው `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` ነው። ግምታዊ አካባቢ ብቻ ከፈቀዱ `precise` እሴቱ false ይሆናል።
- `accuracy="hundredMeters"` ከነባሪው `best` ይልቅ ፈጣን ነው፣ ለአየር ሁኔታ መረጃም በቂ ነው።
- የሙቀት መጠን በ°C፣ የነፋስ ፍጥነት በkm/h ይሰጣል። ሌላ መለኪያ ከፈለጉ በራስዎ ይቀይሩ። `cove.device.locale.get_all()["measurementSystem"]` ተጠቃሚው የሚመርጠውን የመለኪያ ስርዓት ይገልጻል።

<a id="in-node"></a>

## ስክሪፕቱ በNode

ፋይሉን በ`Scripts/weather.mjs` ያስቀምጡ።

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

## ስክሪፕቱን ያስኪዱ

Run ይንኩ ወይም በተርሚናሉ ይህን ያስኪዱ።

```sh
python3 Scripts/weather.py
```

Cove ክፍት ሳለ አካባቢዎን መጠቀም ይችል እንደሆነ ይጠይቃል። በተርሚናሉ `cove call` የተርሚናል ፕሮግራሞች አካባቢዎን መጠቀም ይችሉ እንደሆነም አንድ ጊዜ ይጠይቃል።

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## ለተወሰነ ቦታ የአየር ሁኔታ

`latitude` እና `longitude` ከሰጡ የአየር ሁኔታ ጥሪዎቹ የመሣሪያውን አካባቢ ማንበብ አያስፈልጋቸውም። ስለዚህ የዊጄት ማደሻ ስክሪፕት ወይም ከጀርባ የሚሠራ አቋራጭ ሊጠቀምባቸው ይችላል። መለኪያዎቹን ካልሰጡ ጥሪዎቹ የአሁኑን አካባቢ ስለሚጠቀሙ Cove በማያ ገጹ ላይ ክፍት መሆን አለበት።

የቦታውን መጋጠሚያዎች በ`pim.location.geocode` አንድ ጊዜ ያግኙ።

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## ምንጩን ያሳዩ

Apple መተግበሪያዎች የአየር ሁኔታ መረጃ ምንጩን እንዲገልጹ ይጠይቃል። የአየር ሁኔታን በዊጄት፣ በማሳወቂያ ወይም በገጽ ሲያሳዩ `attribution.serviceName`ን ያሳዩ፣ ወደ `attribution.legalPageURL` የሚወስድ አገናኝም ያክሉ።

## የመንገድ አቅጣጫዎች

`pim.map.getDirections` መስመሩን ከርቀቱ በሜትር፣ ከጉዞ ጊዜው በሰከንድና ከመንገድ ደረጃዎቹ ጋር ይመልሳል።

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` ካልሰጡ መስመሩ አሁን ካሉበት ቦታ ይነሳል። ስለዚህ Cove ክፍት መሆን አለበት። የሕዝብ መጓጓዣ መስመሮች ብዙ ጊዜ የጉዞ ሰዓታትን ብቻ ይመልሳሉ።

## ሊያጋጥሙ የሚችሉ ችግሮች

- `needs-foreground`። Cove በማያ ገጹ ላይ ሳይከፈት የአሁኑ አካባቢ ተጠይቋል (ለምሳሌ ከዊጄት ወይም ከጀርባ ከሚሠራ አቋራጭ)። `latitude` እና `longitude` ይስጡ።
- `permission-denied`። የአካባቢ ፈቃድ ጠፍቷል። በSettings › Apps › Cove › Location ያብሩት።
- `capability-unavailable`። ከዚህ ስሪት ወይም መሣሪያ የአየር ሁኔታ አገልግሎቱን ማግኘት አልተቻለም።
- `native-error` ወይም `timeout`። ኔትወርክ የለም ወይም የApple አገልግሎት መልስ አልሰጠም። ቆይተው እንደገና ይሞክሩ።

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## ቀጣይ እርምጃዎች

- ለማስኬድ ዝግጁ የሆነውን `where_am_i.py` ከCove Examples የ`cove-sdk` አቃፊ ያግኙ። አካባቢ፣ አድራሻ፣ በአቅራቢያ ያሉ ቦታዎችና የአየር ሁኔታ ያሳያል፣ እያንዳንዱ ጥሪ ሳይሳካ ሲቀርም ስህተቱን ያስተናግዳል።
- የሙቀት መጠኑን በዊጄት ለማሳየት [አዝራር ያለው የውሃ ዊጄት](water-widget.md) ላይ የአቀማመጥና የማደሻ ስክሪፕቶችን አሠራር ይመልከቱ።
- የአየር ሁኔታን ወደ [የቀን ዕቅድዎ በአንድ የጠዋት ማሳወቂያ](morning-agenda.md) ያክሉ።
- ለሁሉም የአካባቢና ካርታ ዘዴዎች [የpim ማጣቀሻ](../reference/pim.md#pim.location.getCurrent) ይመልከቱ።

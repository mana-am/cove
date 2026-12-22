# ଅବସ୍ଥାନ, ପାଣିପାଗ ଓ ନିକଟସ୍ଥ ସ୍ଥାନ

`pim.location.getCurrent` ଡିଭାଇସ୍ କେଉଁଠି ଅଛି ଜଣାଏ। `pim.location.reverseGeocode` ସେହି ଅବସ୍ଥାନରୁ ଠିକଣା ବାହାର କରେ। `pim.weather.getCurrent` ଓ `pim.weather.getDaily` ସେଠାର ପାଣିପାଗ Apple Weather ରୁ ଆଣନ୍ତି ଏବଂ `pim.map.search` ଆଖପାଖର ସ୍ଥାନ ଖୋଜେ।

## ଆପଣ କ’ଣ ତିଆରି କରିବେ

ସ୍କ୍ରିପ୍ଟଟି “ହାଙ୍ଗଝୋଉରେ ବର୍ଷା, 12 °C”, ପରବର୍ତ୍ତୀ ତିନି ଦିନର ପୂର୍ବାନୁମାନ ଓ ସବୁଠୁ ନିକଟରେ ଥିବା ତିନୋଟି କଫି ଦୋକାନ ଦେଖାଇବ। ତା’ପରେ ପ୍ରଥମ ଦୋକାନଟି Maps ରେ ଖୋଲିବେ କି ନାହିଁ ପଚାରିବ।

## ଯାହା ଦରକାର

- Cove ସ୍କ୍ରିନ୍‌ରେ ଖୋଲା ଥିବା ଦରକାର। Cove ଖୋଲା ଥିଲେ ହିଁ ବର୍ତ୍ତମାନ ଅବସ୍ଥାନ ପଢ଼ିହେବ।
- ଅବସ୍ଥାନ ଦେଖିବାର ଅନୁମତି। Cove ପ୍ରଥମ ଥର ତାହା ମାଗେ।
- ଠିକଣା, ପାଣିପାଗ ଓ ସ୍ଥାନ ପାଇଁ ନେଟୱର୍କ ସଂଯୋଗ।

<a id="in-python"></a>

## Python ସ୍କ୍ରିପ୍ଟ

`Scripts/weather.py` ନାମରେ ସେଭ୍ କରନ୍ତୁ।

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

- `get_current` ରୁ `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` ଫେରେ। କେବଳ ଆନୁମାନିକ ଅବସ୍ଥାନ ପାଇଁ ଅନୁମତି ଦେଇଥିଲେ `precise` ର ମୂଲ୍ୟ false।
- `accuracy="hundredMeters"` ଡିଫଲ୍ଟ୍ `best` ଠାରୁ ଶୀଘ୍ର ଫଳ ଦିଏ ଏବଂ ପାଣିପାଗ ପାଇଁ ଯଥେଷ୍ଟ।
- ତାପମାତ୍ରା °C ରେ ଓ ପବନର ବେଗ km/h ରେ ମିଳେ। ଅନ୍ୟ ଏକକ ଦରକାର ହେଲେ ନିଜେ ବଦଳାନ୍ତୁ। ବ୍ୟବହାରକାରୀ କେଉଁ ମାପ ପଦ୍ଧତି ପସନ୍ଦ କରନ୍ତି, `cove.device.locale.get_all()["measurementSystem"]` ଜଣାଏ।

<a id="in-node"></a>

## Node ସ୍କ୍ରିପ୍ଟ

`Scripts/weather.mjs` ନାମରେ ସେଭ୍ କରନ୍ତୁ।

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

## ସ୍କ୍ରିପ୍ଟ ଚଲାନ୍ତୁ

Run ଟ୍ୟାପ୍ କରନ୍ତୁ ବା ଟର୍ମିନାଲ୍‌ରେ ଏହି କମାଣ୍ଡ୍ ଚଲାନ୍ତୁ।

```sh
python3 Scripts/weather.py
```

Cove ଖୋଲା ଥିବା ବେଳେ ଅବସ୍ଥାନ ବ୍ୟବହାର କରିପାରିବ କି ନାହିଁ ପଚାରେ। ଟର୍ମିନାଲ୍‌ରୁ `cove call` ଚଲାଇଲେ ଟର୍ମିନାଲ୍ ପ୍ରୋଗ୍ରାମ୍‌ଗୁଡ଼ିକ ଅବସ୍ଥାନ ବ୍ୟବହାର କରିପାରିବେ କି ନାହିଁ ମଧ୍ୟ ଥରେ ପଚାରେ।

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## ଏକ ନିର୍ଦ୍ଦିଷ୍ଟ ସ୍ଥାନର ପାଣିପାଗ

`latitude` ଓ `longitude` ଦେଲେ ପାଣିପାଗ କଲ୍ ଡିଭାଇସ୍‌ର ଅବସ୍ଥାନ ପଢ଼େନି। ତେଣୁ ୱିଜେଟ୍ ରିଫ୍ରେଶ୍ ସ୍କ୍ରିପ୍ଟ ବା ବ୍ୟାକଗ୍ରାଉଣ୍ଡ ସର୍ଟକଟ୍ ଏହା ବ୍ୟବହାର କରିପାରେ। ସେଗୁଡ଼ିକ ନ ଦେଲେ କଲ୍ ବର୍ତ୍ତମାନ ଅବସ୍ଥାନ ବ୍ୟବହାର କରେ, ଯାହା ପାଇଁ Cove ସ୍କ୍ରିନ୍‌ରେ ଖୋଲା ଥିବା ଦରକାର।

`pim.location.geocode` ଦେଇ ସ୍ଥାନଟିର ଅକ୍ଷାଂଶ ଓ ଦ୍ରାଘିମା ଥରେ ବାହାର କରନ୍ତୁ।

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## ପାଣିପାଗ ତଥ୍ୟର ଉତ୍ସ ଦେଖାନ୍ତୁ

ପାଣିପାଗ ତଥ୍ୟ କେଉଁଠୁ ଆସିଛି ଦେଖାଇବାକୁ Apple ଆପ୍‌ଗୁଡ଼ିକୁ କହେ। ୱିଜେଟ୍, ନୋଟିଫିକେସନ୍ ବା ପୃଷ୍ଠାରେ ପାଣିପାଗ ଦେଖାଇବା ବେଳେ `attribution.serviceName` ଦେଖାନ୍ତୁ ଓ `attribution.legalPageURL` ର ଲିଙ୍କ୍ ଦିଅନ୍ତୁ।

## ଯିବା ରାସ୍ତା

`pim.map.getDirections` ଏକ ରାସ୍ତା ଫେରାଏ। ସେଥିରେ ମିଟର୍‌ରେ ଦୂରତା, ସେକେଣ୍ଡ୍‌ରେ ଯାତ୍ରା ସମୟ ଓ ପର୍ଯ୍ୟାୟକ୍ରମେ ନିର୍ଦ୍ଦେଶ ଥାଏ।

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` ନ ଦେଲେ ରାସ୍ତା ବର୍ତ୍ତମାନ ଅବସ୍ଥାନରୁ ଆରମ୍ଭ ହୁଏ। ସେଥିପାଇଁ Cove ଖୋଲା ରଖନ୍ତୁ। ସାଧାରଣ ପରିବହନ ରାସ୍ତାରେ ପ୍ରାୟତଃ ସମୟ ମିଳେ, ପଦକ୍ରମ ମିଳେନି।

## କ’ଣ ଭୁଲ ହୋଇପାରେ

- `needs-foreground` ଆସିଲେ Cove ସ୍କ୍ରିନ୍‌ରେ ନଥିବା ବେଳେ (ୱିଜେଟ୍ ବା ବ୍ୟାକଗ୍ରାଉଣ୍ଡ ସର୍ଟକଟ୍‌ରୁ) ବର୍ତ୍ତମାନ ଅବସ୍ଥାନ ମଗାଯାଇଛି। `latitude` ଓ `longitude` ଦିଅନ୍ତୁ।
- `permission-denied` ଆସିଲେ ଅବସ୍ଥାନ ଅନୁମତି ବନ୍ଦ ଅଛି। Settings › Apps › Cove › Location ରେ ଏହା ଚାଲୁ କରନ୍ତୁ।
- `capability-unavailable` ଆସିଲେ ଏହି ବିଲ୍ଡ୍ ବା ଡିଭାଇସ୍‌ରୁ ପାଣିପାଗ ସେବା ମିଳୁନି।
- `native-error` ବା `timeout` ଆସିଲେ ନେଟୱର୍କ ନଥାଇପାରେ ବା Apple ସେବା ଉତ୍ତର ଦେଇ ନଥାଇପାରେ। ପରେ ପୁଣି ଚେଷ୍ଟା କରନ୍ତୁ।

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## ଏହା ପରେ

- ସିଧା ଚଲାଇ ଦେଖିବାକୁ Cove ର Examples ଭିତରେ ଥିବା `cove-sdk` ଫୋଲ୍ଡର୍‌ରୁ `where_am_i.py` ଖୋଲନ୍ତୁ। ଅବସ୍ଥାନ, ଠିକଣା, ନିକଟସ୍ଥ ସ୍ଥାନ ବା ପାଣିପାଗ ମିଳି ନ ପାରିଲେ ଏହା ଉପଯୁକ୍ତ ବାର୍ତ୍ତା ଦେଖାଏ।
- ତାପମାତ୍ରାକୁ ୱିଜେଟ୍‌ରେ ଦେଖାନ୍ତୁ। ଲେଆଉଟ୍ ଓ ରିଫ୍ରେଶ୍ ସ୍କ୍ରିପ୍ଟ କିପରି ଚାଲେ ଦେଖନ୍ତୁ। [ବଟନ୍ ଥିବା ପାଣି ୱିଜେଟ୍](water-widget.md)
- ସକାଳର ନୋଟିଫିକେସନ୍‌ରେ ପାଣିପାଗ ଯୋଡ଼ନ୍ତୁ। [ଗୋଟିଏ ସକାଳ ନୋଟିଫିକେସନ୍‌ରେ ଆଜିର କାର୍ଯ୍ୟସୂଚୀ](morning-agenda.md)
- ଅବସ୍ଥାନ ଓ ମାନଚିତ୍ରର ସବୁ ମେଥଡ୍ ଦେଖନ୍ତୁ। [pim ରେଫରେନ୍ସ](../reference/pim.md#pim.location.getCurrent)

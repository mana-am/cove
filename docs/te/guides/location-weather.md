# లొకేషన్, వాతావరణం, దగ్గర్లోని ప్రదేశాలు

`pim.location.getCurrent` పరికరం ఎక్కడుందో చెబుతుంది. `pim.location.reverseGeocode` ఆ లొకేషన్‌ను చిరునామాగా మారుస్తుంది. `pim.weather.getCurrent`, `pim.weather.getDaily` అక్కడి Apple Weather సమాచారాన్ని అందిస్తాయి. `pim.map.search` దగ్గర్లోని ప్రదేశాలను వెతుకుతుంది.

## మీరు తయారు చేసేది

“హాంగ్‌జౌలో వర్షం, 12 °C” వంటి ప్రస్తుత వాతావరణం, తర్వాతి మూడు రోజుల సూచన, అతి దగ్గర్లోని మూడు కాఫీ షాప్‌లను ముద్రించే స్క్రిప్ట్. ఆ తర్వాత మొదటి షాప్‌ను Mapsలో తెరవాలా అని అడుగుతుంది.

## మీకు కావాల్సినవి

- Cove తెరపై తెరిచి ఉండాలి. అప్పుడే ప్రస్తుత లొకేషన్ చదవగలదు.
- లొకేషన్ అనుమతి. Cove మొదటిసారి అడుగుతుంది.
- చిరునామాలు, వాతావరణం, ప్రదేశాల కోసం నెట్‌వర్క్.

<a id="in-python"></a>

## Pythonలో స్క్రిప్ట్

దీన్ని `Scripts/weather.py`గా సేవ్ చేయండి.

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

- `get_current` నుంచి `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` వస్తుంది. మీరు సుమారు లొకేషన్‌కు మాత్రమే అనుమతి ఇస్తే `precise` విలువ false అవుతుంది.
- `accuracy="hundredMeters"` డిఫాల్ట్ `best` కంటే వేగంగా పనిచేస్తుంది. వాతావరణానికి ఆ ఖచ్చితత్వం సరిపోతుంది.
- ఉష్ణోగ్రత °Cలో, గాలి వేగం km/hలో ఉంటాయి. ఇతర యూనిట్‌లు కావాలంటే మీరే మార్చుకోండి. యూజర్ ఏ కొలతల పద్ధతిని ఇష్టపడుతున్నారో `cove.device.locale.get_all()["measurementSystem"]` చెబుతుంది.

<a id="in-node"></a>

## Nodeలో స్క్రిప్ట్

దీన్ని `Scripts/weather.mjs`గా సేవ్ చేయండి.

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

## నడపండి

Run నొక్కండి లేదా టెర్మినల్‌లో ఇలా టైప్ చేయండి.

```sh
python3 Scripts/weather.py
```

Cove తెరిచి ఉన్నప్పుడు మీ లొకేషన్‌ను వాడవచ్చా అని అడుగుతుంది. టెర్మినల్ నుంచి `cove call` వాడితే టెర్మినల్ ప్రోగ్రామ్‌లకు మీ లొకేషన్ ఇవ్వవచ్చా అని కూడా ఒకసారి అడుగుతుంది.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## ఒక నిర్దిష్ట ప్రదేశానికి వాతావరణం

`latitude`, `longitude` ఇస్తే వాతావరణ కాల్‌లకు పరికరం లొకేషన్ అవసరం ఉండదు. కాబట్టి విడ్జెట్ రిఫ్రెష్ స్క్రిప్ట్ లేదా బ్యాక్‌గ్రౌండ్ షార్ట్‌కట్ నుంచి వాటిని వాడవచ్చు. ఆ విలువలు ఇవ్వకపోతే కాల్‌లు ప్రస్తుత లొకేషన్‌ను వాడతాయి. దానికి Cove తెరపై ఉండాలి.

ఒక ప్రదేశం కోఆర్డినేట్‌లను `pim.location.geocode`తో ఒకసారి కనుగొనండి.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## వాతావరణ సమాచారం ఎక్కడి నుంచి వచ్చిందో చూపించండి

వాతావరణ సమాచారం ఏ మూలం నుంచి వచ్చిందో యాప్‌లు చూపించాలని Apple కోరుతుంది. విడ్జెట్, నోటిఫికేషన్, పేజీ ఇలా వాతావరణ సమాచారం ఎక్కడ చూపించినా `attribution.serviceName` చూపించి, `attribution.legalPageURL`కి లింక్ ఇవ్వండి.

## దిశలు

`pim.map.getDirections` మార్గాన్ని ఇస్తుంది. అందులో దూరం మీటర్లలో, ప్రయాణ సమయం సెకన్లలో, దశలవారీ దిశలు ఉంటాయి.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` ఇవ్వకపోతే మార్గం ప్రస్తుత లొకేషన్ నుంచి మొదలవుతుంది. అందుకు Cove తెరిచి ఉండాలి. ప్రజా రవాణా మార్గాల్లో తరచూ సమయాలు మాత్రమే ఉంటాయి.

## ఏ సమస్యలు రావచ్చు?

- `needs-foreground`: విడ్జెట్‌లో లేదా బ్యాక్‌గ్రౌండ్ షార్ట్‌కట్‌లో Cove తెరపై లేనప్పుడు ప్రస్తుత లొకేషన్ అడిగారు. దాని స్థానంలో `latitude`, `longitude` ఇవ్వండి.
- `permission-denied`: లొకేషన్ అనుమతి ఆఫ్‌లో ఉంది. Settings › Apps › Cove › Locationలో ఆన్ చేయండి.
- `capability-unavailable`: ఈ బిల్డ్ లేదా పరికరం నుంచి వాతావరణ సేవను చేరుకోలేకపోయింది.
- `native-error` లేదా `timeout`: నెట్‌వర్క్ లేదు లేదా Apple సేవ స్పందించలేదు. కొద్దిసేపటి తర్వాత మళ్లీ ప్రయత్నించండి.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## తర్వాతి దశలు

- వెంటనే నడపగల స్క్రిప్ట్ Cove Examplesలోని `cove-sdk` ఫోల్డర్‌లో `where_am_i.py` పేరుతో ఉంది. లొకేషన్, చిరునామా, దగ్గర్లోని ప్రదేశాలు, వాతావరణం చూపిస్తుంది. ఒక్కో పని విఫలమైనా దాన్ని సవ్యంగా నిర్వహిస్తుంది.
- విడ్జెట్‌లో ఉష్ణోగ్రత చూపించండి. లేఅవుట్‌లు, రిఫ్రెష్ స్క్రిప్ట్‌లు ఎలా పనిచేస్తాయో [బటన్‌తో నీళ్ల విడ్జెట్](water-widget.md)లో చూడండి.
- [ఒకే ఉదయం నోటిఫికేషన్‌లో మీ రోజు](morning-agenda.md)కు వాతావరణం జోడించండి.
- అన్ని లొకేషన్, మ్యాప్ మెథడ్‌లను [pim రిఫరెన్స్](../reference/pim.md#pim.location.getCurrent)లో చూడండి.

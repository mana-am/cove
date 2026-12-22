# स्थान, हवामान आणि जवळपासची ठिकाणे

`pim.location.getCurrent` डिव्हाइस कुठे आहे ते सांगते. `pim.location.reverseGeocode` त्या स्थानाचा पत्ता शोधते. `pim.weather.getCurrent` आणि `pim.weather.getDaily` त्या ठिकाणचे Apple Weather मधले हवामान देतात. `pim.map.search` जवळपासची ठिकाणे शोधते.

## तुम्ही काय बनवाल

“हांगझोऊमध्ये पाऊस, 12 °C” अशी सध्याची स्थिती, पुढच्या तीन दिवसांचा अंदाज आणि सर्वात जवळची तीन कॉफी शॉप्स छापणारी स्क्रिप्ट. ती यादीतले पहिले कॉफी शॉप Maps मध्ये उघडण्याचा पर्यायही देईल.

## काय लागेल

- Cove स्क्रीनवर उघडे ठेवा. सध्याचे स्थान Cove उघडे असतानाच वाचता येते.
- स्थान वापरण्याची परवानगी द्या. Cove पहिल्या वापराच्या वेळी ती विचारेल.
- पत्ते, हवामान आणि ठिकाणे मिळवण्यासाठी नेटवर्क कनेक्शन लागेल.

<a id="in-python"></a>

## Python मधली स्क्रिप्ट

ती `Scripts/weather.py` म्हणून सेव्ह करा.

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

- `get_current` मधून `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` मिळते. तुम्ही फक्त अंदाजे स्थान वापरू दिले असेल तर `precise` चे मूल्य false असते.
- `accuracy="hundredMeters"` हा पर्याय डीफॉल्ट `best` पेक्षा जलद आहे आणि हवामानासाठी पुरेसा आहे.
- तापमान °C मध्ये आणि वाऱ्याचा वेग km/h मध्ये मिळतो. इतर एकके हवी असल्यास स्वतः रूपांतर करा. वापरकर्त्याला कोणती मापन पद्धत हवी आहे ते `cove.device.locale.get_all()["measurementSystem"]` सांगते.

<a id="in-node"></a>

## Node मधली स्क्रिप्ट

ती `Scripts/weather.mjs` म्हणून सेव्ह करा.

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

## स्क्रिप्ट चालवा

Run वर टॅप करा किंवा टर्मिनलमध्ये ही कमांड चालवा.

```sh
python3 Scripts/weather.py
```

Cove उघडे असताना तुमचे स्थान वापरू द्यायचे का ते अ‍ॅप विचारेल. टर्मिनलमध्ये `cove call` वापरल्यास टर्मिनल प्रोग्रामना तुमचे स्थान वापरू द्यायचे का हेही एकदा विचारले जाते.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## ठरावीक ठिकाणचे हवामान

`latitude` आणि `longitude` दिल्यास हवामानाच्या कॉलना डिव्हाइसचे स्थान लागत नाही. त्यामुळे ते विजेटच्या रिफ्रेश स्क्रिप्टमधून किंवा बॅकग्राउंडमध्ये चालणाऱ्या शॉर्टकटमधून वापरता येतात. ही मूल्ये दिली नाहीत तर कॉल सध्याचे स्थान वापरतात, ज्यासाठी Cove स्क्रीनवर उघडे हवे.

`pim.location.geocode` वापरून त्या ठिकाणचे अक्षांश आणि रेखांश एकदा शोधा.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## हवामानाचा स्रोत दाखवा

Apple च्या नियमानुसार अ‍ॅप्सनी हवामानाची माहिती कुठून आली ते दाखवणे आवश्यक आहे. विजेट, सूचना किंवा पानावर हवामान दाखवताना `attribution.serviceName` दाखवा आणि `attribution.legalPageURL` ची लिंक द्या.

## दिशानिर्देश

`pim.map.getDirections` मार्ग देते. त्यात मीटरमधले अंतर, सेकंदांमधला प्रवासाचा वेळ आणि टप्पे असतात.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` दिले नसेल तर मार्ग सध्याच्या स्थानापासून सुरू होतो, त्यामुळे Cove उघडे हवे. सार्वजनिक वाहतुकीच्या मार्गांसाठी अनेकदा वेळा मिळतात, पण टप्पे मिळत नाहीत.

## कोणत्या अडचणी येऊ शकतात

- `needs-foreground`: विजेट किंवा बॅकग्राउंड शॉर्टकटमधून Cove स्क्रीनवर नसताना सध्याचे स्थान मागितले गेले. त्याऐवजी `latitude` आणि `longitude` द्या.
- `permission-denied`: स्थान वापरण्याची परवानगी बंद आहे. Settings › Apps › Cove › Location मध्ये ती चालू करा.
- `capability-unavailable`: या बिल्ड किंवा डिव्हाइसवरून हवामान सेवेशी संपर्क साधता येत नाही.
- `native-error` किंवा `timeout`: नेटवर्क उपलब्ध नाही किंवा Apple च्या सेवेकडून उत्तर मिळाले नाही. थोड्या वेळाने पुन्हा प्रयत्न करा.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## पुढची पावले

- Cove च्या Examples मधल्या `cove-sdk` फोल्डरमध्ये `where_am_i.py` हे चालवण्यासाठी तयार उदाहरण आहे. ते स्थान, पत्ता, जवळपासची ठिकाणे आणि हवामान दाखवते. एखादी माहिती मिळाली नाही तरी बाकीची दाखवते.
- विजेटमध्ये तापमान दाखवा. [पाण्याची नोंद ठेवणारे बटणासह विजेट](water-widget.md) या मार्गदर्शकात मांडणी आणि रिफ्रेश स्क्रिप्ट कशा चालतात ते दिले आहे.
- [तुमचा दिवस एका सकाळच्या सूचनेत](morning-agenda.md) या उदाहरणात हवामान जोडा.
- स्थान आणि नकाशांच्या सर्व मेथड [pim संदर्भात](../reference/pim.md#pim.location.getCurrent) पाहा.

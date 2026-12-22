# लोकेशन, मौसम और आस-पास की जगहें

`pim.location.getCurrent` डिवाइस की लोकेशन बताता है और `pim.location.reverseGeocode` उससे पता निकालता है। `pim.weather.getCurrent` और `pim.weather.getDaily` उस जगह का मौसम Apple से लेते हैं। `pim.map.search` आस-पास की जगहें खोजता है।

## आप क्या बनाएँगे

एक स्क्रिप्ट जो “हांगझोउ में बारिश, 12 °C”, अगले तीन दिनों का मौसम और तीन सबसे नज़दीकी कॉफ़ी दुकानें प्रिंट करती है। फिर यह पहली दुकान को नक़्शा ऐप में खोलने का विकल्प देती है।

## क्या चाहिए

- Cove स्क्रीन पर खुला होना चाहिए। मौजूदा लोकेशन तभी पढ़ी जाती है।
- लोकेशन की अनुमति। Cove पहली बार पूछता है।
- पते, मौसम और जगहों के लिए नेटवर्क कनेक्शन।

<a id="in-python"></a>

## Python में स्क्रिप्ट

इसे `Scripts/weather.py` के नाम से सेव करें।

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

- `get_current` से `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` मिलता है। अगर आपने सिर्फ़ अनुमानित लोकेशन की अनुमति दी है, तो `precise` की वैल्यू false होती है।
- `accuracy="hundredMeters"` डिफ़ॉल्ट `best` से तेज़ है और मौसम के लिए काफ़ी है।
- तापमान °C में और हवा की रफ़्तार किमी/घंटा में मिलती है। दूसरी इकाइयाँ चाहिए तो उन्हें ख़ुद बदलें। `cove.device.locale.get_all()["measurementSystem"]` उपयोगकर्ता की पसंद बताता है।

<a id="in-node"></a>

## Node में स्क्रिप्ट

इसे `Scripts/weather.mjs` के नाम से सेव करें।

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

## स्क्रिप्ट चलाएँ

Run पर टैप करें या टर्मिनल में यह कमांड चलाएँ।

```sh
python3 Scripts/weather.py
```

Cove पूछता है कि क्या ऐप खुले रहने के दौरान आपकी लोकेशन इस्तेमाल कर सकता है। टर्मिनल से `cove call` भी एक बार पूछता है कि क्या टर्मिनल प्रोग्राम आपकी लोकेशन इस्तेमाल कर सकते हैं।

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## किसी तय जगह का मौसम

`latitude` और `longitude` देने पर मौसम की कॉल को डिवाइस की लोकेशन की ज़रूरत नहीं पड़ती। इसलिए उन्हें विजेट की रीफ़्रेश स्क्रिप्ट या बैकग्राउंड शॉर्टकट से भी चला सकते हैं। ये पैरामीटर न देने पर कॉल मौजूदा लोकेशन इस्तेमाल करती हैं, जिसके लिए Cove को स्क्रीन पर खुला रखना पड़ता है।

किसी जगह के निर्देशांक एक बार `pim.location.geocode` से निकाल लें।

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## मौसम की जानकारी का स्रोत दिखाएँ

Apple के मुताबिक ऐप को मौसम की जानकारी का स्रोत दिखाना ज़रूरी है। जहाँ भी मौसम दिखाएँ, जैसे विजेट, सूचना या पेज पर, वहाँ `attribution.serviceName` दिखाएँ और `attribution.legalPageURL` का लिंक दें।

## रास्ता पाएँ

`pim.map.getDirections` रास्ते की दूरी मीटर में, यात्रा का समय सेकंड में और रास्ते के निर्देश लौटाता है।

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` न देने पर रास्ता मौजूदा लोकेशन से शुरू होता है, इसलिए Cove खुला होना चाहिए। सार्वजनिक परिवहन के रास्तों में अक्सर समय मिलता है और अलग-अलग चरणों के निर्देश उपलब्ध नहीं होते।

## कोई दिक्कत आए तो

- `needs-foreground` तब आता है जब Cove स्क्रीन पर खुले बिना मौजूदा लोकेशन माँगी गई हो, जैसे विजेट या बैकग्राउंड शॉर्टकट से। ऐसे में `latitude` और `longitude` दें।
- `permission-denied` का मतलब है कि लोकेशन की अनुमति बंद है। इसे सेटिंग्ज़ › ऐप्स › Cove › लोकेशन में चालू करें।
- `capability-unavailable` का मतलब है कि इस बिल्ड या डिवाइस से मौसम सेवा तक नहीं पहुँचा जा सकता।
- `native-error` या `timeout` का मतलब है कि नेटवर्क नहीं है या Apple की सेवा ने जवाब नहीं दिया। थोड़ी देर बाद फिर कोशिश करें।

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## आगे क्या करें

- Cove के उदाहरणों के `cove-sdk` फ़ोल्डर में `where_am_i.py` चलाने के लिए तैयार है। यह लोकेशन, पता, आस-पास की जगहें और मौसम दिखाती है और हर हिस्से में आने वाली दिक्कत सँभालती है।
- विजेट में तापमान दिखाएँ। [बटन वाला पानी का विजेट](water-widget.md) बताता है कि लेआउट और रीफ़्रेश स्क्रिप्ट कैसे काम करती हैं।
- [सुबह की एक सूचना में आज का कार्यक्रम](morning-agenda.md) में मौसम जोड़ें।
- लोकेशन और नक़्शे के सभी मेथड [pim संदर्भ](../reference/pim.md#pim.location.getCurrent) में देखें।

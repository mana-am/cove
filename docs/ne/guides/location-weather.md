# स्थान, मौसम र नजिकका ठाउँ

`pim.location.getCurrent` ले डिभाइसको स्थान दिन्छ र `pim.location.reverseGeocode` ले त्यसको ठेगाना निकाल्छ। `pim.weather.getCurrent` र `pim.weather.getDaily` ले त्यस स्थानको Apple Weather डेटा दिन्छन्। `pim.map.search` ले वरपरका ठाउँ खोज्छ।

## के बनाउने

«हाङ्झाउमा वर्षा, १२ °C», आगामी तीन दिनको मौसम र सबैभन्दा नजिकका तीन कफी पसल छाप्ने स्क्रिप्ट। यसले सूचीको पहिलो पसल Maps मा खोल्ने विकल्प पनि दिन्छ।

## के चाहिन्छ

- स्क्रिनमा Cove खुला हुनुपर्छ। हालको स्थान पढ्न एप खुला चाहिन्छ।
- स्थानको अनुमति। Cove ले पहिलोपटक सोध्छ।
- ठेगाना, मौसम र ठाउँ खोज्न नेटवर्क।

<a id="in-python"></a>

## Python को स्क्रिप्ट

`Scripts/weather.py` नाममा सेभ गर्नुहोस्।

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

- `get_current` ले `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` फर्काउँछ। अनुमानित स्थानको मात्र अनुमति दिनुभएको छ भने `precise` को मान false हुन्छ।
- `accuracy="hundredMeters"` पूर्वनिर्धारित `best` भन्दा छिटो छ र मौसमका लागि पर्याप्त हुन्छ।
- तापक्रम °C मा र हावाको गति km/h मा आउँछ। अर्को एकाइ चाहिए आफैँ रूपान्तरण गर्नुहोस्। प्रयोगकर्ताले रुचाएको मापन प्रणाली `cove.device.locale.get_all()["measurementSystem"]` बाट थाहा हुन्छ।

<a id="in-node"></a>

## Node को स्क्रिप्ट

`Scripts/weather.mjs` नाममा सेभ गर्नुहोस्।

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

## स्क्रिप्ट चलाउनुहोस्

Run ट्याप गर्नुहोस् वा टर्मिनलमा तलको कमान्ड चलाउनुहोस्।

```sh
python3 Scripts/weather.py
```

Cove ले एप खुला हुँदा तपाईंको स्थान प्रयोग गर्न दिने कि भनेर सोध्छ। टर्मिनलबाट `cove call` चलाउँदा पनि टर्मिनल प्रोग्रामलाई स्थान प्रयोग गर्न दिने कि भनेर एकपटक सोधिन्छ।

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## निश्चित ठाउँको मौसम

`latitude` र `longitude` दिए मौसमका कललाई डिभाइसको स्थान चाहिँदैन। त्यसैले विजेट रिफ्रेस गर्ने स्क्रिप्ट वा पृष्ठभूमिमा चल्ने सर्टकटले पनि ती कल गर्न सक्छन्। यी मान नदिए कलले हालको स्थान प्रयोग गर्छ, जसका लागि Cove स्क्रिनमा खुला हुनुपर्छ।

कुनै ठाउँको अक्षांश र देशान्तर `pim.location.geocode` बाट एकपटक निकाल्नुहोस्।

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## स्रोत देखाउनुहोस्

Apple ले एपहरूमा मौसमको स्रोत देखाउनुपर्ने नियम राखेको छ। मौसम डेटा देखाउने हरेक विजेट, सूचना वा पेजमा `attribution.serviceName` देखाउनुहोस् र `attribution.legalPageURL` को लिङ्क राख्नुहोस्।

## बाटो

`pim.map.getDirections` ले बाटोको विवरण फर्काउँछ। यसमा मिटरमा दूरी, सेकेन्डमा यात्रा समय र बाटोका निर्देशन हुन्छन्।

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` नदिँदा बाटो हालको स्थानबाट सुरु हुन्छ, त्यसैले Cove खुला हुनुपर्छ। सार्वजनिक यातायातका बाटामा प्रायः समय आउँछ, तर हरेक चरणको निर्देशन नआउन सक्छ।

## समस्या पर्दा

- `needs-foreground` तब आउँछ जब Cove स्क्रिनमा नहुँदा, जस्तै विजेट वा पृष्ठभूमिको सर्टकटबाट, हालको स्थान मागिन्छ। त्यसको सट्टा `latitude` र `longitude` दिनुहोस्।
- `permission-denied` आए स्थानको पहुँच बन्द छ। Settings › Apps › Cove › Location मा खोल्नुहोस्।
- `capability-unavailable` आए यो बिल्ड वा डिभाइसबाट मौसम सेवामा पुग्न सकिएन।
- `native-error` वा `timeout` आए नेटवर्क छैन वा Apple को सेवाले जवाफ दिएन। पछि फेरि प्रयास गर्नुहोस्।

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## अब के गर्ने

- सिधै चलाउन मिल्ने `where_am_i.py` Cove को Examples भित्र `cove-sdk` फोल्डरमा छ। यसले स्थान, ठेगाना, नजिकका ठाउँ र मौसम देखाउँछ र कुनै काम असफल भए त्यसलाई सम्हाल्छ।
- विजेटमा तापक्रम राख्न [बटन भएको पानीको विजेट](water-widget.md) मा लेआउट र रिफ्रेस स्क्रिप्ट हेर्नुहोस्।
- [एकै बिहानको सूचनामा आजको तालिका](morning-agenda.md) मा मौसम थप्नुहोस्।
- स्थान र नक्साका सबै मेथड [pim सन्दर्भ](../reference/pim.md#pim.location.getCurrent) मा हेर्नुहोस्।

# સ્થાન, હવામાન અને નજીકનાં સ્થળો

`pim.location.getCurrent` ઉપકરણનું સ્થાન આપે છે, `pim.location.reverseGeocode` તે સ્થાનનું સરનામું આપે છે, `pim.weather.getCurrent` અને `pim.weather.getDaily` ત્યાંનું હવામાન Apple Weatherમાંથી મેળવે છે અને `pim.map.search` આસપાસનાં સ્થળો શોધે છે.

## તમે શું બનાવશો

એક સ્ક્રિપ્ટ જે “હાંગઝોઉમાં વરસાદ, 12 °C”, આવતા ત્રણ દિવસની આગાહી અને ત્રણ સૌથી નજીકની કૉફી શૉપ બતાવે છે. પછી તે પહેલી શૉપને Mapsમાં ખોલવાનો વિકલ્પ આપે છે.

## શું જોઈએ

- Cove સ્ક્રીન પર ખુલ્લી હોવી જોઈએ. હાલનું સ્થાન ત્યારે જ મેળવી શકાય છે.
- સ્થાનનો ઍક્સેસ. Cove પહેલી વાર પરવાનગી માગે છે.
- સરનામાં, હવામાન અને સ્થળો માટે ઇન્ટરનેટ કનેક્શન.

<a id="in-python"></a>

## Pythonમાં સ્ક્રિપ્ટ

તેને `Scripts/weather.py` તરીકે સાચવો.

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

- `get_current` માંથી `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` મળે છે. તમે માત્ર અંદાજિત સ્થાનની પરવાનગી આપી હોય તો `precise`નું મૂલ્ય false હોય છે.
- `accuracy="hundredMeters"` ડિફૉલ્ટ `best` કરતાં ઝડપી છે અને હવામાન માટે પૂરતી ચોકસાઈ આપે છે.
- તાપમાન °Cમાં અને પવનની ઝડપ કિમી/કલાકમાં મળે છે. બીજા એકમોની જરૂર હોય તો જાતે રૂપાંતર કરો. વપરાશકર્તા કઈ માપપદ્ધતિ પસંદ કરે છે તે `cove.device.locale.get_all()["measurementSystem"]` જણાવે છે.

<a id="in-node"></a>

## Nodeમાં સ્ક્રિપ્ટ

તેને `Scripts/weather.mjs` તરીકે સાચવો.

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

## સ્ક્રિપ્ટ ચલાવો

Run પર ટૅપ કરો અથવા ટર્મિનલમાં ચલાવો.

```sh
python3 Scripts/weather.py
```

Cove ખુલ્લી હોય ત્યારે તે તમારા સ્થાનનો ઉપયોગ કરી શકે કે કેમ તે પૂછે છે. ટર્મિનલમાં `cove call` પણ એક વાર પૂછે છે કે ટર્મિનલ પ્રોગ્રામ તમારા સ્થાનનો ઉપયોગ કરી શકે કે કેમ.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## કોઈ ચોક્કસ સ્થળનું હવામાન

`latitude` અને `longitude` આપો તો હવામાન મેળવવા ઉપકરણના સ્થાનની જરૂર પડતી નથી. તેથી વિજેટની રિફ્રેશ સ્ક્રિપ્ટ કે બૅકગ્રાઉન્ડમાં ચાલતો શૉર્ટકટ પણ હવામાન મેળવી શકે છે. આ મૂલ્યો આપ્યા વિના હાલનું સ્થાન વપરાય છે અને એ માટે Cove સ્ક્રીન પર ખુલ્લી હોવી જોઈએ.

`pim.location.geocode` વડે સ્થળના અક્ષાંશ અને રેખાંશ એક વાર શોધી લો.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## હવામાનનો સ્રોત બતાવો

Appleના નિયમ મુજબ ઍપમાં હવામાનની માહિતીનો સ્રોત બતાવવો જરૂરી છે. જ્યાં પણ હવામાન બતાવો, પછી તે વિજેટ, સૂચના કે પેજ હોય, ત્યાં `attribution.serviceName` દર્શાવો અને `attribution.legalPageURL`ની લિંક આપો.

## માર્ગદર્શન

`pim.map.getDirections` માર્ગની વિગતો આપે છે, જેમાં મીટરમાં અંતર, સેકન્ડમાં મુસાફરીનો સમય અને રસ્તાની સૂચનાઓ હોય છે.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` આપ્યા વિના માર્ગ હાલના સ્થાનથી શરૂ થાય છે, એટલે Cove ખુલ્લી હોવી જોઈએ. જાહેર પરિવહનના માર્ગોમાં ઘણી વાર સમય મળે છે પણ પગલાંવાર સૂચનાઓ મળતી નથી.

## શક્ય સમસ્યાઓ

- `needs-foreground` ત્યારે આવે છે જ્યારે Cove સ્ક્રીન પર ખુલ્લી ન હોય અને વિજેટ કે બૅકગ્રાઉન્ડ શૉર્ટકટ હાલનું સ્થાન માગે. તેના બદલે `latitude` અને `longitude` આપો.
- `permission-denied` એટલે સ્થાનનો ઍક્સેસ બંધ છે. Settings › Apps › Cove › Locationમાં તેને ચાલુ કરો.
- `capability-unavailable` એટલે Coveના આ બિલ્ડ અથવા ઉપકરણમાંથી હવામાન સેવાનો સંપર્ક થઈ શકતો નથી.
- `native-error` અથવા `timeout` એટલે ઇન્ટરનેટ કનેક્શન નથી અથવા Appleની સેવાએ જવાબ આપ્યો નથી. થોડી વાર પછી ફરી પ્રયાસ કરો.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## આગળ શું?

- તરત ચલાવવા Coveના Examplesમાં `cove-sdk` ફોલ્ડરની `where_am_i.py` જુઓ. તે સ્થાન, સરનામું, નજીકનાં સ્થળો અને હવામાન મેળવે છે અને દરેકની ભૂલ અલગથી સંભાળે છે.
- વિજેટમાં તાપમાન બતાવવા [બટનવાળું પાણીનું વિજેટ](water-widget.md) જુઓ. તેમાં લેઆઉટ અને રિફ્રેશ સ્ક્રિપ્ટ કેવી રીતે કામ કરે છે તે સમજાવ્યું છે.
- [સવારની એક સૂચનામાં આખા દિવસનું આયોજન](morning-agenda.md) સાથે હવામાન ઉમેરો.
- સ્થાન અને નકશાની બધી મેથડ માટે [pim સંદર્ભ](../reference/pim.md#pim.location.getCurrent) જુઓ.

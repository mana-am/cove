# സ്ഥലവും കാലാവസ്ഥയും അടുത്തുള്ള ഇടങ്ങളും

`pim.location.getCurrent` ഉപകരണം എവിടെയാണെന്ന് കണ്ടെത്തുന്നു. `pim.location.reverseGeocode` ആ സ്ഥലം വിലാസമാക്കി മാറ്റുന്നു. `pim.weather.getCurrent`, `pim.weather.getDaily` എന്നിവ ആ സ്ഥലത്തെ Apple Weather വിവരങ്ങൾ നൽകും. `pim.map.search` അടുത്തുള്ള ഇടങ്ങൾ കണ്ടെത്തും.

## നിങ്ങൾ തയ്യാറാക്കുന്നത്

“ഹാങ്‌ഷൗവിൽ മഴ, 12 °C” എന്നതുപോലെ ഇപ്പോഴത്തെ കാലാവസ്ഥയും അടുത്ത മൂന്നു ദിവസത്തെ പ്രവചനവും ഏറ്റവും അടുത്ത മൂന്ന് കോഫി ഷോപ്പുകളും പ്രിന്റ് ചെയ്യുന്ന സ്ക്രിപ്റ്റ്. ആദ്യത്തെ കോഫി ഷോപ്പ് Maps-ൽ തുറക്കാനുള്ള ഓപ്ഷനും അത് നൽകും.

## വേണ്ടത്

- Cove സ്ക്രീനിൽ തുറന്നിരിക്കണം. ഇപ്പോഴത്തെ സ്ഥലം അപ്പോൾ മാത്രമേ വായിക്കാനാവൂ.
- സ്ഥലം ഉപയോഗിക്കാനുള്ള അനുമതി. ആദ്യ തവണ Cove ചോദിക്കും.
- വിലാസവും കാലാവസ്ഥയും അടുത്തുള്ള ഇടങ്ങളും കണ്ടെത്താൻ നെറ്റ്‌വർക്ക്.

<a id="in-python"></a>

## Python സ്ക്രിപ്റ്റ്

`Scripts/weather.py` എന്ന പേരിൽ സേവ് ചെയ്യുക.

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

- `get_current` നൽകുന്നത് `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` ആണ്. ഏകദേശ സ്ഥലം അറിയാൻ മാത്രം അനുമതി നൽകിയാൽ `precise` false ആയിരിക്കും.
- സ്ഥിരക്രമീകരണമായ `best`-നെക്കാൾ വേഗത്തിൽ `accuracy="hundredMeters"` ഫലം നൽകും. കാലാവസ്ഥയ്ക്ക് ആ കൃത്യത മതി.
- താപനില °C-ലും കാറ്റിന്റെ വേഗം km/h-ലും ലഭിക്കും. മറ്റു യൂണിറ്റുകൾ വേണമെങ്കിൽ സ്ക്രിപ്റ്റിൽ മാറ്റാം. ഉപയോക്താവിന്റെ ഇഷ്ട അളവുരീതി `cove.device.locale.get_all()["measurementSystem"]` നൽകും.

<a id="in-node"></a>

## Node സ്ക്രിപ്റ്റ്

`Scripts/weather.mjs` എന്ന പേരിൽ സേവ് ചെയ്യുക.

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

## പ്രവർത്തിപ്പിക്കുക

Run ടാപ്പ് ചെയ്യുക, അല്ലെങ്കിൽ ടെർമിനലിൽ താഴെയുള്ള കമാൻഡ് നൽകുക.

```sh
python3 Scripts/weather.py
```

Cove തുറന്നിരിക്കുമ്പോൾ നിങ്ങളുടെ സ്ഥലം ഉപയോഗിക്കാൻ അനുമതി ചോദിക്കും. ടെർമിനലിൽ `cove call` ഉപയോഗിക്കുമ്പോൾ ടെർമിനൽ പ്രോഗ്രാമുകൾക്ക് സ്ഥലം ഉപയോഗിക്കാമോ എന്നും ഒരിക്കൽ ചോദിക്കും.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## ഒരു നിശ്ചിത സ്ഥലത്തെ കാലാവസ്ഥ

`latitude`, `longitude` എന്നിവ നൽകിയാൽ കാലാവസ്ഥാ കോളുകൾക്ക് ഉപകരണത്തിന്റെ സ്ഥലം വേണ്ട. അതിനാൽ വിഡ്ജറ്റ് പുതുക്കുന്ന സ്ക്രിപ്റ്റിനോ പശ്ചാത്തല ഷോർട്ട്കട്ടിനോ അവ ഉപയോഗിക്കാം. ഇവ നൽകിയില്ലെങ്കിൽ ഇപ്പോഴത്തെ സ്ഥലം ഉപയോഗിക്കും. അതിന് Cove സ്ക്രീനിൽ തുറന്നിരിക്കണം.

`pim.location.geocode` ഉപയോഗിച്ച് സ്ഥലത്തിന്റെ കോർഡിനേറ്റുകൾ ഒരിക്കൽ കണ്ടെത്തുക.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## കാലാവസ്ഥാ വിവരങ്ങളുടെ ഉറവിടം കാണിക്കുക

കാലാവസ്ഥാ വിവരങ്ങൾ നൽകുന്ന സേവനം ഏതാണെന്ന് കാണിക്കണമെന്ന് Apple ആവശ്യപ്പെടുന്നു. വിഡ്ജറ്റിലോ അറിയിപ്പിലോ പേജിലോ കാലാവസ്ഥാ വിവരങ്ങൾ കാണിക്കുമ്പോൾ `attribution.serviceName` കാണിക്കുക. `attribution.legalPageURL`-ലേക്ക് ലിങ്കും നൽകുക.

## വഴിനിർദേശങ്ങൾ

`pim.map.getDirections` ഒരു യാത്രാവഴി നൽകും. ദൂരം മീറ്ററിലും യാത്രാസമയം സെക്കൻഡിലുമാണ്. ഓരോ ഘട്ടത്തിലെയും നിർദേശങ്ങളും ലഭിക്കും.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` നൽകിയില്ലെങ്കിൽ ഇപ്പോഴത്തെ സ്ഥലത്തുനിന്നാണ് യാത്ര തുടങ്ങുക. അതിന് Cove തുറന്നിരിക്കണം. പൊതുഗതാഗത വഴികൾക്ക് പലപ്പോഴും സമയവിവരം മാത്രമേ ലഭിക്കൂ.

## പ്രശ്നങ്ങൾ വന്നാൽ

- `needs-foreground` ലഭിച്ചാൽ Cove സ്ക്രീനിലില്ലാത്തപ്പോഴാണ് ഇപ്പോഴത്തെ സ്ഥലം ചോദിച്ചത്. വിഡ്ജറ്റിലോ പശ്ചാത്തല ഷോർട്ട്കട്ടിലോ `latitude`, `longitude` എന്നിവ നൽകുക.
- `permission-denied` ലഭിച്ചാൽ സ്ഥലം ഉപയോഗിക്കാനുള്ള അനുമതി ഓഫാണ്. Settings › Apps › Cove › Location എന്നിടത്ത് അത് ഓണാക്കുക.
- `capability-unavailable` ലഭിച്ചാൽ ഈ ബിൽഡിൽനിന്നോ ഉപകരണത്തിൽനിന്നോ കാലാവസ്ഥാ സേവനം ലഭ്യമല്ല.
- `native-error` അല്ലെങ്കിൽ `timeout` ലഭിച്ചാൽ നെറ്റ്‌വർക്ക് ലഭ്യമല്ലായിരിക്കാം, അല്ലെങ്കിൽ Apple-ന്റെ സേവനം മറുപടി നൽകിയില്ലായിരിക്കാം. പിന്നീട് വീണ്ടും ശ്രമിക്കുക.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## അടുത്തതായി

- നേരിട്ട് പ്രവർത്തിപ്പിക്കാവുന്ന `where_am_i.py`, Cove-ലെ Examples വിഭാഗത്തിലെ `cove-sdk` ഫോൾഡറിലുണ്ട്. സ്ഥലം, വിലാസം, അടുത്തുള്ള ഇടങ്ങൾ, കാലാവസ്ഥ എന്നിവയിൽ ഏതെങ്കിലും ലഭ്യമല്ലെങ്കിൽ അത് കൈകാര്യം ചെയ്യും.
- വിഡ്ജറ്റിൽ താപനില കാണിക്കാൻ [ബട്ടണുള്ള വെള്ളക്കുടി വിഡ്ജറ്റ്](water-widget.md) കാണുക. ലേഔട്ടും വിഡ്ജറ്റ് പുതുക്കുന്ന സ്ക്രിപ്റ്റും എങ്ങനെ പ്രവർത്തിക്കുന്നുവെന്ന് അവിടെ കാണാം.
- [ഇന്നത്തെ പരിപാടികൾ ഒറ്റ പ്രഭാത അറിയിപ്പിൽ](morning-agenda.md) കാലാവസ്ഥയും ചേർക്കുക.
- സ്ഥലവും മാപ്പും സംബന്ധിച്ച എല്ലാ മെതേഡുകളും [pim റഫറൻസിൽ](../reference/pim.md#pim.location.getCurrent) കാണാം.

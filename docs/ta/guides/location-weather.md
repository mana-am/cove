# இருப்பிடம், வானிலை, அருகிலுள்ள இடங்கள்

`pim.location.getCurrent` சாதனம் இருக்கும் இடத்தைக் காட்டும். `pim.location.reverseGeocode` அதற்கான முகவரியைத் தரும். `pim.weather.getCurrent`, `pim.weather.getDaily` அந்த இடத்துக்கான Apple வானிலைத் தகவலைத் தரும். `pim.map.search` அருகிலுள்ள இடங்களைக் கண்டுபிடிக்கும்.

## என்ன உருவாக்குவீர்கள்?

“ஹாங்சோவில் மழை, 12 °C” என்பது போன்ற தற்போதைய வானிலை, அடுத்த மூன்று நாட்களுக்கான முன்னறிவிப்பு, அருகிலுள்ள மூன்று காபிக் கடைகள் ஆகியவற்றை அச்சிடும் ஸ்கிரிப்ட். முதல் கடையை Maps-இல் திறக்க வேண்டுமா என்றும் அது கேட்கும்.

## என்ன தேவை?

- Cove திரையில் திறந்திருக்க வேண்டும். அப்போதுதான் தற்போதைய இருப்பிடத்தைப் படிக்க முடியும்.
- இருப்பிட அனுமதி. முதல்முறை Cove கேட்கும்.
- முகவரி, வானிலை, அருகிலுள்ள இடங்களைப் பெற இணைய இணைப்பு.

<a id="in-python"></a>

## Python ஸ்கிரிப்ட்

`Scripts/weather.py` என்ற பெயரில் சேமியுங்கள்.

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

- `get_current`, `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` மதிப்பைத் தரும். தோராயமான இருப்பிடத்துக்கு மட்டும் அனுமதித்தால் `precise` மதிப்பு false ஆக இருக்கும்.
- இயல்புநிலையான `best`-ஐவிட `accuracy="hundredMeters"` வேகமானது. வானிலைக்கு அது போதும்.
- வெப்பநிலை °C-லும் காற்றின் வேகம் km/h-லும் கிடைக்கும். வேறு அலகுகள் தேவைப்பட்டால் நீங்களே மாற்றிக்கொள்ளுங்கள். பயனர் விரும்பும் அளவீட்டு முறையை `cove.device.locale.get_all()["measurementSystem"]` தரும்.

<a id="in-node"></a>

## Node ஸ்கிரிப்ட்

`Scripts/weather.mjs` என்ற பெயரில் சேமியுங்கள்.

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

## இயக்கிப் பாருங்கள்

Run என்பதைத் தட்டுங்கள் அல்லது டெர்மினலில் இதை இயக்குங்கள்.

```sh
python3 Scripts/weather.py
```

Cove திறந்திருக்கும் நேரத்தில் இருப்பிடத்தைப் பயன்படுத்தலாமா என்று கேட்கும். டெர்மினலில் `cove call` பயன்படுத்தும்போது, டெர்மினல் நிரல்கள் உங்கள் இருப்பிடத்தைப் பயன்படுத்தலாமா என்றும் ஒருமுறை கேட்கும்.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## குறிப்பிட்ட இடத்துக்கான வானிலை

`latitude`, `longitude` கொடுத்தால் வானிலை அழைப்புகளுக்குச் சாதனத்தின் இருப்பிடம் தேவையில்லை. விட்ஜெட் புதுப்பிப்பு ஸ்கிரிப்ட்டிலோ பின்னணிக் குறுக்குவழியிலோ அவற்றைப் பயன்படுத்தலாம். அந்த மதிப்புகளைக் கொடுக்காவிட்டால் தற்போதைய இருப்பிடத்தைப் பயன்படுத்தும். அதற்கு Cove திரையில் திறந்திருக்க வேண்டும்.

`pim.location.geocode` மூலம் ஓர் இடத்தின் ஆயத்தொலைவுகளை ஒருமுறை கண்டறியுங்கள்.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## வானிலைத் தரவின் மூலத்தைக் காட்டுங்கள்

செயலிகள் வானிலைத் தகவல் எங்கிருந்து வருகிறது என்பதைக் காட்ட வேண்டும் என்று Apple கோருகிறது. விட்ஜெட், அறிவிப்பு, பக்கம் என வானிலையைக் காட்டும் எல்லா இடங்களிலும் `attribution.serviceName`-ஐக் காட்டி, `attribution.legalPageURL`-க்கு இணைப்பைக் கொடுங்கள்.

## வழித்தடம்

`pim.map.getDirections` வழித்தடத்தைத் தரும். தூரம் மீட்டரிலும் பயண நேரம் வினாடியிலும் கிடைக்கும். வழிமுறைகளும் கிடைக்கும்.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` கொடுக்காவிட்டால் தற்போதைய இருப்பிடத்திலிருந்து வழித்தடம் தொடங்கும். எனவே Cove திறந்திருக்க வேண்டும். பொதுப் போக்குவரத்து வழித்தடங்களில் பெரும்பாலும் நேரங்கள் மட்டும் கிடைக்கும்.

## என்ன சிக்கல் வரலாம்?

- `needs-foreground`: விட்ஜெட் அல்லது பின்னணிக் குறுக்குவழி போல Cove திரையில் இல்லாதபோது தற்போதைய இருப்பிடம் கேட்கப்பட்டது. `latitude`, `longitude` மதிப்புகளைக் கொடுங்கள்.
- `permission-denied`: இருப்பிட அனுமதி முடக்கப்பட்டுள்ளது. அமைப்புகள் › செயலிகள் › Cove › இருப்பிடம் வழியாக இயக்குங்கள்.
- `capability-unavailable`: இந்தப் பதிப்பிலிருந்தோ சாதனத்திலிருந்தோ வானிலைச் சேவையை அணுக முடியவில்லை.
- `native-error` அல்லது `timeout`: இணைய இணைப்பு இல்லை அல்லது Apple சேவை பதிலளிக்கவில்லை. பிறகு மீண்டும் முயலுங்கள்.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## அடுத்த படிகள்

- உடனே இயக்கக்கூடிய `where_am_i.py`, Cove எடுத்துக்காட்டுகளின் `cove-sdk` கோப்புறையில் உள்ளது. இருப்பிடம், முகவரி, அருகிலுள்ள இடங்கள், வானிலை ஆகியவற்றில் ஏதேனும் கிடைக்காவிட்டாலும் ஸ்கிரிப்ட் தொடர்ந்து இயங்கும்.
- வெப்பநிலையை விட்ஜெட்டில் காட்டுங்கள். [பொத்தானுடன் தண்ணீர் விட்ஜெட்](water-widget.md) வழிகாட்டியில் தளவமைப்புகளும் புதுப்பிப்பு ஸ்கிரிப்ட்களும் எப்படிச் செயல்படுகின்றன என்று பாருங்கள்.
- [ஒரே காலை அறிவிப்பில் உங்கள் நாள்](morning-agenda.md) ஸ்கிரிப்டில் வானிலையைச் சேருங்கள்.
- இருப்பிடம், வரைபடம் தொடர்பான எல்லா முறைகளும் [pim குறிப்பேட்டில்](../reference/pim.md#pim.location.getCurrent) உள்ளன.

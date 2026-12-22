# Indawo, isimo sezulu nezindawo eziseduze

`pim.location.getCurrent` ithola indawo yedivayisi. I-`pim.location.reverseGeocode` iyiguqula ibe ikheli, i-`pim.weather.getCurrent` ne-`pim.weather.getDaily` ziletha isimo sezulu se-Apple saleyo ndawo, kanti i-`pim.map.search` ithola izindawo eziseduze.

## Ozokwakha

Iskripthi esibonisa ukuthi “Liyana, 12 °C e-Hangzhou”, isibikezelo sezinsuku ezintathu ezizayo nezitolo zekhofi ezintathu eziseduze. Sibe sesikubuza ukuthi uyafuna yini ukuvula esokuqala ku-Maps.

## Okudingayo

- I-Cove evuliwe esikrinini. Indawo okuyo ifundwa kuphela uma i-Cove ivuliwe.
- Imvume yokusebenzisa indawo okuyo. I-Cove iyicela okokuqala.
- Uxhumano lwe-inthanethi ukuze uthole amakheli, isimo sezulu nezindawo.

<a id="in-python"></a>

## Iskripthi se-Python

Sigcine njenge-`Scripts/weather.py`.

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

- I-`get_current` ibuyisa `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. I-`precise` iba ngu-false uma uvumele kuphela ukusebenzisa indawo elinganiselwe.
- I-`accuracy="hundredMeters"` ishesha kunesilungiselelo esimisiwe esithi `best` futhi inembe ngokwanele ukuthola isimo sezulu.
- Izinga lokushisa liku-°C kanti ijubane lomoya liku-km/h. Ziguqulele kwamanye amayunithi uma uwadinga. I-`cove.device.locale.get_all()["measurementSystem"]` ikutshela ukuthi umsebenzisi ukhetha luphi uhlelo lwamayunithi.

<a id="in-node"></a>

## Iskripthi se-Node

Sigcine njenge-`Scripts/weather.mjs`.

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

## Qalisa iskripthi

Thepha u-Run noma ufake lo myalo kutheminali.

```sh
python3 Scripts/weather.py
```

I-Cove ikubuza ukuthi ingayisebenzisa yini indawo okuyo uma ivuliwe. Kutheminali, i-`cove call` nayo ibuza kanye ukuthi izinhlelo zetheminali zingayisebenzisa yini indawo okuyo.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Isimo sezulu sendawo ethile

Uma unikeza i-`latitude` ne-`longitude`, imisebenzi yesimo sezulu ingasebenza eskriptini esivuselela iwijethi noma esinqamulelini esisebenza ngemuva, ngoba ayidingi indawo yedivayisi. Uma ungazinikezi, isebenzisa indawo okuyo, ngakho i-Cove kudingeka ibe sesikrinini.

Sebenzisa i-`pim.location.geocode` kanye ukuze uthole izixhumanisi zendawo.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Bonisa umthombo

I-Apple idinga ukuthi ama-app abonise umthombo wedatha yesimo sezulu. Nomaphi lapho uyibonisa khona (kuwijethi, esazisweni noma ekhasini), bonisa i-`attribution.serviceName` kanye nesixhumanisi esiya ku-`attribution.legalPageURL`.

## Izikhombisi-ndlela

I-`pim.map.getDirections` ibuyisa umzila, ibanga ngamamitha, isikhathi sohambo ngamasekhondi nezinyathelo.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Uma ungayinikezi i-`origin`, umzila uqala endaweni okuyo, ngakho i-Cove kumelwe ivulwe. Imizila yezithuthi zomphakathi ivame ukunikeza izikhathi kuphela, ingazinikezi izinyathelo.

## Okungase kungahambi kahle

- `needs-foreground` ivela uma iwijethi noma isinqamuleli esisebenza ngemuva sicela indawo okuyo i-Cove ingekho esikrinini. Nikeza i-`latitude` ne-`longitude`.
- `permission-denied` isho ukuthi imvume yokusebenzisa indawo ivaliwe. Yivule ku-Settings › Apps › Cove › Location.
- `capability-unavailable` isho ukuthi le nguqulo ye-Cove noma le divayisi ayikwazi ukufinyelela kusevisi yesimo sezulu.
- `native-error` noma `timeout` isho ukuthi alukho uxhumano noma isevisi ye-Apple ayiphendulanga. Zama futhi kamuva.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Ongakwenza ngokulandelayo

- Zama i-`where_am_i.py` kufolda ethi `cove-sdk` ku-Examples ye-Cove. Ithola indawo, ikheli, izindawo eziseduze nesimo sezulu, futhi ibhekana namaphutha esinyathelweni ngasinye.
- Faka izinga lokushisa kuwijethi. Umhlahlandlela othi [Iwijethi yamanzi enenkinobho](water-widget.md) uchaza izakhiwo nezikripthi zokuvuselela.
- Faka isimo sezulu ku-[Usuku lwakho ngesaziso esisodwa sasekuseni](morning-agenda.md).
- Bheka yonke imisebenzi yendawo neyamamephu [encwadini yereferensi ye-pim](../reference/pim.md#pim.location.getCurrent).

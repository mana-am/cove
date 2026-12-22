# Buvimo vieta, orai ir vietos netoliese

`pim.location.getCurrent` nustato įrenginio buvimo vietą, `pim.location.reverseGeocode` pagal koordinates randa adresą, `pim.weather.getCurrent` ir `pim.weather.getDaily` pateikia tos vietos orus iš Apple, o `pim.map.search` randa vietų netoliese.

## Ką sukursite

Scenarijus išveda, pavyzdžiui, „Hangdžou lyja, 12 °C“, trijų ateinančių dienų prognozę ir tris artimiausias kavines. Tada pasiūlo pirmąją atidaryti programoje „Žemėlapiai“.

## Ko reikės

- Ekrane atidarytos Cove programos, nes dabartinė buvimo vieta nustatoma tik jai esant atidarytai.
- Leidimo naudoti buvimo vietą. Cove jo paprašys pirmą kartą.
- Interneto ryšio adresams, orams ir vietoms rasti.

<a id="in-python"></a>

## Scenarijus su Python

Išsaugokite kaip `Scripts/weather.py`.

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

- `get_current` grąžina `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Jei leidote naudoti tik apytikslę buvimo vietą, `precise` reikšmė yra „false“.
- `accuracy="hundredMeters"` veikia greičiau už numatytąją parinktį `best`, o tokio tikslumo orams pakanka.
- Temperatūra pateikiama °C, vėjo greitis – km/h. Jei reikia kitų vienetų, perskaičiuokite patys. Naudotojo pageidaujamą matavimo sistemą nurodo `cove.device.locale.get_all()["measurementSystem"]`.

<a id="in-node"></a>

## Scenarijus su Node

Išsaugokite kaip `Scripts/weather.mjs`.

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

## Paleiskite scenarijų

Bakstelėkite „Vykdyti“ arba terminale įveskite šią komandą.

```sh
python3 Scripts/weather.py
```

Cove paklaus, ar gali naudoti jūsų buvimo vietą, kol programa atidaryta. Terminale `cove call` dar kartą atskirai paklaus, ar terminalo programos gali naudoti jūsų buvimo vietą. Šis klausimas užduodamas vieną kartą.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Orai pasirinktoje vietoje

Perdavus `latitude` ir `longitude`, orų metodams įrenginio buvimo vietos nereikia, tad jie veikia ir valdiklio atnaujinimo scenarijuje ar fone vykdomoje komandoje. Nepateikus koordinačių naudojama dabartinė buvimo vieta, kuriai nustatyti Cove turi būti atidaryta ekrane.

Vietos koordinates pakanka vieną kartą rasti su `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Nurodykite šaltinį

Apple reikalauja, kad programos nurodytų orų duomenų šaltinį. Kur tik rodote orus (valdiklyje, pranešime ar puslapyje), pateikite `attribution.serviceName` ir nuorodą į `attribution.legalPageURL`.

## Maršrutai

`pim.map.getDirections` grąžina maršrutą su atstumu metrais, kelionės trukme sekundėmis ir atskirų etapų nurodymais.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Nepateikus `origin`, maršrutas pradedamas dabartinėje buvimo vietoje, todėl Cove turi būti atidaryta. Viešojo transporto maršrutuose dažnai pateikiami laikai, o atskirų etapų nurodymai praleidžiami.

## Kas gali nepavykti

- `needs-foreground`. Buvimo vietos paprašyta, kai Cove nebuvo atidaryta ekrane (iš valdiklio arba fone vykdomos komandos). Perduokite `latitude` ir `longitude`.
- `permission-denied`. Prieiga prie buvimo vietos išjungta. Įjunkite ją pasirinkę „Nustatymai“ › „Programos“ › „Cove“ › „Vieta“.
- `capability-unavailable`. Ši programos versija arba įrenginys negali pasiekti orų paslaugos.
- `native-error` arba `timeout`. Nėra interneto ryšio arba Apple paslauga neatsakė. Pabandykite vėliau.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Kiti žingsniai

- Paruoštą scenarijų `where_am_i.py` rasite Cove pavyzdžių aplanke `cove-sdk`. Jis nustato buvimo vietą, randa adresą, vietas netoliese ir orus, o sutrikus kuriai nors funkcijai tvarkingai apdoroja klaidą.
- Rodykite temperatūrą valdiklyje. Vadove [Vandens valdiklis su mygtuku](water-widget.md) paaiškinta, kaip veikia išdėstymai ir atnaujinimo scenarijai.
- Pridėkite orus prie [Dienotvarkės viename rytiniame pranešime](morning-agenda.md).
- Visus vietos ir žemėlapių metodus rasite [pim žinyne](../reference/pim.md#pim.location.getCurrent).

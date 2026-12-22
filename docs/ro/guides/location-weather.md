# Localizarea, vremea și locurile din apropiere

`pim.location.getCurrent` îți spune unde se află dispozitivul, iar `pim.location.reverseGeocode` transformă coordonatele într-o adresă. `pim.weather.getCurrent` și `pim.weather.getDaily` preiau datele meteo de la Apple pentru acea zonă, iar `pim.map.search` găsește locuri în apropiere.

## Ce vei construi

Un script care afișează „Ploaie, 12 °C în Hangzhou”, prognoza pe următoarele trei zile și cele mai apropiate trei cafenele, apoi îți propune să o deschizi pe prima în Hărți.

## De ce ai nevoie

- Cove deschis pe ecran. Localizarea curentă poate fi citită doar cât timp aplicația este vizibilă.
- Acces la localizare. Cove îți cere permisiunea la prima utilizare.
- O conexiune la internet pentru adrese, vreme și locuri.

<a id="in-python"></a>

## Scriptul în Python

Salvează-l ca `Scripts/weather.py`.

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

- `get_current` returnează `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Câmpul `precise` are valoarea false dacă ai permis doar localizarea aproximativă.
- `accuracy="hundredMeters"` este mai rapid decât valoarea implicită `best` și suficient de precis pentru prognoza meteo.
- Temperaturile sunt în °C, iar viteza vântului în km/h. Dacă ai nevoie de alte unități, fă conversia în script. `cove.device.locale.get_all()["measurementSystem"]` îți spune ce sistem de măsură preferă utilizatorul.

<a id="in-node"></a>

## Scriptul în Node

Salvează-l ca `Scripts/weather.mjs`.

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

## Rulează scriptul

Atinge Run sau folosește comanda de mai jos în terminal.

```sh
python3 Scripts/weather.py
```

Cove îți cere permisiunea de a folosi localizarea cât timp aplicația este deschisă. La prima utilizare a localizării din terminal, `cove call` îți cere și permisiunea ca programele din terminal să o poată accesa.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Vremea pentru un loc fix

Dacă transmiți `latitude` și `longitude`, apelurile meteo pot folosi direct aceste coordonate, inclusiv într-un script de actualizare a unui widget sau într-o scurtătură care rulează în fundal. Dacă omiți coordonatele, apelurile folosesc localizarea curentă, disponibilă când Cove este vizibil pe ecran.

Poți afla o singură dată coordonatele unui loc cu `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Afișează sursa

Apple le cere aplicațiilor să indice sursa datelor meteo. Oriunde afișezi datele meteo, fie într-un widget, într-o notificare sau pe o pagină, afișează `attribution.serviceName` și include un link către `attribution.legalPageURL`.

## Itinerare

`pim.map.getDirections` returnează un traseu cu distanța în metri, durata deplasării în secunde și indicațiile de parcurs.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Dacă omiți `origin`, traseul începe din locul în care te afli, așa că trebuie să ai Cove deschis. Traseele cu transportul public includ adesea orele de plecare și de sosire, fără indicații pas cu pas.

## Ce probleme pot apărea

- `needs-foreground` — Ai cerut localizarea curentă când Cove era în fundal, de exemplu dintr-un widget sau o scurtătură. Transmite `latitude` și `longitude` în apel.
- `permission-denied` — Accesul la localizare este dezactivat. Activează-l în Configurări › Aplicații › Cove › Localizare.
- `capability-unavailable` — Serviciul meteo este inaccesibil din această versiune a aplicației sau de pe acest dispozitiv.
- `native-error` sau `timeout` — Lipsește conexiunea la rețea sau serviciul Apple nu a răspuns. Încearcă din nou mai târziu.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Pașii următori

- În exemplele Cove, deschide `where_am_i.py` din dosarul `cove-sdk` pentru o versiune gata de rulat. Aceasta tratează separat erorile de localizare, adresă, căutare în apropiere și vreme.
- Pune temperatura într-un widget. Ghidul [Un widget cu buton pentru paharele de apă](water-widget.md) arată cum funcționează structura widgetului și scripturile de actualizare.
- Adaugă vremea în [Ziua ta într-o singură notificare de dimineață](morning-agenda.md).
- Consultă toate metodele de localizare și hărți în [Referința pim](../reference/pim.md#pim.location.getCurrent).

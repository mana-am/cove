# Lokacija, vrijeme i mjesta u blizini

Metoda `pim.location.getCurrent` očitava lokaciju uređaja, a `pim.location.reverseGeocode` pretvara je u adresu. Metode `pim.weather.getCurrent` i `pim.weather.getDaily` daju Appleove vremenske podatke za tu lokaciju, dok `pim.map.search` pronalazi mjesta u okolini.

## Šta ćete napraviti

Skriptu koja ispisuje „Kišovito, 12 °C u Hangzhouu“, prognozu za naredna tri dana i tri najbliža kafića. Zatim nudi otvaranje prvog rezultata u aplikaciji Maps.

## Šta vam treba

- Cove otvoren na ekranu radi očitavanja trenutne lokacije.
- Dozvola za pristup lokaciji. Cove je traži pri prvom pozivu.
- Mrežna veza za adrese, vremensku prognozu i pretragu mjesta.

<a id="in-python"></a>

## Skripta u jeziku Python

Sačuvajte je kao `Scripts/weather.py`.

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

- Metoda `get_current` vraća `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Vrijednost `precise` je netačna ako ste odobrili samo približnu lokaciju.
- Postavka `accuracy="hundredMeters"` brža je od zadane postavke `best` i dovoljna za prognozu.
- Temperatura je u °C, a brzina vjetra u km/h. Ako trebate druge jedinice, preračunajte ih prema korisničkoj postavci koju daje `cove.device.locale.get_all()["measurementSystem"]`.

<a id="in-node"></a>

## Skripta u okruženju Node

Sačuvajte je kao `Scripts/weather.mjs`.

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

## Pokrenite skriptu

Dodirnite Run ili unesite sljedeću komandu u terminal.

```sh
python3 Scripts/weather.py
```

Cove pita smije li koristiti vašu lokaciju dok je otvoren. Pri prvom pozivu komandom `cove call` traži i odobrenje za pristup lokaciji iz programa u terminalu.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Prognoza za određeno mjesto

Ako navedete `latitude` i `longitude`, vremenski pozivi rade bez očitavanja lokacije uređaja. Zato ih mogu koristiti skripta za osvježavanje widgeta ili prečica u pozadini. Bez tih parametara koriste trenutnu lokaciju, za koju Cove mora biti na ekranu.

Koordinate mjesta možete jednom pronaći metodom `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Navedite izvor

Apple traži da aplikacije navedu izvor vremenskih podataka. Gdje god ih prikazujete (u widgetu, obavijesti ili na stranici), navedite `attribution.serviceName` i dodajte link na `attribution.legalPageURL`.

## Upute za put

Metoda `pim.map.getDirections` vraća rutu s udaljenošću u metrima, trajanjem puta u sekundama i uputama za svaki korak.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Bez parametra `origin` ruta polazi od trenutne lokacije, pa Cove mora biti otvoren. Rute javnog prijevoza često sadrže vrijeme putovanja bez pojedinačnih koraka.

## Moguće greške

- `needs-foreground` znači da je trenutna lokacija zatražena dok Cove nije bio na ekranu, recimo iz widgeta ili prečice u pozadini. Proslijedite `latitude` i `longitude`.
- `permission-denied` znači da je pristup lokaciji isključen. Uključite ga u Settings › Apps › Cove › Location.
- `capability-unavailable` znači da vremenska usluga nije dostupna ovoj verziji aplikacije ili uređaju.
- `native-error` ili `timeout` znači da nema mreže ili da Appleova usluga nije odgovorila. Pokušajte kasnije.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Šta dalje

- U mapi `cove-sdk` među primjerima u aplikaciji Cove nalazi se gotova skripta `where_am_i.py`. Prikazuje lokaciju, adresu, obližnja mjesta i prognozu te obrađuje greške za svaki od tih prikaza.
- Prikažite temperaturu u widgetu. Vodič [Widget za vodu s dugmetom](water-widget.md) pokazuje kako rade rasporedi i skripte za osvježavanje.
- Dodajte prognozu u [jutarnju obavijest s dnevnim rasporedom](morning-agenda.md).
- Sve metode za lokaciju i karte naći ćete u [referenci za pim](../reference/pim.md#pim.location.getCurrent).

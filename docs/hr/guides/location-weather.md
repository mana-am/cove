# Lokacija, prognoza i mjesta u blizini

`pim.location.getCurrent` očitava lokaciju uređaja, a `pim.location.reverseGeocode` iz nje dobiva adresu. `pim.weather.getCurrent` i `pim.weather.getDaily` dohvaćaju podatke iz Appleove aplikacije Vrijeme za tu lokaciju, a `pim.map.search` pronalazi mjesta u blizini.

## Što ćete izraditi

Skripta ispisuje trenutačne uvjete, primjerice „Kiša, 12 °C u Hangzhouu”, prognozu za sljedeća tri dana i tri najbliža kafića. Zatim nudi otvaranje prvog kafića u Kartama.

## Što vam treba

- Cove otvoren na zaslonu jer se trenutačna lokacija može očitati samo dok je aplikacija otvorena.
- Dozvola za pristup lokaciji. Cove je traži pri prvom pozivu.
- Mrežna veza za dohvat adresa, prognoze i mjesta.

<a id="in-python"></a>

## Skripta u jeziku Python

Spremite je kao `Scripts/weather.py`.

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

- `get_current` vraća `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Vrijednost `precise` je false ako ste dopustili samo približnu lokaciju.
- `accuracy="hundredMeters"` brži je od zadane vrijednosti `best` i dovoljno precizan za prognozu.
- Temperatura je u °C, a brzina vjetra u km/h. Ako vam trebaju druge jedinice, sami ih preračunajte. Korisnikov preferirani sustav mjernih jedinica dostupan je preko `cove.device.locale.get_all()["measurementSystem"]`.

<a id="in-node"></a>

## Skripta u Nodeu

Spremite je kao `Scripts/weather.mjs`.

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

Dodirnite Pokreni ili u terminal upišite sljedeću naredbu.

```sh
python3 Scripts/weather.py
```

Cove pita smije li koristiti vašu lokaciju dok je otvoren. Pri korištenju naredbe `cove call` Cove također jednom pita smiju li programi u terminalu koristiti vašu lokaciju.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Prognoza za određeno mjesto

Uz `latitude` i `longitude` pozivi za dohvat prognoze koriste zadane koordinate pa rade i iz skripte za osvježavanje widgeta ili iz prečaca u pozadini. Bez koordinata koriste trenutačnu lokaciju pa Cove mora biti na zaslonu.

Koordinate mjesta dovoljno je jednom pronaći metodom `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Prikažite izvor podataka

Apple zahtijeva da aplikacije navedu izvor vremenskih podataka. Gdje god prikažete prognozu, u widgetu, obavijesti ili na stranici, prikažite `attribution.serviceName` i dodajte poveznicu na `attribution.legalPageURL`.

## Upute za put

`pim.map.getDirections` vraća rutu s udaljenošću u metrima, vremenom putovanja u sekundama i uputama po koracima.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Bez parametra `origin` ruta kreće s trenutačne lokacije pa Cove mora biti otvoren. Rute javnog prijevoza često sadrže vrijeme putovanja bez detaljnih uputa.

## Što može poći po zlu

- `needs-foreground` javlja se kad zatražite trenutačnu lokaciju dok Cove nije na zaslonu, primjerice iz widgeta ili prečaca u pozadini. Predajte `latitude` i `longitude`.
- `permission-denied` znači da je pristup lokaciji isključen. Uključite ga u Postavke › Aplikacije › Cove › Lokacija.
- `capability-unavailable` znači da usluga prognoze nije dostupna u toj verziji aplikacije ili na tom uređaju.
- `native-error` ili `timeout` znači da nema mrežne veze ili da Appleova usluga nije odgovorila. Pokušajte ponovno kasnije.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Sljedeći koraci

- Gotov primjer `where_am_i.py` nalazi se u mapi `cove-sdk` u primjerima aplikacije Cove. Dohvaća lokaciju, adresu, obližnja mjesta i prognozu te obrađuje pogreške za svaki dohvat.
- Stavite temperaturu u widget. Vodič [Widget za unos vode s gumbom](water-widget.md) pokazuje kako rade rasporedi i skripte za osvježavanje.
- Dodajte prognozu u [Svoj dan u jednoj jutarnjoj obavijesti](morning-agenda.md).
- Pregledajte sve metode za lokaciju i karte. [Referentna dokumentacija za pim](../reference/pim.md#pim.location.getCurrent)

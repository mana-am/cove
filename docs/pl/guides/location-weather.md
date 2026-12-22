# Lokalizacja, pogoda i miejsca w pobliżu

`pim.location.getCurrent` odczytuje położenie urządzenia, a `pim.location.reverseGeocode` ustala na tej podstawie adres. `pim.weather.getCurrent` i `pim.weather.getDaily` pobierają dane pogodowe Apple dla tej lokalizacji, a `pim.map.search` wyszukuje miejsca w pobliżu.

## Co zbudujesz

Skrypt wyświetli bieżącą pogodę, np. „Deszcz, 12 °C w Hangzhou”, prognozę na trzy kolejne dni i trzy najbliższe kawiarnie. Zaproponuje też otwarcie pierwszej z nich w Mapach.

## Czego potrzebujesz

- Cove otwartego na ekranie. Bieżącą lokalizację można odczytać tylko wtedy, gdy Cove jest na ekranie.
- Dostępu do lokalizacji. Cove poprosi o niego przy pierwszym użyciu.
- Połączenia z internetem do pobierania adresów, pogody i miejsc.

<a id="in-python"></a>

## Skrypt w Python

Zapisz go jako `Scripts/weather.py`.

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

- `get_current` zwraca `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Pole `precise` ma wartość false, jeśli zezwolisz tylko na dostęp do przybliżonej lokalizacji.
- `accuracy="hundredMeters"` działa szybciej niż domyślne `best` i wystarcza do sprawdzenia pogody.
- Temperatura jest podawana w °C, a prędkość wiatru w km/h. Jeśli potrzebujesz innych jednostek, przelicz je samodzielnie. `cove.device.locale.get_all()["measurementSystem"]` wskazuje preferowany przez użytkownika system miar.

<a id="in-node"></a>

## Skrypt w Node

Zapisz go jako `Scripts/weather.mjs`.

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

## Uruchom skrypt

Stuknij „Uruchom” lub wpisz poniższe polecenie w terminalu.

```sh
python3 Scripts/weather.py
```

Cove zapyta, czy może korzystać z Twojej lokalizacji, gdy aplikacja jest otwarta. Przy wywołaniu `cove call` w terminalu Cove zapyta też jednorazowo o zgodę na dostęp do lokalizacji dla programów terminalowych.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Pogoda dla wybranego miejsca

Po podaniu `latitude` i `longitude` metody pogodowe działają bez dostępu do lokalizacji urządzenia. Możesz więc używać ich w skrypcie odświeżania widżetu lub w skrócie działającym w tle. Jeśli pominiesz współrzędne, metody użyją bieżącej lokalizacji, co wymaga otwarcia Cove na ekranie.

Współrzędne miejsca wystarczy raz sprawdzić za pomocą `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Podaj źródło danych

Apple wymaga wskazania źródła danych pogodowych. Za każdym razem, gdy wyświetlasz pogodę w widżecie, powiadomieniu lub na stronie, podaj `attribution.serviceName` i dodaj link do `attribution.legalPageURL`.

## Wyznaczanie trasy

`pim.map.getDirections` zwraca trasę wraz z odległością w metrach, czasem przejazdu w sekundach i wskazówkami dojazdu.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Jeśli pominiesz `origin`, trasa zacznie się w bieżącej lokalizacji, więc Cove musi być otwarte. W przypadku transportu publicznego często dostępne są tylko czasy przejazdu.

## Co może pójść nie tak

- `needs-foreground` — skrypt próbował odczytać bieżącą lokalizację, gdy Cove nie było na ekranie, np. z widżetu lub skrótu działającego w tle. Podaj `latitude` i `longitude`.
- `permission-denied` — dostęp do lokalizacji jest wyłączony. Włącz go w Ustawieniach › Aplikacje › Cove › Położenie.
- `capability-unavailable` — usługa pogodowa jest niedostępna w tej wersji aplikacji lub na tym urządzeniu.
- `native-error` lub `timeout` — brak połączenia z internetem lub odpowiedzi usługi Apple. Spróbuj ponownie później.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Co dalej

- Gotowy skrypt `where_am_i.py` znajdziesz w folderze `cove-sdk` w przykładach Cove. Odczytuje lokalizację, adres, miejsca w pobliżu i pogodę oraz obsługuje błędy na każdym etapie.
- Wyświetl temperaturę w widżecie. Poradnik [Widżet do liczenia szklanek wody](water-widget.md) pokazuje, jak działają układy i skrypty odświeżania.
- Dodaj pogodę do [porannego powiadomienia z planem dnia](morning-agenda.md).
- Wszystkie metody lokalizacji i map znajdziesz w [dokumentacji pim](../reference/pim.md#pim.location.getCurrent).

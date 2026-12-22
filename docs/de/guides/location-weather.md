# Standort, Wetter und Orte in der Nähe

`pim.location.getCurrent` liefert den Gerätestandort, `pim.location.reverseGeocode` ermittelt daraus eine Adresse, `pim.weather.getCurrent` und `pim.weather.getDaily` rufen die Daten von Apple Wetter ab und `pim.map.search` findet Orte in der Nähe.

## Was du erstellst

Ein Skript, das „Regen, 12 °C in Hangzhou“, die Vorhersage für die nächsten drei Tage und die drei nächstgelegenen Cafés ausgibt. Anschließend bietet es an, das erste Café in „Karten“ zu öffnen.

## Was du brauchst

- Cove im Vordergrund. Der aktuelle Standort lässt sich nur abrufen, solange Cove geöffnet ist.
- Zugriff auf deinen Standort. Cove fragt beim ersten Mal danach.
- Eine Internetverbindung für Adressen, Wetterdaten und die Ortssuche.

<a id="in-python"></a>

## Das Skript in Python

Speichere es als `Scripts/weather.py`.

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

- `get_current` gibt `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` zurück. `precise` ist falsch, wenn du nur den ungefähren Standort freigegeben hast.
- `accuracy="hundredMeters"` ist schneller als die Voreinstellung `best` und reicht für Wetterdaten aus.
- Temperaturen werden in °C und Windgeschwindigkeiten in km/h angegeben. Rechne sie bei Bedarf selbst um. `cove.device.locale.get_all()["measurementSystem"]` zeigt das bevorzugte Maßsystem an.

<a id="in-node"></a>

## Das Skript in Node

Speichere es als `Scripts/weather.mjs`.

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

## Skript ausführen

Tippe auf „Ausführen“ oder gib im Terminal Folgendes ein.

```sh
python3 Scripts/weather.py
```

Cove fragt, ob es deinen Standort verwenden darf, solange die App geöffnet ist. Wenn du `cove call` im Terminal verwendest, fragt Cove auch einmal, ob Terminalprogramme auf deinen Standort zugreifen dürfen.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Wetter für einen festen Ort

Wenn du `latitude` und `longitude` angibst, können auch Skripte zur Widget-Aktualisierung und Kurzbefehle im Hintergrund Wetterdaten abrufen. Ohne Koordinaten verwenden die Aufrufe den aktuellen Standort. Dafür muss Cove im Vordergrund sein.

Ermittle die Koordinaten eines Ortes einmal mit `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Die Quelle angeben

Apple verlangt eine Quellenangabe für Wetterdaten. Zeige überall, wo du Wetterdaten darstellst, etwa in einem Widget, einer Mitteilung oder auf einer Seite, `attribution.serviceName` an und verlinke auf `attribution.legalPageURL`.

## Routen

`pim.map.getDirections` liefert eine Route mit Entfernung in Metern, Reisezeit in Sekunden und den einzelnen Weganweisungen.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Ohne `origin` beginnt die Route am aktuellen Standort. Dafür muss Cove geöffnet sein. Routen mit öffentlichen Verkehrsmitteln enthalten oft Zeitangaben, aber keine einzelnen Weganweisungen.

## Mögliche Probleme

- `needs-foreground` tritt auf, wenn etwa ein Widget oder ein Kurzbefehl im Hintergrund den aktuellen Standort abfragt. Übergib stattdessen `latitude` und `longitude`.
- `permission-denied` bedeutet, dass der Standortzugriff deaktiviert ist. Aktiviere ihn unter „Einstellungen › Apps › Cove › Standort“.
- `capability-unavailable` bedeutet, dass der Wetterdienst mit dieser App-Version oder auf diesem Gerät nicht erreichbar ist.
- `native-error` oder `timeout` deutet auf eine fehlende Internetverbindung hin oder darauf, dass Apples Dienst nicht geantwortet hat. Versuche es später erneut.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Nächste Schritte

- Probiere `where_am_i.py` aus dem Ordner `cove-sdk` in den Cove-Beispielen aus. Es ruft Standort, Adresse, Orte in der Nähe und Wetterdaten ab und fängt Fehler bei jeder Abfrage ab.
- Zeige die Temperatur in einem Widget an. [Ein Trink-Widget mit Taste](water-widget.md) erklärt Layouts und Aktualisierungsskripte.
- Ergänze deine [Termine am Morgen](morning-agenda.md) um das Wetter.
- Alle Methoden für Standort und Karten findest du in der [pim-Referenz](../reference/pim.md#pim.location.getCurrent).

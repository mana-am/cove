# Τοποθεσία, καιρός και κοντινά μέρη

Η `pim.location.getCurrent` βρίσκει τη θέση της συσκευής και η `pim.location.reverseGeocode` τη μετατρέπει σε διεύθυνση. Οι `pim.weather.getCurrent` και `pim.weather.getDaily` δίνουν στοιχεία από τον Καιρό της Apple για τη θέση αυτή, ενώ η `pim.map.search` βρίσκει κοντινά μέρη.

## Τι θα φτιάξεις

Ένα σενάριο που εμφανίζει «Βροχή, 12 °C στη Χανγκτσόου», την πρόγνωση για τις επόμενες τρεις ημέρες και τις τρεις πιο κοντινές καφετέριες. Στη συνέχεια σου προτείνει να ανοίξεις την πρώτη στους Χάρτες.

## Τι χρειάζεσαι

- Το Cove ανοιχτό στην οθόνη. Η τρέχουσα τοποθεσία είναι διαθέσιμη μόνο όσο το Cove είναι ανοιχτό.
- Πρόσβαση στην τοποθεσία. Το Cove ζητά άδεια την πρώτη φορά.
- Σύνδεση στο διαδίκτυο για διευθύνσεις, καιρό και κοντινά μέρη.

<a id="in-python"></a>

## Το σενάριο σε Python

Αποθήκευσέ το ως `Scripts/weather.py`.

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

- Η `get_current` επιστρέφει `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Το `precise` είναι false όταν έχεις επιτρέψει μόνο την κατά προσέγγιση τοποθεσία.
- Το `accuracy="hundredMeters"` είναι πιο γρήγορο από την προεπιλογή `best` και αρκεί για τον καιρό.
- Η θερμοκρασία δίνεται σε °C και η ταχύτητα του ανέμου σε km/h. Αν χρειάζεσαι άλλες μονάδες, κάνε τη μετατροπή στο σενάριο. Το `cove.device.locale.get_all()["measurementSystem"]` δείχνει ποιο σύστημα μονάδων προτιμά ο χρήστης.

<a id="in-node"></a>

## Το σενάριο σε Node

Αποθήκευσέ το ως `Scripts/weather.mjs`.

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

## Εκτέλεση

Άγγιξε «Εκτέλεση» ή πληκτρολόγησε την παρακάτω εντολή στο τερματικό.

```sh
python3 Scripts/weather.py
```

Το Cove ζητά άδεια να χρησιμοποιεί την τοποθεσία σου όσο είναι ανοιχτό. Στο τερματικό, η `cove call` ζητά επίσης μία φορά άδεια χρήσης της τοποθεσίας από προγράμματα του τερματικού.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Καιρός για συγκεκριμένο μέρος

Με `latitude` και `longitude`, οι κλήσεις για τον καιρό λειτουργούν χωρίς τη θέση της συσκευής, ακόμα και από σενάριο ανανέωσης widget ή από συντόμευση στο παρασκήνιο. Χωρίς αυτές τις παραμέτρους χρησιμοποιούν την τρέχουσα θέση και χρειάζονται το Cove ανοιχτό στην οθόνη.

Βρες μία φορά τις συντεταγμένες του μέρους με την `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Εμφάνιση της πηγής

Η Apple ζητά από τις εφαρμογές να αναφέρουν την πηγή των δεδομένων καιρού. Όπου εμφανίζεις αυτά τα δεδομένα, σε widget, γνωστοποίηση ή σελίδα, εμφάνισε το `attribution.serviceName` και βάλε σύνδεσμο προς το `attribution.legalPageURL`.

## Οδηγίες διαδρομής

Η `pim.map.getDirections` επιστρέφει τη διαδρομή με την απόσταση σε μέτρα, τον χρόνο μετακίνησης σε δευτερόλεπτα και τα βήματα.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Χωρίς `origin`, η διαδρομή ξεκινά από την τρέχουσα θέση, οπότε το Cove πρέπει να είναι ανοιχτό. Οι διαδρομές με μέσα μαζικής μεταφοράς συχνά δίνουν χρόνους χωρίς αναλυτικά βήματα.

## Τι μπορεί να πάει στραβά

- `needs-foreground` — Ζητήθηκε η τρέχουσα τοποθεσία ενώ το Cove δεν ήταν στην οθόνη, π.χ. από widget ή συντόμευση στο παρασκήνιο. Δώσε `latitude` και `longitude`.
- `permission-denied` — Η πρόσβαση στην τοποθεσία είναι απενεργοποιημένη. Ενεργοποίησέ τη στις Ρυθμίσεις › Εφαρμογές › Cove › Τοποθεσία.
- `capability-unavailable` — Η υπηρεσία καιρού δεν είναι προσβάσιμη από αυτή την έκδοση ή συσκευή.
- `native-error` ή `timeout` — Δεν υπάρχει σύνδεση ή η υπηρεσία της Apple δεν απάντησε. Δοκίμασε ξανά αργότερα.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Επόμενα βήματα

- Έτοιμο παράδειγμα: το `where_am_i.py` στον φάκελο `cove-sdk` των παραδειγμάτων του Cove βρίσκει θέση, διεύθυνση, κοντινά μέρη και καιρό και χειρίζεται τυχόν αποτυχία σε κάθε βήμα.
- Βάλε τη θερμοκρασία σε widget. Ο οδηγός [Ένα widget καταγραφής νερού με κουμπί](water-widget.md) δείχνει πώς λειτουργούν οι διατάξεις και τα σενάρια ανανέωσης.
- Πρόσθεσε τον καιρό στον οδηγό [Η μέρα σου σε μία πρωινή γνωστοποίηση](morning-agenda.md).
- Όλες οι μέθοδοι τοποθεσίας και χαρτών βρίσκονται στην [Τεκμηρίωση του pim](../reference/pim.md#pim.location.getCurrent).

# Localisation, météo et lieux à proximité

`pim.location.getCurrent` indique la position de l’appareil. `pim.location.reverseGeocode` la convertit en adresse. `pim.weather.getCurrent` et `pim.weather.getDaily` fournissent les données météo d’Apple pour cette position et `pim.map.search` trouve les lieux à proximité.

## Ce que vous allez créer

Un script qui affiche « Pluie, 12 °C à Hangzhou », les prévisions des trois prochains jours et les trois cafés les plus proches. Il propose ensuite d’ouvrir le premier dans Plans.

## Ce qu’il vous faut

- Cove ouvert à l’écran pour lire la position actuelle.
- L’accès à la localisation. Cove le demande au premier appel.
- Une connexion Internet pour les adresses, la météo et les lieux.

<a id="in-python"></a>

## Le script en Python

Enregistrez-le sous `Scripts/weather.py`.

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

- `get_current` renvoie `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. `precise` vaut faux si vous avez autorisé uniquement une localisation approximative.
- `accuracy="hundredMeters"` est plus rapide que la valeur par défaut `best` et suffit pour la météo.
- Les températures sont en °C et la vitesse du vent en km/h. Convertissez-les au besoin. `cove.device.locale.get_all()["measurementSystem"]` indique le système d’unités préféré de l’utilisateur.

<a id="in-node"></a>

## Le script en Node

Enregistrez-le sous `Scripts/weather.mjs`.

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

## Exécuter le script

Touchez Exécuter ou saisissez cette commande dans le terminal.

```sh
python3 Scripts/weather.py
```

Cove vous demande s’il peut accéder à votre position lorsqu’il est ouvert. Depuis le terminal, `cove call` vous demande aussi une fois si les programmes du terminal peuvent y accéder.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Consulter la météo d’un lieu fixe

Avec `latitude` et `longitude`, les appels météo utilisent les coordonnées fournies. Un script d’actualisation de widget ou un raccourci en arrière-plan peut ainsi les utiliser. Si vous omettez les coordonnées, les appels utilisent la position actuelle et Cove doit être à l’écran.

Relevez une fois les coordonnées du lieu avec `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Indiquer la source

Apple exige que les apps indiquent la source des données météo. Chaque fois que vous affichez ces données dans un widget, une notification ou une page, affichez `attribution.serviceName` et ajoutez un lien vers `attribution.legalPageURL`.

## Calculer un itinéraire

`pim.map.getDirections` renvoie un itinéraire avec la distance en mètres, la durée du trajet en secondes et les étapes.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Sans `origin`, le point de départ est la position actuelle. Cove doit donc être ouvert. Pour les trajets en transports en commun, la durée est souvent disponible sans le détail des étapes.

## En cas de problème

- `needs-foreground` indique que la position actuelle a été demandée alors que Cove était hors écran, par exemple depuis un widget ou un raccourci en arrière-plan. Fournissez `latitude` et `longitude`.
- `permission-denied` indique que l’accès à la localisation est désactivé. Activez-le dans Réglages › Apps › Cove › Position.
- `capability-unavailable` indique que le service météo est inaccessible depuis cette version de Cove ou cet appareil.
- `native-error` ou `timeout` indique que la connexion est indisponible ou que le service d’Apple n’a pas répondu. Réessayez plus tard.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Pour aller plus loin

- Retrouvez `where_am_i.py` prêt à l’emploi dans le dossier `cove-sdk` des exemples de Cove. Il gère les erreurs séparément pour la position, l’adresse, les lieux à proximité et la météo.
- Pour afficher la température dans un widget, consultez [Un widget de suivi de l’hydratation avec un bouton](water-widget.md), qui explique la mise en page et les scripts d’actualisation.
- Ajoutez la météo à [Votre programme du jour dans une notification](morning-agenda.md).
- Retrouvez toutes les méthodes de localisation et de cartographie dans la [référence de pim](../reference/pim.md#pim.location.getCurrent).

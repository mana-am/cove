# Posizione, meteo e luoghi nelle vicinanze

`pim.location.getCurrent` rileva la posizione del dispositivo, `pim.location.reverseGeocode` la converte in un indirizzo, `pim.weather.getCurrent` e `pim.weather.getDaily` restituiscono i dati di Meteo di Apple per quella posizione e `pim.map.search` trova luoghi nelle vicinanze.

## Cosa realizzerai

Uno script che stampa «Pioggia, 12 °C a Hangzhou», le previsioni per i prossimi tre giorni e i tre bar più vicini. Poi ti propone di aprire il primo in Mappe.

## Cosa ti serve

- Cove aperto sullo schermo, perché la posizione attuale è disponibile solo in primo piano.
- Il permesso di accedere alla posizione. Cove te lo chiede al primo utilizzo.
- Una connessione di rete per indirizzi, meteo e luoghi.

<a id="in-python"></a>

## Lo script in Python

Salvalo come `Scripts/weather.py`.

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

- `get_current` restituisce `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. `precise` vale false se hai consentito solo l’accesso alla posizione approssimativa.
- `accuracy="hundredMeters"` è più veloce del valore predefinito `best` e offre una precisione sufficiente per il meteo.
- Le temperature sono in °C e la velocità del vento è in km/h. Se ti servono altre unità, puoi convertirle nello script. `cove.device.locale.get_all()["measurementSystem"]` indica il sistema di misura preferito dall’utente.

<a id="in-node"></a>

## Lo script in Node

Salvalo come `Scripts/weather.mjs`.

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

## Esegui lo script

Tocca Esegui oppure digita nel terminale:

```sh
python3 Scripts/weather.py
```

Cove chiede se può usare la tua posizione mentre è aperto. Dal terminale, anche `cove call` chiede una sola volta se i programmi del terminale possono accedere alla posizione.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Meteo per un luogo specifico

Passando `latitude` e `longitude`, le chiamate al meteo possono funzionare anche da uno script di aggiornamento di un widget o da un comando rapido in background. Se ometti le coordinate, usano la posizione attuale, che richiede Cove aperto sullo schermo.

Ricava le coordinate del luogo una volta sola con `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Indica la fonte

Apple richiede alle app di indicare la fonte dei dati meteo. Ogni volta che mostri questi dati in un widget, una notifica o una pagina, visualizza `attribution.serviceName` e includi un link a `attribution.legalPageURL`.

## Indicazioni stradali

`pim.map.getDirections` restituisce un itinerario con la distanza in metri, il tempo di percorrenza in secondi e le indicazioni per ogni tratto.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Se ometti `origin`, l’itinerario parte dalla posizione attuale e Cove deve essere aperto. Gli itinerari con i mezzi pubblici spesso riportano i tempi di percorrenza senza le indicazioni per i singoli tratti.

## Cosa può andare storto

- `needs-foreground` indica che la posizione attuale è stata richiesta mentre Cove era in background, ad esempio da un widget o da un comando rapido. Passa `latitude` e `longitude`.
- `permission-denied` indica che l’accesso alla posizione è disattivato. Attivalo in Impostazioni › App › Cove › Posizione.
- `capability-unavailable` indica che il servizio meteo è irraggiungibile da questa versione o da questo dispositivo.
- `native-error` o `timeout` indicano che manca la connessione oppure che il servizio Apple non ha risposto. Riprova più tardi.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Passi successivi

- Prova `where_am_i.py`, pronto da eseguire nella cartella `cove-sdk` degli esempi di Cove. Mostra posizione, indirizzo, luoghi vicini e meteo e gestisce gli errori di ogni operazione.
- Mostra la temperatura in un widget. La guida a [un widget con un pulsante per tenere il conto dei bicchieri d’acqua](water-widget.md) spiega come funzionano i layout e gli script di aggiornamento.
- Aggiungi il meteo al [riepilogo della giornata in una notifica al mattino](morning-agenda.md).
- Scopri tutti i metodi per la posizione e le mappe nella [documentazione di pim](../reference/pim.md#pim.location.getCurrent).

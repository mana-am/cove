# Sijainti, sää ja lähikohteet

`pim.location.getCurrent` kertoo laitteen sijainnin ja `pim.location.reverseGeocode` muuntaa sen osoitteeksi. `pim.weather.getCurrent` ja `pim.weather.getDaily` hakevat sijainnin säätiedot Applen Sää-palvelusta, ja `pim.map.search` etsii paikkoja lähistöltä.

## Mitä teet

Teet skriptin, joka tulostaa esimerkiksi ”Sadetta, 12 °C, Hangzhou”, kolmen seuraavan päivän sään ja kolme lähintä kahvilaa. Lopuksi skripti tarjoaa mahdollisuuden avata ensimmäisen kahvilan Kartoissa.

## Mitä tarvitset

- Coven näkyviin näytölle. Nykyisen sijainnin voi lukea vain Coven ollessa auki.
- Sijainnin käyttöoikeuden. Cove pyytää sitä ensimmäisellä kerralla.
- Verkkoyhteyden osoitteita, säätä ja paikkahakua varten.

<a id="in-python"></a>

## Skripti Pythonilla

Tallenna tiedostoksi `Scripts/weather.py`.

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

- `get_current` palauttaa kentät `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. `precise` on false, jos olet sallinut vain likimääräisen sijainnin.
- `accuracy="hundredMeters"` on oletusta `best` nopeampi ja riittää säätietoihin.
- Lämpötila annetaan celsiusasteina (°C) ja tuulen nopeus kilometreinä tunnissa (km/h). Muunna yksiköt tarvittaessa itse. Käyttäjän suosima mittajärjestelmä selviää kutsulla `cove.device.locale.get_all()["measurementSystem"]`.

<a id="in-node"></a>

## Skripti Nodella

Tallenna tiedostoksi `Scripts/weather.mjs`.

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

## Aja skripti

Napauta Suorita tai kirjoita päätteeseen seuraava komento.

```sh
python3 Scripts/weather.py
```

Cove kysyy, saako se käyttää sijaintiasi ollessaan auki. Päätteessä `cove call` pyytää lisäksi kerran luvan sille, että pääteohjelmat saavat käyttää sijaintiasi.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Tietyn paikan sää

Kun annat parametrit `latitude` ja `longitude`, säämetodit toimivat laitteen sijainnista riippumatta myös widgetin päivitysskriptissä tai taustalla ajettavassa pikakomennossa. Jos jätät koordinaatit antamatta, metodit käyttävät nykyistä sijaintia ja Cove pitää avata näkyviin.

Selvitä paikan koordinaatit kerran metodilla `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Näytä tietolähde

Apple edellyttää, että apit ilmoittavat säätiedon lähteen. Kun näytät säätietoja widgetissä, ilmoituksessa tai sivulla, näytä `attribution.serviceName` ja lisää linkki osoitteeseen `attribution.legalPageURL`.

## Reittiohjeet

`pim.map.getDirections` palauttaa reitin pituuden metreinä, matka-ajan sekunteina ja reitin vaiheet.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Jos `origin` puuttuu, reitti alkaa nykyisestä sijainnista ja Coven on oltava auki. Joukkoliikennereiteille palautuu usein vain ajat.

## Mahdolliset virheet

- `needs-foreground`: Sijaintia pyydettiin Coven ollessa poissa näytöltä esimerkiksi widgetissä tai taustalla ajettavassa pikakomennossa. Anna parametrit `latitude` ja `longitude`.
- `permission-denied`: Sijainnin käyttöoikeus on pois päältä. Salli sijainnin käyttö kohdassa Asetukset › Apit › Cove › Sijainti.
- `capability-unavailable`: Sääpalvelua ei voi käyttää tällä versiolla tai laitteella.
- `native-error` tai `timeout`: Verkkoyhteys puuttuu tai Applen palvelu ei vastannut. Yritä myöhemmin uudelleen.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Seuraavaksi

- Ajovalmis `where_am_i.py` löytyy Coven esimerkkien kansiosta `cove-sdk`. Se hakee sijainnin, osoitteen, lähikohteet ja sään sekä käsittelee kunkin haun virheet.
- Näytä lämpötila widgetissä. [Vesilasien laskuri painikkeella](water-widget.md) näyttää, miten asettelut ja päivitysskriptit toimivat.
- Lisää sää [aamun kalenteri-ilmoitukseen](morning-agenda.md).
- Katso kaikki sijainti- ja karttametodit [pim-rajapintakuvauksesta](../reference/pim.md#pim.location.getCurrent).

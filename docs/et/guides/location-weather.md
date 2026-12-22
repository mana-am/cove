# Asukoht, ilm ja läheduses olevad kohad

`pim.location.getCurrent` leiab seadme asukoha, `pim.location.reverseGeocode` teisendab selle aadressiks, `pim.weather.getCurrent` ja `pim.weather.getDaily` annavad Apple’i ilmaandmed ning `pim.map.search` leiab ümbruskonnas olevaid kohti.

## Mida lood

Skript kuvab näiteks „Hangzhous sajab vihma, 12 °C“, järgmise kolme päeva prognoosi ja kolm lähimat kohvikut. Seejärel pakub skript võimalust avada esimene kohvik rakenduses Maps.

## Mida vajad

- Hoia Cove ekraanil avatuna. Praeguse asukoha saab tuvastada ainult siis, kui Cove on avatud.
- Asukohaluba. Cove küsib seda esimesel korral.
- Võrguühendus aadresside, ilmaandmete ja kohtade leidmiseks.

<a id="in-python"></a>

## Skript Pythonis

Salvesta see failina `Scripts/weather.py`.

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

- `get_current` tagastab `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Kui lubasid kasutada ainult ligikaudset asukohta, on `precise` väär.
- `accuracy="hundredMeters"` on vaikeväärtusest `best` kiirem ja ilmaandmete jaoks piisavalt täpne.
- Temperatuur on kraadides Celsiuse järgi ja tuule kiirus kilomeetrites tunnis. Vajaduse korral teisenda ühikud ise. Kasutaja eelistuse saad teada avaldisega `cove.device.locale.get_all()["measurementSystem"]`.

<a id="in-node"></a>

## Skript Node’is

Salvesta see failina `Scripts/weather.mjs`.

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

## Käivitamine

Puuduta nuppu Käivita või sisesta terminalis järgmine käsk:

```sh
python3 Scripts/weather.py
```

Cove küsib, kas tohib avatuna sinu asukohta kasutada. Kui kasutad terminalis käsku `cove call`, küsib Cove ka ühekordselt, kas terminaliprogrammid tohivad sinu asukohta kasutada:

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Ilm kindlas kohas

Kui annad parameetrid `latitude` ja `longitude`, saab ilmaandmeid küsida seadme asukohata. Nii töötab päring ka vidina värskendusskriptis või taustal käivitatavas otsetees. Kui jätad need parameetrid välja, kasutatakse praegust asukohta ja Cove peab olema ekraanil avatud.

Koha koordinaadid leiad ühekordse päringuga `pim.location.geocode`:

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Allikale viitamine

Apple nõuab, et rakendused näitaksid ilmaandmete allikat. Kõikjal, kus kuvad ilmaandmeid (vidinas, teavituses või lehel), näita väärtust `attribution.serviceName` ja lisa link aadressile `attribution.legalPageURL`.

## Teekonnajuhised

`pim.map.getDirections` tagastab marsruudi koos vahemaa (meetrites), sõiduaja (sekundites) ja teekonnajuhistega.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Kui jätad parameetri `origin` välja, algab marsruut praegusest asukohast ja Cove peab olema avatud. Ühistranspordimarsruutidel on sageli kellaajad, kuid üksikasjalikud juhised võivad puududa.

## Kui midagi läheb valesti

- `needs-foreground` tekib, kui praegust asukohta küsitakse ajal, mil Cove pole ekraanil (näiteks vidinast või taustal töötavast otseteest). Anna sel juhul parameetrid `latitude` ja `longitude`.
- `permission-denied` tähendab, et asukohaluba on välja lülitatud. Lülita see sisse menüüs Seaded › Rakendused › Cove › Asukoht.
- `capability-unavailable` tähendab, et selles rakenduse järgus või seadmes pole ilmateenus kättesaadav.
- `native-error` või `timeout` tähendab, et võrguühendus puudub või Apple’i teenus ei vastanud. Proovi hiljem uuesti.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Järgmised sammud

- Cove näidete kaustas `cove-sdk` leiad käivitusvalmis faili `where_am_i.py`. See näitab asukohta, aadressi, läheduses olevaid kohti ja ilma ning käsitleb iga päringu tõrkeid eraldi.
- Temperatuuri kuvamiseks vidinas vaata juhendit [Nupuga veejoomise vidin](water-widget.md), mis selgitab paigutusi ja värskendusskripte.
- Lisa ilm juhendis [Sinu päev ühes hommikuses teavituses](morning-agenda.md) loodavale teavitusele.
- Kõik asukoha- ja kaardimeetodid leiad [pim-mooduli teatmikust](../reference/pim.md#pim.location.getCurrent).

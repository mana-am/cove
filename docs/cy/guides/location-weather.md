# Lleoliad, y tywydd a lleoedd cyfagos

Mae `pim.location.getCurrent` yn dweud ble mae'r ddyfais, ac mae `pim.location.reverseGeocode` yn trosi'r lleoliad yn gyfeiriad. Mae `pim.weather.getCurrent` a `pim.weather.getDaily` yn rhoi tywydd Apple ar gyfer y lleoliad, ac mae `pim.map.search` yn dod o hyd i leoedd cyfagos.

## Beth fyddi di'n ei greu

Sgript sy'n argraffu “Glawog, 12 °C yn Hangzhou”, rhagolygon y tridiau nesaf a'r tair siop goffi agosaf. Yna mae'n cynnig agor y siop gyntaf yn Maps.

## Beth sydd ei angen

- Cove ar agor ar y sgrin. Dim ond tra bo Cove ar agor y gellir darllen y lleoliad presennol.
- Caniatâd i gael y lleoliad. Mae Cove yn gofyn y tro cyntaf.
- Cysylltiad rhwydwaith i gael cyfeiriadau, y tywydd a lleoedd cyfagos.

<a id="in-python"></a>

## Y sgript yn Python

Cadwa hi fel `Scripts/weather.py`.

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

- Mae `get_current` yn dychwelyd `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Mae `precise` yn anwir os mai dim ond caniatâd i ddefnyddio lleoliad bras a roddaist ti.
- Mae `accuracy="hundredMeters"` yn gyflymach na'r gosodiad diofyn, `best`, ac yn ddigon manwl ar gyfer y tywydd.
- Mae'r tymheredd mewn °C a chyflymder y gwynt mewn km/h. Os oes angen unedau eraill arnat ti, trosia'r gwerthoedd dy hun. Mae `cove.device.locale.get_all()["measurementSystem"]` yn dweud pa system fesur sydd orau gan y defnyddiwr.

<a id="in-node"></a>

## Y sgript yn Node

Cadwa hi fel `Scripts/weather.mjs`.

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

## Rhedeg y sgript

Tapia Run neu deipia hyn yn y derfynell:

```sh
python3 Scripts/weather.py
```

Mae Cove yn gofyn a gaiff ddefnyddio dy leoliad tra bydd ar agor. Yn y derfynell, mae `cove call` hefyd yn gofyn unwaith a gaiff rhaglenni'r derfynell ddefnyddio dy leoliad:

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Tywydd ar gyfer lle penodol

Os rhoddi di `latitude` a `longitude`, gall y galwadau tywydd weithio heb leoliad y ddyfais. Felly gall sgript adnewyddu teclyn neu lwybr byr sy'n rhedeg yn y cefndir eu defnyddio. Os hepgori di'r ddau baramedr, bydd y galwadau'n defnyddio'r lleoliad presennol, a bydd angen i Cove fod ar y sgrin.

Defnyddia `pim.location.geocode` unwaith i ganfod cyfesurynnau lle:

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Dangos y ffynhonnell

Mae Apple yn mynnu bod apiau'n dangos o ble daw'r tywydd. Ble bynnag rwyt ti'n dangos data tywydd, boed mewn teclyn, hysbysiad neu dudalen, dangosa `attribution.serviceName` a rho ddolen i `attribution.legalPageURL`.

## Cyfarwyddiadau teithio

Mae `pim.map.getDirections` yn dychwelyd llwybr gyda'r pellter mewn metrau, amser y daith mewn eiliadau a'r camau.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Heb `origin`, mae'r llwybr yn dechrau yn y lleoliad presennol, felly rhaid i Cove fod ar agor. Yn aml, amseroedd yn unig sydd ar gael ar gyfer llwybrau trafnidiaeth gyhoeddus.

## Beth all fynd o'i le

- `needs-foreground`. Gofynnwyd am y lleoliad presennol tra nad oedd Cove ar y sgrin, er enghraifft o declyn neu lwybr byr yn y cefndir. Rho `latitude` a `longitude` i'r alwad.
- `permission-denied`. Mae mynediad at leoliad wedi'i ddiffodd. Troa ef ymlaen yn Settings › Apps › Cove › Location.
- `capability-unavailable`. Ni ellir cyrraedd y gwasanaeth tywydd o'r fersiwn hon o'r ap neu o'r ddyfais hon.
- `native-error` neu `timeout`. Does dim cysylltiad rhwydwaith, neu ni wnaeth gwasanaeth Apple ymateb. Rho gynnig arall arni'n nes ymlaen.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Camau nesaf

- I gael fersiwn sy'n barod i'w rhedeg, defnyddia `where_am_i.py` yn ffolder `cove-sdk` yn Examples Cove. Mae'n cael lleoliad, cyfeiriad, lleoedd cyfagos a'r tywydd, ac yn trin gwallau ar wahân ar gyfer pob un.
- I roi'r tymheredd mewn teclyn, gweler sut mae cynlluniau a sgriptiau adnewyddu'n gweithio yn [Teclyn dŵr â botwm](water-widget.md).
- Ychwanega'r tywydd at [Dy ddiwrnod mewn un hysbysiad boreol](morning-agenda.md).
- Mae [cyfeirnod pim](../reference/pim.md#pim.location.getCurrent) yn rhestru'r holl ddulliau ar gyfer lleoliadau a mapiau.

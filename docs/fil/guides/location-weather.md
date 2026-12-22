# Lokasyon, lagay ng panahon at mga lugar sa paligid

Ibinibigay ng `pim.location.getCurrent` ang lokasyon ng device at kinukuha ng `pim.location.reverseGeocode` ang katumbas na address. Ibinibigay ng `pim.weather.getCurrent` at `pim.weather.getDaily` ang ulat ng Apple Weather para roon. Naghahanap naman ang `pim.map.search` ng mga lugar sa paligid.

## Ang gagawin mo

Gagawa ka ng script na magpi-print ng kasalukuyang lagay ng panahon (halimbawa, “Maulan, 12 °C sa Hangzhou”), ang forecast sa susunod na tatlong araw at ang tatlong pinakamalapit na kapihan. Pagkatapos, tatanungin ka nito kung gusto mong buksan ang unang kapihan sa Maps.

## Ang kailangan mo

- Cove na bukas sa screen para mabasa ang kasalukuyang lokasyon.
- Pahintulot na gamitin ang lokasyon. Hihingin ito ng Cove sa unang beses.
- Koneksyon sa internet para sa mga address, lagay ng panahon at mga lugar sa paligid.

<a id="in-python"></a>

## Ang script sa Python

I-save ito bilang `Scripts/weather.py`.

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

- Ibinabalik ng `get_current` ang `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. False ang `precise` kapag tinatayang lokasyon lang ang pinayagan mo.
- Mas mabilis ang `accuracy="hundredMeters"` kaysa sa default na `best` at sapat na ito para sa lagay ng panahon.
- Nasa °C ang temperatura at nasa km/h ang bilis ng hangin. I-convert ang mga ito kung kailangan mo ng ibang unit. Makikita ang gustong sistema ng pagsukat ng user sa `cove.device.locale.get_all()["measurementSystem"]`.

<a id="in-node"></a>

## Ang script sa Node

I-save ito bilang `Scripts/weather.mjs`.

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

## Patakbuhin ang script

I-tap ang Run o i-type ito sa terminal:

```sh
python3 Scripts/weather.py
```

Magtatanong ang Cove kung magagamit nito ang lokasyon mo habang bukas ito. Kapag ginamit mo ang `cove call` sa terminal, minsan din itong magtatanong kung papayagan mong gamitin ng mga program sa terminal ang lokasyon mo:

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Lagay ng panahon sa isang tiyak na lugar

Kapag ibinigay mo ang `latitude` at `longitude`, direktang magagamit ang mga coordinate para sa lagay ng panahon, pati ng script na nagre-refresh ng widget o ng shortcut sa background. Kapag walang ibinigay na coordinate, ginagamit ang kasalukuyang lokasyon, kaya kailangang bukas ang Cove sa screen.

Kunin nang minsanan ang mga coordinate ng lugar gamit ang `pim.location.geocode`:

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Ipakita ang pinagmulan ng ulat

Inaatasan ng Apple ang mga app na tukuyin ang pinagmulan ng ulat sa lagay ng panahon. Saanman mo ipakita ang datos na ito (sa widget, notification o pahina), ipakita ang `attribution.serviceName` at maglagay ng link sa `attribution.legalPageURL`.

## Mga direksyon

Ibinabalik ng `pim.map.getDirections` ang ruta, kasama ang distansya sa metro, tagal ng biyahe sa segundo at ang mga hakbang.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Kapag walang `origin`, magsisimula ang ruta sa kasalukuyang lokasyon, kaya kailangang bukas ang Cove. Madalas na mga oras lang ang kasama sa mga ruta ng pampublikong sasakyan.

## Mga posibleng problema

- `needs-foreground`. Hiningi ang kasalukuyang lokasyon habang wala sa screen ang Cove (halimbawa, mula sa widget o shortcut sa background). Ipasa ang `latitude` at `longitude`.
- `permission-denied`. Naka-off ang access sa lokasyon. I-on ito sa Settings › Apps › Cove › Location.
- `capability-unavailable`. Hindi maabot ang weather service mula sa build o device na ito.
- `native-error` o `timeout`. Walang koneksyon o walang tugon ang serbisyo ng Apple. Subukan ulit mamaya.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Mga susunod na hakbang

- Nasa folder na `cove-sdk` sa Examples ng Cove ang handa nang patakbuhing `where_am_i.py`. Kumukuha ito ng lokasyon, address, mga lugar sa paligid at lagay ng panahon, at maayos na hinahawakan ang mga error sa bawat isa.
- Para ilagay ang temperatura sa widget, tingnan sa [Widget sa pag-inom ng tubig na may button](water-widget.md) kung paano gumagana ang mga layout at script sa pag-refresh.
- Idagdag ang lagay ng panahon sa [Ang iskedyul mo sa isang notification tuwing umaga](morning-agenda.md).
- Tingnan ang lahat ng method para sa lokasyon at mapa sa [Sanggunian ng pim](../reference/pim.md#pim.location.getCurrent).

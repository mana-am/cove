# Staðsetning, veður og staðir í nágrenninu

`pim.location.getCurrent` finnur staðsetningu tækisins, `pim.location.reverseGeocode` flettir upp heimilisfangi út frá henni, `pim.weather.getCurrent` og `pim.weather.getDaily` sækja veður frá Apple fyrir staðinn og `pim.map.search` finnur staði í nágrenninu.

## Það sem þú býrð til

Skripta birtir „Rigning, 12 °C í Hangzhou“, spá fyrir næstu þrjá daga og þrjú næstu kaffihús. Síðan býðst hún til að opna fyrsta kaffihúsið í Kortum.

## Það sem þú þarft

- Cove opið á skjánum. Aðeins er hægt að lesa núverandi staðsetningu á meðan Cove er opið.
- Aðgang að staðsetningu. Cove biður um leyfi í fyrsta sinn.
- Nettengingu til að sækja heimilisföng, veður og staði.

<a id="in-python"></a>

## Skriptan í Python

Vistaðu hana sem `Scripts/weather.py`.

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

- `get_current` skilar `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Gildið `precise` er ósatt ef þú leyfðir aðeins nálgunarstaðsetningu.
- `accuracy="hundredMeters"` er fljótlegra en sjálfgefna gildið `best` og nægir fyrir veður.
- Hiti er í °C og vindhraði í km/klst. Ef þú þarft aðrar einingar sérðu um umbreytinguna. `cove.device.locale.get_all()["measurementSystem"]` segir hvaða mælieiningakerfi notandinn kýs.

<a id="in-node"></a>

## Skriptan í Node

Vistaðu hana sem `Scripts/weather.mjs`.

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

## Keyrðu skriptuna

Pikkaðu á Run eða sláðu eftirfarandi inn í terminalinn.

```sh
python3 Scripts/weather.py
```

Cove spyr hvort það megi nota staðsetninguna þína á meðan forritið er opið. Þegar þú notar `cove call` í terminalnum spyr Cove líka einu sinni hvort terminalforrit megi nota staðsetninguna þína.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Veður fyrir tiltekinn stað

Þegar þú gefur upp `latitude` og `longitude` geta uppfærsluskriptur græja og flýtileiðir í bakgrunni sótt veðrið án þess að lesa staðsetningu tækisins. Ef þessum gildum er sleppt er núverandi staðsetning notuð og þá þarf Cove að vera opið á skjánum.

Þú getur flett upp hnitum staðarins einu sinni með `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Tilgreindu heimildina

Apple krefst þess að forrit tilgreini hvaðan veðurgögnin koma. Hvar sem þú birtir veðurgögn, til dæmis í græju, tilkynningu eða á síðu, skaltu birta `attribution.serviceName` og tengja á `attribution.legalPageURL`.

## Leiðarlýsing

`pim.map.getDirections` skilar leið með vegalengd í metrum, ferðatíma í sekúndum og leiðbeiningum fyrir hvern áfanga.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Ef `origin` er sleppt hefst leiðin á núverandi staðsetningu og þá þarf Cove að vera opið. Leiðir með almenningssamgöngum innihalda oft tímasetningar en enga leiðarlýsingu.

## Ef eitthvað fer úrskeiðis

- `needs-foreground` kemur upp þegar beðið er um núverandi staðsetningu á meðan Cove er ekki á skjánum, til dæmis úr græju eða flýtileið í bakgrunni. Gefðu upp `latitude` og `longitude`.
- `permission-denied` þýðir að slökkt er á staðsetningaraðgangi. Kveiktu á honum í Settings › Apps › Cove › Location.
- `capability-unavailable` þýðir að þessi útgáfa eða þetta tæki nær ekki sambandi við veðurþjónustuna.
- `native-error` eða `timeout` kemur upp ef nettengingu vantar eða þjónusta Apple svarar ekki. Reyndu aftur síðar.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Næstu skref

- Þú getur keyrt `where_am_i.py` úr möppunni `cove-sdk` í dæmasafni Cove. Dæmið sækir staðsetningu, heimilisfang, staði í nágrenninu og veður og meðhöndlar villur í hverri uppflettingu.
- Til að birta hitastig í græju skaltu skoða [Vatnsgræju með hnappi](water-widget.md), sem sýnir hvernig útlit og uppfærsluskriptur virka.
- Bættu veðrinu við [Daginn þinn í einni morguntilkynningu](morning-agenda.md).
- Allar aðferðir fyrir staðsetningu og kort eru í [handbók fyrir pim](../reference/pim.md#pim.location.getCurrent).

# Atrašanās vieta, laikapstākļi un vietas tuvumā

`pim.location.getCurrent` nosaka ierīces atrašanās vietu, un `pim.location.reverseGeocode` pēc tās atrod adresi. `pim.weather.getCurrent` un `pim.weather.getDaily` iegūst Apple laikapstākļu datus šai vietai, un `pim.map.search` atrod vietas tuvumā.

## Ko izveidosi

Skripts izvada pašreizējos laikapstākļus, piemēram, “Handžou līst, 12 °C”, trīs nākamo dienu prognozi un trīs tuvākās kafejnīcas. Tad tas piedāvā atvērt pirmo kafejnīcu lietotnē Kartes.

## Kas vajadzīgs

- Ekrānā atvērta lietotne Cove. Pašreizējo atrašanās vietu var nolasīt tikai tad, kad Cove ir atvērta.
- Piekļuve atrašanās vietai. Cove lūdz atļauju pirmajā reizē.
- Interneta savienojums adrešu, laikapstākļu un tuvumā esošo vietu meklēšanai.

<a id="in-python"></a>

## Python skripts

Saglabā to kā `Scripts/weather.py`.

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

- `get_current` atgriež `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. Ja atļāvi noteikt tikai aptuvenu atrašanās vietu, `precise` vērtība ir false.
- `accuracy="hundredMeters"` darbojas ātrāk par noklusējuma iestatījumu `best` un ir pietiekami precīzs laikapstākļiem.
- Temperatūru norāda °C un vēja ātrumu km/h. Ja vajadzīgas citas mērvienības, pārrēķini tās. `cove.device.locale.get_all()["measurementSystem"]` norāda lietotāja izvēlēto mērvienību sistēmu.

<a id="in-node"></a>

## Node skripts

Saglabā to kā `Scripts/weather.mjs`.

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

## Palaid skriptu

Pieskaries Palaist vai terminālī ievadi šo komandu.

```sh
python3 Scripts/weather.py
```

Cove jautā, vai drīkst izmantot tavu atrašanās vietu, kamēr lietotne ir atvērta. Terminālī `cove call` arī vienreiz jautā, vai termināļa programmas drīkst izmantot atrašanās vietu.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Laikapstākļi noteiktā vietā

Ja norādi `latitude` un `longitude`, laikapstākļu metodēm nav vajadzīga ierīces atrašanās vieta. Tās var izmantot arī logrīka atsvaidzināšanas skripts vai fonā izpildīta saīsne. Ja koordinātas nenorādi, metodes izmanto pašreizējo atrašanās vietu, un Cove jābūt atvērtai ekrānā.

Atrodi vietas koordinātas ar `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Norādi datu avotu

Apple pieprasa lietotnēm norādīt laikapstākļu datu avotu. Visur, kur rādi laikapstākļu datus, piemēram, logrīkā, paziņojumā vai lapā, parādi `attribution.serviceName` un pievieno saiti uz `attribution.legalPageURL`.

## Maršruti

`pim.map.getDirections` atgriež maršrutu ar attālumu metros, ceļā pavadāmo laiku sekundēs un norādēm pa posmiem.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Ja `origin` nav norādīts, maršruts sākas pašreizējā atrašanās vietā, tāpēc Cove jābūt atvērtai. Sabiedriskā transporta maršrutos bieži ir norādīti laiki, bet trūkst detalizētu norāžu pa posmiem.

## Iespējamās problēmas

- `needs-foreground` nozīmē, ka pašreizējā atrašanās vieta pieprasīta, kamēr Cove nebija ekrānā, piemēram, no logrīka vai fonā izpildītas saīsnes. Norādi `latitude` un `longitude`.
- `permission-denied` nozīmē, ka piekļuve atrašanās vietai ir izslēgta. Ieslēdz to sadaļā Iestatījumi › Lietotnes › Cove › Atrašanās vieta.
- `capability-unavailable` nozīmē, ka no šīs lietotnes versijas vai ierīces laikapstākļu pakalpojums nav sasniedzams.
- `native-error` vai `timeout` nozīmē, ka nav interneta savienojuma vai Apple pakalpojums neatbildēja. Mēģini vēlāk.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Nākamie soļi

- Cove piemēru mapē `cove-sdk` atradīsi palaišanai gatavu skriptu `where_am_i.py`. Tas rāda atrašanās vietu, adresi, vietas tuvumā un laikapstākļus un katrā solī apstrādā kļūdas.
- Parādi temperatūru logrīkā. Izkārtojumu un atsvaidzināšanas skriptu darbību rāda [Ūdens uzskaites logrīks ar pogu](water-widget.md).
- Pievieno laikapstākļus rīta paziņojumam. [Tava diena vienā rīta paziņojumā](morning-agenda.md).
- Visas atrašanās vietas un karšu metodes. [pim uzziņas](../reference/pim.md#pim.location.getCurrent).

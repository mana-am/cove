# Mahali ulipo, hali ya hewa na maeneo ya karibu

`pim.location.getCurrent` hutambua kifaa kilipo na `pim.location.reverseGeocode` hubadili eneo hilo kuwa anwani. `pim.weather.getCurrent` na `pim.weather.getDaily` hutoa hali ya hewa ya eneo hilo kutoka Apple Weather, na `pim.map.search` hutafuta maeneo ya karibu.

## Utakachotengeneza

Skripti inayochapisha “Mvua, 12 °C huko Hangzhou”, utabiri wa siku tatu zijazo na maduka matatu ya kahawa yaliyo karibu zaidi. Kisha itakuuliza kama ungependa kufungua duka la kwanza katika Maps.

## Unachohitaji

- Cove iwe wazi kwenye skrini ili iweze kusoma mahali ulipo sasa.
- Ruhusa ya kutumia mahali ulipo. Cove itaiomba mara ya kwanza.
- Muunganisho wa mtandao ili kupata anwani, hali ya hewa na maeneo ya karibu.

<a id="in-python"></a>

## Skripti ya Python

Ihifadhi kama `Scripts/weather.py`.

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

- `get_current` hurudisha `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. `precise` huwa false ikiwa uliruhusu kutumia makadirio ya mahali ulipo pekee.
- `accuracy="hundredMeters"` ni ya haraka kuliko chaguo la kawaida la `best` na ina usahihi wa kutosha kwa hali ya hewa.
- Halijoto ni katika °C na kasi ya upepo ni katika km/h. Badili vipimo mwenyewe ukihitaji vingine. `cove.device.locale.get_all()["measurementSystem"]` huonyesha mfumo wa vipimo anaopendelea mtumiaji.

<a id="in-node"></a>

## Skripti ya Node

Ihifadhi kama `Scripts/weather.mjs`.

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

## Endesha skripti

Gusa Run au andika amri hii kwenye terminal:

```sh
python3 Scripts/weather.py
```

Cove huomba ruhusa ya kutumia mahali ulipo ikiwa wazi. Ukitumia `cove call` kwenye terminal, Cove pia huuliza mara moja kama programu za terminal zinaweza kutumia mahali ulipo:

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Hali ya hewa ya mahali maalumu

Ukipitisha `latitude` na `longitude`, miito ya hali ya hewa hutumia eneo ulilotoa, hivyo skripti ya kusasisha wijeti au njia ya mkato inayoendeshwa chinichini inaweza kuitumia. Ukiacha vigezo hivyo, miito hutumia mahali kifaa kilipo sasa, ambako kunahitaji Cove iwe wazi kwenye skrini.

Pata viwianishi vya eneo mara moja kwa `pim.location.geocode`:

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Onyesha chanzo

Apple inahitaji programu zionyeshe chanzo cha taarifa za hali ya hewa. Popote unapoonyesha data hiyo, iwe kwenye wijeti, arifa au ukurasa, onyesha `attribution.serviceName` na uweke kiungo cha `attribution.legalPageURL`.

## Maelekezo ya safari

`pim.map.getDirections` hurudisha njia ya kufuata, umbali kwa mita, muda wa safari kwa sekunde na hatua za kufuata.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Ukiacha `origin`, safari huanzia mahali ulipo sasa, hivyo Cove lazima iwe wazi. Njia za usafiri wa umma mara nyingi hujumuisha muda pekee bila hatua za kufuata.

## Hitilafu zinazoweza kutokea

- `needs-foreground`: Skripti iliomba mahali ulipo wakati Cove haikuwa kwenye skrini, kwa mfano ilipoendeshwa kupitia wijeti au njia ya mkato ya chinichini. Pitisha `latitude` na `longitude`.
- `permission-denied`: Ruhusa ya kutumia mahali ulipo imezimwa. Iwashe katika Settings › Apps › Cove › Location.
- `capability-unavailable`: Huduma ya hali ya hewa haipatikani kutoka kwenye toleo hili au kifaa hiki.
- `native-error` au `timeout`: Mtandao haupatikani au huduma ya Apple haikujibu. Jaribu tena baadaye.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Hatua zinazofuata

- Skripti iliyo tayari kuendeshwa ni `where_am_i.py` katika folda ya `cove-sdk` ya Examples kwenye Cove. Inashughulikia mahali ulipo, anwani, maeneo ya karibu na hali ya hewa, na kila sehemu hushughulikia hitilafu bila kuvuruga nyingine.
- Weka halijoto kwenye wijeti. Mwongozo wa [Wijeti ya maji yenye kitufe](water-widget.md) unaonyesha jinsi mipangilio na skripti za kusasisha zinavyofanya kazi.
- Ongeza hali ya hewa katika [Ratiba yako katika arifa moja ya asubuhi](morning-agenda.md).
- Tazama mbinu zote za eneo na ramani katika [marejeo ya pim](../reference/pim.md#pim.location.getCurrent).

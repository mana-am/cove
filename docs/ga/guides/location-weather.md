# Suíomh, aimsir agus áiteanna in aice láimhe

Tugann `pim.location.getCurrent` suíomh an ghléis agus tiontaíonn `pim.location.reverseGeocode` ina sheoladh é. Faigheann `pim.weather.getCurrent` agus `pim.weather.getDaily` an aimsir ann ó Apple Weather, agus aimsíonn `pim.map.search` áiteanna sa chomharsanacht.

## An script a scríobhfaidh tú

Priontálfaidh an script “Báisteach, 12 °C in Hangzhou”, réamhaisnéis na dtrí lá amach romhainn agus na trí shiopa caife is gaire. Tabharfaidh sí rogha duit an chéad siopa a oscailt in Maps.

## A bhfuil uait

- Cove oscailte ar an scáileán. Ní léitear an suíomh reatha ach fad a bhíonn Cove oscailte.
- Rochtain ar do shuíomh. Iarrann Cove cead an chéad uair.
- Nasc líonra chun seoltaí, an aimsir agus áiteanna a fháil.

<a id="in-python"></a>

## An script in Python

Sábháil mar `Scripts/weather.py` í.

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

- Tugann `get_current` `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` ar ais. Bíonn `precise` bréagach má thug tú cead do neassuíomh amháin.
- Tá `accuracy="hundredMeters"` níos tapúla ná an réamhshocrú `best` agus sách cruinn don aimsir.
- Tugtar teocht in °C agus luas na gaoithe i km/h. Tiontaigh na luachanna más gá aonaid eile. Insíonn `cove.device.locale.get_all()["measurementSystem"]` duit cé na haonaid is fearr leis an úsáideoir.

<a id="in-node"></a>

## An script in Node

Sábháil mar `Scripts/weather.mjs` í.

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

## Rith an script

Tapáil Run nó clóscríobh an t-ordú seo sa teirminéal.

```sh
python3 Scripts/weather.py
```

Fiafraíonn Cove díot an bhfuil cead aige do shuíomh a úsáid fad a bhíonn sé oscailte. Sa teirminéal, fiafraíonn `cove call` díot uair amháin freisin an bhfuil cead ag cláir teirminéil do shuíomh a úsáid.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## An aimsir in áit ar leith

Nuair a thugann tú `latitude` agus `longitude` do na glaonna aimsire, is féidir iad a úsáid i script athnuachana giuirléide nó in aicearra a ritheann sa chúlra. Má fhágann tú ar lár iad, úsáidtear suíomh reatha an ghléis agus ní mór do Cove a bheith ar an scáileán.

Aimsigh comhordanáidí áite uair amháin le `pim.location.geocode`.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Taispeáin an fhoinse

Éilíonn Apple ar aipeanna foinse na haimsire a thaispeáint. Cibé áit a dtaispeánann tú sonraí aimsire, i ngiuirléid, i bhfógra nó ar leathanach, taispeáin `attribution.serviceName` agus nasc chuig `attribution.legalPageURL`.

## Treoracha slí

Tugann `pim.map.getDirections` bealach ar ais, leis an bhfad i méadair, an t-am taistil i soicindí agus céimeanna an bhealaigh.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Má fhágann tú `origin` ar lár, tosaíonn sé ag do shuíomh reatha agus caithfidh Cove a bheith oscailte. Is minic nach mbíonn ach amanna ar fáil do bhealaí iompair phoiblí.

## Cad is féidir dul amú?

- `needs-foreground` — Iarradh an suíomh reatha agus Cove as an scáileán, mar shampla ó ghiuirléid nó ó aicearra sa chúlra. Tabhair `latitude` agus `longitude` don ghlao ina áit.
- `permission-denied` — Tá rochtain ar do shuíomh múchta. Cuir ar siúl í in Settings › Apps › Cove › Location.
- `capability-unavailable` — Ní féidir an tseirbhís aimsire a bhaint amach ón leagan seo nó ón ngléas seo.
- `native-error` nó `timeout` — Níl nasc líonra ann nó níor fhreagair seirbhís Apple. Bain triail eile as ar ball.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Na chéad chéimeanna eile

- Tá leagan réidh le rith, `where_am_i.py`, san fhillteán `cove-sdk` i samplaí Cove. Faigheann sé an suíomh, an seoladh, áiteanna in aice láimhe agus an aimsir, agus déileálann sé le teip gach glao.
- Cuir an teocht i ngiuirléid. Léiríonn [Giuirléid uisce le cnaipe](water-widget.md) conas a oibríonn leaganacha amach agus scripteanna athnuachana.
- Cuir an aimsir le [Imeachtaí an lae in aon fhógra amháin ar maidin](morning-agenda.md).
- Féach ar gach modh suímh agus léarscáile sa [tagairt do pim](../reference/pim.md#pim.location.getCurrent).

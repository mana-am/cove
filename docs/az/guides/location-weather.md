# Məkan, hava və yaxınlıqdakı yerlər

`pim.location.getCurrent` cihazın yerini müəyyən edir, `pim.location.reverseGeocode` koordinatları ünvana çevirir, `pim.weather.getCurrent` və `pim.weather.getDaily` həmin yer üçün Apple Weather məlumatını qaytarır, `pim.map.search` isə yaxınlıqdakı məkanları tapır.

## Nə hazırlayacaqsınız

Skript «Hançjouda yağışlı, 12 °C» məlumatını, növbəti üç günün proqnozunu və ən yaxın üç qəhvəxananı çap edir. Sonra birinci qəhvəxananı Maps-də açmağı təklif edir.

## Nə lazımdır

- Cove ekranda açıq olmalıdır. Cari məkan yalnız Cove açıq olanda müəyyən edilir.
- Məkan icazəsi. Cove onu ilk dəfə istəyir.
- Ünvanlar, hava və məkanlar üçün şəbəkə bağlantısı.

<a id="in-python"></a>

## Python skripti

Faylı `Scripts/weather.py` adı ilə saxlayın.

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

- `get_current` `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` qaytarır. Yalnız təxmini məkana icazə vermisinizsə, `precise` dəyəri false olur.
- `accuracy="hundredMeters"` standart `best` seçimindən daha sürətlidir və hava məlumatı üçün kifayətdir.
- Temperatur °C, küləyin sürəti isə km/saat ilə verilir. Başqa vahidlər lazımdırsa, onları özünüz çevirin. `cove.device.locale.get_all()["measurementSystem"]` istifadəçinin üstünlük verdiyi ölçü sistemini göstərir.

<a id="in-node"></a>

## Node skripti

Faylı `Scripts/weather.mjs` adı ilə saxlayın.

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

## Skripti işə salın

«İşə sal» düyməsinə toxunun və ya terminalda bu əmri yazın:

```sh
python3 Scripts/weather.py
```

Cove açıq olduğu müddətdə məkanınızdan istifadə etmək üçün icazə istəyir. Terminaldan `cove call` işlətdikdə terminal proqramlarının məkanınızdan istifadə etməsinə icazə verib-vermədiyiniz də bir dəfə soruşulur:

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Konkret yer üçün hava məlumatı

`latitude` və `longitude` verildikdə hava metodlarına cihazın məkanı lazım olmur. Buna görə onları vidcetin yeniləmə skriptindən və ya arxa planda işləyən qısayoldan çağıra bilərsiniz. Koordinatlar verilmədikdə cari məkan istifadə olunur və bunun üçün Cove ekranda açıq olmalıdır.

Məkanın koordinatlarını `pim.location.geocode` ilə bir dəfə tapın:

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Mənbəni göstərin

Apple tətbiqlərdən hava məlumatının mənbəyini göstərməyi tələb edir. Hava məlumatını harada göstərirsinizsə (vidcetdə, bildirişdə və ya səhifədə), `attribution.serviceName` dəyərini göstərin və `attribution.legalPageURL` ünvanına keçid verin.

## Marşrut

`pim.map.getDirections` marşrutu qaytarır. Nəticəyə metrlə məsafə, saniyə ilə yol müddəti və marşrutun addımları daxildir.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` verilmədikdə marşrut cari məkandan başlayır, ona görə Cove açıq olmalıdır. İctimai nəqliyyat marşrutlarında çox vaxt yol müddəti göstərilir, addımlar isə verilmir.

## Mümkün problemlər

- `needs-foreground`: Cove ekranda olmayanda cari məkan istənilib (məsələn, vidcetdən və ya arxa plandakı qısayoldan). `latitude` və `longitude` ötürün.
- `permission-denied`: məkan icazəsi söndürülüb. Parametrlər › Tətbiqlər › Cove › Məkan bölməsində onu aktiv edin.
- `capability-unavailable`: bu versiyadan və ya cihazdan hava xidmətinə qoşulmaq olmur.
- `native-error` və ya `timeout`: şəbəkə bağlantısı yoxdur və ya Apple xidməti cavab verməyib. Daha sonra yenidən cəhd edin.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Növbəti addımlar

- Cove-un Nümunələr bölməsindəki `cove-sdk` qovluğunda hazır `where_am_i.py` skriptini sınayın. Skript məkanı, ünvanı, yaxınlıqdakı yerləri və hava məlumatını alır, hər hansı hissədə xəta olduqda isə onu idarə edir.
- Temperaturu vidcetdə göstərin. [Düyməli su vidceti](water-widget.md) tərtibatların və yeniləmə skriptlərinin necə işlədiyini göstərir.
- Hava məlumatını [Gününüz bir səhər bildirişində](morning-agenda.md) skriptinə əlavə edin.
- Bütün məkan və xəritə metodlarına baxın. [pim arayışı](../reference/pim.md#pim.location.getCurrent)

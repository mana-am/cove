# Konum, hava durumu ve yakındaki yerler

`pim.location.getCurrent` aygıtın konumunu verir, `pim.location.reverseGeocode` bu konumu adrese dönüştürür. `pim.weather.getCurrent` ve `pim.weather.getDaily` bu konum için Apple Hava Durumu verilerini getirir. `pim.map.search` ise yakındaki yerleri bulur.

## Ne yapacaksınız?

Betik “Hangzhou’da yağmurlu, 12 °C” gibi bir bilgi, önümüzdeki üç günün tahmini ve en yakın üç kahve dükkânını yazdırır. Ardından ilk dükkânı Harita’da açmayı önerir.

## Gerekenler

- Cove ekranda açık olmalıdır. Güncel konum yalnızca Cove açıkken okunur.
- Konum erişimi. Cove ilk seferde izin ister.
- Adresler, hava durumu ve yer aramaları için internet bağlantısı.

<a id="in-python"></a>

## Python betiği

`Scripts/weather.py` adıyla kaydedin.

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

- `get_current`, `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` değerini döndürür. Yalnızca yaklaşık konuma izin verdiyseniz `precise` değeri false olur.
- `accuracy="hundredMeters"`, varsayılan `best` seçeneğinden daha hızlıdır ve hava durumu için yeterlidir.
- Sıcaklıklar °C, rüzgâr hızı km/sa cinsindendir. Başka birimlere ihtiyacınız varsa dönüşümü kendiniz yapın. `cove.device.locale.get_all()["measurementSystem"]` kullanıcının tercih ettiği ölçü sistemini verir.

<a id="in-node"></a>

## Node betiği

`Scripts/weather.mjs` adıyla kaydedin.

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

## Çalıştırın

Çalıştır’a dokunun veya terminalde şu komutu girin.

```sh
python3 Scripts/weather.py
```

Cove, uygulama açıkken konumunuzu kullanıp kullanamayacağını sorar. Terminalden `cove call` kullandığınızda Cove ayrıca terminal programlarının konumunuzu kullanmasına izin verip vermediğinizi bir kez sorar.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Belirli bir yerin hava durumu

`latitude` ve `longitude` verdiğinizde hava durumu çağrıları aygıtın konumuna ihtiyaç duymadan çalışır. Böylece bunları bir araç takımının yenileme betiğinde veya arka planda çalışan bir kestirmede kullanabilirsiniz. Koordinatları vermezseniz güncel konum kullanılır ve Cove’un ekranda açık olması gerekir.

Bir yerin koordinatlarını `pim.location.geocode` ile bir kez bulun.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Kaynağı gösterin

Apple, uygulamaların hava durumu verilerinin kaynağını göstermesini şart koşar. Hava durumu verilerini gösterdiğiniz her yerde (araç takımında, bildirimde veya sayfada) `attribution.serviceName` değerini gösterin ve `attribution.legalPageURL` adresine bağlantı verin.

## Yol tarifi

`pim.map.getDirections` bir güzergâh döndürür. Sonuçta metre cinsinden mesafe, saniye cinsinden yolculuk süresi ve güzergâh adımları yer alır.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin` verilmezse rota güncel konumdan başlar, bu yüzden Cove açık olmalıdır. Toplu taşıma rotaları çoğu zaman süre bilgisi içerir ancak adım içermez.

## Karşılaşabileceğiniz sorunlar

- `needs-foreground`, Cove ekranda açık değilken (örneğin bir araç takımından veya arka plandaki kestirmeden) güncel konum istendiğinde görülür. Bunun yerine `latitude` ve `longitude` değerlerini verin.
- `permission-denied`, konum erişimi kapalıyken görülür. Ayarlar › Uygulamalar › Cove › Konum bölümünden erişimi açın.
- `capability-unavailable`, bu sürümden veya aygıttan hava durumu hizmetine erişilemediğini gösterir.
- `native-error` veya `timeout`, ağ bağlantısı olmadığında ya da Apple’ın hizmeti yanıt vermediğinde görülür. Daha sonra yeniden deneyin.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Sonraki adımlar

- Cove’un Örnekler bölümündeki `cove-sdk` klasöründe çalıştırmaya hazır `where_am_i.py` dosyasını bulabilirsiniz. Betik konum, adres, yakındaki yerler ve hava durumu bilgilerini alır ve her işlemde oluşabilecek hatayı ele alır.
- Sıcaklığı bir araç takımında gösterin. Yerleşimlerin ve yenileme betiklerinin nasıl çalıştığını öğrenin. [Düğmeli su takibi araç takımı](water-widget.md)
- Sabah bildiriminize hava durumunu ekleyin. [Gününüz tek bir sabah bildiriminde](morning-agenda.md)
- Tüm konum ve harita yöntemlerine göz atın. [pim başvuru kılavuzu](../reference/pim.md#pim.location.getCurrent)

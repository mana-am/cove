# 現在地、天気、近くのお店

`pim.location.getCurrent`で端末の現在地を取得し、`pim.location.reverseGeocode`で住所に変換できます。`pim.weather.getCurrent`と`pim.weather.getDaily`でその場所のAppleの天気情報を取得でき、`pim.map.search`で周辺の施設を探せます。

## 作るもの

「杭州は雨、12 °C」のような現在の天気、今後3日間の予報、近くのカフェ3軒を表示し、最初のカフェを「マップ」で開くか尋ねるスクリプトです。

## 必要なもの

- Coveを画面に表示した状態。現在地を取得できるのはCoveが開いている間だけです。
- 位置情報へのアクセス許可。初回にCoveが確認します。
- ネットワーク接続。住所、天気、周辺の施設を調べるために使います。

<a id="in-python"></a>

## Pythonのスクリプト

`Scripts/weather.py`として保存します。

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

- `get_current`は`{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`を返します。おおよその位置情報だけを許可している場合、`precise`はfalseです。
- `accuracy="hundredMeters"`はデフォルトの`best`より速く、天気を調べるには十分な精度です。
- 気温は°C、風速はkm/hです。別の単位が必要な場合はスクリプトで換算します。ユーザーが選んだ単位系は`cove.device.locale.get_all()["measurementSystem"]`で確認できます。

<a id="in-node"></a>

## Nodeのスクリプト

`Scripts/weather.mjs`として保存します。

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

## 実行する

「実行」をタップするか、ターミナルで次のコマンドを実行します。

```sh
python3 Scripts/weather.py
```

Coveの使用中に位置情報へのアクセスを許可するか、確認が表示されます。ターミナルから`cove call`を使う場合は、ターミナルのプログラムに位置情報へのアクセスを許可するかどうかも一度確認されます。

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## 決まった場所の天気を調べる

天気を取得するときに`latitude`と`longitude`を渡せば、端末の位置情報が不要になるため、ウィジェットの更新用スクリプトやバックグラウンドのショートカットでも使えます。座標を省略すると現在地を使うため、Coveを画面に表示しておく必要があります。

場所の座標は、`pim.location.geocode`で一度調べておけます。

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## 天気情報の出典を表示する

Appleでは、天気情報を表示するアプリに出典の明記を求めています。ウィジェット、通知、ページなどに天気情報を表示するときは、`attribution.serviceName`を表示し、`attribution.legalPageURL`へのリンクを付けます。

## 経路を調べる

`pim.map.getDirections`は、距離（メートル）、所要時間（秒）、区間ごとの案内を返します。

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin`を省略すると現在地が出発地点になるため、Coveを開いておく必要があります。公共交通機関の経路では、所要時間だけが返り、区間ごとの案内が含まれないことがあります。

## うまくいかないとき

- `needs-foreground`：ウィジェットやバックグラウンドのショートカットなど、Coveが画面に表示されていない状態で現在地を取得しようとしました。`latitude`と`longitude`を渡してください。
- `permission-denied`：位置情報へのアクセスがオフです。「設定」›「アプリ」›「Cove」›「位置情報」で有効にします。
- `capability-unavailable`：このビルドまたは端末から天気サービスに接続できません。
- `native-error`または`timeout`：ネットワーク接続がないか、Appleのサービスが応答しませんでした。時間をおいて試してください。

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## 次のステップ

- すぐに試せるスクリプトは、Coveのサンプルの`cove-sdk`フォルダにある`where_am_i.py`です。現在地、住所、周辺の施設、天気を取得し、それぞれ取得に失敗した場合にも対処します。
- ウィジェットに気温を表示するには、[ボタン付きの水分補給ウィジェット](water-widget.md)でレイアウトと更新用スクリプトの使い方を確認できます。
- [朝の通知で今日の予定を確認する](morning-agenda.md)スクリプトに天気を追加できます。
- 位置情報とマップの全メソッドは[pimリファレンス](../reference/pim.md#pim.location.getCurrent)で確認できます。

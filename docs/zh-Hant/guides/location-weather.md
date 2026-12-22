# 位置、天氣與附近地點

`pim.location.getCurrent` 會取得裝置位置，`pim.location.reverseGeocode` 會將位置轉成地址，`pim.weather.getCurrent` 和 `pim.weather.getDaily` 會取得該地點的 Apple 天氣資料，而 `pim.map.search` 會找出附近地點。

## 你會做出什麼

這支指令稿會印出「杭州，有雨，12 °C」、未來三天的預報，以及最近的三家咖啡店，最後詢問是否在「地圖」中開啟第一家店的位置。

## 開始前的準備

- 讓 Cove 顯示在畫面上。只有此時才能取得目前位置。
- 允許 Cove 存取位置。Cove 會在首次使用時詢問。
- 連上網路，以便查詢地址、天氣和地點。

<a id="in-python"></a>

## Python 指令稿

將檔案儲存為 `Scripts/weather.py`。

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

- `get_current` 會回傳 `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`。若只允許使用概略位置，`precise` 為 false。
- `accuracy="hundredMeters"` 比預設的 `best` 更快，精度足以查詢天氣。
- 溫度以 °C 表示，風速以 km/h 表示。若需要其他單位，可自行換算。`cove.device.locale.get_all()["measurementSystem"]` 會告訴你使用者偏好的度量衡制。

<a id="in-node"></a>

## Node 指令稿

將檔案儲存為 `Scripts/weather.mjs`。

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

## 執行指令稿

點一下「執行」，或在終端機輸入以下命令。

```sh
python3 Scripts/weather.py
```

Cove 會詢問是否允許在使用 App 期間取得你的位置。從終端機使用 `cove call` 時，Cove 也會詢問一次是否允許終端機程式使用你的位置。

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## 查詢固定地點的天氣

提供 `latitude` 和 `longitude` 後，天氣查詢就無須讀取裝置位置，因此可用於小工具的更新指令稿或在背景執行的捷徑。省略這兩個參數時，查詢會使用目前位置，Cove 必須顯示在畫面上。

用 `pim.location.geocode` 查出某個地點的座標，之後就能重複使用。

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## 標示資料來源

Apple 要求 App 標示天氣資料的來源。無論在小工具、通知或網頁顯示天氣資料，都要顯示 `attribution.serviceName`，並提供通往 `attribution.legalPageURL` 的連結。

## 查詢路線

`pim.map.getDirections` 會回傳路線，包括距離（公尺）、行程時間（秒）和各步驟。

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

省略 `origin` 時，會以目前位置為起點，因此 Cove 必須開啟。大眾運輸路線通常會提供時間，但沒有詳細步驟。

## 可能遇到的問題

- `needs-foreground`：要求取得目前位置時，Cove 未顯示在畫面上，例如從小工具或背景捷徑執行。可以直接傳入 `latitude` 和 `longitude`。
- `permission-denied`：位置存取已關閉。請到「設定」›「App」›「Cove」›「位置」開啟。
- `capability-unavailable`：目前的組建或裝置無法連上天氣服務。
- `native-error` 或 `timeout`：網路未連線，或 Apple 的服務沒有回應。請稍後再試。

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## 接著試試

- 可直接執行的版本：Cove 範例的 `cove-sdk` 檔案夾中有 `where_am_i.py`，會查詢位置、地址、附近地點和天氣，並分別處理各項查詢失敗的情況。
- 在小工具中顯示溫度：[有按鈕的喝水小工具](water-widget.md) 示範了版面配置和更新指令稿的用法。
- 把天氣加到 [一則晨間通知看完今日行程](morning-agenda.md)。
- 查閱所有定位和地圖方法：[pim 參考手冊](../reference/pim.md#pim.location.getCurrent)。

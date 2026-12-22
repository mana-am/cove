# 位置、天气和附近地点

`pim.location.getCurrent` 获取设备的位置，`pim.location.reverseGeocode` 将坐标转换成地址，`pim.weather.getCurrent` 和 `pim.weather.getDaily` 提供该位置的 Apple 天气数据，`pim.map.search` 则能找到附近的地点。

## 脚本能做什么

脚本会输出“杭州，下雨，12 °C”这样的当前天气、未来三天的预报，以及最近的三家咖啡店，然后问你是否要在“地图”中打开第一家。

## 开始之前

- 让 Cove 保持在屏幕上打开。只有这样才能读取当前位置。
- 开启定位权限。Cove 首次访问时会询问。
- 连接网络，以查询地址、天气和附近地点。

<a id="in-python"></a>

## Python 脚本

将脚本保存为 `Scripts/weather.py`。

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

- `get_current` 返回 `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`。如果只允许使用大致位置，`precise` 为假。
- `accuracy="hundredMeters"` 比默认的 `best` 更快，精度也足以查询天气。
- 温度单位为 °C，风速单位为 km/h。如果需要其他单位，可以自行换算。用 `cove.device.locale.get_all()["measurementSystem"]` 可以查询用户偏好的度量衡制式。

<a id="in-node"></a>

## Node 脚本

将脚本保存为 `Scripts/weather.mjs`。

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

## 运行脚本

点按“运行”，或在终端输入以下命令。

```sh
python3 Scripts/weather.py
```

Cove 会询问是否允许在使用 App 时访问你的位置。在终端中使用 `cove call` 时，Cove 还会单独询问一次是否允许终端程序访问位置。

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## 查询固定地点的天气

传入 `latitude` 和 `longitude` 后，天气查询无需读取设备位置，所以可以在小组件刷新脚本或后台快捷指令中使用。省略这两个参数时，会使用当前位置，此时 Cove 必须显示在屏幕上。

可以先用 `pim.location.geocode` 查一次地点坐标。

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## 标明数据来源

Apple 要求 App 标明天气数据的来源。在小组件、通知或页面等任何展示天气数据的地方，都要显示 `attribution.serviceName`，并提供指向 `attribution.legalPageURL` 的链接。

## 查询路线

`pim.map.getDirections` 返回路线，包括以米为单位的距离、以秒为单位的预计用时，以及分步指引。

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

省略 `origin` 时，路线会从当前位置出发，所以 Cove 必须保持打开。公共交通路线通常会返回预计用时，但可能没有分步指引。

## 常见问题

- `needs-foreground` 表示 Cove 未显示在屏幕上时请求了当前位置，例如从小组件或后台快捷指令发起请求。可以改为传入 `latitude` 和 `longitude`。
- `permission-denied` 表示定位权限已关闭。请在“设置” › “App” › “Cove” › “位置”中开启。
- `capability-unavailable` 表示当前构建版本或设备无法访问天气服务。
- `native-error` 或 `timeout` 表示设备未联网，或 Apple 服务未响应。可以稍后再试。

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## 接下来做什么

- 在 Cove 示例的 `cove-sdk` 文件夹中，可以直接运行 `where_am_i.py`。它会获取位置、地址、附近地点和天气，并分别处理查询失败的情况。
- 想把温度放进小组件，可以参考[带按钮的喝水小组件](water-widget.md)，了解布局和刷新脚本的用法。
- 把天气加进[每日晨间日程通知](morning-agenda.md)。
- 所有位置和地图方法都收录在 [pim 参考手册](../reference/pim.md#pim.location.getCurrent)中。

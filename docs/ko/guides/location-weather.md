# 현재 위치, 날씨, 주변 장소

`pim.location.getCurrent`는 기기의 현재 위치를 가져오고, `pim.location.reverseGeocode`는 그 위치를 주소로 바꿉니다. `pim.weather.getCurrent`와 `pim.weather.getDaily`는 해당 위치의 Apple 날씨를 가져오고, `pim.map.search`는 주변 장소를 찾습니다.

## 만들 결과

“항저우에 비, 12 °C” 같은 현재 날씨와 앞으로 3일간의 예보, 가장 가까운 카페 세 곳을 출력합니다. 그런 다음 첫 번째 카페를 지도 앱에서 열지 묻습니다.

## 준비물

- 화면에 열려 있는 Cove. 현재 위치는 Cove가 열려 있을 때만 읽을 수 있습니다.
- 위치 접근 권한. 처음 실행할 때 Cove가 요청합니다.
- 주소, 날씨, 주변 장소를 조회할 인터넷 연결.

<a id="in-python"></a>

## Python 스크립트

`Scripts/weather.py`로 저장하세요.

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

- `get_current`는 `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`를 반환합니다. 대략적인 위치만 허용하면 `precise`가 false입니다.
- `accuracy="hundredMeters"`는 기본값인 `best`보다 빠르며 날씨를 조회하기에 충분합니다.
- 기온은 °C, 풍속은 km/h로 제공됩니다. 다른 단위가 필요하면 직접 변환하세요. `cove.device.locale.get_all()["measurementSystem"]`으로 사용자가 선호하는 단위계를 확인할 수 있습니다.

<a id="in-node"></a>

## Node 스크립트

`Scripts/weather.mjs`로 저장하세요.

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

## 실행하기

실행을 탭하거나 터미널에서 다음 명령을 입력하세요.

```sh
python3 Scripts/weather.py
```

Cove를 사용하는 동안 위치 접근을 허용할지 묻는 메시지가 표시됩니다. 터미널에서 `cove call`을 사용하면 터미널 프로그램에도 위치 접근을 허용할지 한 번 묻습니다.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## 특정 장소의 날씨 확인하기

`latitude`와 `longitude`를 지정하면 기기의 위치를 읽지 않고 날씨를 가져올 수 있어 위젯 새로 고침 스크립트나 백그라운드 단축어에서도 사용할 수 있습니다. 두 값을 생략하면 현재 위치를 사용하므로 Cove가 화면에 열려 있어야 합니다.

`pim.location.geocode`로 장소의 좌표를 한 번 찾아두세요.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## 출처 표시하기

Apple은 앱에 날씨 데이터의 출처를 표시하도록 요구합니다. 위젯, 알림, 페이지 등 날씨 데이터를 표시하는 곳에는 `attribution.serviceName`을 표시하고 `attribution.legalPageURL`로 연결하는 링크를 넣으세요.

## 경로 찾기

`pim.map.getDirections`는 경로의 거리(미터), 이동 시간(초), 단계별 안내를 반환합니다.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

`origin`을 생략하면 현재 위치에서 출발하므로 Cove가 열려 있어야 합니다. 대중교통 경로는 이동 시간만 제공하고 단계별 안내는 생략하는 경우가 많습니다.

## 문제 해결

- `needs-foreground`: 위젯이나 백그라운드 단축어처럼 Cove가 화면에 열려 있지 않은 상태에서 현재 위치를 요청했습니다. `latitude`와 `longitude`를 직접 전달하세요.
- `permission-denied`: 위치 접근이 꺼져 있습니다. 설정 › 앱 › Cove › 위치에서 허용하세요.
- `capability-unavailable`: 이 빌드 또는 기기에서 날씨 서비스에 연결할 수 없습니다.
- `native-error` 또는 `timeout`: 인터넷에 연결되어 있지 않거나 Apple 서비스가 응답하지 않았습니다. 나중에 다시 시도하세요.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## 다음 단계

- 바로 실행할 수 있는 예제는 Cove의 예제에 있는 `cove-sdk` 폴더의 `where_am_i.py`입니다. 위치, 주소, 주변 장소, 날씨를 조회하고 각 조회에서 오류가 나면 처리합니다.
- 위젯에 기온을 표시하려면 [버튼으로 물 마신 양을 기록하는 위젯](water-widget.md)에서 레이아웃과 새로 고침 스크립트 사용법을 확인하세요.
- [아침 알림 하나로 오늘 일정 확인하기](morning-agenda.md)에 날씨를 추가해 보세요.
- 위치와 지도 메서드의 전체 목록은 [pim 레퍼런스](../reference/pim.md#pim.location.getCurrent)에서 확인할 수 있습니다.

# Vị trí, thời tiết và địa điểm lân cận

`pim.location.getCurrent` lấy vị trí thiết bị. `pim.location.reverseGeocode` đổi tọa độ thành địa chỉ. `pim.weather.getCurrent` và `pim.weather.getDaily` lấy dữ liệu thời tiết của Apple tại đó, còn `pim.map.search` tìm các địa điểm xung quanh.

## Bạn sẽ tạo gì

Script in “Có mưa, 12 °C tại Hàng Châu”, dự báo ba ngày tới và ba quán cà phê gần nhất, rồi hỏi bạn có muốn mở quán đầu tiên trong Bản đồ hay không.

## Bạn cần gì

- Cove đang hiển thị trên màn hình để đọc vị trí hiện tại.
- Quyền truy cập vị trí. Cove sẽ hỏi ở lần đầu.
- Kết nối mạng để tra địa chỉ, thời tiết và địa điểm.

<a id="in-python"></a>

## Script bằng Python

Lưu script thành `Scripts/weather.py`.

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

- `get_current` trả về `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}`. `precise` có giá trị false nếu bạn chỉ cấp quyền dùng vị trí gần đúng.
- `accuracy="hundredMeters"` nhanh hơn mức mặc định `best` và đủ chính xác để xem thời tiết.
- Nhiệt độ tính bằng °C và tốc độ gió tính bằng km/h. Bạn có thể tự đổi đơn vị khi cần. `cove.device.locale.get_all()["measurementSystem"]` cho biết hệ đo lường người dùng chọn.

<a id="in-node"></a>

## Script bằng Node

Lưu script thành `Scripts/weather.mjs`.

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

## Chạy script

Chạm vào Chạy hoặc nhập lệnh sau trong terminal.

```sh
python3 Scripts/weather.py
```

Cove hỏi bạn có cho phép dùng vị trí khi ứng dụng đang mở hay không. Khi dùng `cove call` trong terminal, Cove cũng hỏi một lần xem các chương trình terminal có được dùng vị trí của bạn hay không.

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## Thời tiết tại một địa điểm cố định

Khi có `latitude` và `longitude`, các lệnh lấy thời tiết dùng tọa độ đã cho, nên script làm mới tiện ích hoặc phím tắt chạy nền cũng dùng được. Nếu bỏ qua hai tham số này, lệnh sẽ dùng vị trí hiện tại và cần Cove hiển thị trên màn hình.

Dùng `pim.location.geocode` để tra tọa độ của địa điểm một lần.

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## Hiển thị nguồn dữ liệu

Apple yêu cầu ứng dụng ghi rõ nguồn dữ liệu thời tiết. Dù hiển thị trong tiện ích, thông báo hay trên một trang, hãy hiện `attribution.serviceName` và liên kết đến `attribution.legalPageURL`.

## Chỉ đường

`pim.map.getDirections` trả về tuyến đường gồm khoảng cách tính bằng mét, thời gian di chuyển tính bằng giây và các bước chỉ đường.

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

Nếu bỏ qua `origin`, tuyến đường bắt đầu từ vị trí hiện tại, nên Cove phải đang mở. Tuyến giao thông công cộng thường chỉ có thời gian di chuyển.

## Lỗi thường gặp

- `needs-foreground` xuất hiện khi tiện ích hoặc phím tắt chạy nền yêu cầu vị trí hiện tại. Hãy truyền `latitude` và `longitude`.
- `permission-denied` xuất hiện khi quyền truy cập vị trí bị tắt. Bật lại trong Cài đặt › Ứng dụng › Cove › Vị trí.
- `capability-unavailable` cho biết bản dựng hoặc thiết bị này không truy cập được dịch vụ thời tiết.
- `native-error` hoặc `timeout` có thể do mất kết nối mạng hoặc dịch vụ của Apple chưa phản hồi. Hãy thử lại sau.

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## Bước tiếp theo

- Chạy thử `where_am_i.py` trong thư mục `cove-sdk` ở mục Ví dụ của Cove. Script lấy vị trí, địa chỉ, địa điểm xung quanh và thời tiết, đồng thời xử lý lỗi riêng cho từng phần.
- Đưa nhiệt độ lên tiện ích. [Tiện ích theo dõi lượng nước có nút bấm](water-widget.md) hướng dẫn cách tạo bố cục và dùng script làm mới.
- Thêm thời tiết vào [Lịch trong ngày gói gọn trong một thông báo buổi sáng](morning-agenda.md).
- Xem tất cả phương thức về vị trí và bản đồ trong [tài liệu tham chiếu pim](../reference/pim.md#pim.location.getCurrent).

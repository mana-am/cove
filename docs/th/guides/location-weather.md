# ตำแหน่ง สภาพอากาศ และสถานที่ใกล้เคียง

`pim.location.getCurrent` อ่านตำแหน่งอุปกรณ์ แล้วใช้ `pim.location.reverseGeocode` แปลงพิกัดเป็นที่อยู่ ส่วน `pim.weather.getCurrent` และ `pim.weather.getDaily` ให้ข้อมูลสภาพอากาศจาก Apple สำหรับตำแหน่งนั้น และ `pim.map.search` ใช้ค้นหาสถานที่ใกล้เคียง

## สิ่งที่จะสร้าง

สคริปต์ที่แสดงข้อความอย่าง “ฝนตก 12 °C ที่หางโจว” พร้อมพยากรณ์อากาศสามวันถัดไปและร้านกาแฟที่อยู่ใกล้ที่สุดสามร้าน จากนั้นจะถามว่าต้องการเปิดร้านแรกในแผนที่หรือไม่

## สิ่งที่ต้องใช้

- เปิด Cove บนหน้าจอไว้ เพราะอ่านตำแหน่งปัจจุบันได้เฉพาะตอนที่ Cove เปิดอยู่
- สิทธิ์เข้าถึงตำแหน่งที่ตั้ง Cove จะถามในครั้งแรก
- การเชื่อมต่อเครือข่ายเพื่อดูที่อยู่ สภาพอากาศ และสถานที่

<a id="in-python"></a>

## สคริปต์ใน Python

บันทึกเป็น `Scripts/weather.py`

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

- `get_current` คืนค่า `{latitude, longitude, altitude, accuracy, speed, course, timestamp, precise}` โดย `precise` จะเป็น false เมื่ออนุญาตให้ใช้เฉพาะตำแหน่งโดยประมาณ
- `accuracy="hundredMeters"` เร็วกว่าค่าเริ่มต้น `best` และแม่นยำพอสำหรับดูสภาพอากาศ
- อุณหภูมิใช้หน่วย °C และความเร็วลมใช้ km/h หากต้องการหน่วยอื่นให้แปลงเอง ดูระบบหน่วยที่ผู้ใช้เลือกได้จาก `cove.device.locale.get_all()["measurementSystem"]`

<a id="in-node"></a>

## สคริปต์ใน Node

บันทึกเป็น `Scripts/weather.mjs`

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

## รันสคริปต์

แตะ Run หรือใช้คำสั่งต่อไปนี้ในเทอร์มินัล

```sh
python3 Scripts/weather.py
```

Cove จะถามว่าอนุญาตให้ใช้ตำแหน่งที่ตั้งขณะเปิดแอปหรือไม่ เมื่อใช้ `cove call` จากเทอร์มินัล Cove จะถามอีกครั้งหนึ่งว่าอนุญาตให้โปรแกรมในเทอร์มินัลใช้ตำแหน่งของคุณหรือไม่

```sh
cove call pim.location.getCurrent '{"accuracy":"kilometer"}' | jq '{latitude, longitude}'
cove call pim.weather.getCurrent '{"latitude":30.27,"longitude":120.15}' | jq .temperature
```

## สภาพอากาศของสถานที่ที่ระบุ

เมื่อส่ง `latitude` และ `longitude` เมธอดสภาพอากาศใช้พิกัดที่ระบุได้เลย สคริปต์รีเฟรชวิดเจ็ตหรือคำสั่งลัดที่ทำงานเบื้องหลังจึงเรียกใช้ได้ หากละพิกัดไว้ เมธอดจะใช้ตำแหน่งปัจจุบัน ซึ่งต้องเปิด Cove บนหน้าจอ

ใช้ `pim.location.geocode` เพื่อหาพิกัดของสถานที่ครั้งเดียว

```python
home = cove.pim.location.geocode(address="West Lake, Hangzhou")[0]
print(home["latitude"], home["longitude"])
```

## แสดงแหล่งข้อมูล

Apple กำหนดให้แอปแสดงแหล่งที่มาของข้อมูลสภาพอากาศ ทุกที่ที่แสดงข้อมูลนี้ เช่น วิดเจ็ต การแจ้งเตือน หรือหน้าเว็บ ให้แสดง `attribution.serviceName` และลิงก์ไปยัง `attribution.legalPageURL`

## เส้นทาง

`pim.map.getDirections` คืนเส้นทางพร้อมระยะทางเป็นเมตร เวลาเดินทางเป็นวินาที และขั้นตอนการเดินทาง

```python
route = cove.pim.map.get_directions(destination="Hangzhou East Railway Station", transport="automobile")
print(f"{route['distance'] / 1000:.1f} km, {route['expectedTravelTime'] / 60:.0f} minutes")
for step in route["steps"]:
    print("-", step["instructions"])
```

ถ้าไม่ระบุ `origin` เส้นทางจะเริ่มจากตำแหน่งปัจจุบัน จึงต้องเปิด Cove ไว้ เส้นทางขนส่งสาธารณะมักมีข้อมูลเวลา แต่ไม่มีขั้นตอนการเดินทาง

## ปัญหาที่อาจพบ

- `needs-foreground` เกิดเมื่อขอตำแหน่งปัจจุบันขณะที่ Cove ไม่อยู่บนหน้าจอ เช่น จากวิดเจ็ตหรือคำสั่งลัดเบื้องหลัง ให้ส่ง `latitude` และ `longitude`
- `permission-denied` หมายถึงยังไม่ได้เปิดสิทธิ์เข้าถึงตำแหน่ง เปิดได้ที่ การตั้งค่า › แอป › Cove › ตำแหน่งที่ตั้ง
- `capability-unavailable` หมายถึงแอปรุ่นนี้หรืออุปกรณ์นี้เข้าถึงบริการสภาพอากาศไม่ได้
- `native-error` หรือ `timeout` เกิดเมื่อไม่มีเครือข่ายหรือบริการของ Apple ไม่ตอบสนอง ลองอีกครั้งภายหลัง

```python
try:
    here = cove.pim.location.get_current()
except cove.CoveError as e:
    if e.code in ("permission-denied", "needs-foreground"):
        print("No location; using a fixed place.")
```

## ขั้นตอนถัดไป

- ลองตัวอย่างพร้อมรัน `where_am_i.py` ในโฟลเดอร์ `cove-sdk` ของ Examples ใน Cove สคริปต์จะแสดงตำแหน่ง ที่อยู่ สถานที่ใกล้เคียง และสภาพอากาศ พร้อมจัดการข้อผิดพลาดแยกกัน
- ใส่อุณหภูมิในวิดเจ็ต ดูวิธีใช้เลย์เอาต์และสคริปต์รีเฟรชใน [วิดเจ็ตนับแก้วน้ำแบบมีปุ่ม](water-widget.md)
- เพิ่มสภาพอากาศใน [กำหนดการวันนี้ในการแจ้งเตือนยามเช้า](morning-agenda.md)
- ดูเมธอดตำแหน่งและแผนที่ทั้งหมดใน [เอกสารอ้างอิง pim](../reference/pim.md#pim.location.getCurrent)

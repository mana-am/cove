# ดูกำหนดการทั้งวันในการแจ้งเตือนตอนเช้า

สคริปต์ประมาณ 20 บรรทัดอ่านกิจกรรมวันนี้จากแอปปฏิทินแล้วส่งเป็นการแจ้งเตือนเดียว คำสั่งอัตโนมัติในแอปคำสั่งลัดจะรันให้ทุกเช้าโดยไม่ต้องเปิด Cove

## สิ่งที่จะสร้าง

เวลา 7:00 น. การแจ้งเตือนจะแสดงว่า “วันนี้มี 3 กิจกรรม” พร้อมกิจกรรมละหนึ่งบรรทัด เช่น “09:30 ประชุมทีม” และ “13:00 กินมื้อเที่ยงกับแซม” ถ้าวันไหนว่าง การแจ้งเตือนก็จะบอกว่าวันนั้นไม่มีกิจกรรม

## สิ่งที่ต้องใช้

- Cove บน iPhone หรือ iPad โดยมีโฟลเดอร์ Cove ในแอปไฟล์ (บน iPhone ของฉัน › Cove)
- สิทธิ์เข้าถึงปฏิทินและสิทธิ์แสดงการแจ้งเตือน ระบบจะขอทั้งสองสิทธิ์ในครั้งแรก ให้รันสคริปต์ใน Cove หนึ่งครั้งก่อนตั้งให้ทำงานอัตโนมัติ
- แอปคำสั่งลัดสำหรับรันสคริปต์ทุกวัน

<a id="in-python"></a>

## สคริปต์ Python

บันทึกเป็น `Scripts/agenda.py` ในโฟลเดอร์ Cove

```python
from datetime import date, datetime, timedelta

import cove

today = date.today()
events = cove.pim.calendar.get_events(
    start_date=today.isoformat(),
    end_date=(today + timedelta(days=1)).isoformat(),
)

lines = []
for event in events:
    if event["allDay"]:
        lines.append(f"All day  {event['title']}")
    else:
        start = datetime.fromisoformat(event["startDate"]).astimezone()
        lines.append(f"{start:%H:%M}  {event['title']}")

if lines:
    title = f"{len(lines)} event{'s' if len(lines) > 1 else ''} today"
    body = "\n".join(lines)
else:
    title, body = "Nothing planned today", "Enjoy the free day."

cove.notify(title=title, body=body, id="morning-agenda")
print(title)
print(body)
```

`get_events` คืนกิจกรรมทั้งหมดระหว่างสองวันที่ระบุ โดยเรียงจากกิจกรรมแรกสุด กิจกรรมที่เกิดซ้ำจะแสดงหนึ่งครั้งต่อวันที่มีกิจกรรมนั้น วันที่ที่ได้เป็นข้อความรูปแบบ ISO 8601 ใช้ `astimezone()` เพื่อแปลงเป็นเวลาท้องถิ่น

เมื่อใช้ `id` เดิม การแจ้งเตือนใหม่จะแทนที่ของเมื่อวาน ศูนย์การแจ้งเตือนจึงเก็บไว้เพียงรายการเดียว

<a id="in-node"></a>

## สคริปต์ Node

บันทึกเป็น `Scripts/agenda.mjs`

```js
import { pim, extension } from 'cove';

const today = new Date();
const day = (d) => d.toLocaleDateString('en-CA'); // YYYY-MM-DD, local time
const tomorrow = new Date(today.getTime() + 24 * 60 * 60 * 1000);

const events = await pim.calendar.getEvents({ startDate: day(today), endDate: day(tomorrow) });

const lines = events.map((e) => {
  if (e.allDay) return `All day  ${e.title}`;
  const time = new Date(e.startDate).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  return `${time}  ${e.title}`;
});

const title = lines.length ? `${lines.length} event${lines.length > 1 ? 's' : ''} today` : 'Nothing planned today';
const body = lines.length ? lines.join('\n') : 'Enjoy the free day.';

await extension.notification.send({ title, body, id: 'morning-agenda' });
console.log(title);
console.log(body);
```

## รันใน Cove หนึ่งครั้ง

เปิดไฟล์แล้วแตะรัน หรือพิมพ์ในเทอร์มินัลดังนี้

```sh
python3 Scripts/agenda.py
```

Cove จะขอสิทธิ์เข้าถึงปฏิทิน แล้วขอสิทธิ์แสดงการแจ้งเตือน แตะอนุญาตทั้งสองครั้ง การแจ้งเตือนจะปรากฏทันทีแม้เปิด Cove อยู่

คุณยังลองแต่ละส่วนจากเทอร์มินัลได้ด้วย

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

ครั้งแรกที่โปรแกรมในเทอร์มินัลอ่านปฏิทิน Cove จะถามหนึ่งครั้งว่าจะอนุญาตให้โปรแกรมในเทอร์มินัลเข้าถึงปฏิทินหรือไม่

## ตั้งให้รันทุกเช้า

1. เปิดแอปคำสั่งลัดแล้วแตะการทำงานอัตโนมัติ
2. แตะปุ่มบวก เลือกเวลาของวัน ตั้งเป็น 7:00 น. และทุกวัน จากนั้นเลือกทำงานทันที
3. เพิ่มการทำงาน **รันสคริปต์ Python** ของ Cove แล้วตั้งช่องสคริปต์เป็น `Scripts/agenda.py`
4. สำหรับเวอร์ชัน Node ให้เพิ่ม **รันคำสั่งเชลล์** แทน แล้วใช้คำสั่ง `node Scripts/agenda.mjs`

การทำงานนี้รันสคริปต์โดยไม่ต้องเปิด Cove และคืนข้อความที่สคริปต์พิมพ์ออกมา การเรียกใช้ปฏิทินและการแจ้งเตือนไม่ต้องใช้หน้าต่างจึงทำงานได้ในโหมดนี้ ส่วนกล่องโต้ตอบต้องมีหน้าต่าง ดู[แนวคิด](../concepts.md)

## ปัญหาที่อาจพบ

- `permission-denied` หมายถึงปิดสิทธิ์เข้าถึงปฏิทินหรือการแจ้งเตือนไว้ ให้เปิดที่การตั้งค่า › แอป › Cove
- `needs-foreground` หมายถึงยังไม่เคยตอบคำขอสิทธิ์ ให้รันสคริปต์ใน Cove หนึ่งครั้ง
- ถ้าการแจ้งเตือนไม่ปรากฏ ให้ตรวจสอบโหมดโฟกัสและการตั้งค่า › การแจ้งเตือน › Cove

หากต้องการจัดการข้อผิดพลาดเอง ให้ใช้โค้ดนี้

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## ขั้นตอนถัดไป

- ในโฟลเดอร์ `cove-sdk` ของตัวอย่างใน Cove มีสคริปต์พร้อมรัน ได้แก่ `calendar_today.mjs` สำหรับดูกิจกรรมวันนี้ และ `notifications.py` สำหรับส่งการแจ้งเตือนพร้อมปุ่มที่รันสคริปต์ได้
- เพิ่มรายการเตือนความจำของวันนี้ด้วย [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) และ `due_before`
- เพิ่มข้อมูลสภาพอากาศด้วย [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) ดู[ตำแหน่งที่ตั้งและสภาพอากาศ](location-weather.md)
- หากตั้งเวลาการแจ้งเตือนจาก Cove โดยตรง `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` จะส่งข้อความเดิมซ้ำ ส่วนคำสั่งอัตโนมัติข้างต้นจะสร้างข้อความใหม่ทุกวัน

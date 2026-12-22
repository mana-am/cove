# รันสคริปต์จากแอปคำสั่งลัดและลิงก์

การทำงานของ Cove ในแอปคำสั่งลัดรันสคริปต์ Python, Node หรือเชลล์ได้โดยไม่ต้องเปิด Cove ใช้ `shortcuts.getInput` รับข้อความและ `shortcuts.setOutput` ส่งข้อความกลับ ใช้ `shortcuts.run` เรียกคำสั่งลัดจากสคริปต์ และใช้ลิงก์ `cove://run` เริ่มสคริปต์จากที่ใดก็ได้

## การทำงานของ Cove ในแอปคำสั่งลัด

| การทำงาน | สิ่งที่ทำ |
| --- | --- |
| **รันโค้ด Python** | รันโค้ดที่พิมพ์ใน Cove Python โดยไม่ต้องเปิด Cove อาร์กิวเมนต์จะอยู่ใน `sys.argv[1:]` และการทำงานจะคืนข้อความที่โค้ดพิมพ์ออกมา |
| **รันสคริปต์ Python** | รันไฟล์ `.py` จากโฟลเดอร์ Cove เช่น `Scripts/report.py` โดยไม่ต้องเปิด Cove อาร์กิวเมนต์จะอยู่ใน `sys.argv[1:]` |
| **รันคำสั่งเชลล์** | รันคำสั่งใน Linux ของ Cove จากโฟลเดอร์ Cove โดยไม่ต้องเปิดแอป ข้อมูลเข้าจะส่งผ่านอินพุตมาตรฐาน ใช้ได้กับ Node (`node Scripts/tool.mjs`), Bash และภาษาอื่น ๆ |
| **รันคำสั่งใน Cove** | เปิด Cove แล้วรันคำสั่งในเทอร์มินัลใหม่ ซึ่งจะแสดงผลลัพธ์ให้เห็น |

ทุกการทำงานใช้ได้กับการทำงานอัตโนมัติส่วนบุคคลและ Siri สามรายการแรกเปิดตัวเลือกให้หยุดเมื่อเกิดข้อผิดพลาดได้ คำสั่งลัดจึงหยุดเมื่อสคริปต์จบด้วยข้อผิดพลาด

## ข้อมูลเข้าและผลลัพธ์

`shortcuts.getInput()` คืนข้อความที่คำสั่งลัดส่งมาในการรันครั้งนี้ ซึ่งก็คือข้อมูลเข้าของ **รันคำสั่งเชลล์** หากไม่ได้เริ่มจากแอปคำสั่งลัด จะคืน `None` (Node ใช้ `null`) สำหรับการทำงานของ Python ให้ส่งข้อความเป็นอาร์กิวเมนต์แล้วอ่านจาก `sys.argv`

`shortcuts.setOutput` กำหนดผลลัพธ์ที่การทำงานจะส่งกลับแทนข้อความทั้งหมดที่สคริปต์พิมพ์ออกมา ข้อความจะถูกส่งกลับตามเดิม ส่วนรายการและอ็อบเจ็กต์จะแปลงเป็นข้อความ JSON เมธอดนี้คืนค่า false เมื่อไม่ได้เริ่มรันจากแอปคำสั่งลัด

สำหรับสคริปต์ Python ให้ใช้ **รันคำสั่งเชลล์** กับคำสั่ง `python3 Scripts/words.py` แล้วส่งข้อความเป็นข้อมูลเข้า

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

คำสั่งลัดจะได้รับ `{"words": 12, "characters": 64}` ใช้การทำงานรับพจนานุกรมจากข้อมูลเข้าเพื่ออ่านค่า

ใน Node ทำได้แบบเดียวกันด้วยคำสั่ง `node Scripts/words.mjs`

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

และใน Bash ใช้คำสั่งเทอร์มินัลดังนี้

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## สิ่งที่ทำงานได้โดยไม่เปิดหน้าต่าง

การทำงานข้างต้น ปุ่มวิดเจ็ต และลิงก์ x-callback-url รันสคริปต์ได้ขณะปิด Cove โดยมีรายละเอียดดังนี้

- เมธอดที่ทำงานได้โดยไม่ต้องแสดงหน้าต่าง ได้แก่ การแจ้งเตือน ปฏิทิน เตือนความจำ รายชื่อ ไฟล์ พวงกุญแจ iCloud, `web.evaluate`, โมเดลบนอุปกรณ์ และวิดเจ็ต
- เมธอดที่ต้องแสดงบางอย่างหรือเปิด Cove บนหน้าจอจะได้ข้อผิดพลาด `needs-foreground` ได้แก่ `ui.*`, ตัวเลือก กล้อง แผ่นแชร์ การอ่านคลิปบอร์ด ตำแหน่งที่ตั้งปัจจุบัน การสั่นตอบสนอง และ `shortcuts.run`
- ระบบจะขอสิทธิ์เมื่อเปิด Cove เท่านั้น ให้รันสคริปต์ใน Cove หนึ่งครั้งแล้วตอบคำขอสิทธิ์ก่อนตั้งให้ทำงานอัตโนมัติ
- แอปที่ทำงานเบื้องหลังได้หน่วยความจำน้อยกว่า ระบบอาจหยุดสคริปต์ที่ใช้ทรัพยากรสูง เช่น อาร์เรย์ NumPy หรือตาราง Pandas ขนาดใหญ่ ให้ใช้ **รันคำสั่งใน Cove** สำหรับสคริปต์เหล่านี้

ตรวจสอบก่อนรันได้ด้วย `cove.app.capabilities.get()["methods"]["ui.alert"]` ซึ่งจะให้ `{"available": false, "reason": "needs-foreground"}` เมื่อไม่มีหน้าต่าง

## เรียกคำสั่งลัดจากสคริปต์

`shortcuts.run` เปิดแอปคำสั่งลัด รันคำสั่งลัดตามชื่อที่ระบุ จากนั้นกลับมาที่ Cove และคืนผลลัพธ์เป็นข้อความ โดยต้องเปิด Cove อยู่บนหน้าจอ

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

หากคำสั่งลัดไม่ส่งผลลัพธ์หรือคุณสั่งหยุด เมธอดจะคืน `None` (`null`) หากแอปคำสั่งลัดไม่ส่งการควบคุมกลับมาภายใน `timeout` วินาที (ค่าเริ่มต้น 300) จะได้ข้อผิดพลาด `timeout` ส่วน `shortcuts.open(name="Log Water")` ใช้เปิดดูคำสั่งลัดเท่านั้น

## เริ่มสคริปต์ด้วยลิงก์

แอป หน้าเว็บ หรือคำสั่งลัด (เปิด URL) สามารถเริ่มสคริปต์ในโฟลเดอร์ Cove ได้

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` เป็นพาธสัมพัทธ์จากโฟลเดอร์ Cove หรือพาธเต็ม รองรับสคริปต์ Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby และเชลล์
- `arg` แต่ละรายการจะกลายเป็นอาร์กิวเมนต์หนึ่งตัว (`sys.argv[1:]`, `process.argv.slice(2)`)
- `input=` เพิ่มข้อความที่สคริปต์อ่านได้จาก `cove.context["input"]`
- Cove จะเปิดแอปแล้วรันสคริปต์ในเทอร์มินัลใหม่ ครั้งแรก Cove จะให้เลือกว่าจะรัน อนุญาตเสมอ หรือยกเลิก หน้าเว็บใดก็เปิดลิงก์แบบนี้ได้ จึงควรอนุญาตเฉพาะสคริปต์ที่ไว้ใจ

หากต้องการรันสคริปต์โดยไม่เปิดเทอร์มินัลและรับผลลัพธ์กลับมา ให้ใช้รูปแบบ x-callback-url

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

เมื่อสคริปต์จบด้วยสถานะ 0 Cove จะเปิด `x-success` พร้อม `result=<what it printed>` หากจบด้วยสถานะอื่น Cove จะเปิด `x-error` พร้อม `errorMessage` และ `errorCode`

## ดูว่าสคริปต์เริ่มจากที่ใด

`cove.context` (Python) และ `context` (Node) บอกว่าสคริปต์เริ่มทำงานอย่างไร หากคุณรันเองหรือเริ่มผ่านการทำงานในแอปคำสั่งลัด ค่าจะเป็น `{}` สำหรับแอปคำสั่งลัดให้ใช้ `shortcuts.getInput()`

| `source` | เริ่มจาก | ข้อมูลอื่นในบริบท |
| --- | --- | --- |
| `link` | ลิงก์ `cove://run` | `url`, `input` |
| `x-callback-url` | ลิงก์ `cove://x-callback-url/run` | `url`, `input` |
| `notification` | การแตะการแจ้งเตือนที่ส่งด้วย `run` | `notification` มี `{id, action}` (`open` หรือ ID ของปุ่ม) |
| `widget` | ปุ่มวิดเจ็ตหรือสคริปต์รีเฟรชวิดเจ็ต | `widget` (ID ของวิดเจ็ต), `action` (`button` หรือ `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

ข้อมูลบริบทอยู่ในตัวแปรสภาพแวดล้อม `COVE_CONTEXT` ในรูปแบบ JSON สคริปต์เชลล์และภาษาอื่นจึงอ่านได้ด้วย

## ปัญหาที่อาจพบ

- ถ้าการทำงานไม่คืนผลลัพธ์ สคริปต์อาจไม่ได้พิมพ์อะไรออกมาหรือเรียก `setOutput` ดูว่าเกิดอะไรขึ้นได้จากการรันล่าสุดใน Cove ซึ่งมีเป็นวิดเจ็ตด้วย
- `needs-foreground` หมายถึงสคริปต์ใช้เมธอดที่ต้องเปิด Cove บนหน้าจอ ดูรายการด้านบน
- `permission-denied` หมายถึงมีการปฏิเสธสิทธิ์ ให้เปิดสิทธิ์ในการตั้งค่า › แอป › Cove
- ถ้าแตะลิงก์แล้วไม่มีอะไรเกิดขึ้น พาธ `script` อาจไม่มีอยู่ในโฟลเดอร์ Cove หรือคุณอาจแตะยกเลิก

## ขั้นตอนถัดไป

- ตัวอย่างพร้อมรันในโฟลเดอร์ `cove-sdk` ของตัวอย่างใน Cove ได้แก่ `shortcuts_io.sh` (รับข้อมูลเข้าและส่งผลลัพธ์ด้วยการรันคำสั่งเชลล์) และ `run_from_link.py` (ใช้ลิงก์ `cove://run` และรายการใน Spotlight เริ่มสคริปต์ แล้วดูค่าที่ `cove.context` ส่งกลับ)
- [ดูกำหนดการทั้งวันในการแจ้งเตือนตอนเช้า](morning-agenda.md) ใช้การทำงานอัตโนมัติรันสคริปต์ทุกเช้า
- [บันทึกหน้าเว็บเป็น Markdown](save-web-page.md) ใช้คำสั่งลัดรันสคริปต์จากเมนูแชร์ของ Safari
- อ่านรายละเอียดเรื่องสิทธิ์ การทำงานเบื้องหลัง และข้อผิดพลาดใน[แนวคิด](../concepts.md)

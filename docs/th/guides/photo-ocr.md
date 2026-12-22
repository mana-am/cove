# คัดลอกข้อความจากรูปภาพ

`media.photoPicker.pickSingle` ให้คุณเลือกรูป และ `media.scan.text` อ่านข้อความในรูปบนอุปกรณ์ สคริปต์สิบกว่าบรรทัดก็เปลี่ยนภาพหน้ากระดาษ ป้าย หรือใบเสร็จเป็นข้อความที่คัดลอกได้

## สิ่งที่จะสร้าง

รันสคริปต์แล้วเลือกรูป สคริปต์จะแสดงข้อความที่อ่านได้และคัดลอกลงคลิปบอร์ด

## สิ่งที่ต้องใช้

- Cove บน iPhone หรือ iPad โดยเปิดแอปไว้บนหน้าจอ เพราะตัวเลือกรูปภาพต้องใช้หน้าต่าง
- ใช้ได้โดยไม่ต้องขอสิทธิ์หรือเชื่อมต่อเครือข่าย ตัวเลือกรูปภาพของระบบจะส่งเฉพาะรูปที่คุณเลือก และจะอ่านข้อความบนอุปกรณ์

<a id="in-python"></a>

## สคริปต์ Python

บันทึกเป็น `Scripts/photo_text.py`

```python
import sys

import cove

photo = cove.media.photo_picker.pick_single(type="image")
if photo is None:
    sys.exit("No photo picked.")

result = cove.media.scan.text(path=photo["path"])
if not result["text"]:
    sys.exit("No text found in the photo.")

print(result["text"])
cove.copy(text=result["text"])
cove.ui.toast(text=f"Copied {len(result['lines'])} lines", style="success")
```

- `pick_single` คัดลอกรูปไปไว้ใน `~/Cove SDK/Photos` แล้วคืนค่า `{path, type, width, height, ...}` หากยกเลิกจะคืน `None`
- `scan.text` คืนค่า `{text, lines}` แต่ละบรรทัดมี `text`, `confidence` (0 ถึง 1) และ `box` ซึ่งระบุตำแหน่งในภาพเป็นสัดส่วนโดยอ้างอิงจากมุมซ้ายบน
- รูปภาพมักอยู่ในรูปแบบ HEIC ซึ่ง `scan.text` รองรับพร้อมกับ JPEG และ PNG

<a id="in-node"></a>

## สคริปต์ Node

บันทึกเป็น `Scripts/photo-text.mjs`

```js
import { data, media, ui } from 'cove';

const photo = await media.photoPicker.pickSingle({ type: 'image' });
if (!photo) {
  console.error('No photo picked.');
  process.exit(1);
}

const result = await media.scan.text({ path: photo.path });
if (!result.text) {
  console.error('No text found in the photo.');
  process.exit(1);
}

console.log(result.text);
await data.clipboard.write({ text: result.text });
await ui.toast({ text: `Copied ${result.lines.length} lines`, style: 'success' });
```

## รันสคริปต์

แตะรันในตัวแก้ไขสคริปต์ หรือพิมพ์ในเทอร์มินัลดังนี้

```sh
python3 Scripts/photo_text.py
```

ถ้ามีรูปอยู่ในโฟลเดอร์ Cove แล้ว ก็ใช้จากเทอร์มินัลได้เช่นกัน

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

ใช้พาธเต็มหรือพาธสัมพัทธ์จากโฟลเดอร์ Cove (บน iPhone ของฉัน › Cove ในแอปไฟล์)

## วิธีให้อ่านได้แม่นขึ้น

- หากทราบภาษา ให้ระบุ `languages=["en-US", "zh-Hans"]` ตามลำดับที่ต้องการ ค่าเริ่มต้นจะตรวจหาภาษาให้อัตโนมัติ
- `level="fast"` อ่านตัวอักษรขนาดใหญ่ที่เห็นชัดได้เร็วกว่า ส่วนค่าเริ่มต้น `accurate` เหมาะกับตัวพิมพ์ขนาดเล็ก
- เก็บเฉพาะบรรทัดที่โมเดลอ่านได้อย่างมั่นใจด้วย `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`

## วิธีอื่นในการนำรูปเข้ามา

- เลือกหลายรูปพร้อมกันด้วย `cove.media.photo_picker.pick(limit=0)` ซึ่งคืนรายการรูป (0 คือไม่จำกัดจำนวน)
- ถ่ายรูปใหม่ด้วย `cove.media.camera.take_photo()` ระบบจะขอสิทธิ์ใช้กล้องในครั้งแรก
- สแกนเอกสารด้วย `cove.media.scan.document()` ซึ่งเปิดตัวสแกนเอกสารของระบบ ปรับแต่ละหน้าให้ตรง แล้วคืนพาธของภาพตามลำดับหน้า ส่งพาธแต่ละรายการให้ `scan.text`
- เรียกภาพถ่ายหน้าจอล่าสุดด้วย `cove.media.photo_library.get_latest(limit=1)` ซึ่งคืนรูปและภาพถ่ายหน้าจอล่าสุดโดยไม่เปิดตัวเลือกรูปภาพ วิธีนี้ต้องเข้าถึงคลังรูปภาพทั้งหมด ระบบจึงขอสิทธิ์ในครั้งแรก
- อ่านคิวอาร์โค้ดและบาร์โค้ดจากรูปด้วย `cove.media.scan.barcode_in_image(path=...)`

## ปัญหาที่อาจพบ

- `needs-foreground` หมายถึงตัวเลือกรูปภาพต้องเปิด Cove ไว้บนหน้าจอ หากรันคำสั่งลัดเบื้องหลัง ให้ส่งไฟล์เข้ามาแล้วเรียกเฉพาะ `scan.text` ซึ่งใช้ได้โดยไม่ต้องเปิดหน้าต่าง
- `invalid-input` หมายถึงพาธไม่ได้ชี้ไปที่ไฟล์ ให้ใช้พาธเต็มหรือพาธสัมพัทธ์จากโฟลเดอร์ Cove
- `permission-denied` เกิดเฉพาะเมื่อปิดสิทธิ์สำหรับกล้อง ตัวสแกนเอกสาร หรือ `photo_library.get_latest` ให้เปิดสิทธิ์ที่การตั้งค่า › แอป › Cove

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## ขั้นตอนถัดไป

- สคริปต์พร้อมรัน `photo_text.py` อยู่ในโฟลเดอร์ `cove-sdk` ของตัวอย่างใน Cove ส่วน `camera_and_photos.py` ในโฟลเดอร์เดียวกันใช้ถ่ายรูป บันทึกรูปลงในแอปรูปภาพ และค้นหาภาพถ่ายหน้าจอล่าสุด
- สรุปหรือแปลข้อความด้วย [สรุปข้อความในคลิปบอร์ด](summarize-clipboard.md) และ [ai.translate.translate](../reference/ai.md#ai.translate.translate)
- บันทึกผลเป็นรายการเตือนความจำด้วย [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder)
- ดูเมธอดสแกนทั้งหมดใน[เอกสารอ้างอิง media](../reference/media.md#media.scan.text)

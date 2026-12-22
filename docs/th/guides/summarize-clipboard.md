# สรุปข้อความในคลิปบอร์ดด้วยโมเดลบนอุปกรณ์

`ai.local.generate` ใช้โมเดลบนอุปกรณ์ของ Apple ตอบพรอมต์ สคริปต์จึงอ่านข้อความที่คุณคัดลอก สรุป และใส่ผลสรุปกลับลงคลิปบอร์ดได้ ทุกขั้นตอนทำบนอุปกรณ์แบบออฟไลน์

## สิ่งที่จะสร้าง

คัดลอกบทความหรือข้อความยาว ๆ แล้วรันสคริปต์ กล่องแจ้งเตือนจะแสดงสรุปสามประโยค เมื่อแตะคัดลอก ข้อความสรุปจะแทนที่ข้อความเดิมในคลิปบอร์ด

## สิ่งที่ต้องใช้

- iOS หรือ iPadOS 26 ขึ้นไป บนอุปกรณ์ที่รองรับ Apple Intelligence และเปิด Apple Intelligence ไว้ในการตั้งค่า
- เปิด Cove บนหน้าจอเพื่ออ่านคลิปบอร์ดและแสดงกล่องแจ้งเตือน
- ทำงานได้โดยไม่ต้องใช้เครือข่ายหรือคีย์ API ข้อมูลทั้งหมดอยู่บนอุปกรณ์

โมเดลมีขนาดเล็ก เหมาะกับการสรุป เรียบเรียง และดึงรายละเอียดจากข้อความ ส่วนคำถามที่ต้องอาศัยความรู้เพิ่มเติมอาจตอบได้ไม่แม่นยำ

## ตรวจว่าโมเดลพร้อมใช้งานหรือไม่

```python
import cove

print(cove.ai.local.get_status())
```

`available` เป็น true เมื่อใช้งานได้ หากใช้ไม่ได้ `reason` จะบอกสาเหตุ เช่น `os` (ระบบเก่ากว่าเวอร์ชัน 26) หรือ `device` ส่วน `detail` จะบอกรายละเอียด เช่น `appleIntelligenceNotEnabled` หรือ `modelNotReady` (ยังดาวน์โหลดอยู่) และ `message` เป็นข้อความที่นำไปแสดงได้

<a id="in-python"></a>

## สคริปต์ Python

บันทึกเป็น `Scripts/summarize.py`

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` และ `cove.copy()` เป็นชื่อย่อของ `cove.data.clipboard.read()` และ `cove.data.clipboard.write()`
- `ui.alert` คืนดัชนีของปุ่มที่แตะ ค่า 0 คือคัดลอก หากปิดกล่องแจ้งเตือนโดยไม่เลือกปุ่ม เมธอดจะคืน `None`
- สคริปต์ใช้เฉพาะ 12,000 อักขระแรก โมเดลอ่านข้อความได้จำกัดในแต่ละครั้ง หากข้อความยาวเกินไปจะเกิดข้อผิดพลาด

<a id="in-node"></a>

## สคริปต์ Node

บันทึกเป็น `Scripts/summarize.mjs`

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## รันสคริปต์

คัดลอกข้อความ สลับไปที่ Cove แล้วแตะรัน หรือพิมพ์ในเทอร์มินัลดังนี้

```sh
python3 Scripts/summarize.py
```

ระบบอาจถามว่าอนุญาตให้ Cove วางข้อมูลจากแอปอื่นหรือไม่ ให้แตะอนุญาตการวาง

## ผลลัพธ์แบบมีโครงสร้าง

`ai.local.generate_object` (ใน Node ใช้ `ai.local.generateObject`) คืนข้อมูลตามโครงสร้าง JSON Schema แทนข้อความ เช่น รายการสิ่งที่ต้องทำจากข้อความหนึ่งฉบับ

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

ผลลัพธ์จะมีโครงสร้างตามที่กำหนดเสมอ โดย `description` ของแต่ละพร็อพเพอร์ตีจะบอกโมเดลว่าควรใส่ข้อมูลอะไร

## ปัญหาที่อาจพบ

- `capability-unavailable` หมายถึงใช้โมเดลไม่ได้ในตอนนี้ ดูสาเหตุได้จาก `ai.local.getStatus()`
- `needs-foreground` หมายถึงคลิปบอร์ดและกล่องแจ้งเตือนต้องเปิด Cove บนหน้าจอ สคริปต์นี้จึงรันจากปุ่มวิดเจ็ตหรือคำสั่งลัดเบื้องหลังไม่ได้ หากต้องรันเบื้องหลัง ให้ส่งข้อความเป็นข้อมูลเข้าของคำสั่งลัดแล้วส่งสรุปเป็นการแจ้งเตือน
- `invalid-input` หมายถึงพรอมต์และคำตอบยาวเกินขีดจำกัดของโมเดล หรือข้อความเป็นภาษาที่โมเดลไม่รองรับ (`status["languages"]` แสดงภาษาที่รองรับ)

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## ขั้นตอนถัดไป

- ตัวอย่างพร้อมรันในโฟลเดอร์ `cove-sdk` ของตัวอย่างใน Cove ได้แก่ `web_summary.mjs` (สรุปหน้าเว็บหรือบอกสาเหตุที่ใช้โมเดลไม่ได้) และ `clipboard.mjs` (จัดข้อความที่คัดลอกให้เรียบร้อย)
- แปลข้อความสรุปแบบออฟไลน์ด้วย [ai.translate.translate](../reference/ai.md#ai.translate.translate)
- อ่านสรุปออกเสียงด้วย `cove.speak(text=summary)`
- สรุปเนื้อหาจากหน้าเว็บตามวิธีใน[บันทึกหน้าเว็บเป็น Markdown](save-web-page.md)

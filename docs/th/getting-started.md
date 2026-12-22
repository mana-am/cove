# เริ่มต้นใช้งาน

สคริปต์ Cove SDK แรกของคุณใช้เวลาเพียงไม่กี่นาที โดยจะส่งการแจ้งเตือนและพูดคำทักทายออกเสียง คุณใช้แค่ Cove อย่างเดียวก็พอ เพราะโมดูล `cove` (ส่วนของ Cove ที่สคริปต์ของคุณสื่อสารด้วย) มีมาให้ในตัวแล้ว จึงไม่ต้องติดตั้งอะไรเพิ่ม

## Python

สร้างไฟล์ชื่อ `hello.py` ในโฟลเดอร์ใดก็ได้ที่คุณเปิดไว้ใน Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

กด ▶ (Run) ที่มุมขวาบนของตัวแก้ไข หรือพิมพ์ `python3 hello.py` ในเทอร์มินัลของ Cove ในครั้งแรก iOS จะถามว่าอนุญาตให้ Cove ส่งการแจ้งเตือนหรือไม่ ให้แตะ อนุญาต จากนั้นการแจ้งเตือนจะปรากฏขึ้น และอุปกรณ์ของคุณจะพูดว่า "Hello from Cove"

ใน Python ทุกการเรียกใช้จะรอจนกว่าจะเสร็จสิ้นและส่งผลลัพธ์กลับมา ชื่อต่างๆ จะใช้ขีดล่าง (underscore) และพารามิเตอร์ทุกตัว (ค่าที่คุณส่งให้การเรียกใช้) จะระบุชื่อไว้: `title="..."`

### Cove Python และ Linux Python

Cove มีสภาพแวดล้อม Python สองแบบ และโมดูล `cove` ทำงานได้ในทั้งสองแบบ:

- **Cove Python (`python3`, `pip`, ปุ่ม ▶ Run, โน้ตบุ๊ก และ คำสั่งลัด)**: Python 3.14 ที่ทำงานแบบเนทีฟภายในแอป เริ่มต้นทำงานในระดับมิลลิวินาที ทำงานแบบออฟไลน์ได้พร้อม NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` และ `apple_fm_sdk` ที่ติดตั้งมาให้ในตัว และให้คุณติดตั้งแพ็กเกจที่เป็น pure-Python ด้วย `pip install` ได้
- **Linux Python (`python3-linux`, `pip-linux` หรือ `COVE_PYTHON_DISABLE=1`)**: Linux Python แบบเต็มรูปแบบภายในสภาพแวดล้อมเทอร์มินัลของ Cove ใช้เมื่อแพ็กเกจต้องการการคอมไพล์ C/Rust แบบเนทีฟหรือไลบรารีระบบของ Linux หรือเมื่อทำงานกับไฟล์นอกโฟลเดอร์ของ Cove

## JavaScript และ TypeScript

สร้างไฟล์ชื่อ `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

กด ▶ (Run) หรือพิมพ์ `node hello.mjs` ในเทอร์มินัล ใน Node ทุกการเรียกใช้จะส่งคืน Promise ซึ่งเป็นวิธีของ JavaScript ที่บอกว่า "คำตอบจะมาในอีกสักครู่" ให้เขียน `await` หน้าการเรียกใช้เพื่อรอผลลัพธ์ พารามิเตอร์จะเป็นอ็อบเจกต์เดียวคือ `{ title: '...' }` นามสกุล `.mjs` ช่วยให้คุณใช้ `await` ที่ระดับบนสุดของไฟล์ได้ ในไฟล์ `.js` ให้ใช้ `const { notify } = require('cove')` ภายในฟังก์ชัน `async` หากชอบ TypeScript มากกว่า ให้ตั้งชื่อไฟล์ว่า `hello.ts`: Cove จะรันไฟล์นั้นได้ทันที และตัวแก้ไขจะรู้จักไทป์ของทุกเมธอด

## เทอร์มินัล

โปรแกรมใดๆ ในเทอร์มินัลของ Cove สามารถใช้ SDK ได้ด้วย `cove call` จึงใช้งานได้จาก Bash, PHP, Ruby และโปรแกรม Linux ได้ด้วย:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` จะรับชื่อเต็มของเมธอดและพารามิเตอร์ในรูปแบบ JSON (ข้อมูลที่เขียนเป็นข้อความ เช่น `{"text":"Hi"}`) แล้วพิมพ์ผลลัพธ์ออกมาเป็น JSON เมื่อไม่มีผลลัพธ์ (`null` เช่น หลังจากกด ยกเลิก) จะไม่พิมพ์อะไรออกมา `cove methods` จะแสดงรายการเมธอดทั้งหมดและบอกว่าสามารถใช้งานได้ในขณะนี้หรือไม่

## ถามคำถาม

กล่องโต้ตอบทำงานในลักษณะเดียวกัน สคริปต์นี้จะถามชื่อของคุณและกล่าวทักทาย:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

เมื่อคุณแตะ ยกเลิก การเรียกใช้จะส่งคืน `None` ใน Python และ `null` ใน Node ซึ่งไม่ใช่ข้อผิดพลาด

## เมื่อเกิดข้อผิดพลาด

การเรียกใช้ที่ไม่ทำงานจะส่งข้อผิดพลาดพร้อมรหัสที่บอกสาเหตุ:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

รหัสที่พบบ่อยที่สุด: `permission-denied` (คุณปฏิเสธสิทธิ์การเข้าถึง สามารถเปลี่ยนได้ที่ การตั้งค่า › แอป › Cove) และ `needs-foreground` (เมธอดนี้แสดงผลบางอย่างบนหน้าจอ ดังนั้นต้องเปิด Cove ไว้) ดูรหัสทั้งหมดในภาษาที่เข้าใจง่ายพร้อมวิธีแก้ไขได้ที่: [เมื่อเกิดข้อผิดพลาด](troubleshooting.md)

## ตัวอย่างที่พร้อมรัน

Cove มาพร้อมสคริปต์ตัวอย่างสั้นๆ สำหรับทุกส่วนของ SDK เลือก **File › Open Examples** ใน Cove (หรือแตะไอคอนของ Cove ค้างไว้แล้วเลือก **Examples & Courses**) เปิดโฟลเดอร์ `cove-sdk` เปิดไฟล์ แล้วกด ▶ ดูรายการทั้งหมดได้ที่ [ตัวอย่าง](examples.md) พร้อมคำอธิบายว่าแต่ละตัวอย่างทำอะไรและอาจขอสิทธิ์ใดบ้าง

- `hello_device.py`: รวมสคริปต์ด้านบนไว้ในไฟล์เดียว: ข้อมูลอุปกรณ์ การสั่นที่สัมผัสได้ และประโยคที่พูดออกเสียง
- `dialogs.py`: ช่องข้อความ รายการ วันที่ การแจ้งเตือน และแบนเนอร์
- `notifications.py`: การแจ้งเตือนพร้อมปุ่มที่จะรันสคริปต์อีกครั้งเมื่อคุณแตะ
- `device_status.sh`: แบบเดียวกันจาก bash ด้วย `cove call` และ `jq`

แต่ละตัวอย่างจะจัดการกับฟีเจอร์ที่อุปกรณ์ไม่มี (เช่น ตัวจำลองไม่มีกล้อง) ด้วยข้อความสั้นๆ คุณจึงสามารถรันได้ทั้งหมด

## ขั้นตอนถัดไป

- สร้างวิดเจ็ตบนหน้าจอโฮม: [วิดเจ็ตดื่มน้ำ](guides/water-widget.md)
- รับข้อมูลกิจกรรมของวันนี้ทุกเช้า: [กำหนดการยามเช้า](guides/morning-agenda.md)
- รันสคริปต์จาก คำสั่งลัด หรือ Siri: [คำสั่งลัด](guides/shortcuts.md)
- พูดคุยกับโมเดลบนอุปกรณ์ของ Apple ด้วยแพ็กเกจ Python ของ Apple เอง ซึ่งเป็นโค้ดเดียวกับบน Mac: [แพ็กเกจ Python ของ Apple (apple_fm_sdk)](apple-foundation-models.md)
- ให้ผู้ช่วย AI เขียนสคริปต์ให้คุณ: รัน **Cove SDK: Add Instructions for AI to This Project** จาก Command Palette หรือดูที่ [การใช้งานร่วมกับผู้ช่วย AI](ai-assistants.md)
- เปิดเอกสารเหล่านี้จาก Cove: รัน **Cove SDK: Open Documentation** จาก Command Palette หรือเมนู Help เพื่อเปิดเอกสารบนเว็บไซต์ในภาษาของคุณ หรือเปิดสำเนาภาษาอังกฤษที่มีอยู่ใน Cove เมื่อคุณออฟไลน์
- ดูเมธอดทั้งหมด: [ข้อมูลอ้างอิง](reference/index.md)

# วิดเจ็ตติดตามการดื่มน้ำพร้อมปุ่มกด

สคริปต์จะกำหนดเลย์เอาต์ของวิดเจ็ตด้วย `extension.widget.set` จากนั้นวิดเจ็ตจะแสดงผลบนหน้าจอโฮม และปุ่มบนวิดเจ็ตจะรันสคริปต์อีกตัวเพื่อนับจำนวนแก้วและวาดวิดเจ็ตใหม่อีกครั้งโดยไม่ต้องเปิด Cove

## สิ่งที่คุณจะได้สร้าง

วิดเจ็ตขนาดเล็กที่มีรูปหยดน้ำ ข้อความ "5 of 8 glasses" แถบความคืบหน้า และปุ่ม "+1 glass" ทุกครั้งที่แตะจะบวกจำนวนแก้วเพิ่ม 1 และเริ่มนับใหม่ทุกวัน

## สิ่งที่ต้องใช้

- แอป Cove บน iPhone หรือ iPad ไม่ต้องขอสิทธิ์ใดๆ เพราะวิดเจ็ตไม่จำเป็นต้องใช้สิทธิ์
- ไฟล์สั้นๆ 3 ไฟล์ในโฟลเดอร์ `water` ภายในโฟลเดอร์ของ Cove (ใน iPhone ของฉัน › Cove › water)

## วิดเจ็ตจากสคริปต์ทำงานอย่างไร

- สคริปต์ของคุณจะส่งเลย์เอาต์ไปให้ ทั้งสแต็ก ข้อความ สัญลักษณ์ แถบความคืบหน้า และปุ่ม Cove จะบันทึกไว้แล้วให้วิดเจ็ต "Cove Script" เป็นตัววาด
- ตัววิดเจ็ตไม่ได้รันสคริปต์ของคุณเพื่อวาดตัวเอง แต่จะแสดงเลย์เอาต์ล่าสุดจนกว่าจะมีสคริปต์เรียก `set` อีกครั้ง
- ปุ่มจะระบุชื่อสคริปต์ไว้ เมื่อแตะปุ่ม ระบบจะรันสคริปต์นั้นในเบื้องหลัง แล้ววาดวิดเจ็ตใหม่อีกครั้ง
- สคริปต์ที่รันจากปุ่มจะไม่สามารถแสดงอะไรบนหน้าจอได้ เมธอดที่ต้องเปิด Cove อย่างกล่องโต้ตอบ ตัวเลือก และอื่นๆ จะล้มเหลวพร้อมแจ้ง `needs-foreground`

<a id="in-python"></a>

## สคริปต์ใน Python

`water/water.py` ทำหน้าที่เก็บจำนวนนับและวาดวิดเจ็ต:

```python
import json
from datetime import date
from pathlib import Path

import cove

GOAL = 8
STATE = Path(__file__).with_name("count.json")


def load():
    try:
        state = json.loads(STATE.read_text())
    except (FileNotFoundError, ValueError):
        state = {}
    if state.get("day") != date.today().isoformat():
        state = {"day": date.today().isoformat(), "glasses": 0}
    return state


def save(state):
    STATE.write_text(json.dumps(state))


def show(state):
    glasses = state["glasses"]
    cove.extension.widget.set(
        id="water",
        spec={
            "background": "#E8F4FF",
            "content": {"type": "vstack", "alignment": "leading", "spacing": 6, "children": [
                {"type": "symbol", "name": "drop.fill", "size": 24, "color": "blue"},
                {"type": "text", "text": f"{glasses} of {GOAL} glasses", "size": 18, "weight": "bold"},
                {"type": "progress", "value": min(glasses, GOAL), "total": GOAL, "color": "blue"},
                {"type": "button", "script": "water/add.py", "title": "+1 glass"},
            ]},
        },
        refresh={"script": "water/show.py", "minutes": 60},
    )
```

`water/add.py` คือสคริปต์ที่ปุ่มจะรัน:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` จะวาดวิดเจ็ตโดยไม่นับเพิ่ม คุณรันไฟล์นี้หนึ่งครั้งเพื่อสร้างวิดเจ็ต และ `refresh` ด้านบนก็จะรันไฟล์นี้ประมาณทุกชั่วโมงเพื่อให้วันใหม่เริ่มนับจากศูนย์

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## สคริปต์ใน Node

`water/water.mjs`:

```js
import { readFileSync, writeFileSync } from 'node:fs';
import { extension } from 'cove';

const GOAL = 8;
const STATE = new URL('./count.json', import.meta.url);
const today = () => new Date().toLocaleDateString('en-CA'); // YYYY-MM-DD, local time

export function load() {
  let state = {};
  try { state = JSON.parse(readFileSync(STATE, 'utf8')); } catch {}
  return state.day === today() ? state : { day: today(), glasses: 0 };
}

export function save(state) {
  writeFileSync(STATE, JSON.stringify(state));
}

export async function show(state) {
  await extension.widget.set({
    id: 'water',
    spec: {
      background: '#E8F4FF',
      content: { type: 'vstack', alignment: 'leading', spacing: 6, children: [
        { type: 'symbol', name: 'drop.fill', size: 24, color: 'blue' },
        { type: 'text', text: `${state.glasses} of ${GOAL} glasses`, size: 18, weight: 'bold' },
        { type: 'progress', value: Math.min(state.glasses, GOAL), total: GOAL, color: 'blue' },
        { type: 'button', script: 'water/add.mjs', title: '+1 glass' },
      ] },
    },
    refresh: { script: 'water/show.mjs', minutes: 60 },
  });
}
```

`water/add.mjs`:

```js
import { load, save, show } from './water.mjs';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.mjs`:

```js
import { load, show } from './water.mjs';

await show(load());
```

<a id="in-tsx"></a>

## สคริปต์ใน TypeScript พร้อม JSX

ในไฟล์ `.tsx` คุณสามารถเขียนเลย์เอาต์เป็น JSX ได้ โดย `VStack`, `Symbol`, `Text`, `Progress`, `Button` และคอมโพเนนต์อื่นๆ มาจาก `cove` ซึ่งแต่ละตัวจะสร้างโหนดเหมือนด้านบน เช่น `<Text size={18}>Hi</Text>` ก็คือ `{ type: 'text', text: 'Hi', size: 18 }` ตัวแก้ไขโค้ดจะช่วยเติมพร็อพและแจ้งเตือนจุดที่ผิดพลาดให้ด้วย

`water/water.tsx`:

```tsx
/** @jsxImportSource cove */
import { readFileSync, writeFileSync } from 'node:fs';
import { extension, VStack, Symbol, Text, Progress, Button } from 'cove';

const GOAL = 8;
const STATE = new URL('./count.json', import.meta.url);
const today = () => new Date().toLocaleDateString('en-CA'); // YYYY-MM-DD, local time

export type State = { day: string; glasses: number };

export function load(): State {
  let state: Partial<State> = {};
  try { state = JSON.parse(readFileSync(STATE, 'utf8')); } catch {}
  return state.day === today() ? (state as State) : { day: today(), glasses: 0 };
}

export function save(state: State) {
  writeFileSync(STATE, JSON.stringify(state));
}

export async function show(state: State) {
  await extension.widget.set({
    id: 'water',
    spec: {
      background: '#E8F4FF',
      content: (
        <VStack alignment="leading" spacing={6}>
          <Symbol name="drop.fill" size={24} color="blue" />
          <Text size={18} weight="bold">{state.glasses} of {GOAL} glasses</Text>
          <Progress value={Math.min(state.glasses, GOAL)} total={GOAL} color="blue" />
          <Button script="water/add.ts">+1 glass</Button>
        </VStack>
      ),
    },
    refresh: { script: 'water/show.ts', minutes: 60 },
  });
}
```

`water/add.ts`:

```ts
import { load, save, show } from './water.tsx';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.ts`:

```ts
import { load, show } from './water.tsx';

await show(load());
```

การทำงานของ JSX ในไฟล์นี้:

- บรรทัดแรก `/** @jsxImportSource cove */` จะบอก TypeScript และตัวแก้ไขโค้ดว่า JSX ในไฟล์นี้ใช้สร้างเลย์เอาต์วิดเจ็ต หากไม่มีบรรทัดนี้ Cove ก็ยังรันไฟล์ `.tsx` ที่อิมพอร์ต `cove` และไม่ได้อ้างถึง React ได้ แต่ตัวแก้ไขโค้ดจะแสดงข้อผิดพลาด หากต้องการตั้งค่าทั้งโฟลเดอร์ ให้ใส่ `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` ในไฟล์ `tsconfig.json`
- ข้อความภายใน `<Text>` คือข้อความที่จะแสดง ส่วนข้อความภายใน `<Button>` หรือ `<Link>` คือชื่อปุ่ม และ children อื่นๆ จะเป็นหน้าตาของปุ่มนั้น
- ข้อความในสแต็กจะกลายเป็นโหนดข้อความ ส่วน `null`, `false` และ `undefined` จะถูกข้ามไป ดังนั้นจึงเขียน `{done && <Text>Done</Text>}` ได้ และลิสต์ที่ได้จาก `map` จะถูกยุบรวมให้แบนลง
- คอมโพเนนต์ที่คุณสร้างเองคือฟังก์ชันที่คืนค่าโหนด: `function Drop() { return <Symbol name="drop.fill" />; }`
- ใช้ JSX ผสมกับอ็อบเจกต์ได้: child อาจเป็น `{ type: 'divider' }` ก็ได้ ในไฟล์ `.mjs` ที่ไม่มี JSX ให้เรียกคอมโพเนนต์เป็นฟังก์ชัน: `Text({ children: 'Hi' })`
- โหนด `date` ใช้ชื่อว่า `DateText` เพื่อไม่ให้ทับกับ `Date` ของ JavaScript เอง ส่วน `Symbol` จะทับ `Symbol` ของ JavaScript ในไฟล์นั้น จึงควรอิมพอร์ตด้วยชื่ออื่นหากต้องใช้ทั้งคู่: `import { Symbol as Icon } from 'cove'`

## นำไปวางบนหน้าจอโฮม

1. รัน `water/show.py` (หรือ `water/show.mjs`, `water/show.ts`) หนึ่งครั้งใน Cove โดยแตะ Run หรือพิมพ์ `python3 water/show.py` ในเทอร์มินัลจากโฟลเดอร์ของ Cove
2. แตะหน้าจอโฮมค้างไว้ แตะ แก้ไข แล้วเลือก เพิ่มวิดเจ็ต ค้นหา Cove แล้วเลือก **Cove Script** เลือกขนาดเล็กแล้วเพิ่มลงหน้าจอ
3. แตะวิดเจ็ตใหม่ค้างไว้แล้วแตะ แก้ไขวิดเจ็ต เลือก **water**
4. แตะ "+1 glass" ตัวเลขจะเพิ่มขึ้นหลังจากนั้นครู่หนึ่ง

พาธของสคริปต์ในเลย์เอาต์ (`script` ของปุ่ม, `refresh`) จะอ้างอิงจากโฟลเดอร์ของ Cove หรือใช้พาธเต็มก็ได้

## พื้นฐานเลย์เอาต์

โหนดหนึ่งๆ จะมีหน้าตาเป็น `{"type": ..., ...}` พร้อม `children` สำหรับสแต็ก ประเภทที่มีให้ใช้คือ `vstack`, `hstack`, `zstack`, `text`, `symbol` (ชื่อ SF Symbol), `image` (พาธไฟล์ โดย Cove จะคัดลอกและย่อขนาดให้), `spacer`, `divider`, `date` (นับถอยหลังแบบเรียลไทม์หรือเวลาสัมพัทธ์), `gauge`, `progress`, `button` และ `link` ทุกโหนดรองรับ `padding`, `frame`, `background`, `cornerRadius`, `opacity` และ `foreground` สีสามารถระบุเป็น `#RRGGBB` หรือชื่อสีอย่าง `blue`, `secondary` หรือ `accent` และหากใส่เป็นลิสต์ของสีจะได้เป็นการไล่ระดับสี

ใน JSX ประเภทเหล่านี้จะเป็นคอมโพเนนต์ที่ใช้พร็อพเหมือนกัน ได้แก่ `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (สำหรับ `date`), `Gauge`, `Progress`, `Button` และ `Link`

สำหรับขนาดต่างๆ ให้ระบุ `families`: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}` ขนาดใดที่ไม่ได้กำหนดโหนดเฉพาะไว้จะใช้ `content` แทน ดูรายการทั้งหมดได้ที่ [extension.widget.set](../reference/extension.md#extension.widget.set)

## ข้อจำกัด

- วิดเจ็ตหนึ่งอันมีได้สูงสุด 500 โหนด ซ้อนลึกได้สูงสุด 24 ระดับ ขนาดเลย์เอาต์ไม่เกิน 256 KB และมีรูปภาพได้ไม่เกิน 10 รูป เลย์เอาต์ที่ใหญ่กว่านี้จะล้มเหลวพร้อมแจ้ง `invalid-input`
- สคริปต์รีเฟรชจะรันประมาณทุก `minutes` (อย่างน้อย 15 นาที) โดย iOS จะเป็นผู้ตัดสินใจเวลาจริง ซึ่งมักจะช้ากว่านั้น
- วิดเจ็ตจะเปลี่ยนก็ต่อเมื่อสคริปต์เรียก `set` หากต้องการนาฬิกาหรือการนับถอยหลัง ให้ใช้โหนด `date` เพราะมันอัปเดตได้เอง
- สคริปต์จากปุ่มและสคริปต์รีเฟรชไม่มีหน้าต่าง การแจ้งเตือน ไฟล์ ปฏิทิน และเมธอดเงียบๆ อื่นๆ ใช้งานได้ แต่ `ui.*` ตัวเลือก และการสั่นจะใช้งานไม่ได้

## สิ่งที่อาจผิดพลาดได้

- วิดเจ็ตบอกว่าไม่มีอะไรจะแสดง: ให้รัน `show.py` หนึ่งครั้ง จากนั้นแก้ไขวิดเจ็ตแล้วเลือก `water` อีกครั้ง
- แตะแล้วไม่มีอะไรเกิดขึ้น: พาธ `script` ของปุ่มต้องชี้ไปยังไฟล์ที่มีอยู่จริงโดยอ้างอิงจากโฟลเดอร์ของ Cove ลองรัน `python3 water/add.py` ในเทอร์มินัลเพื่อดูข้อผิดพลาด
- `invalid-input`: id มีอักขระอื่นนอกเหนือจากตัวอักษร ตัวเลข `.`, `_` และ `-` หรือเลย์เอาต์เกินข้อจำกัดด้านบน ข้อความแจ้งเตือนจะบอกสาเหตุให้ทราบ

## ขั้นตอนถัดไป

- เวอร์ชันไฟล์เดียว: `widget_counter.py` ในโฟลเดอร์ `cove-sdk` ของ Examples ใน Cove เป็นตัวนับที่ปุ่ม +1 รันสคริปต์เดียวกัน ส่วน `water_widget.tsx` ในนั้นคือวิดเจ็ตนี้ที่เขียนรวมในไฟล์ TSX เดียว และ `countdown.mjs` แสดงตัวอย่างกิจกรรมสด
- ดูรายการและลบวิดเจ็ต: [extension.widget.list](../reference/extension.md#extension.widget.list) และ [extension.widget.remove](../reference/extension.md#extension.widget.remove)
- เตือนตัวเองให้ดื่มน้ำด้วยการแจ้งเตือนรายวัน: ดู [Your day in one morning notification](morning-agenda.md)
- อ่านเพิ่มเติมเกี่ยวกับการรันโดยไม่มีหน้าต่าง: [Concepts](../concepts.md)

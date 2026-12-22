# پانی کا حساب رکھنے والا بٹن دار ویجٹ

اسکرپٹ `extension.widget.set` سے ویجٹ کا لے آؤٹ بتاتی ہے۔ ویجٹ اسے ہوم اسکرین پر دکھاتا ہے۔ بٹن دبانے پر دوسری اسکرپٹ Cove کھولے بغیر ایک گلاس شمار کرتی ہے اور ویجٹ دوبارہ بناتی ہے۔

## آپ کیا بنائیں گے

ایک چھوٹا ویجٹ جس میں پانی کا قطرہ، «8 میں سے 5 گلاس»، پیش رفت دکھانے والی پٹی اور «+1 گلاس» کا بٹن ہے۔ ہر بار ٹیپ کرنے پر ایک گلاس بڑھتا ہے۔ گنتی ہر روز نئے سرے سے شروع ہوتی ہے۔

## کیا چاہیے

- iPhone یا iPad پر Cove۔ ویجٹس کے لیے کسی اجازت کی ضرورت نہیں۔
- Cove کے فولڈر میں `water` نام کے فولڈر کے اندر تین مختصر فائلیں (On My iPhone › Cove › water)۔

## اسکرپٹ والے ویجٹس کیسے کام کرتے ہیں

- آپ کی اسکرپٹ اسٹیکس، متن، علامتوں، پیش رفت کی پٹی اور بٹنوں پر مشتمل لے آؤٹ بھیجتی ہے۔ Cove اسے محفوظ کرتا ہے اور «Cove Script» ویجٹ اسے دکھاتا ہے۔
- ویجٹ خود کو دکھانے کے لیے آپ کی اسکرپٹ نہیں چلاتا۔ وہ آخری لے آؤٹ دکھاتا ہے، جب تک کوئی اسکرپٹ دوبارہ `set` کال نہ کرے۔
- بٹن میں اسکرپٹ کا نام ہوتا ہے۔ ٹیپ کرنے پر وہ اسکرپٹ پس منظر میں چلتی ہے، پھر ویجٹ دوبارہ دکھایا جاتا ہے۔
- بٹن سے چلنے والی اسکرپٹس اسکرین پر کچھ نہیں دکھا سکتیں۔ ڈائیلاگ، انتخاب کی ونڈوز اور Cove کھلا ہونے پر چلنے والے دوسرے میتھڈز `needs-foreground` دیتے ہیں۔

<a id="in-python"></a>

## Python میں اسکرپٹس

`water/water.py` گنتی محفوظ کرتی ہے اور ویجٹ دکھاتی ہے۔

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

بٹن `water/add.py` چلاتا ہے۔

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` گنتی بڑھائے بغیر ویجٹ دکھاتی ہے۔ ویجٹ بنانے کے لیے اسے ایک بار چلائیں۔ اوپر دیا گیا `refresh` بھی اسے تقریباً ہر گھنٹے چلاتا ہے، اس لیے نئے دن میں گنتی صفر سے شروع ہوتی ہے۔

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node میں اسکرپٹس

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

## TypeScript میں JSX کے ساتھ اسکرپٹس

آپ `.tsx` فائل میں لے آؤٹ JSX میں لکھ سکتے ہیں۔ `VStack`, `Symbol`, `Text`, `Progress`, `Button` اور دوسرے کمپوننٹس `cove` سے آتے ہیں۔ ہر کمپوننٹ اوپر جیسا نوڈ بناتا ہے۔ مثلاً `<Text size={18}>Hi</Text>` سے `{ type: 'text', text: 'Hi', size: 18 }` بنتا ہے۔ ایڈیٹر ان کے props خود مکمل کرتا ہے اور غلطیوں کی نشان دہی کرتا ہے۔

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

یہاں JSX اس طرح کام کرتا ہے۔

- پہلی سطر `/** @jsxImportSource cove */`، TypeScript اور ایڈیٹر کو بتاتی ہے کہ اس فائل کا JSX ویجٹ کا لے آؤٹ بناتا ہے۔ اس سطر کے بغیر بھی Cove ایسی `.tsx` فائل چلا لیتا ہے جو `cove` امپورٹ کرتی ہے اور React کا ذکر نہیں کرتی، مگر ایڈیٹر غلطیاں دکھاتا ہے۔ پورے فولڈر کے لیے اس کی `tsconfig.json` میں `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` رکھیں۔
- `<Text>` کے اندر لکھا متن وہیں دکھتا ہے۔ `<Button>` یا `<Link>` کے اندر کا متن اس کا عنوان بنتا ہے۔ باقی چائلڈ عناصر اس کی شکل طے کرتے ہیں۔
- اسٹیک کے اندر متن ایک ٹیکسٹ نوڈ بن جاتا ہے۔ `null`، `false` اور `undefined` چھوڑ دیے جاتے ہیں، اس لیے `{done && <Text>Done</Text>}` کام کرتا ہے۔ `map` سے ملنے والی فہرستیں ایک سطح پر آ جاتی ہیں۔
- آپ کے اپنے کمپوننٹس ایسے فنکشن ہیں جو نوڈ واپس کرتے ہیں، مثلاً `function Drop() { return <Symbol name="drop.fill" />; }`۔
- JSX اور آبجیکٹس ساتھ استعمال کر سکتے ہیں۔ مثلاً ایک چائلڈ `{ type: 'divider' }` ہو سکتا ہے۔ JSX کے بغیر `.mjs` فائل میں کمپوننٹ کو فنکشن کی طرح کال کریں، مثلاً `Text({ children: 'Hi' })`۔
- `date` نوڈ کا کمپوننٹ `DateText` ہے تاکہ JavaScript کا اپنا `Date` بھی کام کرتا رہے۔ `Symbol` اس فائل میں JavaScript کے اپنے `Symbol` کا نام استعمال کرتا ہے۔ دونوں چاہییں تو اسے دوسرے نام سے امپورٹ کریں، مثلاً `import { Symbol as Icon } from 'cove'`۔

## ہوم اسکرین پر لگائیں

1. Cove میں `water/show.py` (یا `water/show.mjs`، `water/show.ts`) ایک بار چلائیں۔ Run پر ٹیپ کریں یا Cove کے فولڈر سے ٹرمینل میں `python3 water/show.py` لکھیں۔
2. ہوم اسکرین کو دبا کر رکھیں، Edit اور پھر Add Widget پر ٹیپ کریں۔ Cove تلاش کریں اور **Cove Script** منتخب کریں۔ چھوٹا سائز منتخب کر کے ویجٹ شامل کریں۔
3. نئے ویجٹ کو دبا کر رکھیں اور Edit Widget پر ٹیپ کریں۔ **water** منتخب کریں۔
4. «+1 glass» پر ٹیپ کریں۔ ایک لمحے بعد گنتی بڑھ جائے گی۔

لے آؤٹ میں اسکرپٹ کے راستے (بٹن کا `script` اور `refresh`) Cove کے فولڈر کے لحاظ سے یا مکمل راستے ہو سکتے ہیں۔

## لے آؤٹ کی بنیادی باتیں

نوڈ کی شکل `{"type": ..., ...}` ہوتی ہے۔ اسٹیکس میں `children` بھی ہوتا ہے۔ اقسام میں `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbol کا نام)، `image` (فائل کا راستہ، جسے Cove کاپی کر کے چھوٹا کرتا ہے)، `spacer`, `divider`, `date` (چلتی ہوئی الٹی گنتی یا نسبتی وقت)، `gauge`, `progress`, `button` اور `link` شامل ہیں۔ ہر نوڈ `padding`, `frame`, `background`, `cornerRadius`, `opacity` اور `foreground` قبول کرتا ہے۔ رنگ `#RRGGBB` یا `blue`، `secondary` اور `accent` جیسے ناموں سے دیں۔ رنگوں کی فہرست سے گریڈیئنٹ بنتا ہے۔

JSX میں یہی اقسام انہی props والے کمپوننٹس ہیں۔ ان میں `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date` کے لیے)، `Gauge`, `Progress`, `Button` اور `Link` شامل ہیں۔

الگ سائز کے لیے `families` دیں، مثلاً `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`۔ جس سائز کا اپنا نوڈ نہ ہو وہ `content` استعمال کرتا ہے۔ پوری فہرست [extension.widget.set](../reference/extension.md#extension.widget.set) میں ہے۔

## حدود

- فی ویجٹ زیادہ سے زیادہ 500 نوڈز، 24 سطحوں کی گہرائی، 256 KB کا لے آؤٹ اور 10 تصاویر۔ بڑی لے آؤٹ پر `invalid-input` ملتا ہے۔
- ریفریش اسکرپٹ تقریباً ہر `minutes` منٹ (کم از کم 15) بعد چلتی ہے۔ اصل وقت iOS طے کرتا ہے اور اکثر اس میں تاخیر ہوتی ہے۔
- ویجٹ تبھی بدلتا ہے جب کوئی اسکرپٹ `set` کال کرے۔ گھڑی اور الٹی گنتی کے لیے `date` نوڈ استعمال کریں۔ یہ خود اپ ڈیٹ ہوتا ہے۔
- بٹن اور ریفریش سے چلنے والی اسکرپٹس کی کوئی ونڈو نہیں ہوتی۔ نوٹیفکیشن، فائلیں، کیلنڈر اور پس منظر میں چلنے والے دوسرے میتھڈز کام کرتے ہیں۔ `ui.*`، انتخاب کی ونڈوز اور لمسی ردعمل دستیاب نہیں ہوتے۔

## اگر کچھ غلط ہو جائے

- ویجٹ کہتا ہے کہ دکھانے کے لیے کچھ نہیں۔ `show.py` ایک بار چلائیں، پھر ویجٹ میں ترمیم کریں اور `water` دوبارہ منتخب کریں۔
- ٹیپ کرنے پر کچھ نہیں ہوتا۔ بٹن کا `script` راستہ Cove کے فولڈر کے لحاظ سے کسی موجودہ فائل کی طرف ہونا چاہیے۔ غلطیاں دیکھنے کے لیے ٹرمینل میں `python3 water/add.py` چلائیں۔
- `invalid-input` کا مطلب ہے کہ ID میں حروف، ہندسوں، `.`، `_` اور `-` کے علاوہ کوئی حرف ہے یا لے آؤٹ اوپر دی گئی حد سے باہر ہے۔ پیغام میں وجہ درج ہوتی ہے۔

## اگلے قدم

- ایک فائل والا ورژن دیکھیں۔ Cove کی Examples میں `cove-sdk` فولڈر کے اندر `widget_counter.py` کا +1 بٹن اسی اسکرپٹ کو چلاتا ہے۔ وہیں `water_widget.tsx` میں یہ ویجٹ ایک TSX فائل میں ہے۔ `countdown.mjs` ایک Live Activity دکھاتی ہے۔
- ویجٹس کی فہرست دیکھنے اور انہیں ہٹانے کے لیے [extension.widget.list](../reference/extension.md#extension.widget.list) اور [extension.widget.remove](../reference/extension.md#extension.widget.remove) استعمال کریں۔
- پانی پینے کی روزانہ یاد دہانی کے لیے [صبح کی ایک اطلاع میں پورے دن کا شیڈول](morning-agenda.md) دیکھیں۔
- ونڈو کے بغیر اسکرپٹ چلانے کی تفصیل [بنیادی تصورات](../concepts.md) میں دیکھیں۔

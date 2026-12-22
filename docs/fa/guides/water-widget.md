# ویجت دکمه‌دار برای پیگیری آب

یک اسکریپت با `extension.widget.set` چیدمان ویجت را تعریف می‌کند. ویجت آن را در صفحهٔ اصلی نشان می‌دهد و دکمه‌اش اسکریپت دیگری را اجرا می‌کند که بدون باز کردن Cove، یک لیوان به شمارش اضافه می‌کند و ویجت را دوباره نمایش می‌دهد.

## چه می‌سازید

ویجتی کوچک با یک قطره، متن «۵ از ۸ لیوان»، نوار پیشرفت و دکمهٔ «یک لیوان دیگر». هر بار که روی دکمه بزنید، یک لیوان اضافه می‌شود. شمارش هر روز از نو شروع می‌شود.

## چه لازم دارید

- Cove روی iPhone یا iPad. ویجت‌ها مجوزی لازم ندارند.
- سه فایل کوتاه در پوشهٔ `water` در پوشهٔ Cove (On My iPhone › Cove › water).

## ویجت‌های اسکریپتی چطور کار می‌کنند

- اسکریپت شما چیدمانی شامل پشته‌ها، متن، نمادها، نوار پیشرفت و دکمه‌ها می‌فرستد. Cove آن را ذخیره می‌کند و ویجت «Cove Script» آن را نمایش می‌دهد.
- ویجت آخرین چیدمان را نمایش می‌دهد تا اسکریپتی دوباره `set` را فراخوانی کند.
- هر دکمه به یک اسکریپت اشاره می‌کند. با زدن روی آن، اسکریپت در پس‌زمینه اجرا و ویجت دوباره نمایش داده می‌شود.
- اسکریپتی که با دکمه اجرا می‌شود نمی‌تواند چیزی روی صفحه نمایش دهد. پنجره‌های گفت‌وگو، انتخاب‌گرها و سایر متدهایی که به باز بودن Cove نیاز دارند با خطای `needs-foreground` روبه‌رو می‌شوند.

<a id="in-python"></a>

## اسکریپت‌ها در Python

`water/water.py` تعداد لیوان‌ها را نگه می‌دارد و ویجت را نمایش می‌دهد.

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

دکمه، `water/add.py` را اجرا می‌کند.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` ویجت را بدون افزایش شمارش نمایش می‌دهد. برای ایجاد ویجت یک بار آن را اجرا کنید. تنظیم `refresh` در بالا هم تقریباً هر ساعت آن را اجرا می‌کند تا روز جدید از صفر شروع شود.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## اسکریپت‌ها در Node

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

## اسکریپت‌ها در TypeScript با JSX

در فایل `.tsx` می‌توانید چیدمان را با JSX بنویسید. `VStack`، `Symbol`، `Text`، `Progress`، `Button` و اجزای دیگر از `cove` می‌آیند و همان گره‌های بالا را می‌سازند. مثلاً `<Text size={18}>Hi</Text>` معادل `{ type: 'text', text: 'Hi', size: 18 }` است. ویرایشگر ویژگی‌های اجزا را تکمیل و خطاها را مشخص می‌کند.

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

نحوهٔ کار JSX در اینجا:

- خط اول، یعنی `/** @jsxImportSource cove */`، به TypeScript و ویرایشگر می‌گوید JSX این فایل برای ساخت چیدمان ویجت است. بدون این خط، Cove همچنان فایل `.tsx` را که `cove` را وارد کرده و اشاره‌ای به React ندارد اجرا می‌کند، ولی ویرایشگر خطا نشان می‌دهد. برای اعمال تنظیم به کل پوشه، `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` را در `tsconfig.json` آن قرار دهید.
- نوشتهٔ داخل `<Text>` متن آن است. نوشتهٔ داخل `<Button>` یا `<Link>` عنوان آن است و فرزندان دیگر ظاهر آن را تعیین می‌کنند.
- متن داخل پشته به گرهٔ متنی تبدیل می‌شود. مقادیر `null`، `false` و `undefined` حذف می‌شوند، پس `{done && <Text>Done</Text>}` کار می‌کند. فهرست‌های حاصل از `map` به یک سطح تبدیل می‌شوند.
- مؤلفه‌های خودتان تابع‌هایی هستند که گره برمی‌گردانند، مثل `function Drop() { return <Symbol name="drop.fill" />; }`.
- می‌توانید JSX و اشیا را با هم به کار ببرید. مثلاً فرزند می‌تواند `{ type: 'divider' }` باشد. در فایل `.mjs` بدون JSX، مؤلفه‌ها را فراخوانی کنید، مثل `Text({ children: 'Hi' })`.
- گرهٔ `date` با `DateText` ساخته می‌شود تا بتوانید همچنان از `Date` خود JavaScript استفاده کنید. `Symbol` در آن فایل نام `Symbol` در JavaScript را می‌پوشاند. اگر به هر دو نیاز دارید، آن را با نام دیگری وارد کنید: `import { Symbol as Icon } from 'cove'`.

## افزودن به صفحهٔ اصلی

1. `water/show.py` (یا `water/show.mjs`، `water/show.ts`) را یک بار در Cove اجرا کنید. دکمهٔ اجرا را بزنید یا از پوشهٔ Cove در ترمینال `python3 water/show.py` را وارد کنید.
2. صفحهٔ اصلی را لمس کنید و نگه دارید، روی Edit و سپس Add Widget بزنید. Cove را پیدا کنید و **Cove Script** را انتخاب کنید. اندازهٔ کوچک را انتخاب و ویجت را اضافه کنید.
3. ویجت جدید را لمس کنید و نگه دارید، سپس روی Edit Widget بزنید و **water** را انتخاب کنید.
4. روی «+1 glass» بزنید. عدد پس از لحظه‌ای بیشتر می‌شود.

مسیر اسکریپت‌ها در چیدمان (`script` دکمه و `refresh`) می‌تواند نسبت به پوشهٔ Cove یا مطلق باشد.

## اصول چیدمان

هر گره به شکل `{"type": ..., ...}` است و پشته‌ها `children` هم دارند. انواع گره عبارت‌اند از `vstack`، `hstack`، `zstack`، `text`، `symbol` (نام یک SF Symbol)، `image` (مسیر فایلی که Cove کپی و کوچک می‌کند)، `spacer`، `divider`، `date` (شمارش معکوس زنده یا زمان نسبی)، `gauge`، `progress`، `button` و `link`. همهٔ گره‌ها `padding`، `frame`، `background`، `cornerRadius`، `opacity` و `foreground` می‌پذیرند. رنگ‌ها به شکل `#RRGGBB` یا نام‌هایی مثل `blue`، `secondary` یا `accent` هستند. فهرستی از رنگ‌ها یک گرادیان می‌سازد.

در JSX، انواع گره مؤلفه‌هایی با همان ویژگی‌ها هستند: `VStack`، `HStack`، `ZStack`، `Text`، `Symbol`، `Image`، `Spacer`، `Divider`، `DateText` (برای `date`)، `Gauge`، `Progress`، `Button` و `Link`.

برای تعریف اندازه‌های مختلف، `families` را بدهید: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. اندازه‌ای که گرهٔ جداگانه ندارد از `content` استفاده می‌کند. فهرست کامل در [extension.widget.set](../reference/extension.md#extension.widget.set) آمده است.

## محدودیت‌ها

- برای هر ویجت حداکثر ۵۰۰ گره، عمق ۲۴ سطح، ۲۵۶ کیلوبایت برای چیدمان و ۱۰ تصویر مجاز است. چیدمان‌های بزرگ‌تر خطای `invalid-input` می‌دهند.
- اسکریپت نوسازی تقریباً به فاصلهٔ تعیین‌شده در `minutes` اجرا می‌شود (حداقل ۱۵ دقیقه). زمان واقعی را iOS تعیین می‌کند و اغلب دیرتر است.
- ویجت فقط با فراخوانی `set` از یک اسکریپت تغییر می‌کند. برای ساعت و شمارش معکوس از گرهٔ `date` استفاده کنید که خودش به‌روز می‌شود.
- اسکریپت‌های دکمه و نوسازی پنجره ندارند. اعلان، فایل، تقویم و دیگر متدهای پس‌زمینه کار می‌کنند. `ui.*`، انتخاب‌گرها و بازخورد لمسی در این حالت در دسترس نیستند.

## رفع اشکال

- اگر ویجت می‌گوید چیزی برای نمایش ندارد، یک بار `show.py` را اجرا کنید، سپس ویجت را ویرایش کنید و دوباره `water` را انتخاب کنید.
- اگر با زدن دکمه اتفاقی نمی‌افتد، مسیر `script` دکمه باید نسبت به پوشهٔ Cove به فایلی موجود اشاره کند. برای دیدن خطاها، `python3 water/add.py` را در ترمینال اجرا کنید.
- خطای `invalid-input` یعنی شناسه نویسه‌ای غیر از حرف، رقم، `.`، `_` یا `-` دارد یا چیدمان از یکی از حدهای بالا گذشته است. پیام دلیل دقیق را می‌گوید.

## قدم‌های بعدی

- برای نمونهٔ تک‌فایلی، `widget_counter.py` را در پوشهٔ `cove-sdk` بخش نمونه‌های Cove ببینید. این شمارنده با دکمهٔ ‎+1 همان اسکریپت را اجرا می‌کند. در همان پوشه، `water_widget.tsx` این ویجت را در یک فایل TSX می‌سازد و `countdown.mjs` یک Live Activity نمایش می‌دهد.
- برای فهرست کردن و حذف ویجت‌ها، از [extension.widget.list](../reference/extension.md#extension.widget.list) و [extension.widget.remove](../reference/extension.md#extension.widget.remove) استفاده کنید.
- برای یادآوری روزانهٔ نوشیدن آب، [برنامهٔ روز در یک اعلان صبحگاهی](morning-agenda.md) را ببینید.
- برای اطلاعات بیشتر دربارهٔ اجرای بدون پنجره، [مفاهیم](../concepts.md) را ببینید.

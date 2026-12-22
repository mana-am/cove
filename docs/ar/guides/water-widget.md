# أداة بزر لتتبّع شرب الماء

يصف سكربت تخطيط الأداة باستخدام `extension.widget.set`. تعرض الأداة التخطيط على الشاشة الرئيسية، ويشغّل زرها سكربتًا آخر يضيف كوبًا إلى العدّاد ويعيد رسم الأداة من دون فتح Cove.

## ما ستنشئه

أداة صغيرة فيها قطرة ماء وعبارة «5 من 8 أكواب» وشريط تقدم وزر «+1 كوب». تضيف كل ضغطة كوبًا. يبدأ العد من الصفر كل يوم.

## ما تحتاج إليه

- Cove على iPhone أو iPad. لا تحتاج الأدوات إلى أذونات.
- ثلاثة ملفات قصيرة في مجلد `water` داخل مجلد Cove («على الـ iPhone الخاص بي» › Cove › water).

## كيف تعمل أدوات السكربتات

- يرسل سكربتك تخطيطًا يضم حاويات ونصوصًا ورموزًا وشريط تقدم وأزرارًا. يحفظ Cove التخطيط وترسمه أداة «Cove Script».
- تعرض الأداة آخر تخطيط وصلها إلى أن يستدعي سكربت `set` مجددًا. لا تشغّل الأداة السكربت لترسم نفسها.
- يحدد الزر سكربتًا. عند الضغط عليه يُشغّل السكربت في الخلفية، ثم يُعاد رسم الأداة.
- لا يمكن للسكربتات التي تعمل من زر عرض أي شيء على الشاشة. تفشل مربعات الحوار والمنتقيات وغيرها من الطرق التي تتطلب فتح Cove بالخطأ `needs-foreground`.

<a id="in-python"></a>

## السكربتات في Python

يحفظ `water/water.py` العدد ويرسم الأداة:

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

يشغّل الزر `water/add.py`:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

يرسم `water/show.py` الأداة دون زيادة العدد. شغّله مرة واحدة لإنشاء الأداة. يشغّله إعداد `refresh` أعلاه أيضًا مرة كل ساعة تقريبًا، ليبدأ اليوم الجديد من الصفر.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## السكربتات في Node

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

## السكربتات في TypeScript باستخدام JSX

في ملف `.tsx` يمكنك كتابة التخطيط بصيغة JSX. تأتي `VStack` و`Symbol` و`Text` و`Progress` و`Button` وغيرها من `cove`. ينشئ كل مكوّن العقدة نفسها الموضّحة أعلاه. مثلًا، `<Text size={18}>Hi</Text>` يقابل `{ type: 'text', text: 'Hi', size: 18 }`. يقترح المحرر إكمال الخصائص ويشير إلى الأخطاء.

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

كيف تعمل JSX هنا:

- يحدد السطر الأول، `/** @jsxImportSource cove */`، لـ TypeScript والمحرر أن JSX في هذا الملف تُنشئ تخطيطات للأدوات. يظل Cove قادرًا على تشغيل ملف `.tsx` يستورد `cove` ولا يذكر React دون هذا السطر، لكن المحرر سيعرض أخطاء. لتطبيق الإعداد على مجلد كامل، أضف `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` إلى ملف `tsconfig.json` فيه.
- النص داخل `<Text>` هو محتواه النصي. والنص داخل `<Button>` أو `<Link>` هو عنوانه، فيما تحدد العناصر الفرعية الأخرى مظهره.
- يتحوّل النص داخل الحاوية إلى عقدة نصية. يجري تجاهل `null` و`false` و`undefined`، لذا يعمل `{done && <Text>Done</Text>}`. وتُدمج عناصر القوائم الناتجة من `map` في مستوى واحد.
- مكوّناتك الخاصة هي دوال تعيد عقدة، مثل `function Drop() { return <Symbol name="drop.fill" />; }`.
- يمكنك الجمع بين JSX والكائنات. يمكن أن يكون العنصر الفرعي `{ type: 'divider' }`. وفي ملف `.mjs` دون JSX، استدعِ المكوّنات مباشرة: `Text({ children: 'Hi' })`.
- اسم مكوّن العقدة `date` هو `DateText` ليظل `Date` الخاص بـ JavaScript متاحًا. أما `Symbol` فيحجب `Symbol` الخاص بـ JavaScript داخل الملف. إذا احتجت إلى الاثنين، فاستورد المكوّن باسم مختلف: `import { Symbol as Icon } from 'cove'`.

## إضافة الأداة إلى الشاشة الرئيسية

1. شغّل `water/show.py` (أو `water/show.mjs` أو `water/show.ts`) مرة في Cove. اضغط على «تشغيل»، أو اكتب `python3 water/show.py` في الطرفية من مجلد Cove.
2. المس الشاشة الرئيسية مطولًا، واضغط على «تعديل»، ثم «إضافة أداة». ابحث عن Cove واختر **Cove Script**. اختر الحجم الصغير وأضف الأداة.
3. المس الأداة الجديدة مطولًا واضغط على «تحرير الأداة». اختر **water**.
4. اضغط على «+1 glass». سيزداد العدد بعد لحظة.

تُكتب مسارات السكربتات في التخطيط (`script` للزر و`refresh`) إما كنسبية إلى مجلد Cove أو كمسارات مطلقة.

## أساسيات التخطيط

تُكتب العقدة بصيغة `{"type": ..., ...}`، وتحتوي الحاويات على `children`. الأنواع المتاحة هي `vstack` و`hstack` و`zstack` و`text` و`symbol` (اسم رمز من SF Symbols) و`image` (مسار ملف ينسخه Cove ويصغّره) و`spacer` و`divider` و`date` (عدّ تنازلي مباشر أو وقت نسبي) و`gauge` و`progress` و`button` و`link`. تقبل كل عقدة `padding` و`frame` و`background` و`cornerRadius` و`opacity` و`foreground`. تُكتب الألوان بصيغة `#RRGGBB` أو بأسماء مثل `blue` و`secondary` و`accent`. وتمثّل قائمة الألوان تدرّجًا لونيًا.

في JSX، تظهر الأنواع كمكوّنات بالخصائص نفسها: `VStack` و`HStack` و`ZStack` و`Text` و`Symbol` و`Image` و`Spacer` و`Divider` و`DateText` (لنوع `date`) و`Gauge` و`Progress` و`Button` و`Link`.

لتخصيص التخطيط حسب الحجم، استخدم `families`: ‏`{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. يستخدم أي حجم لا توجد له عقدة خاصة قيمة `content`. تجد القائمة الكاملة في [extension.widget.set](../reference/extension.md#extension.widget.set).

## الحدود

- الحد الأقصى لكل أداة 500 عقدة و24 مستوى من التداخل و256 كيلوبايت للتخطيط و10 صور. تفشل التخطيطات التي تتجاوز هذه الحدود بالخطأ `invalid-input`.
- يُشغّل سكربت التحديث كل `minutes` دقيقة تقريبًا، بحد أدنى 15 دقيقة. يحدد iOS الموعد الفعلي، وغالبًا ما يكون لاحقًا.
- تتغير الأداة عند استدعاء سكربت لـ `set`. استخدم عقدة `date` للساعات والعدّ التنازلي، فهي تتحدث تلقائيًا.
- تعمل سكربتات الأزرار والتحديث دون نافذة. تعمل الإشعارات والملفات والتقويم والطرق الأخرى التي لا تتطلب عرض Cove، بينما تتعذر `ui.*` والمنتقيات والاستجابات اللمسية.

## المشكلات المحتملة

- الأداة تعرض رسالة تفيد بعدم وجود محتوى: شغّل `show.py` مرة، ثم حرّر الأداة واختر `water` مجددًا.
- لا يحدث شيء عند الضغط: يجب أن يشير مسار `script` للزر إلى ملف موجود نسبةً إلى مجلد Cove. جرّب `python3 water/add.py` في الطرفية لترى الأخطاء.
- `invalid-input`: يحتوي المعرّف على محارف غير الحروف والأرقام و`.` و`_` و`-`، أو يتجاوز التخطيط أحد الحدود المذكورة أعلاه. تحدد رسالة الخطأ السبب.

## الخطوات التالية

- لتجربة نسخة بملف واحد، افتح `widget_counter.py` في مجلد `cove-sdk` ضمن أمثلة Cove. فيه عدّاد يشغّل زر +1 فيه السكربت نفسه. ويتضمن المجلد أيضًا `water_widget.tsx`، وهو نسخة من هذه الأداة في ملف TSX واحد. ويعرض `countdown.mjs` نشاطًا مباشرًا.
- لعرض الأدوات وحذفها، استخدم [extension.widget.list](../reference/extension.md#extension.widget.list) و[extension.widget.remove](../reference/extension.md#extension.widget.remove).
- لتذكير نفسك بشرب الماء بإشعار يومي، راجع [يومك في إشعار صباحي واحد](morning-agenda.md).
- لمزيد من المعلومات عن التشغيل دون نافذة، راجع [المفاهيم](../concepts.md).

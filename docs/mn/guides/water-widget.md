# Товчтой усны тоолуурын виджет

Скрипт `extension.widget.set`-ээр виджетийн бүтцийг тодорхойлно. Виджет тэр бүтцийг нүүр дэлгэцэд харуулна. Товчийг дарахад өөр скрипт ажиллаж, Cove-ийг нээлгүйгээр уусан усны тоонд нэг аяга нэмээд виджетийг дахин дүрсэлнэ.

## Хийх зүйл

Жижиг виджетэд усны дусал, «8 аяганаас 5», явцын зурвас, «+1 аяга» гэсэн товч байна. Товч дарах бүрд нэг аяга нэмэгдэнэ. Тоолуур өдөр бүр тэгээс эхэлнэ.

## Хэрэгтэй зүйлс

- iPhone эсвэл iPad дээрх Cove. Виджетэд зөвшөөрөл шаардахгүй.
- Cove-ийн хавтас доторх `water` хавтаст байрлах гурван жижиг файл (On My iPhone › Cove › water).

## Скриптээр удирддаг виджет хэрхэн ажилладаг вэ

- Скрипт нь бүлэг, бичвэр, тэмдэг, явцын зурвас, товч зэргээс бүрдэх бүтцийг илгээнэ. Cove бүтцийг хадгалж, «Cove Script» виджет түүнийг дүрсэлнэ.
- Виджет өөрийгөө дүрслэхийн тулд скриптийг ажиллуулдаггүй. Скрипт дахин `set` дуудах хүртэл сүүлд илгээсэн бүтэц харагдана.
- Товчид ажиллуулах скриптийг зааж өгнө. Товчийг дарахад скрипт далд горимд ажиллаад виджет дахин дүрслэгдэнэ.
- Товчоор ажиллуулсан скрипт дэлгэцэд юм харуулах боломжгүй. Харилцах цонх, сонгогч болон Cove нээлттэй үед л ашиглах бусад метод `needs-foreground` алдаа гаргана.

<a id="in-python"></a>

## Python скриптүүд

`water/water.py` тоог хадгалж, виджетийг дүрсэлнэ.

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

Товч `water/add.py` скриптийг ажиллуулна.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` тоог нэмэлгүйгээр виджетийг дүрсэлнэ. Виджет үүсгэхдээ нэг удаа ажиллуулна. Дээрх `refresh` мөн ойролцоогоор цаг тутам ажиллуулдаг тул шинэ өдөр тэгээс эхэлнэ.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node скриптүүд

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

## JSX ашигласан TypeScript скриптүүд

`.tsx` файлд бүтцийг JSX-ээр бичиж болно. `VStack`, `Symbol`, `Text`, `Progress`, `Button` болон бусад компонентыг `cove`-оос авна. Тэдгээр нь дээрхтэй ижил зангилаа үүсгэнэ. Жишээ нь `<Text size={18}>Hi</Text>` нь `{ type: 'text', text: 'Hi', size: 18 }`-тай адил. Засварлагч компонентын шинж чанарыг автоматаар гүйцээж, алдааг тэмдэглэнэ.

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

Энд JSX дараах байдлаар ажиллана.

- Эхний мөрийн `/** @jsxImportSource cove */` нь энэ файл дахь JSX виджетийн бүтэц үүсгэдгийг TypeScript болон засварлагчид заана. Энэ мөр байхгүй ч `cove`-ийг импортолсон, React дурдаагүй `.tsx` файлыг Cove ажиллуулна. Харин засварлагч алдаа заана. Тохиргоог хавтас даяар хэрэглэх бол `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}`-г тухайн хавтасны `tsconfig.json` файлд оруулна.
- `<Text>` доторх бичвэр нь түүний агуулга. `<Button>` эсвэл `<Link>` доторх бичвэр нь гарчиг болж, бусад дэд элемент нь харагдах байдлыг тодорхойлно.
- Бүлэг доторх бичвэр бичвэрийн зангилаа болно. `null`, `false`, `undefined`-ийг алгасдаг тул `{done && <Text>Done</Text>}` ажиллана. `map`-ийн буцаасан жагсаалтыг нэг түвшинд задлана.
- Өөрийн компонент нь зангилаа буцаадаг функц байна. Жишээ нь `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX болон объектыг хольж болно. Дэд элемент нь `{ type: 'divider' }` байж болно. JSX ашигладаггүй `.mjs` файлд компонентыг шууд дуудна. Жишээ нь `Text({ children: 'Hi' })`.
- `date` зангилааг `DateText` гэж нэрлэдэг тул JavaScript-ийн өөрийн `Date` хэвийн ажиллана. `Symbol` нь тухайн файлд JavaScript-ийн өөрийн `Symbol` нэрийг дарна. Хоёуланг нь ашиглах бол өөр нэрээр импортлоорой: `import { Symbol as Icon } from 'cove'`.

## Нүүр дэлгэцэд нэмэх

1. Cove-д `water/show.py` (эсвэл `water/show.mjs`, `water/show.ts`)-ийг нэг удаа ажиллуулна. Run товчийг дарах эсвэл Cove-ийн хавтаснаас терминалд `python3 water/show.py` гэж бичнэ.
2. Нүүр дэлгэцийг удаан дараад Edit, дараа нь Add Widget-ийг товшино. Cove-ийг олоод **Cove Script**-ийг сонгоно. Жижиг хэмжээг сонгож виджетээ нэмнэ.
3. Шинэ виджетийг удаан дараад Edit Widget-ийг товшино. **water**-ийг сонгоно.
4. «+1 glass» товчийг дарна. Удалгүй тоо нэмэгдэнэ.

Бүтэц доторх скриптийн зам (товчны `script`, `refresh`) нь Cove-ийн хавтастай харьцангуй эсвэл бүтэн зам байж болно.

## Бүтцийн үндэс

Зангилааг `{"type": ..., ...}` хэлбэрээр бичнэ. Бүлэгт `children` өгнө. Төрлүүд нь `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbol-ийн нэр), `image` (файлын зам, Cove хуулж жижигрүүлнэ), `spacer`, `divider`, `date` (шинэчлэгддэг тоолуур эсвэл харьцангуй хугацаа), `gauge`, `progress`, `button`, `link` юм. Зангилаа бүр `padding`, `frame`, `background`, `cornerRadius`, `opacity`, `foreground` утгыг хүлээн авна. Өнгийг `#RRGGBB` хэлбэрээр эсвэл `blue`, `secondary`, `accent` зэрэг нэрээр өгнө. Өнгөний жагсаалт өгвөл өнгөний уусалт үүснэ.

JSX-д ижил шинж чанартай компонентууд хэрэглэнэ: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date`-д), `Gauge`, `Progress`, `Button`, `Link`.

Өөр өөр хэмжээнд зориулж `families` өгнө: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Тусдаа зангилаа заагаагүй хэмжээ `content`-ийг ашиглана. Бүрэн жагсаалтыг [extension.widget.set](../reference/extension.md#extension.widget.set)-ээс үзээрэй.

## Хязгаарлалт

- Нэг виджет дээд тал нь 500 зангилаа, 24 түвшин, 256 КБ бүтэц, 10 зурагтай байна. Хязгаараас хэтэрвэл `invalid-input` алдаа гарна.
- Шинэчлэх скрипт ойролцоогоор `minutes` минут тутам ажиллана (хамгийн багадаа 15 минут). Яг хэзээ ажиллахыг iOS шийддэг бөгөөд ихэнхдээ арай хожуу ажиллана.
- Скрипт `set` дуудах үед л виджет өөрчлөгдөнө. Цаг болон үлдсэн хугацааг харуулахдаа өөрөө шинэчлэгддэг `date` зангилааг ашиглаарай.
- Товч болон шинэчлэлтийн скрипт цонхгүй ажилладаг. Мэдэгдэл, файл, хуанли зэрэг дэлгэц шаардахгүй метод ажиллана. `ui.*`, сонгогч, чичиргээт хариу үйлдэл ажиллахгүй.

## Алдаа гарвал

- Виджет харуулах зүйлгүй гэсэн бол `show.py`-г нэг удаа ажиллуулаад, виджетээ засан `water`-ийг дахин сонгоно.
- Товч дарахад юу ч болохгүй бол товчны `script` замыг шалгаарай. Зам Cove-ийн хавтастай харьцангуй бөгөөд байгаа файлыг заах ёстой. Алдааг харахын тулд терминалд `python3 water/add.py` гэж ажиллуулж үзээрэй.
- `invalid-input` алдаа гарвал ID-д үсэг, цифр, `.`, `_`, `-`-ээс өөр тэмдэгт орсон эсвэл бүтэц дээрх хязгаарын аль нэгийг давсан байна. Алдааны мэдэгдэлд аль нь болохыг заана.

## Дараагийн алхам

- Нэг файлтай хувилбарыг Cove-ийн жишээнүүдийн `cove-sdk` хавтаснаас үзээрэй. `widget_counter.py` нь +1 товчоороо өөрийн скриптийг ажиллуулдаг тоолуур. Тэр хавтасны `water_widget.tsx` нь энэ виджетийн нэг TSX файлтай хувилбар. `countdown.mjs` нь Live Activity харуулна.
- Виджетүүдийг жагсаах болон устгахдаа [extension.widget.list](../reference/extension.md#extension.widget.list), [extension.widget.remove](../reference/extension.md#extension.widget.remove)-ийг ашиглана.
- Өдөр бүр ус уух сануулга авахын тулд [Өдрийн хуваарь өглөөний нэг мэдэгдлээр](morning-agenda.md)-ийг үзээрэй.
- Цонхгүй ажиллуулах талаар [Үндсэн ойлголтууд](../concepts.md)-аас дэлгэрүүлж уншаарай.

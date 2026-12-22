# Виџет за следење на внесот на вода со копче

Скриптата го задава распоредот со `extension.widget.set`. Виџетот го прикажува на почетниот екран, а копчето стартува друга скрипта што додава една чаша и повторно го исцртува виџетот без да го отвори Cove.

## Што ќе направите

Мал виџет со капка, текст „5 од 8 чаши“, лента за напредок и копче „+1 чаша“. Секој допир додава по една чаша. Бројачот се враќа на нула секој ден.

## Што ви треба

- Cove на iPhone или iPad. На виџетите не им требаат дозволи.
- Три кратки датотеки во папката `water` во папката на Cove (On My iPhone › Cove › water).

## Како работат виџетите со скрипти

- Скриптата испраќа распоред со групи елементи, текст, симболи, лента за напредок и копчиња. Cove го зачувува, а виџетот „Cove Script“ го прикажува.
- Виџетот го прикажува последниот распоред додека некоја скрипта повторно не повика `set`. За самиот приказ не ја извршува скриптата.
- Копчето задава скрипта. Кога ќе го допрете, скриптата се извршува во заднина, а виџетот повторно се исцртува.
- Скриптите што се стартуваат со копче работат без приказ на екранот. Дијалозите, изборниците и другите методи што бараат отворен Cove враќаат `needs-foreground`.

<a id="in-python"></a>

## Скриптите во Python

`water/water.py` го чува бројот на чаши и го исцртува виџетот:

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

Копчето ја стартува `water/add.py`:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` го исцртува виџетот без да додаде чаша. Стартувајте ја еднаш за да го создадете виџетот. Поставката `refresh` погоре ја стартува приближно секој час, па секој нов ден почнува од нула.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Скриптите во Node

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

## Скриптите во TypeScript со JSX

Во датотека `.tsx` можете да го напишете распоредот како JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` и другите компоненти доаѓаат од `cove` и ги создаваат истите јазли како погоре. На пример, `<Text size={18}>Hi</Text>` одговара на `{ type: 'text', text: 'Hi', size: 18 }`. Уредувачот ги дополнува нивните својства и ги означува грешките.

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

Како работи JSX тука:

- Првиот ред, `/** @jsxImportSource cove */`, им кажува на TypeScript и на уредувачот дека JSX во оваа датотека задава распоред на виџет. Cove ќе ја изврши датотеката `.tsx` и без тој ред ако таа увезува `cove` и не го споменува React, но уредувачот ќе прикаже грешки. За цела папка додајте `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` во нејзината датотека `tsconfig.json`.
- Текстот во `<Text>` е неговата содржина. Текстот во `<Button>` или `<Link>` е неговиот наслов, а другите подредени елементи го одредуваат изгледот.
- Текстот во група станува текстуален јазол. Вредностите `null`, `false` и `undefined` се изоставуваат, па `{done && <Text>Done</Text>}` работи. Вгнездените списоци од `map` се спојуваат во еден список.
- Сопствените компоненти се функции што враќаат јазол, на пример `function Drop() { return <Symbol name="drop.fill" />; }`.
- Можете да комбинирате JSX и објекти. Подреден елемент може да биде `{ type: 'divider' }`. Во датотека `.mjs` без JSX, повикајте ја компонентата како функција, на пример `Text({ children: 'Hi' })`.
- За јазолот `date` се користи `DateText`, па вградениот `Date` од JavaScript и понатаму работи. `Symbol` во таа датотека го засенува вградениот `Symbol` од JavaScript. Ако ви требаат двата, увезете го под друго име со `import { Symbol as Icon } from 'cove'`.

## Додајте го на почетниот екран

1. Стартувајте ја `water/show.py` (или `water/show.mjs`, `water/show.ts`) еднаш во Cove. Допрете Run или напишете `python3 water/show.py` во терминалот од папката на Cove.
2. Допрете и задржете на почетниот екран, допрете Edit, па Add Widget. Најдете го Cove и изберете **Cove Script**. Изберете ја малата големина и додајте го виџетот.
3. Допрете и задржете на новиот виџет и допрете Edit Widget. Изберете **water**.
4. Допрете „+1 glass“. Бројот ќе се зголеми по кратко време.

Патеките до скриптите во распоредот (`script` за копчето и `refresh`) може да бидат релативни на папката на Cove или апсолутни.

## Основи на распоредот

Јазолот има облик `{"type": ..., ...}`, со `children` за групите. Достапни се `vstack`, `hstack`, `zstack`, `text`, `symbol` (име на симбол од SF Symbols), `image` (патека до датотека што Cove ја копира и намалува), `spacer`, `divider`, `date` (одбројување во живо или релативно време), `gauge`, `progress`, `button` и `link`. Секој јазол прифаќа `padding`, `frame`, `background`, `cornerRadius`, `opacity` и `foreground`. Боите се задаваат како `#RRGGBB` или со имиња како `blue`, `secondary` или `accent`. Список од бои дава градиент.

Во JSX типовите се компоненти со истите својства. Тоа се `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (за `date`), `Gauge`, `Progress`, `Button` и `Link`.

За различни големини задајте `families` во облик `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Големината без свој јазол користи `content`. Целиот список е во документацијата за [extension.widget.set](../reference/extension.md#extension.widget.set).

## Ограничувања

- Најмногу 500 јазли, 24 нивоа на вгнездување, 256 KB за распоредот и 10 слики по виџет. Поголемите распореди враќаат `invalid-input`.
- Скриптата за освежување се извршува приближно на секои `minutes` минути (најмалку 15). iOS го одредува точниот момент, често подоцна.
- Виџетот се менува само кога скрипта ќе повика `set`. За часовници и одбројување користете јазол `date`, кој се ажурира сам.
- Скриптите за копчиња и освежување работат без прозорец. Достапни се известувања, датотеки, календар и други методи што работат во заднина. `ui.*`, изборниците и хаптиката се недостапни.

## Можни проблеми

- Ако виџетот вели дека нема што да прикаже, стартувајте ја `show.py` еднаш, уредете го виџетот и повторно изберете `water`.
- Ако ништо не се случи при допир, проверете дали патеката `script` на копчето води до постојна датотека и е релативна на папката на Cove. Пробајте со `python3 water/add.py` во терминалот за да ги видите грешките.
- `invalid-input` значи дека идентификаторот содржи знаци освен букви, цифри, `.`, `_` и `-` или дека распоредот надминува некое од ограничувањата погоре. Пораката ја наведува причината.

## Следни чекори

- Верзии во една датотека има во папката `cove-sdk` меѓу примерите во Cove. `widget_counter.py` е бројач чие копче +1 ја стартува истата скрипта, а `water_widget.tsx` е овој виџет во една TSX-датотека. `countdown.mjs` прикажува Live Activity.
- За да ги наведете или отстраните виџетите, користете [extension.widget.list](../reference/extension.md#extension.widget.list) и [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- За дневен потсетник да пиете вода, видете [Вашиот ден во едно утринско известување](morning-agenda.md).
- За повеќе информации за извршувањето без прозорец, видете [Основни поими](../concepts.md).

# Віджэт для ўліку вады з кнопкай

Скрыпт задае макет праз `extension.widget.set`, а віджэт паказвае яго на галоўным экране. Кнопка запускае іншы скрыпт, які дадае шклянку да лічыльніка і абнаўляе віджэт без адкрыцця Cove.

## Што вы створыце

Невялікі віджэт з кропляй, надпісам «5 з 8 шклянак», паласой прагрэсу і кнопкай «+1 шклянка». Кожнае націсканне дадае шклянку. Штодня лічыльнік пачынае з нуля.

## Што спатрэбіцца

- Cove на iPhone або iPad. Для віджэтаў дазволы не патрэбныя.
- Тры невялікія файлы ў папцы `water` у папцы Cove («На маім iPhone» › Cove › water).

## Як працуюць віджэты са скрыптамі

- Скрыпт дасылае макет са стэкамі, тэкстам, сімваламі, паласой прагрэсу і кнопкамі. Cove захоўвае яго, а віджэт «Cove Script» адлюстроўвае.
- Віджэт паказвае апошні захаваны макет, пакуль скрыпт зноў не выкліча `set`. Для самога адлюстравання скрыпт не запускаецца.
- У кнопцы задаецца скрыпт. Націсканне запускае яго ў фонавым рэжыме, пасля чаго віджэт абнаўляецца.
- Скрыпты кнопак працуюць без доступу да экрана. Дыялогі, вокны выбару і іншыя метады, якім патрэбна адкрытая праграма Cove, вяртаюць памылку `needs-foreground`.

<a id="in-python"></a>

## Скрыпты на Python

`water/water.py` захоўвае паказанне лічыльніка і адлюстроўвае віджэт.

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

Кнопка запускае `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` адлюстроўвае віджэт без дадавання шклянкі. Запусціце яго адзін раз, каб стварыць віджэт. Параметр `refresh` вышэй таксама запускае яго прыкладна штогадзіну, таму з пачаткам новага дня лічыльнік скідаецца да нуля.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Скрыпты на Node

`water/water.mjs`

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

`water/add.mjs`

```js
import { load, save, show } from './water.mjs';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.mjs`

```js
import { load, show } from './water.mjs';

await show(load());
```

<a id="in-tsx"></a>

## Скрыпты на TypeScript з JSX

У файле `.tsx` макет можна запісаць на JSX. Кампаненты `VStack`, `Symbol`, `Text`, `Progress`, `Button` і іншыя імпартуюцца з `cove`. Кожны стварае такі ж вузел, як у прыкладах вышэй. Напрыклад, `<Text size={18}>Hi</Text>` адпавядае `{ type: 'text', text: 'Hi', size: 18 }`. Рэдактар прапануе аўтадапаўненне ўласцівасцей і падсвечвае памылкі.

`water/water.tsx`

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

`water/add.ts`

```ts
import { load, save, show } from './water.tsx';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.ts`

```ts
import { load, show } from './water.tsx';

await show(load());
```

Як тут працуе JSX

- Першы радок, `/** @jsxImportSource cove */`, паведамляе TypeScript і рэдактару, што JSX у файле апісвае макет віджэта. Без гэтага радка Cove усё роўна запусціць файл `.tsx`, калі той імпартуе `cove` і не згадвае React, але рэдактар пакажа памылкі. Каб наладзіць усю папку, дадайце `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` у яе файл `tsconfig.json`.
- Тэкст унутры `<Text>` становіцца змесцівам вузла. Тэкст унутры `<Button>` або `<Link>` становіцца загалоўкам, а астатнія даччыныя элементы вызначаюць выгляд.
- Тэкст у стэку становіцца тэкставым вузлом. Значэнні `null`, `false` і `undefined` прапускаюцца, таму `{done && <Text>Done</Text>}` працуе. Спісы з `map` разгортваюцца ў адзін узровень.
- Уласны кампанент — гэта функцыя, якая вяртае вузел, напрыклад `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX можна спалучаць з аб’ектамі. Напрыклад, даччыным элементам можа быць `{ type: 'divider' }`. У файле `.mjs` без JSX выклікайце кампаненты як функцыі, напрыклад `Text({ children: 'Hi' })`.
- Вузлу `date` адпавядае кампанент `DateText`, таму ўбудаваны `Date` у JavaScript застаецца даступным. Кампанент `Symbol` хавае аднайменны ўбудаваны `Symbol` у гэтым файле. Калі патрэбныя абодва, імпартуйце кампанент пад іншай назвай: `import { Symbol as Icon } from 'cove'`.

## Як дадаць віджэт на галоўны экран

1. Адзін раз запусціце ў Cove `water/show.py` (або `water/show.mjs`, `water/show.ts`). Націсніце «Запусціць» або ўвядзіце `python3 water/show.py` у тэрмінале з папкі Cove.
2. Дакраніцеся да галоўнага экрана і ўтрымлівайце палец. Націсніце «Рэдагаваць», потым «Дадаць віджэт». Знайдзіце Cove і выберыце **Cove Script**. Выберыце малы памер і дадайце віджэт.
3. Дакраніцеся да новага віджэта і ўтрымлівайце палец, потым націсніце «Рэдагаваць віджэт». Выберыце **water**.
4. Націсніце «+1 glass». Праз імгненне лік павялічыцца.

Шляхі да скрыптоў у макеце (параметр кнопкі `script` і `refresh`) могуць быць адноснымі да папкі Cove або абсалютнымі.

## Асновы макета

Вузел мае выгляд `{"type": ..., ...}`, а ў стэкаў ёсць поле `children`. Даступныя тыпы `vstack`, `hstack`, `zstack`, `text`, `symbol` (назва сімвала SF Symbols), `image` (шлях да файла, які Cove капіруе і памяншае), `spacer`, `divider`, `date` (аўтаматычны адлік або адносны час), `gauge`, `progress`, `button` і `link`. Кожны вузел падтрымлівае `padding`, `frame`, `background`, `cornerRadius`, `opacity` і `foreground`. Колер можна задаць як `#RRGGBB` або па назве, напрыклад `blue`, `secondary` ці `accent`. Спіс колераў задае градыент.

У JSX гэтым тыпам адпавядаюць кампаненты з тымі ж уласцівасцямі: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (для `date`), `Gauge`, `Progress`, `Button` і `Link`.

Макеты для розных памераў можна задаць праз `families`, напрыклад `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Для памеру без уласнага вузла выкарыстоўваецца `content`. Поўны спіс ёсць у [extension.widget.set](../reference/extension.md#extension.widget.set).

## Абмежаванні

- На адзін віджэт дапускаецца да 500 вузлоў, 24 узроўняў укладзенасці, 256 КБ макета і 10 відарысаў. Калі перавысіць любое абмежаванне, узнікне `invalid-input`.
- Скрыпт абнаўлення запускаецца прыкладна раз на `minutes` хвілін (не менш за 15). Фактычны час вызначае iOS, і запуск часта адбываецца пазней.
- Макет віджэта змяняецца толькі пасля выкліку `set`. Для гадзіннікаў і адліку выкарыстоўвайце вузел `date`, які абнаўляецца сам.
- Скрыпты кнопак і абнаўлення працуюць без акна. Даступныя апавяшчэнні, файлы, каляндар і іншыя метады, якім не патрэбна ўзаемадзеянне. `ui.*`, вокны выбару і тактыльны водгук недаступныя.

## Як выправіць непаладкі

- Віджэт паведамляе, што яму няма чаго паказваць. Адзін раз запусціце `show.py`, адрэдагуйце віджэт і зноў выберыце `water`.
- Пасля націскання нічога не адбываецца. Праверце, ці шлях `script` у кнопцы паказвае на існы файл адносна папкі Cove. Каб убачыць памылкі, выканайце `python3 water/add.py` у тэрмінале.
- `invalid-input` азначае, што ў ідэнтыфікатары ёсць сімвалы, адрозныя ад літар, лічбаў, `.`, `_` і `-`, або што макет перавышае адно з названых абмежаванняў. Паведамленне ўдакладняе прычыну.

## Што далей

- У папцы `cove-sdk` сярод прыкладаў Cove ёсць `widget_counter.py` — лічыльнік у адным файле, кнопка +1 якога запускае той жа скрыпт. Там жа `water_widget.tsx` рэалізуе гэты віджэт у адным файле TSX, а `countdown.mjs` паказвае Live Activity.
- Прагляд спіса і выдаленне віджэтаў даступныя праз [extension.widget.list](../reference/extension.md#extension.widget.list) і [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Наладзьце штодзённае апавяшчэнне, каб не забывацца піць ваду. [Ваш дзень у адным ранішнім апавяшчэнні](morning-agenda.md)
- Падрабязней пра запуск без акна. [Асноўныя паняцці](../concepts.md)

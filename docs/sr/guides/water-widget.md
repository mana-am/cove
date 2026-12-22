# Виџет за праћење уноса воде са дугметом

Скрипта задаје распоред виџета позивом `extension.widget.set`. Виџет га приказује на почетном екрану, а дугме покреће другу скрипту која додаје чашу и поново исцртава виџет без отварања апликације Cove.

## Шта ћете направити

Мали виџет са капљицом, текстом „5 од 8 чаша“, траком напретка и дугметом „+1 чаша“. Сваки додир додаје чашу. Бројање сваког дана креће испочетка.

## Шта вам треба

- Cove на уређају iPhone или iPad. Виџетима нису потребне дозволе.
- Три кратке датотеке у фасцикли `water` унутар фасцикле апликације Cove (На мом iPhone-у › Cove › water).

## Како раде виџети са скриптама

- Скрипта шаље распоред са групама елемената, текстом, симболима, траком напретка и дугмадима. Cove га чува, а виџет „Cove Script“ исцртава.
- Виџет приказује последњи распоред све док скрипта поново не позове `set`. За сам приказ не покреће скрипту.
- Дугме упућује на скрипту. Додир покреће ту скрипту у позадини, па се виџет поново исцртава.
- Скрипте покренуте дугметом не могу ништа да прикажу на екрану. Дијалози, избор и други методи који захтевају да Cove буде отворен враћају грешку `needs-foreground`.

<a id="in-python"></a>

## Скрипте у језику Python

`water/water.py` чува број чаша и исцртава виџет.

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

Дугме покреће `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` исцртава виџет без додавања чаше. Покрените је једном да направите виџет. Горње подешавање `refresh` покреће је отприлике сваки сат, па сваки нови дан почиње од нуле.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Скрипте у окружењу Node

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

## Скрипте у језику TypeScript уз JSX

У датотеци `.tsx` можете да напишете распоред у JSX-у. Компоненте `VStack`, `Symbol`, `Text`, `Progress`, `Button` и остале долазе из модула `cove`. Свака прави исти чвор као у претходним примерима. Тако `<Text size={18}>Hi</Text>` одговара чвору `{ type: 'text', text: 'Hi', size: 18 }`. Уређивач допуњује својства компоненти и означава грешке.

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

Како овде ради JSX

- Први ред, `/** @jsxImportSource cove */`, говори језику TypeScript и уређивачу да JSX у овој датотеци описује распоред виџета. Cove и без тог реда покреће датотеку `.tsx` која увози `cove` и не помиње React, али уређивач приказује грешке. За целу фасциклу у њен `tsconfig.json` упишите `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}`.
- Текст унутар `<Text>` је његов садржај. Текст унутар `<Button>` или `<Link>` служи као наслов, а остали подређени елементи одређују изглед.
- Текст у групи постаје текстуални чвор. Вредности `null`, `false` и `undefined` се прескачу, па израз `{done && <Text>Done</Text>}` ради. Угнежђене листе из `map` своде се на један ниво.
- Сопствене компоненте су функције које враћају чвор, на пример `function Drop() { return <Symbol name="drop.fill" />; }`.
- Можете да комбинујете JSX и објекте. Подређени елемент може бити `{ type: 'divider' }`. У датотеци `.mjs` без JSX-а позовите компоненте као функције, на пример `Text({ children: 'Hi' })`.
- Чвор `date` се зове `DateText`, па уграђени JavaScript-ов `Date` и даље ради. У тој датотеци `Symbol` заклања уграђени JavaScript-ов `Symbol`. Ако вам требају оба, увезите компоненту под другим именом као у `import { Symbol as Icon } from 'cove'`.

## Додајте виџет на почетни екран

1. Једном покрените `water/show.py` (или `water/show.mjs`, `water/show.ts`) у апликацији Cove. Додирните Покрени или у терминалу из фасцикле апликације Cove унесите `python3 water/show.py`.
2. Додирните и задржите почетни екран, па додирните Уреди, а затим Додај виџет. Пронађите Cove и изаберите **Cove Script**. Изаберите малу величину и додајте виџет.
3. Додирните и задржите нови виџет, па додирните Уреди виџет. Изаберите **water**.
4. Додирните „+1 glass“. Број ће се убрзо повећати.

Путање до скрипти у распореду (`script` за дугме, `refresh`) могу бити релативне у односу на фасциклу апликације Cove или апсолутне.

## Основе распореда

Чвор има облик `{"type": ..., ...}`, а групе елемената имају и `children`. Типови су `vstack`, `hstack`, `zstack`, `text`, `symbol` (име симбола из збирке SF Symbols), `image` (путања до датотеке коју Cove копира и смањује), `spacer`, `divider`, `date` (одбројавање уживо или релативно време), `gauge`, `progress`, `button` и `link`. Сваки чвор прихвата `padding`, `frame`, `background`, `cornerRadius`, `opacity` и `foreground`. Боје се задају као `#RRGGBB` или именима као што су `blue`, `secondary` и `accent`. Листа боја ствара градијент.

У JSX-у типови су компоненте са истим својствима, односно `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (за `date`), `Gauge`, `Progress`, `Button` и `Link`.

За различите величине задајте `families` у облику `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Величина без сопственог чвора користи `content`. Цела листа је у опису метода [extension.widget.set](../reference/extension.md#extension.widget.set).

## Ограничења

- Највише 500 чворова, 24 нивоа дубине, 256 KB за распоред и 10 слика по виџету. Већи распореди враћају грешку `invalid-input`.
- Скрипта за освежавање покреће се отприлике сваких `minutes` минута (најмање 15). iOS одређује стварно време покретања, често нешто касније.
- Виџет се мења само кад скрипта позове `set`. За сатове и одбројавање користите чвор `date` који се сам освежава.
- Скрипте дугмета и освежавања раде без прозора. Обавештења, датотеке, календар и други методи који не траже приказ су доступни, док `ui.*`, избор и хаптички одзив не раде.

## Шта може да пође по злу

- Виџет јавља да нема шта да прикаже. Једном покрените `show.py`, па уредите виџет и поново изаберите `water`.
- На додир се ништа не дешава. Путања `script` за дугме мора да упућује на постојећу датотеку у односу на фасциклу апликације Cove. Покрените `python3 water/add.py` у терминалу да видите грешке.
- `invalid-input` значи да id садржи знакове осим слова, цифара, `.`, `_` и `-` или да распоред прекорачује неко од наведених ограничења. Порука наводи узрок.

## Следећи кораци

- За верзију у једној датотеци погледајте `widget_counter.py` у фасцикли `cove-sdk` међу примерима апликације Cove. То је бројач чије дугме +1 покреће исту скрипту. Ту је и `water_widget.tsx`, овај виџет у једној TSX датотеци, а `countdown.mjs` приказује активност уживо.
- За листу и уклањање виџета користите [extension.widget.list](../reference/extension.md#extension.widget.list) и [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Подесите дневно обавештење као подсетник да попијете воду. Погледајте [Ваш дан у једном јутарњем обавештењу](morning-agenda.md).
- Више о раду без прозора прочитајте у [Основним појмовима](../concepts.md).

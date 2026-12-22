# Уиджит за вода с бутон

Скриптът описва оформлението на уиджита чрез `extension.widget.set`; уиджитът го показва на началния екран, а бутонът му изпълнява друг скрипт, който отброява една чаша и прерисува уиджита, без да отваря Cove.

## Какво ще създадете

Малък уиджит: капка, „5 of 8 glasses“, лента за напредък и бутон „+1 glass“. Всяко докосване добавя по една чаша. Броенето започва отначало всеки ден.

## Какво ви е необходимо

- Cove на iPhone или iPad. Без разрешения: уиджитите не се нуждаят от такива.
- Три кратки файла в папка `water` в папката на Cove (На моя iPhone › Cove › water).

## Как работят уиджитите със скриптове

- Вашият скрипт изпраща оформление: стекове, текст, символи, лента за напредък, бутони. Cove го съхранява, а уиджитът „Cove Script“ го рисува.
- Уиджитът не изпълнява скрипта ви, за да се нарисува. Той показва последното оформление, докато някой скрипт не извика `set` отново.
- Бутонът посочва името на скрипт. Докосването му изпълнява този скрипт във фонов режим, след което уиджитът се прерисува.
- Скриптовете, стартирани от бутон, не могат да показват нищо на екрана: диалогови прозорци, инструменти за избор и други методи, изискващи отворен Cove, се провалят с грешка `needs-foreground`.

<a id="in-python"></a>

## Скриптовете в Python

`water/water.py` пази броя и рисува уиджита:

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

`water/add.py` е скриптът, който бутонът изпълнява:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` рисува уиджита без да брои. Изпълнете го веднъж, за да създадете уиджита; параметърът `refresh` по-горе също го изпълнява приблизително на всеки час, така че новият ден да започва от нула.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Скриптовете в Node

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

## Скриптовете в TypeScript, с JSX

Във файл `.tsx` можете да опишете оформлението като JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` и останалите идват от `cove` и всеки от тях създава същия възел като по-горе: `<Text size={18}>Hi</Text>` е `{ type: 'text', text: 'Hi', size: 18 }`. Редакторът довършва техните свойства и отбелязва грешките.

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

Как работи JSX тук:

- Първият ред, `/** @jsxImportSource cove */`, казва на TypeScript и на редактора, че JSX в този файл създава оформления за уиджити. Без него Cove все пак ще изпълни `.tsx` файл, който импортира `cove` и не споменава React, но редакторът ще показва грешки. За цяла папка поставете `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` в нейния `tsconfig.json`.
- Текстът вътре в `<Text>` е неговият текст. Текстът вътре в `<Button>` или `<Link>` е неговото заглавие; останалите дъщерни елементи определят как изглежда.
- Текстът в стек се превръща в текстов възел. `null`, `false` и `undefined` се пропускат, така че `{done && <Text>Done</Text>}` работи. Списъците от `map` се изравняват.
- Вашите собствени компоненти са функции, които връщат възел: `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX и обектите могат да се смесват: дъщерен елемент може да бъде `{ type: 'divider' }`. В `.mjs` файл без JSX извиквайте компонентите като функции: `Text({ children: 'Hi' })`.
- Възелът `date` е `DateText`, за да може собственият `Date` на JavaScript да продължи да работи. `Symbol` скрива собствения `Symbol` на JavaScript в този файл; импортирайте го под друго име, ако ви трябват и двата: `import { Symbol as Icon } from 'cove'`.

## Поставяне на началния екран

1. Изпълнете `water/show.py` (или `water/show.mjs`, `water/show.ts`) веднъж в Cove: докоснете Run или въведете `python3 water/show.py` в терминала от папката на Cove.
2. Докоснете и задръжте началния екран, докоснете Edit, след това Add Widget. Намерете Cove и изберете **Cove Script**. Изберете малкия размер и го добавете.
3. Докоснете и задръжте новия уиджит и докоснете Edit Widget. Изберете **water**.
4. Докоснете „+1 glass“. Числото се увеличава след миг.

Пътищата до скриптовете в оформлението (`script` на бутон, `refresh`) са относителни спрямо папката на Cove или абсолютни.

## Основи на оформлението

Всеки възел е `{"type": ..., ...}` с `children` за стековете. Типове: `vstack`, `hstack`, `zstack`, `text`, `symbol` (име на SF Symbol), `image` (път до файл; Cove го копира и смалява), `spacer`, `divider`, `date` (обратно броене на живо или относително време), `gauge`, `progress`, `button` и `link`. Всеки възел приема `padding`, `frame`, `background`, `cornerRadius`, `opacity` и `foreground`. Цветовете са `#RRGGBB` или имена като `blue`, `secondary` или `accent`; списък от цветове образува градиент.

В JSX типовете са компоненти със същите свойства: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (за `date`), `Gauge`, `Progress`, `Button` и `Link`.

За различни размери задайте `families`: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Размер без собствен възел използва `content`. Пълният списък се намира в [extension.widget.set](../reference/extension.md#extension.widget.set).

## Ограничения

- Най-много 500 възела, 24 нива на дълбочина, 256 KB оформление и 10 изображения на уиджит. По-големите оформления се провалят с `invalid-input`.
- Скриптът за опресняване се изпълнява приблизително на всеки `minutes` (поне 15). iOS решава точното време, често по-късно.
- Уиджитът се променя само когато скрипт извика `set`. Използвайте възел `date` за часовници и обратни броения: той се обновява сам.
- Скриптовете за бутони и опресняване нямат прозорец. Известията, файловете, календарът и други тихи методи работят; `ui.*`, инструментите за избор и хаптиката не работят.

## Какво може да се обърка

- Уиджитът казва, че няма какво да покаже: изпълнете `show.py` веднъж, след това редактирайте уиджита и изберете `water` отново.
- Нищо не се случва при докосване: пътят `script` на бутона трябва да сочи към съществуващ файл, относителен спрямо папката на Cove. Опитайте `python3 water/add.py` в терминала, за да видите грешките.
- `invalid-input`: идентификаторът съдържа символи, различни от букви, цифри, `.`, `_` и `-`, или оформлението нарушава някое от ограниченията по-горе. Съобщението казва кое точно.

## Следващи стъпки

- Версия в един файл: `widget_counter.py` в папката `cove-sdk` на примерите на Cove — брояч, чийто бутон +1 изпълнява същия скрипт; `water_widget.tsx` там е този уиджит в един TSX файл. `countdown.mjs` показва Дейност на живо.
- Преглед и премахване на уиджити: [extension.widget.list](../reference/extension.md#extension.widget.list) и [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Напомняйте си да пиете вода с ежедневно известие: вижте [Вашият ден в едно сутрешно известие](morning-agenda.md).
- Повече за изпълнението без прозорец: [Концепции](../concepts.md).

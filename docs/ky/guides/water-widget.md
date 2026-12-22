# Баскычтуу суу эсептегич виджет

Скрипт виджеттин макетин `extension.widget.set` аркылуу сүрөттөйт. Виджет аны башкы экранда көрсөтөт. Баскычты таптаганда, башка скрипт Cove'ду ачпай эле бир стаканды эсепке кошуп, виджетти кайра тартат.

## Эмне жасайсыз

Чакан виджетте тамчы, «8 стакандын 5и» деген жазуу, жүрүш тилкеси жана «+1 стакан» баскычы болот. Ар бир таптоодо бир стакан кошулат. Эсеп күн сайын кайра башталат.

## Эмне керек

- iPhone же iPad'дагы Cove. Виджетке уруксат талап кылынбайт.
- Cove папкасындагы `water` папкасына салынган үч чакан файл (On My iPhone › Cove › water).

## Скрипт менен башкарылган виджеттер кантип иштейт

- Скриптиңиз топтордон, тексттен, белгилерден, жүрүш тилкесинен жана баскычтардан турган макетти жөнөтөт. Cove макетти сактайт, ал эми «Cove Script» виджети аны тартат.
- Виджет өзүн тартуу үчүн скриптиңизди иштетпейт. Скрипт `set` ыкмасын кайра чакырганга чейин акыркы макет көрсөтүлөт.
- Баскычка скрипт көрсөтүлөт. Баскычты таптаганда, ал скрипт фондо иштеп, андан соң виджет кайра тартылат.
- Баскыч аркылуу иштеген скрипттер экранга эч нерсе чыгара албайт. Диалогдор, тандоо терезелери жана Cove ачык турганда гана иштеген башка ыкмалар `needs-foreground` катасын чыгарат.

<a id="in-python"></a>

## Python скрипттери

`water/water.py` эсепти сактап, виджетти тартат.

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

Баскыч `water/add.py` скриптин иштетет.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` эсепти көбөйтпөй виджетти тартат. Виджетти түзүү үчүн аны бир жолу иштетиңиз. Жогорудагы `refresh` да аны болжол менен саат сайын иштетип турат, ошондуктан жаңы күн нөлдөн башталат.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node скрипттери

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

## JSX колдонгон TypeScript скрипттери

`.tsx` файлында макетти JSX менен жазсаңыз болот. `VStack`, `Symbol`, `Text`, `Progress`, `Button` жана башка компоненттер `cove` модулунан алынат. Ар бири жогорудагыдай эле түйүн түзөт. Мисалы, `<Text size={18}>Hi</Text>` менен `{ type: 'text', text: 'Hi', size: 18 }` бирдей. Редактор компоненттердин касиеттерин толуктап, каталарды белгилейт.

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

Бул жерде JSX төмөнкүдөй иштейт.

- Биринчи саптагы `/** @jsxImportSource cove */` TypeScript менен редакторго бул файлдагы JSX виджеттин макетин түзөрүн билдирет. Бул сап жок болсо да, Cove `cove` модулун импорттогон жана React колдонулбаган `.tsx` файлын иштетет, бирок редактор каталарды көрсөтөт. Бүтүндөй папка үчүн анын `tsconfig.json` файлына `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` деп жазыңыз.
- `<Text>` ичиндеги текст анын мазмуну болот. `<Button>` же `<Link>` ичиндеги текст анын аталышы болот, ал эми башка ички элементтер анын көрүнүшүн аныктайт.
- Топтогу текст текст түйүнүнө айланат. `null`, `false` жана `undefined` өткөрүлүп жиберилет, ошондуктан `{done && <Text>Done</Text>}` иштейт. `map` чыгарган тизмелер бир деңгээлге жайылтылат.
- Өз компоненттериңиз түйүн кайтарган функциялар болот. Мисалы, `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX менен объекттерди аралаштырса болот. Мисалы, ички элемент `{ type: 'divider' }` боло алат. JSX жок `.mjs` файлында компонентти түз чакырыңыз: `Text({ children: 'Hi' })`.
- `date` түйүнү `DateText` деп аталат, ошондуктан JavaScript'тин `Date` объектиси кадимкидей иштейт. `Symbol` ошол файлда JavaScript'тин өзүнүн `Symbol` атын жаап калат. Экөө тең керек болсо, башка ат менен импорттоңуз: `import { Symbol as Icon } from 'cove'`.

## Башкы экранга кошуу

1. Cove'до `water/show.py` (же `water/show.mjs`, `water/show.ts`) скриптин бир жолу иштетиңиз. Run баскычын таптаңыз же терминалда Cove папкасынан `python3 water/show.py` деп жазыңыз.
2. Башкы экранды басып кармап, Edit, анан Add Widget баскычын таптаңыз. Cove'ду таап, **Cove Script** виджетин тандаңыз. Кичине өлчөмүн тандап, кошуңуз.
3. Жаңы виджетти басып кармап, Edit Widget баскычын таптаңыз. **water** дегенди тандаңыз.
4. «+1 glass» баскычын таптаңыз. Сан бир аздан кийин көбөйөт.

Макеттеги скрипт жолдору (баскычтын `script` параметри жана `refresh`) Cove папкасына салыштырмалуу же абсолюттук жол болушу мүмкүн.

## Макеттин негиздери

Түйүн `{"type": ..., ...}` түрүндө жазылат. Топтордо `children` болот. Түйүндөрдүн түрлөрү төмөнкүлөр: `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbol аталышы), `image` (файлдын жолу, Cove аны көчүрүп, кичирейтет), `spacer`, `divider`, `date` (жандуу артка санак же салыштырмалуу убакыт), `gauge`, `progress`, `button` жана `link`. Ар бир түйүн `padding`, `frame`, `background`, `cornerRadius`, `opacity` жана `foreground` параметрлерин кабыл алат. Түстөр `#RRGGBB` форматында же `blue`, `secondary`, `accent` сыяктуу аталыштар менен берилет. Түстөрдүн тизмеси градиент түзөт.

JSX'те ошол эле касиеттери бар компоненттер колдонулат: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date` үчүн), `Gauge`, `Progress`, `Button` жана `Link`.

Ар башка өлчөмдөр үчүн `families` параметрин бериңиз: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Өз түйүнү көрсөтүлбөгөн өлчөмгө `content` колдонулат. Толук тизме [extension.widget.set](../reference/extension.md#extension.widget.set) барагында.

## Чектөөлөр

- Бир виджетке эң көп дегенде 500 түйүн, 24 деңгээл, 256 КБ макет жана 10 сүрөт туура келет. Чектен ашкан макеттер `invalid-input` катасын чыгарат.
- Жаңыртуу скрипти болжол менен ар `minutes` мүнөт сайын иштейт (кеминде 15 мүнөт). Так убакытты iOS аныктайт жана скрипт көбүнчө кечирээк иштейт.
- Виджет скрипт `set` ыкмасын чакырганда гана өзгөрөт. Сааттар жана артка санактар үчүн `date` түйүнүн колдонуңуз. Ал өзү жаңыланат.
- Баскыч жана жаңыртуу скрипттеринин терезеси болбойт. Билдирмелер, файлдар, жылнаама жана экранга чыкпаган башка ыкмалар иштейт. `ui.*`, тандоо терезелери жана тактилдик жооп жеткиликсиз.

## Көйгөйлөрдү чечүү

- Виджет көрсөтө турган эч нерсе жок десе, `show.py` скриптин бир жолу иштетиңиз. Анан виджетти түзөтүп, `water` дегенди кайра тандаңыз.
- Баскычты таптаганда эч нерсе болбосо, анын `script` жолу Cove папкасындагы же ага салыштырмалуу даректелген, бар файлды көрсөтүшү керек. Каталарды көрүү үчүн терминалда `python3 water/add.py` командасын иштетип көрүңүз.
- `invalid-input` катасы ID'де тамгалар, цифралар, `.`, `_` жана `-` белгилеринен башка белги бар экенин же макет жогорудагы чектин биринен ашканын билдирет. Ката билдирүүсүндө так себеби көрсөтүлөт.

## Кийинки кадамдар

- Бир файлдык нуска: Cove'дун мисалдарындагы `cove-sdk` папкасында `widget_counter.py` файлы бар. Анын +1 баскычы ошол эле скриптти иштетет. Ошол жердеги `water_widget.tsx` — бул виджеттин бир TSX файлга жазылган нускасы. `countdown.mjs` Live Activity көрсөтөт.
- Виджеттерди тизмектөө жана алып салуу үчүн [extension.widget.list](../reference/extension.md#extension.widget.list) жана [extension.widget.remove](../reference/extension.md#extension.widget.remove) ыкмаларын колдонуңуз.
- Суу ичүүнү күн сайын эске салуу үчүн [Бир таңкы билдирмеде бүт күндүн планы](morning-agenda.md) колдонмосун караңыз.
- Терезесиз иштетүү тууралуу кененирээк [Негизги түшүнүктөр](../concepts.md) барагынан окуңуз.

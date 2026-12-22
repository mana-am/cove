# ’n Waterwidget met ’n knoppie

’n Skrip beskryf die uitleg van ’n widget met `extension.widget.set`. Die widget wys dit op die tuisskerm. Sy knoppie laat ’n ander skrip loop wat ’n glas bytel en die widget herteken sonder om Cove oop te maak.

## Wat jy bou

’n Klein widget met ’n druppel, “5 of 8 glasses”, ’n vorderingsbalk en ’n “+1 glass”-knoppie. Elke tik tel ’n glas by. Die telling begin elke dag van voor af.

## Wat jy nodig het

- Cove op jou iPhone of iPad. Widgets werk sonder toestemmings.
- Drie kort lêers in ’n `water`-subvouer in Cove se vouer (On My iPhone › Cove › water).

## Hoe skripwidgets werk

- Jou skrip stuur ’n uitleg met stapels, teks, simbole, ’n vorderingsbalk en knoppies. Cove stoor dit en die “Cove Script”-widget teken dit.
- Die widget teken homself met die laaste gestoorde uitleg totdat ’n skrip `set` weer oproep.
- ’n Knoppie verwys na ’n skrip. As jy daarop tik, loop die skrip in die agtergrond en die widget word weer geteken.
- Skripte wat deur ’n knoppie begin, kan niks op die skerm wys nie. Dialoogvensters, kiesers en ander metodes wat vereis dat Cove oop is, gee die fout `needs-foreground`.

<a id="in-python"></a>

## Die skripte in Python

`water/water.py` hou die telling by en teken die widget:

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

Die knoppie laat `water/add.py` loop:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` teken die widget sonder om die telling te verhoog. Laat dit een keer loop om die widget te skep. Die `refresh` hier bo laat dit ook ongeveer elke uur loop sodat elke nuwe dag by nul begin.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Die skripte in Node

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

## Die skripte in TypeScript met JSX

In ’n `.tsx`-lêer kan jy die uitleg as JSX skryf. `VStack`, `Symbol`, `Text`, `Progress`, `Button` en die ander kom uit `cove`. Elkeen skep dieselfde nodus as hier bo. `<Text size={18}>Hi</Text>` stem byvoorbeeld ooreen met `{ type: 'text', text: 'Hi', size: 18 }`. Die redigeerder vul hul eienskappe aan en merk foute uit.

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

Só werk JSX hier:

- Die eerste reël, `/** @jsxImportSource cove */`, sê vir TypeScript en die redigeerder dat die JSX in dié lêer widgetuitlegte bou. Daarsonder kan Cove steeds ’n `.tsx`-lêer laat loop wat `cove` invoer en React glad nie noem nie, maar die redigeerder wys foute. Plaas `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` in die vouer se `tsconfig.json` om die instelling op die hele vouer toe te pas.
- Die teks binne `<Text>` is die teks wat verskyn. Die teks binne `<Button>` of `<Link>` is die titel. Ander kindelemente bepaal hoe dit lyk.
- Teks in ’n stapel word ’n teksnodus. `null`, `false` en `undefined` word uitgelaat, dus werk `{done && <Text>Done</Text>}`. Lyste uit `map` word platgemaak.
- Jou eie komponente is funksies wat ’n nodus teruggee, soos `function Drop() { return <Symbol name="drop.fill" />; }`.
- Jy kan JSX en objekte meng. ’n Kindnodus kan byvoorbeeld `{ type: 'divider' }` wees. Roep die komponente in ’n `.mjs`-lêer sonder JSX as funksies op, soos `Text({ children: 'Hi' })`.
- Die `date`-nodus gebruik `DateText` sodat JavaScript se eie `Date` steeds werk. `Symbol` verberg JavaScript se eie `Symbol` in dié lêer. As jy albei nodig het, voer die komponent onder ’n ander naam in met `import { Symbol as Icon } from 'cove'`.

## Plaas dit op die tuisskerm

1. Laat `water/show.py` (of `water/show.mjs`, `water/show.ts`) een keer in Cove loop. Tik Run of tik `python3 water/show.py` in die terminaal terwyl jy in Cove se vouer is.
2. Hou jou vinger op die tuisskerm, tik Edit en dan Add Widget. Soek Cove en kies **Cove Script**. Kies die klein grootte en voeg dit by.
3. Hou jou vinger op die nuwe widget en tik Edit Widget. Kies **water**.
4. Tik “+1 glass”. Die getal styg ná ’n oomblik.

Skrippaaie in ’n uitleg (’n knoppie se `script` of die `refresh`) kan relatief tot Cove se vouer of absoluut wees.

## Basiese uitlegreëls

’n Nodus het die vorm `{"type": ..., ...}`, met `children` vir stapels. Die tipes is `vstack`, `hstack`, `zstack`, `text`, `symbol` (’n SF Symbol-naam), `image` (’n lêerpad waarvan Cove die prent kopieer en verklein), `spacer`, `divider`, `date` (’n aftelling wat bywerk of ’n relatiewe tyd), `gauge`, `progress`, `button` en `link`. Elke nodus aanvaar `padding`, `frame`, `background`, `cornerRadius`, `opacity` en `foreground`. Gebruik `#RRGGBB` of name soos `blue`, `secondary` of `accent` vir kleure. ’n Lys kleure vorm ’n kleurgradiënt.

In JSX is die tipes komponente met dieselfde eienskappe: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (vir `date`), `Gauge`, `Progress`, `Button` en `Link`.

Gee `families` vir verskillende groottes, byvoorbeeld `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. ’n Grootte sonder sy eie nodus gebruik `content`. Die volledige lys is in [extension.widget.set](../reference/extension.md#extension.widget.set).

## Perke

- Hoogstens 500 nodusse, 24 vlakke diep, 256 KB se uitleg en 10 beelde per widget. Groter uitlegte gee die fout `invalid-input`.
- ’n Verversingskrip loop ongeveer elke `minutes` minute (minstens 15). iOS bepaal die werklike tyd, dikwels later.
- Die widget verander slegs wanneer ’n skrip `set` oproep. Gebruik ’n `date`-nodus vir horlosies en aftellings. Dit werk vanself by.
- Knoppie- en verversingskripte loop sonder ’n venster. Kennisgewings, lêers, die kalender en ander agtergrondmetodes werk. `ui.*`, kiesers en tasbare terugvoer werk nie in dié skripte nie.

## Wat kan skeefloop

- Die widget sê dit het niks om te wys nie. Laat `show.py` een keer loop, wysig die widget en kies weer `water`.
- Niks gebeur wanneer jy tik nie. Die knoppie se `script`-pad moet na ’n bestaande lêer relatief tot Cove se vouer wys. Probeer `python3 water/add.py` in die terminaal om die foute te sien.
- As jy `invalid-input` kry, bevat die ID ’n karakter buiten letters, syfers, `.`, `_` en `-`, of die uitleg oorskry ’n perk hier bo. Die boodskap sê watter probleem dit is.

## Volgende stappe

- Vir ’n weergawe in een lêer, gebruik `widget_counter.py` in die `cove-sdk`-vouer van Cove se voorbeelde. Dis ’n teller waarvan die +1-knoppie dieselfde skrip laat loop. `water_widget.tsx` in dieselfde vouer bevat hierdie widget in een TSX-lêer. `countdown.mjs` wys ’n Live Activity.
- Lys en verwyder widgets met [extension.widget.list](../reference/extension.md#extension.widget.list) en [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Herinner jouself met ’n daaglikse kennisgewing om water te drink. Sien [Jou dag in een oggendkennisgewing](morning-agenda.md).
- Lees meer oor skripte wat sonder ’n venster loop in [Konsepte](../concepts.md).

# Vandens valdiklis su mygtuku

Scenarijus aprašo valdiklio išdėstymą naudodamas `extension.widget.set`; valdiklis jį rodo pradžios ekrane, o jo mygtukas paleidžia kitą scenarijų, kuris suskaičiuoja stiklinę ir vėl nupiešia valdiklį neatidarius Cove.

## Ką sukursite

Mažą valdiklį: lašelį, „5 of 8 glasses“, eigos juostą ir mygtuką „+1 glass“. Kiekvienas bakstelėjimas prideda stiklinę. Skaičiavimas kasdien pradedamas iš naujo.

## Ko jums reikės

- Cove programėlės iPhone arba iPad įrenginyje. Jokių leidimų: valdikliams jų nereikia.
- Trijų trumpų failų aplanke `water`, esančiame Cove aplanke (Mano iPhone įrenginyje › Cove › water).

## Kaip veikia scenarijų valdikliai

- Jūsų scenarijus išsiunčia išdėstymą: dėklus, tekstą, simbolius, eigos juostą, mygtukus. Cove jį išsaugo, o valdiklis „Cove Script“ jį nupiešia.
- Valdiklis nepaleidžia jūsų scenarijaus tam, kad pats save nupieštų. Jis rodo paskutinį išdėstymą, kol scenarijus vėl neiškviečia `set`.
- Mygtukas nurodo scenarijų. Jį bakstelėjus, tas scenarijus paleidžiamas fone, o tada valdiklis nupiešiamas iš naujo.
- Iš mygtuko paleisti scenarijai negali nieko rodyti ekrane: dialogo langai, parinkikliai ir kiti tik atidarytoje Cove programėlėje veikiantys metodai nepavyksta su klaida `needs-foreground`.

<a id="in-python"></a>

## Scenarijai Python kalba

`water/water.py` saugo skaičių ir nupiešia valdiklį:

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

`water/add.py` yra tai, ką paleidžia mygtukas:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` nupiešia valdiklį neskaičiuodamas. Paleiskite jį vieną kartą, kad sukurtumėte valdiklį; aukščiau nurodytas `refresh` taip pat paleidžia jį maždaug kas valandą, todėl nauja diena prasideda nuo nulio.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Scenarijai Node aplinkoje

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

## Scenarijai TypeScript kalba su JSX

`.tsx` faile išdėstymą galite rašyti kaip JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` ir kiti komponentai ateina iš `cove`, ir kiekvienas jų sukuria tokį patį mazgą kaip aukščiau: `<Text size={18}>Hi</Text>` yra `{ type: 'text', text: 'Hi', size: 18 }`. Redaktorius užbaigia jų savybes ir pažymi klaidas.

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

Kaip čia veikia JSX:

- Pirmoji eilutė `/** @jsxImportSource cove */` nurodo TypeScript ir redaktoriui, kad šiame faile esantis JSX kuria valdiklių išdėstymus. Be jos Cove vis tiek paleidžia `.tsx` failą, kuris importuoja `cove` ir nemini React, tačiau redaktorius rodo klaidas. Visam aplankui į jo `tsconfig.json` įrašykite `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}`.
- Tekstas `<Text>` viduje yra jo tekstas. Tekstas `<Button>` arba `<Link>` viduje yra jo pavadinimas; kiti vaikiniai elementai nusako jo išvaizdą.
- Tekstas dėkle tampa teksto mazgu. `null`, `false` ir `undefined` praleidžiami, todėl `{done && <Text>Done</Text>}` veikia. Sąrašai iš `map` išlyginami.
- Jūsų pačių komponentai yra funkcijos, grąžinančios mazgą: `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX ir objektai dera tarpusavyje: vaikinis elementas gali būti `{ type: 'divider' }`. `.mjs` faile be JSX kvieskite komponentus kaip funkcijas: `Text({ children: 'Hi' })`.
- `date` mazgas yra `DateText`, kad paties JavaScript `Date` vis tiek veiktų. `Symbol` tame faile paslepia paties JavaScript `Symbol`; jei reikia abiejų, importuokite jį kitu vardu: `import { Symbol as Icon } from 'cove'`.

## Įdėkite jį į pradžios ekraną

1. Paleiskite `water/show.py` (arba `water/show.mjs`, `water/show.ts`) vieną kartą Cove programėlėje: bakstelėkite Paleisti arba terminale iš Cove aplanko įveskite `python3 water/show.py`.
2. Palieskite ir palaikykite pradžios ekraną, bakstelėkite Redaguoti, tada Pridėti valdiklį. Raskite Cove ir pasirinkite **Cove Script**. Pasirinkite mažą dydį ir pridėkite jį.
3. Palieskite ir palaikykite naująjį valdiklį ir bakstelėkite Redaguoti valdiklį. Pasirinkite **water**.
4. Bakstelėkite „+1 glass“. Po akimirkos skaičius padidės.

Scenarijų keliai išdėstyme (mygtuko `script`, `refresh`) yra santykiniai Cove aplanko atžvilgiu arba absoliutūs.

## Išdėstymo pagrindai

Mazgas yra `{"type": ..., ...}` su `children` dėklams. Tipai: `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbol pavadinimas), `image` (failo kelias; Cove jį nukopijuoja ir sumažina), `spacer`, `divider`, `date` (tiesioginis atgalinis skaičiavimas arba santykinis laikas), `gauge`, `progress`, `button` ir `link`. Kiekvienas mazgas priima `padding`, `frame`, `background`, `cornerRadius`, `opacity` ir `foreground`. Spalvos yra `#RRGGBB` arba tokie pavadinimai kaip `blue`, `secondary` ar `accent`; spalvų sąrašas yra gradientas.

JSX sintaksėje tipai yra komponentai su tomis pačiomis savybėmis: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (vietoj `date`), `Gauge`, `Progress`, `Button` ir `Link`.

Skirtingiems dydžiams nurodykite `families`: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Dydis be savo mazgo naudoja `content`. Visas sąrašas yra [extension.widget.set](../reference/extension.md#extension.widget.set).

## Apribojimai

- Daugiausia 500 mazgų, 24 gylio lygiai, 256 KB išdėstymo ir 10 paveikslėlių vienam valdikliui. Didesni išdėstymai nepavyksta su klaida `invalid-input`.
- Atnaujinimo scenarijus paleidžiamas maždaug kas `minutes` (bent 15). iOS nusprendžia tikrąjį laiką, dažnai vėliau.
- Valdiklis keičiasi tik tada, kai scenarijus iškviečia `set`. Laikrodžiams ir atgaliniams skaičiavimams naudokite `date` mazgą: jis atsinaujina pats.
- Mygtuko ir atnaujinimo scenarijai neturi lango. Pranešimai, failai, kalendorius ir kiti tylūs metodai veikia; `ui.*`, parinkikliai ir haptika – ne.

## Kas gali nepavykti

- Valdiklis rodo, kad neturi ką rodyti: paleiskite `show.py` vieną kartą, tada redaguokite valdiklį ir vėl pasirinkite `water`.
- Bakstelėjus nieko neįvyksta: mygtuko `script` kelias turi rodyti į esamą failą, santykinį Cove aplanko atžvilgiu. Pabandykite terminale paleisti `python3 water/add.py`, kad pamatytumėte klaidas.
- `invalid-input`: id turi kitų simbolių nei raidės, skaitmenys, `.`, `_` ir `-`, arba išdėstymas pažeidžia aukščiau nurodytą apribojimą. Pranešime nurodoma, kurį.

## Kiti žingsniai

- Vieno failo versija: `widget_counter.py` Cove pavyzdžių aplanke `cove-sdk` – skaitiklis, kurio +1 mygtukas paleidžia tą patį scenarijų; ten esantis `water_widget.tsx` yra šis valdiklis viename TSX faile. `countdown.mjs` rodo Tiesioginę veiklą.
- Valdiklių sąrašas ir šalinimas: [extension.widget.list](../reference/extension.md#extension.widget.list) ir [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Priminkite sau gerti vandenį kasdieniu pranešimu: žr. [Jūsų diena viename rytiniame pranešime](morning-agenda.md).
- Daugiau apie veikimą be lango: [Sąvokos](../concepts.md).

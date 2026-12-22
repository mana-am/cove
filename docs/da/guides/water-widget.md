# En vandwidget med en knap

Et script beskriver widgettens layout med `extension.widget.set`. Widgetten viser layoutet på hjemmeskærmen. Når du trykker på knappen, kører et andet script, der tæller et glas og tegner widgetten igen uden at åbne Cove.

## Det bygger du

En lille widget med en dråbe, teksten ”5 of 8 glasses”, en statuslinje og knappen ”+1 glass”. Hvert tryk lægger ét glas til. Tælleren starter forfra hver dag.

## Det skal du bruge

- Cove på iPhone eller iPad. Widgets kræver ingen tilladelser.
- Tre korte filer i undermappen `water` i Coves mappe (På min iPhone › Cove › water).

## Sådan fungerer widgets med scripts

- Dit script sender et layout med stakke, tekst, symboler, en statuslinje og knapper. Cove gemmer layoutet, og widgetten ”Cove Script” viser det.
- Widgetten viser det seneste layout, indtil et script kalder `set` igen.
- En knap angiver, hvilket script der skal køre. Når du trykker på den, kører scriptet i baggrunden, hvorefter widgetten tegnes igen.
- Scripts fra knapper kører uden brugerflade. Dialoger, vælgere og andre metoder, der kræver, at Cove er åbent, giver fejlen `needs-foreground`.

<a id="in-python"></a>

## Scriptene i Python

`water/water.py` holder styr på antallet af glas og tegner widgetten:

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

Knappen kører `water/add.py`:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` tegner widgetten uden at lægge et glas til. Kør scriptet én gang for at oprette widgetten. Indstillingen `refresh` ovenfor kører det også cirka hver time, så hver ny dag starter på nul.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Scriptene i Node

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

## Scriptene i TypeScript med JSX

I en `.tsx`-fil kan du skrive layoutet i JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` og de øvrige komponenter kommer fra `cove`. Hver komponent opretter samme slags node som ovenfor. `<Text size={18}>Hi</Text>` svarer til `{ type: 'text', text: 'Hi', size: 18 }`. Editoren foreslår egenskaber og markerer fejl.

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

Sådan fungerer JSX her:

- Første linje, `/** @jsxImportSource cove */`, fortæller TypeScript og editoren, at filens JSX beskriver widgetlayout. Uden linjen kan Cove stadig køre en `.tsx`-fil, der importerer `cove` og ikke henviser til React, men editoren viser fejl. Hvis indstillingen skal gælde for en hel mappe, skal du tilføje `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` i mappens `tsconfig.json`.
- Teksten i `<Text>` er nodens tekst. Teksten i `<Button>` eller `<Link>` er dens titel. Andre underordnede elementer bestemmer udseendet.
- Tekst i en stak bliver til en tekstnode. `null`, `false` og `undefined` springes over, så `{done && <Text>Done</Text>}` virker. Indlejrede lister fra `map` samles til én liste.
- Du kan skrive dine egne komponenter som funktioner, der returnerer en node, f.eks. `function Drop() { return <Symbol name="drop.fill" />; }`.
- Du kan blande JSX og objekter. En underordnet node kan f.eks. være `{ type: 'divider' }`. I en `.mjs`-fil uden JSX kalder du komponenterne direkte, som i `Text({ children: 'Hi' })`.
- Noden `date` hedder `DateText`, så JavaScripts egen `Date` stadig virker. `Symbol` skjuler JavaScripts egen `Symbol` i filen. Har du brug for begge, kan du importere Cove-komponenten under et andet navn, som i `import { Symbol as Icon } from 'cove'`.

## Sæt widgetten på hjemmeskærmen

1. Kør `water/show.py` (eller `water/show.mjs`, `water/show.ts`) én gang i Cove. Tryk på Kør, eller skriv `python3 water/show.py` i terminalen fra Coves mappe.
2. Hold fingeren på hjemmeskærmen, tryk på Rediger og derefter på Tilføj widget. Find Cove, og vælg **Cove Script**. Vælg den lille størrelse, og tilføj widgetten.
3. Hold fingeren på den nye widget, og tryk på Rediger widget. Vælg **water**.
4. Tryk på ”+1 glass”. Tallet stiger efter et øjeblik.

Scriptstier i et layout (knappens `script` og `refresh`) kan være relative til Coves mappe eller absolutte.

## Grundlæggende layout

En node skrives som `{"type": ..., ...}`, med `children` til stakke. Typerne er `vstack`, `hstack`, `zstack`, `text`, `symbol` (navnet på et SF-symbol), `image` (en filsti til et billede, som Cove kopierer og formindsker), `spacer`, `divider`, `date` (en nedtælling eller relativ tid, der opdateres), `gauge`, `progress`, `button` og `link`. Alle noder kan tage `padding`, `frame`, `background`, `cornerRadius`, `opacity` og `foreground`. Angiv farver som `#RRGGBB` eller med navne som `blue`, `secondary` eller `accent`. En liste over farver giver et farveforløb.

I JSX svarer typerne til komponenter med de samme egenskaber. De hedder `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (til `date`), `Gauge`, `Progress`, `Button` og `Link`.

Angiv `families` til forskellige størrelser, f.eks. `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. En størrelse uden sin egen node bruger `content`. Hele listen findes under [extension.widget.set](../reference/extension.md#extension.widget.set).

## Grænser

- Hver widget kan højst have 500 noder, 24 niveauer, 256 KB layoutdata og 10 billeder. Større layout giver fejlen `invalid-input`.
- Et opdateringsscript kører cirka med det interval i minutter, der er angivet i `minutes` (mindst 15). iOS bestemmer det faktiske tidspunkt, som ofte ligger senere.
- Widgetten ændrer sig kun, når et script kalder `set`. Brug en `date`-node til ure og nedtællinger, så den opdateres automatisk.
- Knap- og opdateringsscripts kører uden et vindue. Notifikationer, filer, kalender og andre baggrundsmetoder virker. `ui.*`, vælgere og haptisk feedback kræver, at Cove er åbent.

## Hvis noget går galt

- Hvis widgetten siger, at den ikke har noget at vise, skal du køre `show.py` én gang, redigere widgetten og vælge `water` igen.
- Hvis der ikke sker noget, når du trykker, skal du tjekke, at knappens `script` peger på en eksisterende fil relativt til Coves mappe. Kør `python3 water/add.py` i terminalen for at se eventuelle fejl.
- Hvis du får `invalid-input`, indeholder id'et andre tegn end bogstaver, tal, `.`, `_` og `-`, eller også overskrider layoutet en af grænserne ovenfor. Fejlbeskeden fortæller hvilken.

## Næste trin

- I mappen `cove-sdk` blandt Coves eksempler ligger `widget_counter.py`, en tæller, hvor +1-knappen kører det samme script. `water_widget.tsx` indeholder hele vandwidgetten i én TSX-fil. `countdown.mjs` viser en liveaktivitet.
- Vis og fjern widgets med [extension.widget.list](../reference/extension.md#extension.widget.list) og [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Mind dig selv om at drikke med en daglig notifikation. Se [Din dag i én morgennotifikation](morning-agenda.md).
- Læs om kørsel uden vindue i [Grundbegreber](../concepts.md).

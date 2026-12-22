# En widget som teller vannglass

Et skript beskriver widgetens layout med `extension.widget.set`. Widgeten viser den på hjemskjermen, og knappen kjører et annet skript som teller ett glass til og tegner widgeten på nytt uten å åpne Cove.

## Dette lager du

En liten widget med en dråpe, «5 av 8 glass», en fremdriftslinje og knappen «+1 glass». Hvert trykk legger til ett glass. Telleren starter på null hver dag.

## Dette trenger du

- Cove på iPhone eller iPad. Widgeter trenger ingen tillatelser.
- Tre korte filer i mappen `water` i Cove-mappen (På min iPhone › Cove › water).

## Slik fungerer skriptwidgeter

- Skriptet sender en layout med stabler, tekst, symboler, fremdriftslinje og knapper. Cove lagrer den, og widgeten «Cove Script» tegner den.
- Widgeten kjører ikke skriptet for å tegne seg selv. Den viser den siste layouten til et skript kaller `set` igjen.
- Knappen viser til et skript. Når du trykker, kjøres skriptet i bakgrunnen, og widgeten tegnes på nytt.
- Skript som startes fra en knapp, kan ikke vise noe på skjermen. Dialoger, velgere og andre metoder som krever at Cove er åpen, gir `needs-foreground`.

<a id="in-python"></a>

## Skriptene i Python

`water/water.py` holder styr på antallet og tegner widgeten.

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

Knappen kjører `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` tegner widgeten uten å legge til et glass. Kjør det én gang for å opprette widgeten. Innstillingen `refresh` ovenfor kjører det også omtrent hver time, slik at telleren starter på null neste dag.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Skriptene i Node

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

## Skriptene i TypeScript med JSX

I en `.tsx`-fil kan du skrive layouten som JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` og de andre kommer fra `cove` og lager de samme nodene som ovenfor. For eksempel tilsvarer `<Text size={18}>Hi</Text>` noden `{ type: 'text', text: 'Hi', size: 18 }`. Redigeringsverktøyet fullfører egenskapene og markerer feil.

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

Slik fungerer JSX her.

- Første linje, `/** @jsxImportSource cove */`, forteller TypeScript og redigeringsverktøyet at JSX-koden i filen lager widgetlayouter. Uten den kjører Cove fortsatt en `.tsx`-fil som importerer `cove` og ikke nevner React, men redigeringsverktøyet viser feil. Legg inn `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` i mappens `tsconfig.json` for å angi dette for hele mappen.
- Teksten i `<Text>` er teksten som vises. Teksten i `<Button>` eller `<Link>` er tittelen. Andre underelementer bestemmer utseendet.
- Tekst i en stabel blir til en tekstnode. `null`, `false` og `undefined` utelates, så `{done && <Text>Done</Text>}` fungerer. Lister fra `map` flates ut.
- Egne komponenter er funksjoner som returnerer en node, som `function Drop() { return <Symbol name="drop.fill" />; }`.
- Du kan blande JSX og objekter. Et underelement kan være `{ type: 'divider' }`. I en `.mjs`-fil uten JSX kaller du komponentene direkte, som `Text({ children: 'Hi' })`.
- Noden `date` heter `DateText`, slik at JavaScripts egen `Date` fortsatt fungerer. `Symbol` skjuler JavaScripts egen `Symbol` i filen. Trenger du begge, kan du importere komponenten som `import { Symbol as Icon } from 'cove'`.

## Legg widgeten på hjemskjermen

1. Kjør `water/show.py` (eller `water/show.mjs`, `water/show.ts`) én gang i Cove. Trykk på Kjør, eller skriv `python3 water/show.py` i terminalen fra Cove-mappen.
2. Trykk og hold på hjemskjermen, trykk på Rediger og deretter Legg til widget. Finn Cove og velg **Cove Script**. Velg den lille størrelsen og legg til widgeten.
3. Trykk og hold på den nye widgeten og trykk på Rediger widget. Velg **water**.
4. Trykk på «+1 glass». Tallet øker etter et øyeblikk.

Skriptstier i en layout (`script` på en knapp, `refresh`) er relative til Cove-mappen eller absolutte.

## Grunnleggende om layout

En node er `{"type": ..., ...}` med `children` for stabler. Typene er `vstack`, `hstack`, `zstack`, `text`, `symbol` (navnet på et SF Symbol), `image` (en filsti som Cove bruker til å kopiere og krympe bildet), `spacer`, `divider`, `date` (en løpende nedtelling eller relativ tid), `gauge`, `progress`, `button` og `link`. Alle noder tar `padding`, `frame`, `background`, `cornerRadius`, `opacity` og `foreground`. Farger angis som `#RRGGBB` eller navn som `blue`, `secondary` eller `accent`. En liste med farger gir en fargeovergang.

I JSX er typene komponenter med de samme egenskapene: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (for `date`), `Gauge`, `Progress`, `Button` og `Link`.

Angi `families` for ulike størrelser, som `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. En størrelse uten egen node bruker `content`. Se hele listen i [extension.widget.set](../reference/extension.md#extension.widget.set).

## Begrensninger

- Hver widget kan ha opptil 500 noder, 24 nivåer, 256 KB layout og 10 bilder. Større layouter gir `invalid-input`.
- Et oppdateringsskript kjører omtrent så ofte som angitt i `minutes` (minst 15 minutter). iOS bestemmer tidspunktet, som ofte blir senere.
- Widgeten endres bare når et skript kaller `set`. Bruk en `date`-node for klokker og nedtellinger som oppdateres automatisk.
- Knappeskript og oppdateringsskript kjører uten vindu. Varsler, filer, kalender og andre metoder som fungerer i bakgrunnen, kan brukes. `ui.*`, velgere og følbar respons krever at Cove er åpen.

## Hvis noe går galt

- Widgeten sier at den ikke har noe å vise. Kjør `show.py` én gang, rediger widgeten og velg `water` igjen.
- Ingenting skjer når du trykker. Knappens `script`-sti må peke til en eksisterende fil, relativt til Cove-mappen. Prøv `python3 water/add.py` i terminalen for å se eventuelle feil.
- `invalid-input` betyr at ID-en inneholder andre tegn enn bokstaver, sifre, `.`, `_` og `-`, eller at layouten overskrider en av grensene ovenfor. Feilmeldingen sier hva som er galt.

## Neste steg

- Alt i én fil. I `cove-sdk`-mappen under eksemplene i Cove finner du `widget_counter.py`, en teller der +1-knappen kjører samme skript, og `water_widget.tsx`, denne widgeten i én TSX-fil. `countdown.mjs` viser en Direkteaktivitet.
- Vis og fjern widgeter med [extension.widget.list](../reference/extension.md#extension.widget.list) og [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Minn deg selv på å drikke med et daglig varsel. Se [Dagen din i ett morgenvarsel](morning-agenda.md).
- Les mer om kjøring uten vindu i [Grunnbegreper](../concepts.md).

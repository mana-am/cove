# Pripomoček z gumbom za beleženje popite vode

Skript določi postavitev pripomočka z `extension.widget.set`, pripomoček pa jo prikaže na začetnem zaslonu. Gumb zažene drug skript, ki prišteje kozarec in znova izriše pripomoček, ne da bi odprl Cove.

## Kaj boste izdelali

Majhen pripomoček s kapljico, napisom »5 od 8 kozarcev«, vrstico napredka in gumbom »+1 kozarec«. Z vsakim dotikom prištejete kozarec. Vsak dan se štetje začne znova.

## Kaj potrebujete

- Cove v napravi iPhone ali iPad. Pripomočki ne potrebujejo dovoljenj.
- Tri kratke datoteke v podmapi `water` v mapi aplikacije Cove (V mojem iPhone › Cove › water).

## Kako delujejo pripomočki s skripti

- Skript pošlje postavitev s skladi, besedilom, simboli, vrstico napredka in gumbi. Cove jo shrani, pripomoček »Cove Script« pa jo izriše.
- Pripomoček pri izrisu ne zažene skripta. Zadnjo postavitev prikazuje, dokler skript znova ne pokliče `set`.
- Gumb določa skript. Ko ga tapnete, se skript zažene v ozadju, pripomoček pa se nato znova izriše.
- Skripti, zagnani z gumbom, ne morejo ničesar prikazati na zaslonu. Pogovorna okna, izbirniki in druge metode, ki zahtevajo odprto aplikacijo Cove, vrnejo napako `needs-foreground`.

<a id="in-python"></a>

## Skripti v Python

Skript `water/water.py` hrani število kozarcev in izriše pripomoček.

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

Gumb zažene `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

Skript `water/show.py` izriše pripomoček brez prištevanja kozarca. Zaženite ga enkrat, da ustvarite pripomoček. Nastavitev `refresh` zgoraj ga nato zažene približno vsako uro, tako da se nov dan začne z ničlo.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Skripti v Node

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

## Skripti v TypeScript z JSX

V datoteki `.tsx` lahko postavitev zapišete v JSX. Komponente `VStack`, `Symbol`, `Text`, `Progress`, `Button` in druge prihajajo iz `cove` in ustvarijo enaka vozlišča kot zgoraj. Zapis `<Text size={18}>Hi</Text>` ustreza vozlišču `{ type: 'text', text: 'Hi', size: 18 }`. Urejevalnik dopolnjuje lastnosti komponent in označuje napake.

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

Kako tukaj deluje JSX

- Prva vrstica, `/** @jsxImportSource cove */`, pove TypeScript in urejevalniku, da JSX v datoteki določa postavitev pripomočka. Cove lahko tudi brez te vrstice zažene datoteko `.tsx`, ki uvozi `cove` in ne omenja React, vendar urejevalnik prikaže napake. Za celotno mapo dodajte `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` v njeno datoteko `tsconfig.json`.
- Besedilo v `<Text>` je njegova vsebina. Besedilo v `<Button>` ali `<Link>` je njegov naslov, drugi podrejeni elementi pa določajo videz.
- Besedilo v skladu postane besedilno vozlišče. Vrednosti `null`, `false` in `undefined` se izpustijo, zato `{done && <Text>Done</Text>}` deluje. Seznami iz `map` se vstavijo brez gnezdenja.
- Lastne komponente so funkcije, ki vrnejo vozlišče, na primer `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX lahko kombinirate z objekti. Podrejeni element je lahko `{ type: 'divider' }`. V datoteki `.mjs` brez JSX komponente pokličite neposredno, na primer `Text({ children: 'Hi' })`.
- Vozlišče `date` je `DateText`, zato vgrajeni `Date` v JavaScript še vedno deluje. `Symbol` v tej datoteki prekrije vgrajeni `Symbol` jezika JavaScript. Če potrebujete oba, komponento uvozite pod drugim imenom z `import { Symbol as Icon } from 'cove'`.

## Dodajanje na začetni zaslon

1. V Cove enkrat zaženite `water/show.py` (ali `water/show.mjs`, `water/show.ts`). Tapnite Zaženi ali v terminalu iz mape aplikacije Cove vnesite `python3 water/show.py`.
2. Pridržite prst na začetnem zaslonu, tapnite Uredi in nato Dodaj pripomoček. Poiščite Cove in izberite **Cove Script**. Izberite majhno velikost in dodajte pripomoček.
3. Pridržite novi pripomoček in tapnite Uredi pripomoček. Izberite **water**.
4. Tapnite »+1 glass«. Številka se čez trenutek poveča.

Poti do skriptov v postavitvi (`script` gumba, `refresh`) so lahko relativne glede na mapo aplikacije Cove ali absolutne.

## Osnove postavitve

Vozlišče ima obliko `{"type": ..., ...}`, skladi pa imajo še `children`. Na voljo so tipi `vstack`, `hstack`, `zstack`, `text`, `symbol` (ime simbola iz SF Symbols), `image` (pot do datoteke, ki jo Cove kopira in pomanjša), `spacer`, `divider`, `date` (odštevanje v živo ali relativni čas), `gauge`, `progress`, `button` in `link`. Vsako vozlišče sprejme `padding`, `frame`, `background`, `cornerRadius`, `opacity` in `foreground`. Barve zapišete kot `#RRGGBB` ali z imeni, kot so `blue`, `secondary` ali `accent`. Seznam barv ustvari barvni preliv.

V JSX so ti tipi komponente z enakimi lastnostmi: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (za `date`), `Gauge`, `Progress`, `Button` in `Link`.

Za različne velikosti podajte `families` v obliki `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Velikost brez lastnega vozlišča uporabi `content`. Celoten seznam je v [extension.widget.set](../reference/extension.md#extension.widget.set).

## Omejitve

- Pripomoček lahko vsebuje največ 500 vozlišč, 24 ravni gnezdenja, 256 KB podatkov postavitve in 10 slik. Ob prekoračitvi se pojavi napaka `invalid-input`.
- Skript za osveževanje se zažene približno vsakih `minutes` minut (najmanj 15). Dejanski čas določi iOS in ga pogosto prestavi na pozneje.
- Pripomoček se spremeni šele, ko skript pokliče `set`. Za ure in odštevanje uporabite vozlišče `date`, ki se posodablja samo.
- Skripti gumbov in osveževanja tečejo brez okna. Obvestila, datoteke, koledar in druge metode za delo v ozadju delujejo. Klici `ui.*`, izbirniki in tipni odziv zahtevajo odprto aplikacijo.

## Kaj gre lahko narobe

- Pripomoček sporoča, da nima ničesar za prikaz. Enkrat zaženite `show.py`, nato uredite pripomoček in znova izberite `water`.
- Ob dotiku se nič ne zgodi. Pot `script` gumba mora kazati na obstoječo datoteko in biti relativna glede na mapo aplikacije Cove. Za prikaz napak poskusite v terminalu zagnati `python3 water/add.py`.
- `invalid-input` pomeni, da identifikator vsebuje znake poleg črk, števk, `.`, `_` in `-` ali da postavitev presega katero od zgornjih omejitev. Podrobnosti so v sporočilu o napaki.

## Naslednji koraki

- Različico v eni datoteki najdete v mapi `cove-sdk` med primeri v Cove. V števcu `widget_counter.py` gumb +1 zažene isti skript. Datoteka `water_widget.tsx` vsebuje ta pripomoček v eni datoteki TSX. `countdown.mjs` prikaže dejavnost v živo.
- Za seznam in odstranjevanje pripomočkov uporabite [extension.widget.list](../reference/extension.md#extension.widget.list) in [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Dnevno obvestilo vas lahko opomni na pitje vode. Glejte [Vaš dan v enem jutranjem obvestilu](morning-agenda.md).
- Več o izvajanju brez okna najdete v razdelku [Osnovni pojmi](../concepts.md).

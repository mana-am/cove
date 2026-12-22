# Widget za praćenje unosa vode s gumbom

Skripta definira raspored widgeta pozivom `extension.widget.set`. Widget ga prikazuje na početnom zaslonu, a njegov gumb pokreće drugu skriptu koja dodaje čašu i ponovno iscrtava widget bez otvaranja aplikacije Cove.

## Što ćete napraviti

Mali widget s kapljicom, tekstom „5 od 8 čaša”, trakom napretka i gumbom „+1 čaša”. Svaki dodir dodaje jednu čašu. Brojanje svaki dan počinje ispočetka.

## Što vam treba

- Cove na uređaju iPhone ili iPad. Widgeti ne traže dopuštenja.
- Tri kratke datoteke u mapi `water` unutar mape aplikacije Cove (Na mojem iPhoneu › Cove › water).

## Kako rade widgeti sa skriptama

- Skripta šalje raspored koji čine slogovi, tekst, simboli, traka napretka i gumbi. Cove ga sprema, a widget „Cove Script” iscrtava.
- Widget prikazuje posljednji spremljeni raspored sve dok skripta ponovno ne pozove `set`. Za sam prikaz ne pokreće skriptu.
- Gumb upućuje na skriptu. Dodir pokreće tu skriptu u pozadini, nakon čega se widget ponovno iscrtava.
- Skripte pokrenute gumbom ne mogu ništa prikazati na zaslonu. Dijalozi, odabir i druge metode koje zahtijevaju otvorenu aplikaciju Cove vraćaju pogrešku `needs-foreground`.

<a id="in-python"></a>

## Skripte u jeziku Python

`water/water.py` bilježi broj čaša i iscrtava widget.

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

Gumb pokreće `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` iscrtava widget bez dodavanja čaše. Pokrenite skriptu jednom kako biste izradili widget. Gornja postavka `refresh` pokreće je otprilike svaki sat pa brojanje svakog novog dana počinje od nule.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Skripte u okruženju Node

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

## Skripte u jeziku TypeScript uz JSX

U datoteci `.tsx` raspored možete napisati u JSX-u. Komponente `VStack`, `Symbol`, `Text`, `Progress`, `Button` i ostale dolaze iz modula `cove`. Svaka stvara isti čvor kao u prethodnim primjerima. Tako `<Text size={18}>Hi</Text>` odgovara čvoru `{ type: 'text', text: 'Hi', size: 18 }`. Uređivač automatski dopunjava njihova svojstva i označava pogreške.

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

Kako ovdje radi JSX

- Prvi redak, `/** @jsxImportSource cove */`, govori jeziku TypeScript i uređivaču da JSX u ovoj datoteci opisuje raspored widgeta. Cove i bez njega pokreće datoteku `.tsx` koja uvozi `cove` i ne spominje React, ali uređivač prikazuje pogreške. Za cijelu mapu upišite `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` u njezin `tsconfig.json`.
- Tekst unutar `<Text>` njegov je sadržaj. Tekst unutar `<Button>` ili `<Link>` njihov je naslov, a ostali podređeni elementi određuju izgled.
- Tekst u slogu postaje tekstni čvor. Vrijednosti `null`, `false` i `undefined` preskaču se pa izraz `{done && <Text>Done</Text>}` radi. Ugniježđeni popisi koje daje `map` svode se na jednu razinu.
- Vlastite komponente pišete kao funkcije koje vraćaju čvor, primjerice `function Drop() { return <Symbol name="drop.fill" />; }`.
- Možete kombinirati JSX i objekte. Podređeni element može biti `{ type: 'divider' }`. U datoteci `.mjs` bez JSX-a pozovite komponente kao funkcije, primjerice `Text({ children: 'Hi' })`.
- Čvor `date` zove se `DateText` pa ugrađeni JavaScriptov `Date` i dalje radi. U toj datoteci `Symbol` zaklanja ugrađeni JavaScriptov `Symbol`. Ako vam trebaju oba, uvezite komponentu pod drugim imenom kao u `import { Symbol as Icon } from 'cove'`.

## Dodajte widget na početni zaslon

1. Jednom pokrenite `water/show.py` (ili `water/show.mjs`, `water/show.ts`) u aplikaciji Cove. Dodirnite Pokreni ili u terminalu iz mape aplikacije Cove upišite `python3 water/show.py`.
2. Dodirnite i zadržite početni zaslon pa dodirnite Uredi i Dodaj widget. Pronađite Cove i odaberite **Cove Script**. Odaberite malu veličinu i dodajte widget.
3. Dodirnite i zadržite novi widget pa dodirnite Uredi widget. Odaberite **water**.
4. Dodirnite „+1 glass”. Broj će se nakon trenutka povećati.

Putanje skripti u rasporedu (`script` za gumb, `refresh`) relativne su u odnosu na mapu aplikacije Cove ili su apsolutne.

## Osnove rasporeda

Čvor ima oblik `{"type": ..., ...}`, a slogovi imaju i `children`. Vrste su `vstack`, `hstack`, `zstack`, `text`, `symbol` (naziv simbola iz zbirke SF Symbols), `image` (putanja do datoteke koju Cove kopira i smanjuje), `spacer`, `divider`, `date` (odbrojavanje uživo ili relativno vrijeme), `gauge`, `progress`, `button` i `link`. Svaki čvor prihvaća `padding`, `frame`, `background`, `cornerRadius`, `opacity` i `foreground`. Boje se zadaju kao `#RRGGBB` ili nazivima poput `blue`, `secondary` ili `accent`. Popis boja stvara gradijent.

U JSX-u vrste su komponente s istim svojstvima, odnosno `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (za `date`), `Gauge`, `Progress`, `Button` i `Link`.

Za različite veličine zadajte `families` u obliku `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Veličina bez vlastitog čvora koristi `content`. Potpuni je popis u opisu metode [extension.widget.set](../reference/extension.md#extension.widget.set).

## Ograničenja

- Po widgetu je dopušteno najviše 500 čvorova, 24 razine dubine, 256 KB za raspored i 10 slika. Veći rasporedi vraćaju pogrešku `invalid-input`.
- Skripta za osvježavanje pokreće se otprilike svakih `minutes` minuta (najmanje 15). iOS određuje stvarno vrijeme pokretanja, često nešto kasnije.
- Widget se mijenja samo kad skripta pozove `set`. Za satove i odbrojavanja koristite čvor `date` koji se sam osvježava.
- Skripte gumba i osvježavanja rade bez prozora. Dostupne su obavijesti, datoteke, kalendar i druge metode koje ne traže prikaz, dok `ui.*`, odabir i dodirne povratne informacije ne rade.

## Što može poći po zlu

- Widget javlja da nema što prikazati. Jednom pokrenite `show.py`, potom uredite widget i ponovno odaberite `water`.
- Dodir ne pokreće ništa. Putanja `script` gumba mora upućivati na postojeću datoteku u odnosu na mapu aplikacije Cove. Pokrenite `python3 water/add.py` u terminalu da biste vidjeli pogreške.
- `invalid-input` znači da id sadržava znakove osim slova, znamenki, `.`, `_` i `-` ili da raspored premašuje neko od gornjih ograničenja. U poruci piše što je posrijedi.

## Sljedeći koraci

- Za verziju u jednoj datoteci pogledajte `widget_counter.py` u mapi `cove-sdk` među primjerima aplikacije Cove. To je brojač čiji gumb +1 pokreće istu skriptu. Ondje je i `water_widget.tsx`, ovaj widget u jednoj TSX datoteci, a `countdown.mjs` prikazuje aktivnost uživo.
- Za prikaz popisa i uklanjanje widgeta koristite [extension.widget.list](../reference/extension.md#extension.widget.list) i [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Postavite dnevnu obavijest kao podsjetnik da popijete vodu. Pogledajte [Vaš dan u jednoj jutarnjoj obavijesti](morning-agenda.md).
- Više o radu bez prozora pročitajte u [Osnovnim pojmovima](../concepts.md).

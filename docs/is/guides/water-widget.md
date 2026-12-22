# Vatnsgræja með hnappi

Skrifta lýsir útliti græjunnar með `extension.widget.set`. Græjan birtist á heimaskjánum og hnappurinn keyrir aðra skriftu sem bætir við einu glasi og teiknar græjuna aftur án þess að opna Cove.

## Það sem þú býrð til

Lítil græja með vatnsdropa, textanum „5 af 8 glösum“, framvindustiku og hnappinum „+1 glas“. Hver snerting bætir við einu glasi. Talningin byrjar aftur á núlli á hverjum degi.

## Það sem þú þarft

- Cove á iPhone eða iPad. Græjur þurfa engar heimildir.
- Þrjár stuttar skrár í undirmöppunni `water` í möppu Cove (Á iPhone-num mínum › Cove › water).

## Svona virka skriftugræjur

- Skriftan sendir útlitslýsingu með stöflum, texta, táknum, framvindustiku og hnöppum. Cove vistar hana og græjan „Cove Script“ teiknar hana.
- Græjan sýnir síðasta útlit þar til skrifta kallar aftur á `set`. Hún keyrir ekki skriftuna til að teikna sig.
- Hnappurinn vísar í skriftu. Þegar ýtt er á hann keyrir skriftan í bakgrunni og græjan er svo teiknuð aftur.
- Skriftur sem keyra frá hnappi geta ekkert birt á skjánum. Svargluggar, valgluggar og aðrar aðferðir sem krefjast þess að Cove sé opið skila `needs-foreground`.

<a id="in-python"></a>

## Skrifturnar í Python

`water/water.py` heldur utan um fjöldann og teiknar græjuna:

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

Hnappurinn keyrir `water/add.py`:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` teiknar græjuna án þess að breyta fjöldanum. Keyrðu hana einu sinni til að búa græjuna til. Stillingin `refresh` hér að ofan keyrir hana líka um það bil á klukkustundar fresti svo talningin byrji á núlli á nýjum degi.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Skrifturnar í Node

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

## Skrifturnar í TypeScript með JSX

Í `.tsx`-skrá geturðu lýst útlitinu með JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` og hinir íhlutirnir koma úr `cove`. Hver þeirra býr til sams konar hnút og hér að ofan. Til dæmis jafngildir `<Text size={18}>Hi</Text>` hnútnum `{ type: 'text', text: 'Hi', size: 18 }`. Ritillinn stingur upp á eigindum þeirra og merkir villur.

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

Svona virkar JSX hér:

- Fyrsta línan, `/** @jsxImportSource cove */`, segir TypeScript og ritlinum að JSX í skránni lýsi útliti græju. Án hennar keyrir Cove samt `.tsx`-skrá sem flytur inn `cove` og nefnir ekki React, en ritillinn sýnir villur. Til að stilla heila möppu skaltu setja `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` í `tsconfig.json` í möppunni.
- Textinn innan `<Text>` er birtur sem texti. Texti innan `<Button>` eða `<Link>` er heiti íhlutarins. Önnur börn ráða útlitinu.
- Texti í stafla verður að textahnút. Gildunum `null`, `false` og `undefined` er sleppt, svo `{done && <Text>Done</Text>}` virkar. Listar úr `map` eru flattir út.
- Þínir eigin íhlutir eru föll sem skila hnút, til dæmis `function Drop() { return <Symbol name="drop.fill" />; }`.
- Þú getur blandað saman JSX og hlutum. Barn getur verið `{ type: 'divider' }`. Í `.mjs`-skrá án JSX kallarðu beint á íhlutina, til dæmis `Text({ children: 'Hi' })`.
- Íhluturinn fyrir `date` heitir `DateText` svo að innbyggt `Date` í JavaScript virki áfram. `Symbol` skyggir á innbyggt `Symbol` í skránni. Flyttu íhlutinn inn undir öðru heiti ef þú þarft bæði, með `import { Symbol as Icon } from 'cove'`.

## Bættu græjunni á heimaskjáinn

1. Keyrðu `water/show.py` (eða `water/show.mjs`, `water/show.ts`) einu sinni í Cove. Ýttu á Keyra eða sláðu inn `python3 water/show.py` í útstöðinni úr möppu Cove.
2. Haltu fingri á heimaskjánum, ýttu á Breyta og síðan Bæta við græju. Finndu Cove og veldu **Cove Script**. Veldu litlu stærðina og bættu græjunni við.
3. Haltu fingri á nýju græjunni og ýttu á Breyta græju. Veldu **water**.
4. Ýttu á „+1 glas“. Talan hækkar eftir augnablik.

Skriftuslóðir í útlitslýsingu (`script` hnapps eða `refresh`) mega vera miðaðar við möppu Cove eða algildar.

## Grunnatriði útlits

Hnútur er `{"type": ..., ...}` með `children` fyrir stafla. Tegundirnar eru `vstack`, `hstack`, `zstack`, `text`, `symbol` (heiti SF Symbols-tákns), `image` (skráarslóð að mynd sem Cove afritar og minnkar), `spacer`, `divider`, `date` (sjálfvirkur niðurtalningartími eða afstæður tími), `gauge`, `progress`, `button` og `link`. Allir hnútar taka við `padding`, `frame`, `background`, `cornerRadius`, `opacity` og `foreground`. Litir eru tilgreindir með `#RRGGBB` eða heitum eins og `blue`, `secondary` eða `accent`. Listi af litum myndar litastigul.

Í JSX eru tegundirnar íhlutir með sömu eigindum: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (fyrir `date`), `Gauge`, `Progress`, `Button` og `Link`.

Notaðu `families` fyrir mismunandi stærðir, til dæmis `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Stærð sem hefur engan eigin hnút notar `content`. Listinn í heild er í [extension.widget.set](../reference/extension.md#extension.widget.set).

## Takmarkanir

- Hver græja má hafa mest 500 hnúta, 24 lög, 256 KB af útlitsgögnum og 10 myndir. Stærra útlit skilar `invalid-input`.
- Uppfærsluskrifta keyrir um það bil á `minutes` mínútna fresti (minnst 15). iOS ræður hvenær hún keyrir og það getur orðið síðar.
- Græjan breytist aðeins þegar skrifta kallar á `set`. Notaðu `date`-hnút fyrir klukkur og niðurtalningu því hann uppfærist sjálfkrafa.
- Hnappa- og uppfærsluskriftur keyra án glugga. Tilkynningar, skrár, dagatöl og aðrar aðferðir sem þurfa ekkert viðmót virka. `ui.*`, valgluggar og snertisvörun eru ótiltæk.

## Ef eitthvað fer úrskeiðis

- Græjan segist ekkert hafa til að sýna. Keyrðu `show.py` einu sinni, breyttu síðan græjunni og veldu `water` aftur.
- Ekkert gerist þegar ýtt er á hnappinn. Slóðin í `script` þarf að vísa í skrá sem er til og miðast við möppu Cove. Prófaðu `python3 water/add.py` í útstöðinni til að sjá villur.
- `invalid-input` birtist ef auðkennið inniheldur önnur tákn en bókstafi, tölustafi, `.`, `_` og `-` eða ef farið er yfir mörkin hér að ofan. Villuboðin segja hvað á við.

## Næstu skref

- Í `cove-sdk`-möppunni í dæmum Cove er `widget_counter.py`, teljari í einni skrá þar sem +1-hnappurinn keyrir sömu skriftu. Þar er líka `water_widget.tsx`, þessi græja í einni TSX-skrá. `countdown.mjs` sýnir virka aðgerð.
- Skoðaðu lista yfir græjur og fjarlægðu þær með [extension.widget.list](../reference/extension.md#extension.widget.list) og [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Minntu þig á að drekka vatn með daglegri tilkynningu. Sjá [Dagurinn þinn í einni morguntilkynningu](morning-agenda.md).
- Lestu meira um keyrslu án glugga í [Hugtökum](../concepts.md).

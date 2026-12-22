# Widget dŵr â botwm

Mae sgript yn disgrifio cynllun y widget gyda `extension.widget.set`. Mae'r widget yn dangos y cynllun ar y sgrin hafan ac mae'r botwm yn rhedeg sgript arall sy'n cyfrif gwydraid ac yn ail-lunio'r widget heb agor Cove.

## Beth fyddwch chi'n ei greu

Widget bach â diferyn, y testun “5 o 8 gwydraid”, bar cynnydd a botwm “+1 glass”. Mae pob tap yn ychwanegu gwydraid. Mae'r cyfrif yn ailddechrau bob dydd.

## Beth sydd ei angen

- Cove ar iPhone neu iPad. Mae widgets yn gweithio heb ganiatâd.
- Tair ffeil fer mewn ffolder `water` yn ffolder Cove (On My iPhone › Cove › water).

## Sut mae widgets sgript yn gweithio

- Mae eich sgript yn anfon cynllun â staciau, testun, symbolau, bar cynnydd a botymau. Mae Cove yn ei gadw ac mae'r widget “Cove Script” yn ei lunio.
- Mae'r widget yn dangos y cynllun diwethaf a gadwyd nes bod sgript yn galw `set` eto.
- Mae pob botwm yn enwi sgript. Mae tapio'r botwm yn rhedeg y sgript yn y cefndir ac yna mae'r widget yn cael ei ail-lunio.
- Mae sgriptiau botwm yn rhedeg heb ddangos dim ar y sgrin. Mae deialogau, dewiswyr a dulliau eraill sy'n gofyn bod Cove ar agor yn methu gyda `needs-foreground`.

<a id="in-python"></a>

## Y sgriptiau yn Python

Mae `water/water.py` yn cadw'r cyfrif ac yn llunio'r widget:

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

Mae'r botwm yn rhedeg `water/add.py`:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

Mae `water/show.py` yn llunio'r widget heb ychwanegu at y cyfrif. Rhedwch y sgript unwaith i greu'r widget. Mae `refresh` uchod hefyd yn ei rhedeg tua unwaith yr awr fel bod y cyfrif yn dechrau o sero bob diwrnod newydd.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Y sgriptiau yn Node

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

## Y sgriptiau yn TypeScript gyda JSX

Mewn ffeil `.tsx` gallwch ysgrifennu'r cynllun yn JSX. Daw `VStack`, `Symbol`, `Text`, `Progress`, `Button` a'r cydrannau eraill o `cove`. Mae pob un yn creu'r un nod ag uchod. Er enghraifft, mae `<Text size={18}>Hi</Text>` yn cyfateb i `{ type: 'text', text: 'Hi', size: 18 }`. Mae'r golygydd yn cwblhau'r priodweddau ac yn dangos gwallau.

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

Sut mae JSX yn gweithio yma:

- Mae'r llinell gyntaf, `/** @jsxImportSource cove */`, yn dweud wrth TypeScript a'r golygydd fod y JSX yn y ffeil hon yn creu cynlluniau widgets. Heb y llinell honno, bydd Cove yn dal i redeg ffeil `.tsx` sy'n mewnforio `cove` heb gyfeirio at React, ond bydd y golygydd yn dangos gwallau. I osod hyn ar gyfer ffolder gyfan, rhowch `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` yn `tsconfig.json` y ffolder.
- Y testun y tu mewn i `<Text>` yw'r testun a ddangosir. Y testun y tu mewn i `<Button>` neu `<Link>` yw'r teitl. Mae'r elfennau sy'n blant eraill yn pennu'r golwg.
- Mae testun mewn stac yn troi'n nod testun. Hepgorir `null`, `false` ac `undefined`, felly mae `{done && <Text>Done</Text>}` yn gweithio. Mae rhestrau o `map` yn cael eu gwastatáu.
- Mae eich cydrannau eich hun yn ffwythiannau sy'n dychwelyd nod, fel `function Drop() { return <Symbol name="drop.fill" />; }`.
- Gallwch gyfuno JSX a gwrthrychau. Gall plentyn fod yn `{ type: 'divider' }`. Mewn ffeil `.mjs` heb JSX, galwch y cydrannau fel ffwythiannau, er enghraifft `Text({ children: 'Hi' })`.
- Enw cydran y nod `date` yw `DateText` fel bod `Date` JavaScript yn dal i weithio. Mae `Symbol` yn cuddio `Symbol` JavaScript yn y ffeil honno. Os oes angen y ddau arnoch, mewnforiwch y gydran dan enw arall: `import { Symbol as Icon } from 'cove'`.

## Ychwanegu'r widget at y sgrin hafan

1. Rhedwch `water/show.py` (neu `water/show.mjs`, `water/show.ts`) unwaith yn Cove. Tapiwch Rhedeg neu teipiwch `python3 water/show.py` yn y derfynell o ffolder Cove.
2. Cyffyrddwch â'r sgrin hafan a daliwch eich bys arni. Tapiwch Edit, yna Add Widget. Dewch o hyd i Cove a dewiswch **Cove Script**. Dewiswch y maint bach ac ychwanegwch y widget.
3. Cyffyrddwch â'r widget newydd a daliwch eich bys arno. Tapiwch Edit Widget a dewiswch **water**.
4. Tapiwch “+1 glass”. Bydd y rhif yn cynyddu ymhen eiliad.

Gall llwybrau sgript mewn cynllun (`script` botwm a `refresh`) fod yn gymharol â ffolder Cove neu'n absoliwt.

## Hanfodion cynllunio

Mae nod ar ffurf `{"type": ..., ...}` ac mae gan staciau `children`. Y mathau yw `vstack`, `hstack`, `zstack`, `text`, `symbol` (enw SF Symbol), `image` (llwybr ffeil mae Cove yn ei chopïo ac yn ei lleihau), `spacer`, `divider`, `date` (cyfrif i lawr neu amser cymharol sy'n diweddaru'n fyw), `gauge`, `progress`, `button` a `link`. Mae pob nod yn derbyn `padding`, `frame`, `background`, `cornerRadius`, `opacity` a `foreground`. Defnyddiwch `#RRGGBB` neu enwau fel `blue`, `secondary` ac `accent` ar gyfer lliwiau. Mae rhestr o liwiau'n creu graddiant.

Yn JSX, mae'r mathau'n gydrannau â'r un priodweddau: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (ar gyfer `date`), `Gauge`, `Progress`, `Button` a `Link`.

Ar gyfer meintiau gwahanol, rhowch `families` ar y ffurf `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Mae maint heb ei nod ei hun yn defnyddio `content`. Mae'r rhestr lawn yn [extension.widget.set](../reference/extension.md#extension.widget.set).

## Terfynau

- Mae pob widget yn derbyn hyd at 500 o nodau, 24 lefel o ddyfnder, 256 KB o ddata cynllun a 10 delwedd. Mae cynlluniau sy'n mynd dros y terfynau'n methu gyda `invalid-input`.
- Mae sgript adnewyddu'n rhedeg ar gyfnodau sydd tua'r gwerth yn `minutes` (o leiaf 15). iOS sy'n pennu'r amser go iawn, sy'n aml yn hwyrach.
- Dim ond pan fydd sgript yn galw `set` y bydd y widget yn newid. Defnyddiwch nod `date` ar gyfer clociau a chyfrif i lawr. Mae'n diweddaru ar ei ben ei hun.
- Mae sgriptiau botwm ac adnewyddu yn rhedeg heb ffenestr. Mae hysbysiadau, ffeiliau, y calendr a dulliau eraill sy'n gweithio yn y cefndir ar gael. Mae `ui.*`, dewiswyr ac adborth haptig yn gofyn bod Cove ar agor.

## Beth all fynd o'i le

- Os yw'r widget yn dweud nad oes ganddo ddim i'w ddangos, rhedwch `show.py` unwaith, yna golygwch y widget a dewiswch `water` eto.
- Os nad oes dim yn digwydd wrth dapio'r botwm, gwiriwch fod llwybr `script` y botwm yn pwyntio at ffeil sy'n bodoli a'i fod yn gymharol â ffolder Cove. Rhowch gynnig ar `python3 water/add.py` yn y derfynell i weld unrhyw wallau.
- Os gwelwch `invalid-input`, mae'r dynodwr yn cynnwys nod heblaw llythyren, digid, `.`, `_` neu `-`, neu mae'r cynllun yn mynd dros un o'r terfynau uchod. Mae'r neges yn nodi'r achos.

## Camau nesaf

- Yn ffolder `cove-sdk` yn Enghreifftiau Cove, mae `widget_counter.py` yn gyfrifydd un ffeil â botwm +1 sy'n rhedeg yr un sgript. Mae `water_widget.tsx` yn cynnwys y widget hwn mewn un ffeil TSX. Mae `countdown.mjs` yn dangos Live Activity.
- I restru a thynnu widgets, gweler [extension.widget.list](../reference/extension.md#extension.widget.list) ac [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- I'ch atgoffa i yfed gyda hysbysiad dyddiol, gweler [Eich diwrnod mewn un hysbysiad bob bore](morning-agenda.md).
- I ddysgu mwy am redeg heb ffenestr, gweler [Cysyniadau](../concepts.md).

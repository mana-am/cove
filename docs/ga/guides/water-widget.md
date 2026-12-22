# Giuirléid uisce le cnaipe

Sainmhíníonn script leagan amach giuirléide le `extension.widget.set`. Taispeánann an ghiuirléid an leagan amach ar an scáileán baile. Ritheann a cnaipe script eile a chuireann spéacla uisce leis an gcomhaireamh agus a tharraingíonn an ghiuirléid as an nua, gan Cove a oscailt.

## An méid a chruthóidh tú

Beidh braon, an téacs “5 of 8 glasses”, barra dul chun cinn agus cnaipe “+1 glass” ar an ngiuirléid bheag. Cuireann gach tapáil spéacla amháin leis. Tosaíonn an comhaireamh ón tús gach lá.

## A mbeidh uait

- Cove ar iPhone nó iPad. Oibríonn giuirléidí gan ceadanna.
- Trí chomhad ghearra i bhfofhillteán `water` i bhfillteán Cove (On My iPhone › Cove › water).

## An chaoi a n-oibríonn giuirléidí scripte

- Seolann do script leagan amach ina bhfuil cruacha, téacs, siombailí, barra dul chun cinn agus cnaipí. Stórálann Cove é agus tarraingíonn an ghiuirléid “Cove Script” é.
- Taispeánann an ghiuirléid an leagan amach deireanach go dtí go nglaonn script ar `set` arís. Úsáideann sí an leagan stóráilte chun í féin a tharraingt.
- Sonraíonn cnaipe ainm scripte. Má thapálann tú é, ritheann an script sa chúlra agus tarraingítear an ghiuirléid arís.
- Ritheann scripteanna cnaipe gan taispeáint ar an scáileán. Teipeann ar dhialóga, ar roghnóirí agus ar mhodhanna eile a éilíonn go mbeadh Cove oscailte, agus tugtar `needs-foreground` ar ais.

<a id="in-python"></a>

## Na scripteanna in Python

Coinníonn `water/water.py` an comhaireamh agus tarraingíonn sé an ghiuirléid:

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

Seo é an comhad a ritheann an cnaipe, `water/add.py`:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

Tarraingíonn `water/show.py` an ghiuirléid gan an comhaireamh a mhéadú. Rith uair amháin é chun an ghiuirléid a chruthú. Ritheann `refresh` thuas é tuairim is uair san uair freisin, ionas go dtosóidh lá nua ag nialas.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Na scripteanna in Node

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

## Na scripteanna in TypeScript le JSX

I gcomhad `.tsx`, is féidir leat an leagan amach a scríobh in JSX. Tagann `VStack`, `Symbol`, `Text`, `Progress`, `Button` agus na comhpháirteanna eile ó `cove`. Cruthaíonn gach ceann acu nód den chineál céanna is a bhí thuas. Is ionann `<Text size={18}>Hi</Text>` agus `{ type: 'text', text: 'Hi', size: 18 }`. Comhlánaíonn an t-eagarthóir a n-airíonna agus marcálann sé earráidí.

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

Seo mar a oibríonn JSX anseo:

- Insíonn an chéad líne, `/** @jsxImportSource cove */`, do TypeScript agus don eagarthóir go gcruthaíonn JSX sa chomhad seo leaganacha amach do ghiuirléidí. Mura bhfuil sí ann, ritheann Cove comhad `.tsx` fós má iompórtálann sé `cove` agus mura luann sé React, ach taispeánann an t-eagarthóir earráidí. Chun an socrú a chur i bhfeidhm ar fhillteán iomlán, cuir `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` ina chomhad `tsconfig.json`.
- Is é an téacs taobh istigh de `<Text>` an téacs a thaispeántar. Is é an téacs taobh istigh de `<Button>` nó `<Link>` a theideal. Socraíonn na fochomhpháirteanna eile a chuma.
- Déantar nód téacs de théacs i gcruach. Fágtar `null`, `false` agus `undefined` ar lár, mar sin oibríonn `{done && <Text>Done</Text>}`. Déantar liostaí ó `map` a leacú.
- Is feidhmeanna iad do chomhpháirteanna féin a thugann nód ar ais, mar shampla `function Drop() { return <Symbol name="drop.fill" />; }`.
- Is féidir JSX agus réada a mheascadh. Mar shampla, is féidir `{ type: 'divider' }` a úsáid mar mhacnód. I gcomhad `.mjs` gan JSX, glaoigh ar na comhpháirteanna mar fheidhmeanna, mar shampla `Text({ children: 'Hi' })`.
- Úsáidtear `DateText` don nód `date`, ionas go n-oibreoidh `Date` JavaScript mar is gnách. Cuireann `Symbol` `Symbol` JavaScript i bhfolach sa chomhad sin. Má theastaíonn an dá cheann uait, iompórtáil faoi ainm eile é le `import { Symbol as Icon } from 'cove'`.

## Cuir ar an scáileán baile é

1. Rith `water/show.py` (nó `water/show.mjs`, `water/show.ts`) uair amháin in Cove. Tapáil Run, nó clóscríobh `python3 water/show.py` sa teirminéal ó fhillteán Cove.
2. Leag méar ar an scáileán baile agus coinnigh uirthi í. Tapáil Edit agus ansin Add Widget. Aimsigh Cove agus roghnaigh **Cove Script**. Roghnaigh an méid beag agus cuir leis an scáileán é.
3. Leag méar ar an ngiuirléid nua agus coinnigh uirthi í. Tapáil Edit Widget agus roghnaigh **water**.
4. Tapáil “+1 glass”. Méadóidh an uimhir i gceann tamaillín.

Is féidir le conairí scripte i leagan amach (`script` cnaipe nó `refresh`) a bheith coibhneasta le fillteán Cove nó a bheith ina gconairí absalóideacha.

## Bunghnéithe an leagain amach

Bíonn an fhoirm `{"type": ..., ...}` ar nód agus bíonn `children` ag cruacha. Is iad na cineálacha ná `vstack`, `hstack`, `zstack`, `text`, `symbol` (ainm SF Symbol), `image` (conair chomhaid a chóipeálann Cove agus a laghdaíonn sé), `spacer`, `divider`, `date` (comhaireamh síos beo nó am coibhneasta), `gauge`, `progress`, `button` agus `link`. Glacann gach nód le `padding`, `frame`, `background`, `cornerRadius`, `opacity` agus `foreground`. Sonraítear dathanna mar `#RRGGBB` nó le hainmneacha ar nós `blue`, `secondary` nó `accent`. Cruthaíonn liosta dathanna grádán.

In JSX, is comhpháirteanna leis na hairíonna céanna iad na cineálacha: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (le haghaidh `date`), `Gauge`, `Progress`, `Button` agus `Link`.

Úsáid `families` chun méideanna éagsúla a shonrú, mar shampla `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Úsáideann méid nach bhfuil nód dá chuid féin aige `content`. Tá an liosta iomlán in [extension.widget.set](../reference/extension.md#extension.widget.set).

## Teorainneacha

- Uasmhéid de 500 nód, 24 leibhéal doimhneachta, 256 KB don leagan amach agus 10 n-íomhá in aghaidh na giuirléide. Tugann leaganacha amach níos mó `invalid-input` ar ais.
- Ritheann script athnuachana thart ar gach `minutes` nóiméad (15 ar a laghad). Is é iOS a roghnaíonn an t-am iarbhír agus is minic a ritheann sí níos déanaí.
- Athraíonn an ghiuirléid nuair a ghlaonn script ar `set` amháin. Úsáid nód `date` le haghaidh clog agus comhaireamh síos, óir nuashonraíonn sé é féin.
- Ritheann scripteanna cnaipe agus athnuachana gan fuinneog. Oibríonn fógraí, comhaid, an féilire agus modhanna eile sa chúlra. Teastaíonn fuinneog le haghaidh `ui.*`, roghnóirí agus aiseolas tadhlach.

## Má théann rud éigin amú

- Deir an ghiuirléid nach bhfuil rud ar bith le taispeáint aici. Rith `show.py` uair amháin, ansin cuir an ghiuirléid in eagar agus roghnaigh `water` arís.
- Ní tharlaíonn aon rud nuair a thapálann tú an cnaipe. Caithfidh conair `script` an chnaipe comhad atá ann cheana a shonrú, i gcoibhneas le fillteán Cove. Bain triail as `python3 water/add.py` sa teirminéal chun na hearráidí a fheiceáil.
- Má fhaigheann tú `invalid-input`, tá carachtar san aitheantas seachas litir, digit, `.`, `_` nó `-`, nó sáraíonn an leagan amach teorainn thuas. Insíonn an teachtaireacht duit cén fhadhb atá ann.

## Na chéad chéimeanna eile

- Tá leagan aon chomhaid, `widget_counter.py`, i bhfillteán `cove-sdk` i samplaí Cove. Ritheann a chnaipe +1 an script chéanna. Is leagan den ghiuirléid seo in aon chomhad TSX amháin é `water_widget.tsx` san fhillteán céanna. Taispeánann `countdown.mjs` Live Activity.
- Liostaigh agus bain giuirléidí le [extension.widget.list](../reference/extension.md#extension.widget.list) agus [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Socraigh fógra laethúil le cur i gcuimhne duit uisce a ól. Féach [Do lá in aon fhógra maidine amháin](morning-agenda.md).
- Léigh tuilleadh faoi scripteanna a rith gan fuinneog in [Coincheapa](../concepts.md).

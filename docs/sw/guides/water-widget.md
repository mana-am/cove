# Wijeti ya kufuatilia maji yenye kitufe

Skripti huweka mpangilio wa wijeti kwa `extension.widget.set`. Wijeti huonekana kwenye skrini ya mwanzo. Ukigusa kitufe chake, skripti nyingine huhesabu glasi moja na kuonyesha upya wijeti bila kufungua Cove.

## Utakachotengeneza

Wijeti ndogo yenye tone la maji, maandishi “glasi 5 kati ya 8”, upau wa maendeleo na kitufe cha “+1 glass” (ongeza glasi moja). Kila mguso unaongeza glasi moja. Hesabu huanza upya kila siku.

## Unachohitaji

- Cove kwenye iPhone au iPad. Wijeti hazihitaji ruhusa.
- Faili tatu fupi kwenye folda ya `water` ndani ya folda ya Cove (On My iPhone › Cove › water).

## Jinsi wijeti za skripti zinavyofanya kazi

- Skripti yako hutuma mpangilio wenye vikundi vya vipengele, maandishi, alama, upau wa maendeleo na vitufe. Cove huuhifadhi na wijeti ya “Cove Script” huuonyesha.
- Wijeti huonyesha mpangilio wa mwisho uliohifadhiwa hadi skripti iite `set` tena.
- Kitufe hutaja skripti ya kuendesha. Ukikigusa, skripti hiyo huendeshwa chinichini kisha wijeti huonyeshwa upya.
- Skripti zinazoendeshwa kwa kugusa kitufe haziwezi kuonyesha chochote kwenye skrini. Visanduku vya mazungumzo, viteua na mbinu nyingine zinazohitaji Cove iwe wazi hurejesha `needs-foreground`.

<a id="in-python"></a>

## Skripti za Python

`water/water.py` huhifadhi hesabu na kuonyesha wijeti.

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

Kitufe huendesha `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` huonyesha wijeti bila kuongeza glasi. Iendeshe mara moja ili kuunda wijeti. `refresh` iliyo hapo juu pia huiendesha takribani kila saa, hivyo hesabu huanza sifuri kila siku.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Skripti za Node

Faili la `water/water.mjs`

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

Faili la `water/add.mjs`

```js
import { load, save, show } from './water.mjs';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

Faili la `water/show.mjs`

```js
import { load, show } from './water.mjs';

await show(load());
```

<a id="in-tsx"></a>

## Skripti za TypeScript kwa kutumia JSX

Katika faili la `.tsx` unaweza kuandika mpangilio kwa JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` na vipengele vingine vinatoka kwenye `cove`. Kila kimoja huunda nodi inayolingana na mifano iliyo hapo juu. Kwa mfano, `<Text size={18}>Hi</Text>` ni sawa na `{ type: 'text', text: 'Hi', size: 18 }`. Kihariri hukamilisha props za vipengele hivyo na kuonyesha hitilafu.

Faili la `water/water.tsx`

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

Faili la `water/add.ts`

```ts
import { load, save, show } from './water.tsx';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

Faili la `water/show.ts`

```ts
import { load, show } from './water.tsx';

await show(load());
```

Hivi ndivyo JSX inavyofanya kazi hapa.

- Mstari wa kwanza, `/** @jsxImportSource cove */`, huiambia TypeScript na kihariri kuwa JSX iliyo kwenye faili hili huunda mipangilio ya wijeti. Hata bila mstari huo, Cove huendesha faili la `.tsx` linaloleta `cove` bila kutaja React. Kihariri kitaonyesha hitilafu. Ili kuweka mipangilio hii kwa folda nzima, weka `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` kwenye `tsconfig.json` yake.
- Maandishi ndani ya `<Text>` ndiyo yanayoonyeshwa. Maandishi ndani ya `<Button>` au `<Link>` huwa kichwa chake. Vipengele vingine vya ndani huamua mwonekano wake.
- Maandishi katika kikundi huwa nodi ya maandishi. `null`, `false` na `undefined` huachwa nje, kwa hiyo `{done && <Text>Done</Text>}` inafanya kazi. Orodha kutoka `map` huwekwa katika ngazi moja.
- Vipengele vyako vinaweza kuwa vitendakazi vinavyorejesha nodi, kama vile `function Drop() { return <Symbol name="drop.fill" />; }`.
- Unaweza kuchanganya JSX na objekti. Kwa mfano, kipengele cha ndani kinaweza kuwa `{ type: 'divider' }`. Katika faili la `.mjs` lisilo na JSX, ita vipengele moja kwa moja, kama vile `Text({ children: 'Hi' })`.
- Nodi ya `date` huitwa `DateText` ili `Date` ya JavaScript iendelee kufanya kazi. `Symbol` hufunika `Symbol` ya JavaScript katika faili hilo. Ukihitaji zote mbili, leta ile ya Cove kwa jina lingine, kama vile `import { Symbol as Icon } from 'cove'`.

## Iweke kwenye skrini ya mwanzo

1. Endesha `water/show.py` (au `water/show.mjs`, `water/show.ts`) mara moja kwenye Cove. Gusa Run au andika `python3 water/show.py` kwenye terminali ukiwa katika folda ya Cove.
2. Gusa na ushikilie skrini ya mwanzo, gusa Edit kisha Add Widget. Tafuta Cove na uchague **Cove Script**. Chagua ukubwa mdogo kisha uiongeze.
3. Gusa na ushikilie wijeti mpya kisha uguse Edit Widget. Chagua **water**.
4. Gusa “+1 glass”. Nambari itaongezeka baada ya muda mfupi.

Njia za skripti kwenye mpangilio (`script` ya kitufe na `refresh`) zinaweza kuanzia kwenye folda ya Cove au kuwa njia kamili.

## Misingi ya mpangilio

Nodi huandikwa kama `{"type": ..., ...}`. Kwa vikundi vya vipengele, jumuisha `children`. Aina ni `vstack`, `hstack`, `zstack`, `text`, `symbol` (jina la SF Symbol), `image` (njia ya faili ambalo Cove hunakili na kupunguza), `spacer`, `divider`, `date` (hesabu inayoshuka au muda unaolinganishwa na wakati wa sasa), `gauge`, `progress`, `button` na `link`. Kila nodi hukubali `padding`, `frame`, `background`, `cornerRadius`, `opacity` na `foreground`. Andika rangi kama `#RRGGBB` au tumia majina kama `blue`, `secondary` au `accent`. Orodha ya rangi huunda mpito wa rangi.

Katika JSX, aina hizo ni vipengele vyenye props zilezile, yaani `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (kwa `date`), `Gauge`, `Progress`, `Button` na `Link`.

Kwa ukubwa tofauti, weka `families` kwa muundo wa `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Ukubwa usio na nodi yake hutumia `content`. Orodha kamili iko katika [extension.widget.set](../reference/extension.md#extension.widget.set).

## Mipaka

- Kila wijeti inaweza kuwa na hadi nodi 500, ngazi 24 za kina, KB 256 za mpangilio na picha 10. Mpangilio unaozidi mipaka hiyo hurejesha `invalid-input`.
- Skripti ya kusasisha huendeshwa takribani kila baada ya dakika zilizowekwa katika `minutes` (angalau 15). iOS huamua muda halisi na mara nyingi huiendesha baadaye.
- Wijeti husasishwa pale tu skripti inapoita `set`. Kwa saa na hesabu zinazoshuka, tumia nodi ya `date` inayojisasisha yenyewe.
- Skripti za kitufe na za kusasisha huendeshwa bila dirisha. Arifa, faili, kalenda na mbinu nyingine za chinichini hufanya kazi. `ui.*`, viteua na mitetemo havipatikani.

## Matatizo yanayoweza kutokea

- Wijeti ikisema haina cha kuonyesha, endesha `show.py` mara moja, kisha hariri wijeti na uchague `water` tena.
- Ukigusa kitufe na hakuna kinachotokea, hakikisha njia ya `script` ya kitufe inaelekea kwenye faili lililopo ikianzia katika folda ya Cove. Jaribu `python3 water/add.py` kwenye terminali ili kuona hitilafu.
- Ukipata `invalid-input`, kitambulisho kina vibambo visivyo herufi, tarakimu, `.`, `_` na `-`, au mpangilio umezidi mojawapo ya mipaka hapo juu. Ujumbe wa hitilafu hueleza tatizo lipi limetokea.

## Hatua zinazofuata

- Kwa mfano wa faili moja, fungua `widget_counter.py` kwenye folda ya `cove-sdk` katika mifano ya Cove. Ni kihesabu chenye kitufe cha +1 kinachoendesha skripti hiyohiyo. `water_widget.tsx` katika folda hiyo ni wijeti hii kwenye faili moja la TSX. `countdown.mjs` huonyesha Live Activity.
- Orodhesha na uondoe wijeti kwa [extension.widget.list](../reference/extension.md#extension.widget.list) na [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Jiwekee arifa ya kila siku ya kukumbuka kunywa maji. Tazama [Ratiba yako katika arifa moja ya asubuhi](morning-agenda.md).
- Soma zaidi kuhusu kuendesha skripti bila dirisha katika [Dhana za msingi](../concepts.md).

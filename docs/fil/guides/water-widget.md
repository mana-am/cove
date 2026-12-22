# Widget na may button para sa pag-inom ng tubig

Itinatakda ng script ang layout gamit ang `extension.widget.set`. Ipinapakita ito ng widget sa Home Screen. Kapag tinap ang button, tatakbo ang isa pang script para magdagdag ng isang baso sa bilang at iguhit muli ang widget kahit sarado ang Cove.

## Ang gagawin mo

Isang maliit na widget na may patak ng tubig, tekstong "5 of 8 glasses" (5 sa 8 baso), progress bar at button na "+1 glass". Nagdaragdag ng isang baso ang bawat tap. Nagsisimula muli sa zero ang bilang araw-araw.

## Ang kailangan mo

- Cove sa iPhone o iPad. Gumagana ang mga widget kahit walang hinihinging pahintulot.
- Tatlong maikling file sa folder na `water` sa loob ng folder ng Cove (On My iPhone › Cove › water).

## Paano gumagana ang mga widget na gumagamit ng script

- Nagpapadala ang script mo ng layout na may mga stack, teksto, simbolo, progress bar at button. Sine-save ito ng Cove at iginuguhit ng widget na "Cove Script".
- Ipinapakita ng widget ang huling layout hanggang may script na tumawag ulit sa `set`. Hindi nito pinapatakbo ang script para iguhit ang sarili nito.
- May nakatalagang script ang bawat button. Kapag tinap ang button, tatakbo ang script sa background at iguguhit muli ang widget.
- Walang maipapakita sa screen ang script na pinapatakbo ng button. Magbabalik ng `needs-foreground` ang mga dialog, picker at iba pang method na nangangailangang bukas ang Cove.

<a id="in-python"></a>

## Mga script sa Python

Itinatago ng `water/water.py` ang bilang at iginuguhit nito ang widget.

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

Pinapatakbo ng button ang `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

Iginuguhit ng `water/show.py` ang widget nang walang idinaragdag sa bilang. Patakbuhin ito nang isang beses para magawa ang widget. Pinapatakbo rin ito ng `refresh` sa itaas nang humigit-kumulang isang beses bawat oras para magsimula sa zero ang bilang sa bagong araw.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Mga script sa Node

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

## Mga script sa TypeScript gamit ang JSX

Sa file na `.tsx`, puwede mong isulat ang layout sa JSX. Mula sa `cove` ang `VStack`, `Symbol`, `Text`, `Progress`, `Button` at iba pa. Gumagawa ang bawat isa ng katumbas na node gaya ng nasa itaas. Halimbawa, ang `<Text size={18}>Hi</Text>` ay katumbas ng `{ type: 'text', text: 'Hi', size: 18 }`. Kinukumpleto ng editor ang mga prop at minamarkahan ang mga error.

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

Ganito gumagana ang JSX dito

- Sinasabi ng unang linya, `/** @jsxImportSource cove */`, sa TypeScript at sa editor na gumagawa ng mga layout ng widget ang JSX sa file na ito. Kahit wala ang linyang ito, mapapatakbo pa rin ng Cove ang isang `.tsx` file na nag-i-import ng `cove` at walang binabanggit na React, pero magpapakita ng mga error ang editor. Para sa buong folder, ilagay ang `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` sa `tsconfig.json` nito.
- Ang teksto sa loob ng `<Text>` ang ipapakita nitong teksto. Ang teksto sa loob ng `<Button>` o `<Link>` ang pamagat nito. Ang iba pang child element ang tumutukoy sa hitsura nito.
- Nagiging text node ang teksto sa loob ng stack. Nilalaktawan ang `null`, `false` at `undefined`, kaya gumagana ang `{done && <Text>Done</Text>}`. Pinapantay sa iisang antas ang mga listahang mula sa `map`.
- Ang sarili mong mga component ay mga function na nagbabalik ng node, gaya ng `function Drop() { return <Symbol name="drop.fill" />; }`.
- Puwedeng pagsamahin ang JSX at mga object. Halimbawa, puwedeng maging child ang `{ type: 'divider' }`. Sa file na `.mjs` na walang JSX, direktang tawagin ang component, gaya ng `Text({ children: 'Hi' })`.
- `DateText` ang component para sa node na `date` para gumana pa rin ang sariling `Date` ng JavaScript. Natatabunan ng `Symbol` ang sariling `Symbol` ng JavaScript sa file na iyon. Kung kailangan mo pareho, i-import ito sa ibang pangalan gamit ang `import { Symbol as Icon } from 'cove'`.

## Idagdag sa Home Screen

1. Patakbuhin nang isang beses ang `water/show.py` (o `water/show.mjs`, `water/show.ts`) sa Cove. I-tap ang Run o i-type ang `python3 water/show.py` sa terminal mula sa folder ng Cove.
2. Pindutin nang matagal ang Home Screen, i-tap ang Edit, at pagkatapos ay Add Widget. Hanapin ang Cove at piliin ang **Cove Script**. Piliin ang maliit na sukat at idagdag ito.
3. Pindutin nang matagal ang bagong widget at i-tap ang Edit Widget. Piliin ang **water**.
4. I-tap ang "+1 glass". Tataas ang bilang pagkaraan ng ilang sandali.

Ang mga path ng script sa layout (`script` ng button o `refresh`) ay maaaring relative sa folder ng Cove o absolute.

## Mga batayan ng layout

Ang node ay `{"type": ..., ...}` na may `children` para sa mga stack. Kasama sa mga type ang `vstack`, `hstack`, `zstack`, `text`, `symbol` (pangalan ng SF Symbol), `image` (path ng file na kokopyahin at liliitan ng Cove), `spacer`, `divider`, `date` (countdown na kusang nag-a-update o oras na kaugnay ng kasalukuyan), `gauge`, `progress`, `button` at `link`. Tumatanggap ang bawat node ng `padding`, `frame`, `background`, `cornerRadius`, `opacity` at `foreground`. Puwedeng `#RRGGBB` ang kulay o pangalan gaya ng `blue`, `secondary` o `accent`. Nagiging gradient ang listahan ng mga kulay.

Sa JSX, mga component ang mga type at pareho ang mga prop ng mga ito. Nariyan ang `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (para sa `date`), `Gauge`, `Progress`, `Button` at `Link`.

Para sa iba't ibang sukat, itakda ang `families` gaya ng `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Gagamitin ng sukat na walang sariling node ang `content`. Nasa [extension.widget.set](../reference/extension.md#extension.widget.set) ang kumpletong listahan.

## Mga limitasyon

- Hanggang 500 node, 24 na antas ng lalim, 256 KB na layout at 10 larawan bawat widget. Magbabalik ng `invalid-input` ang layout na lumampas sa mga limitasyong ito.
- Tumatakbo ang refresh script sa pagitan ng humigit-kumulang `minutes` minuto (15 man lang). iOS ang nagtatakda ng aktuwal na oras, na kadalasang mas huli.
- Nagbabago lang ang widget kapag tumawag ang script sa `set`. Gumamit ng `date` node para sa mga orasan at countdown para kusa itong mag-update.
- Tumatakbo nang walang window ang mga script ng button at refresh. Gumagana ang mga notification, file, kalendaryo at iba pang method na walang kailangang ipakita sa screen. Hindi available ang `ui.*`, mga picker at haptics.

## Kapag may problema

- Kung sinasabi ng widget na wala itong maipakita, patakbuhin nang isang beses ang `show.py`, i-edit ang widget at piliin ulit ang `water`.
- Kung walang nangyayari kapag tinap ang button, tiyaking tumutukoy ang path na `script` sa kasalukuyang file mula sa folder ng Cove. Subukan ang `python3 water/add.py` sa terminal para makita ang mga error.
- Kung lumabas ang `invalid-input`, maaaring may character ang ID bukod sa mga letra, numero, `.`, `_` at `-`, o lumampas sa limitasyon ang layout. Nakasaad ang dahilan sa mensahe.

## Mga susunod na hakbang

- Subukan ang bersyon na nasa iisang file. Nasa folder na `cove-sdk` sa Examples ng Cove ang `widget_counter.py`, isang counter na nagpapatakbo ng parehong script kapag tinap ang +1. Nandoon din ang widget na ito bilang iisang TSX file na `water_widget.tsx`. Nagpapakita ng Live Activity ang `countdown.mjs`.
- Para ilista at alisin ang mga widget, tingnan ang [extension.widget.list](../reference/extension.md#extension.widget.list) at [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Para maalalang uminom ng tubig sa pamamagitan ng araw-araw na notification, tingnan ang [Ang iskedyul mo sa isang notification tuwing umaga](morning-agenda.md).
- Para sa higit pa tungkol sa pagpapatakbo nang walang window, basahin ang [Mga konsepto](../concepts.md).

# Një widget me buton për të numëruar gotat e ujit

Një skript përcakton pamjen e widget-it me `extension.widget.set`. Widget-i e shfaq atë në ekranin kryesor dhe butoni vë në punë një skript tjetër që shton një gotë dhe përditëson pamjen, pa hapur Cove.

## Çfarë do të krijosh

Një widget të vogël me një pikë uji, numërimin «5 nga 8 gota», një shirit progresi dhe butonin «+1 gotë». Çdo prekje shton një gotë. Numërimi rinis çdo ditë.

## Çfarë të duhet

- Cove në iPhone ose iPad. Widget-et nuk kërkojnë leje.
- Tre skedarë të shkurtër në nëndosjen `water` të dosjes së Cove (On My iPhone › Cove › water).

## Si funksionojnë widget-et me skripte

- Skripti dërgon një strukturë me grupe elementesh, tekst, simbole, një shirit progresi dhe butona. Cove e ruan dhe widget-i «Cove Script» e shfaq.
- Widget-i ruan pamjen e fundit derisa një skript të thërrasë përsëri `set`. Shfaqja e pamjes nuk e nis vetvetiu skriptin.
- Çdo buton përcakton një skript. Kur e prek, skripti ekzekutohet në sfond dhe widget-i vizatohet përsëri.
- Skriptet që nisen nga butoni ekzekutohen pa ndërfaqe në ekran. Dialogët, përzgjedhësit dhe metodat e tjera që kërkojnë hapjen e Cove japin gabimin `needs-foreground`.

<a id="in-python"></a>

## Skriptet në Python

`water/water.py` ruan numrin e gotave dhe vizaton widget-in.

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

Butoni ekzekuton `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` vizaton widget-in pa shtuar gotë. Ekzekutoje një herë për ta krijuar widget-in. Parametri `refresh` më sipër e nis gjithashtu afërsisht çdo orë, kështu që çdo ditë nis nga zero.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Skriptet në Node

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

## Skriptet në TypeScript me JSX

Në një skedar `.tsx` mund ta shkruash strukturën e pamjes në JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` dhe komponentët e tjerë vijnë nga `cove`. Secili krijon të njëjtën nyjë si më sipër. Për shembull, `<Text size={18}>Hi</Text>` jep `{ type: 'text', text: 'Hi', size: 18 }`. Redaktuesi plotëson vetitë e komponentëve dhe shënon gabimet.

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

Si funksionon JSX këtu

- Rreshti i parë, `/** @jsxImportSource cove */`, i tregon TypeScript dhe redaktuesit se JSX në këtë skedar përcakton pamje widget-esh. Pa të, Cove e ekzekuton gjithsesi një skedar `.tsx` që importon `cove` dhe nuk përmend React, por redaktuesi shfaq gabime. Për ta zbatuar cilësimin për gjithë dosjen, vendos `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` në skedarin e saj `tsconfig.json`.
- Teksti brenda `<Text>` është teksti që shfaqet. Teksti brenda `<Button>` ose `<Link>` shërben si titull, ndërsa elementet e tjera të ndërthurura përcaktojnë pamjen.
- Teksti në një grup bëhet nyjë teksti. Vlerat `null`, `false` dhe `undefined` shpërfillen, ndaj `{done && <Text>Done</Text>}` funksionon. Listat e krijuara me `map` sheshohen.
- Komponentët e tu janë funksione që kthejnë një nyjë, si `function Drop() { return <Symbol name="drop.fill" />; }`.
- Mund të ndërthurësh JSX dhe objekte. Një element fëmijë mund të jetë `{ type: 'divider' }`. Në një skedar `.mjs` pa JSX, thirri komponentët drejtpërdrejt, si `Text({ children: 'Hi' })`.
- Nyja `date` quhet `DateText`, që të mund të përdorësh ende `Date` të JavaScript. Në atë skedar, `Symbol` fsheh `Symbol` të JavaScript. Nëse të duhen të dyja, importo komponentin me një emër tjetër, si `import { Symbol as Icon } from 'cove'`.

## Vendose në ekranin kryesor

1. Ekzekuto një herë `water/show.py` (ose `water/show.mjs`, `water/show.ts`) në Cove. Prek Run ose shkruaj `python3 water/show.py` në terminal nga dosja e Cove.
2. Mbaje gishtin mbi ekranin kryesor, prek Edit, pastaj Add Widget. Gjej Cove dhe zgjidh **Cove Script**. Zgjidh madhësinë e vogël dhe shtoje.
3. Mbaje gishtin mbi widget-in e ri dhe prek Edit Widget. Zgjidh **water**.
4. Prek «+1 glass». Pas pak, numri rritet.

Shtigjet e skripteve në strukturën e pamjes (`script` i një butoni, `refresh`) mund të jenë relative ndaj dosjes së Cove ose absolute.

## Bazat e strukturës së pamjes

Një nyjë ka formën `{"type": ..., ...}`. Grupet përdorin edhe `children`. Llojet janë `vstack`, `hstack`, `zstack`, `text`, `symbol` (emri i një simboli SF), `image` (shteg skedari që Cove e kopjon dhe e zvogëlon), `spacer`, `divider`, `date` (numërim mbrapsht në kohë reale ose kohë relative), `gauge`, `progress`, `button` dhe `link`. Çdo nyjë pranon `padding`, `frame`, `background`, `cornerRadius`, `opacity` dhe `foreground`. Ngjyrat shkruhen si `#RRGGBB` ose me emra si `blue`, `secondary` ose `accent`. Një listë ngjyrash krijon një gradient.

Në JSX, llojet janë komponentë me të njëjtat veti: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (për `date`), `Gauge`, `Progress`, `Button` dhe `Link`.

Për madhësi të ndryshme, jep `families` me vlera si `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Një madhësi pa nyjë të vetën përdor `content`. Lista e plotë gjendet te [extension.widget.set](../reference/extension.md#extension.widget.set).

## Kufijtë

- Çdo widget mund të ketë deri në 500 nyja, 24 nivele thellësi, 256 KB për strukturën e pamjes dhe 10 imazhe. Tejkalimi i këtyre kufijve jep `invalid-input`.
- Skripti i rifreskimit ekzekutohet afërsisht çdo `minutes` minuta (të paktën 15). iOS vendos kohën e saktë, shpesh më vonë.
- Widget-i ndryshon vetëm kur një skript thërret `set`. Për orë dhe numërime mbrapsht, përdor një nyjë `date`, e cila përditësohet vetë.
- Skriptet e butonave dhe të rifreskimit punojnë pa dritare. Njoftimet, skedarët, kalendari dhe funksionet e tjera pa ndërfaqe janë të disponueshme. Thirrjet `ui.*`, përzgjedhësit dhe reagimet haptike nuk funksionojnë.

## Kur diçka nuk shkon

- Widget-i thotë se nuk ka çfarë të shfaqë. Ekzekuto një herë `show.py`, pastaj modifiko widget-in dhe zgjidh sërish `water`.
- Nuk ndodh asgjë kur prek butonin. Shtegu `script` i butonit duhet të çojë te një skedar ekzistues, duke u nisur nga dosja e Cove. Provo `python3 water/add.py` në terminal për të parë gabimet.
- `invalid-input` shfaqet kur identifikuesi përmban shenja të tjera përveç shkronjave, shifrave, `.`, `_` dhe `-`, ose kur struktura tejkalon një kufi të mësipërm. Mesazhi ta tregon arsyen.

## Hapat e mëtejshëm

- Versioni me një skedar. Në dosjen `cove-sdk` te shembujt e Cove, `widget_counter.py` është një numërues, butoni +1 i të cilit nis të njëjtin skript. Në të njëjtën dosje, `water_widget.tsx` është ky widget në një skedar TSX. `countdown.mjs` shfaq një Live Activity.
- Rendit dhe hiq widget-et me [extension.widget.list](../reference/extension.md#extension.widget.list) dhe [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Kujtoji vetes të pish ujë me një njoftim ditor. Shih [Dita jote në një njoftim mëngjesi](morning-agenda.md).
- Për më shumë mbi ekzekutimin pa dritare, lexo [Konceptet](../concepts.md).

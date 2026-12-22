# Iwijethi yamanzi enenkinobho

Iskripthi sichaza isakhiwo sewijethi nge-`extension.widget.set`; iwijethi iyayibonisa esikrinini sasekhaya, futhi inkinobho yayo igijima esinye iskripthi esibala ingilazi futhi sidwebe iwijethi futhi, ngaphandle kokuvula i-Cove.

## Ozokwakha

Iwijethi encane: iconsi, "5 of 8 glasses", ibha yenqubekela phambili nenkinobho ethi "+1 glass". Ukuthepha ngakunye kwengeza ingilazi. Ukubala kuqala phansi nsuku zonke.

## Okudingayo

- I-Cove ku-iPhone noma ku-iPad. Azikho izimvume: amawijethi awadingi lutho.
- Amafayela amathathu amafushane kufolda ethi `water` kufolda ye-Cove (Ku-iPhone Yami › Cove › water).

## Indlela amawijethi eskripthi asebenza ngayo

- Iskripthi sakho sithumela isakhiwo: izitaki, umbhalo, izimpawu, ibha yenqubekela phambili, izinkinobho. I-Cove iyayigcina futhi iwijethi ye-"Cove Script" iyayidweba.
- Iwijethi ayigijimi iskripthi sakho ukuze izidwebe. Ibonisa isakhiwo sokugcina kuze kube yilapho iskripthi sibiza `set` futhi.
- Inkinobho iqamba iskripthi. Ukuyithepha kugijima leso sikripthi ngemuva, bese iwijethi idwetshwa futhi.
- Izikripthi ezigijima zisuka enkinobheni azikwazi ukubonisa lutho esikrinini: amabhokisi engxoxo, izikhethi nezinye izindlela ze-Cove-kuphela ziyahluleka nge-`needs-foreground`.

<a id="in-python"></a>

## Izikripthi nge-Python

I-`water/water.py` igcina ukubala futhi idweba iwijethi:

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

I-`water/add.py` yilokho inkinobho ekugijimayo:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

I-`water/show.py` idweba iwijethi ngaphandle kokubala. Uyigijima kanye ukuze wakhe iwijethi; i-`refresh` engenhla nayo iyayigijima cishe njalo ngehora, ukuze usuku olusha luqale ku-zero.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Izikripthi nge-Node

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

## Izikripthi nge-TypeScript, nge-JSX

Kufayela le-`.tsx` ungabhala isakhiwo njenge-JSX. I-`VStack`, `Symbol`, `Text`, `Progress`, `Button` nezinye zivela ku-`cove`, futhi ngayinye yenza i-node efanayo nengenhla: `<Text size={18}>Hi</Text>` ngu-`{ type: 'text', text: 'Hi', size: 18 }`. Umhleli uqedela ama-props azo futhi umaka amaphutha.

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

Indlela i-JSX esebenza ngayo lapha:

- Umugqa wokuqala, `/** @jsxImportSource cove */`, utshela i-TypeScript nomhleli ukuthi i-JSX ekuleli fayela yenza izakhiwo zewijethi. Ngaphandle kwayo, i-Cove isagijima ifayela le-`.tsx` elingenisa i-`cove` futhi elingakhulumi nge-React, kodwa umhleli ubonisa amaphutha. Kufolda yonke, faka `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` ku-`tsconfig.json` yayo.
- Umbhalo ongaphakathi kwe-`<Text>` ungumbhalo wayo. Umbhalo ongaphakathi kwe-`<Button>` noma i-`<Link>` uyisihloko sayo; ezinye izingane ziyilokho ekubukeka ngakho.
- Umbhalo osesitakini uba yi-text node. I-`null`, `false` ne-`undefined` ziyashiywa, ngakho i-`{done && <Text>Done</Text>}` iyasebenza. Uhlu oluvela ku-`map` luyahlanganiswa.
- Izingxenye zakho siqu ziyimisebenzi ebuyisela i-node: `function Drop() { return <Symbol name="drop.fill" />; }`.
- I-JSX nezinto kuyaxubana: ingane ingaba ngu-`{ type: 'divider' }`. Kufayela le-`.mjs` ngaphandle kwe-JSX, biza izingxenye: `Text({ children: 'Hi' })`.
- I-node ye-`date` iyi-`DateText`, ukuze i-`Date` ye-JavaScript isasebenze. I-`Symbol` ifihla i-`Symbol` ye-JavaScript kulelo fayela; yingenise ngaphansi kwelinye igama uma uzidinga zombili: `import { Symbol as Icon } from 'cove'`.

## Yibeke esikrinini sasekhaya

1. Gijima i-`water/show.py` (noma i-`water/show.mjs`, `water/show.ts`) kanye ku-Cove: thepha u-Run, noma thayipha u-`python3 water/show.py` ku-terminal usuka kufolda ye-Cove.
2. Thinta futhi ubambe isikrini sasekhaya, thepha u-Edit, bese u-Add Widget. Thola i-Cove bese ukhetha i-**Cove Script**. Khetha usayizi omncane bese uyengeza.
3. Thinta futhi ubambe iwijethi entsha bese uthepha u-Edit Widget. Khetha u-**water**.
4. Thepha u-"+1 glass". Inombolo iyakhuphuka ngemva kwesikhashana.

Izindlela zeskripthi esakhiweni (`script` yenkinobho, `refresh`) zihlobene nefolda ye-Cove, noma ziphelele.

## Izisekelo zesakhiwo

I-node ngu-`{"type": ..., ...}` ene-`children` yezitaki. Izinhlobo: `vstack`, `hstack`, `zstack`, `text`, `symbol` (igama le-SF Symbol), `image` (indlela yefayela; i-Cove iyakopisha futhi iyayinciphisa), `spacer`, `divider`, `date` (ukubala okubukhoma noma isikhathi esihlobene), `gauge`, `progress`, `button` ne-`link`. Yonke i-node ithatha i-`padding`, `frame`, `background`, `cornerRadius`, `opacity` ne-`foreground`. Imibala ingu-`#RRGGBB` noma amagama afana no-`blue`, `secondary` noma `accent`; uhlu lwemibala luyi-gradient.

Ku-JSX izinhlobo ziyizingxenye ezinama-props afanayo: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (ye-`date`), `Gauge`, `Progress`, `Button` ne-`Link`.

Kumasayizi ahlukene, nikeza i-`families`: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Usayizi ongenayo i-node yawo usebenzisa i-`content`. Uhlu oluphelele luku-[extension.widget.set](../reference/extension.md#extension.widget.set).

## Imikhawulo

- Okungenani ama-node angu-500, amazinga angu-24 ukujula, ama-KB angu-256 esakhiwo nezithombe eziyi-10 ngewijethi ngayinye. Izakhiwo ezinkulu ziyahluleka nge-`invalid-input`.
- Iskripthi sokuvuselela sigijima cishe njalo nge-`minutes` (okungenani i-15). I-iOS inquma isikhathi sangempela, ngokuvamile kamuva.
- Iwijethi ishintsha kuphela lapho iskripthi sibiza i-`set`. Sebenzisa i-node ye-`date` yamawashi nokubala phansi: izivuselela yona.
- Izikripthi zenkinobho nezokuvuselela azinalo iwindi. Izaziso, amafayela, ikhalenda nezinye izindlela ezithulile ziyasebenza; i-`ui.*`, izikhethi nama-haptics akusebenzi.

## Okungahamba kabi

- Iwijethi ithi ayinalutho olubonakalayo: gijima i-`show.py` kanye, bese uhlela iwijethi futhi ukhethe i-`water` futhi.
- Akukho okwenzekayo lapho uthepha: indlela ye-`script` yenkinobho kufanele ikhombe efayeleni elikhona, ehlobene nefolda ye-Cove. Zama i-`python3 water/add.py` ku-terminal ukuze ubone amaphutha.
- `invalid-input`: i-id inezinhlamvu ezingezona izinhlamvu, amadijithi, `.`, `_` ne-`-`, noma isakhiwo siphula umkhawulo ongenhla. Umlayezo usho ukuthi yikuphi.

## Izinyathelo ezilandelayo

- Inguqulo yefayela elilodwa: `widget_counter.py` kufolda ye-`cove-sdk` yama-Examples e-Cove, isibali esinobhatani +1 esigijima iskripthi esifanayo; i-`water_widget.tsx` lapho iyile wijiethi kufayela elilodwa le-TSX. I-`countdown.mjs` ibonisa i-Live Activity.
- Faka ohlwini futhi ususe amawijethi: [extension.widget.list](../reference/extension.md#extension.widget.list) kanye ne-[extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Zikhumbuze ukuphuza ngesaziso sansuku zonke: bheka [Usuku lwakho esazisweni esisodwa sasekuseni](morning-agenda.md).
- Okwengeziwe ngokugijima ngaphandle kwewindi: [Imiqondo](../concepts.md).

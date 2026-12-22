# బటన్ ఉన్న నీటి లెక్క విడ్జెట్

స్క్రిప్ట్ `extension.widget.set` ద్వారా విడ్జెట్ లేఅవుట్‌ను నిర్దేశిస్తుంది. విడ్జెట్ దాన్ని హోమ్ స్క్రీన్‌పై చూపిస్తుంది. దాని బటన్ Cove తెరవకుండానే మరో స్క్రిప్ట్‌ను నడిపి, లెక్కకు ఒక గ్లాసును జోడించి, విడ్జెట్‌ను మళ్లీ చూపిస్తుంది.

## మీరు తయారు చేసేది

నీటి చుక్క, “8 గ్లాసుల్లో 5”, ప్రోగ్రెస్ బార్, “+1 గ్లాసు” బటన్ ఉన్న చిన్న విడ్జెట్. బటన్‌ను నొక్కిన ప్రతిసారీ లెక్కకు ఒక గ్లాసు చేరుతుంది. ప్రతి రోజు లెక్క మళ్లీ మొదలవుతుంది.

## మీకు కావాల్సినవి

- iPhone లేదా iPadలో Cove. విడ్జెట్‌లకు అనుమతులు అవసరం లేదు.
- Cove ఫోల్డర్‌లోని `water` ఫోల్డర్‌లో మూడు చిన్న ఫైళ్లు (నా iPhoneలో › Cove › water).

## స్క్రిప్ట్ విడ్జెట్‌లు ఎలా పని చేస్తాయి

- మీ స్క్రిప్ట్ స్టాక్‌లు, టెక్స్ట్, చిహ్నాలు, ప్రోగ్రెస్ బార్, బటన్‌లతో కూడిన లేఅవుట్‌ను పంపుతుంది. Cove దాన్ని భద్రపరుస్తుంది, “Cove Script” విడ్జెట్ దాన్ని చూపిస్తుంది.
- విడ్జెట్ తనను తాను చూపించుకోవడానికి మీ స్క్రిప్ట్‌ను నడపదు. మరో స్క్రిప్ట్ `set`ను పిలిచే వరకు చివరి లేఅవుట్‌నే చూపిస్తుంది.
- బటన్‌లో స్క్రిప్ట్ పేరు ఉంటుంది. దాన్ని నొక్కితే ఆ స్క్రిప్ట్ నేపథ్యంలో నడుస్తుంది. ఆ తర్వాత విడ్జెట్ మళ్లీ కనిపిస్తుంది.
- బటన్ నుంచి నడిచే స్క్రిప్ట్‌లు స్క్రీన్‌పై ఏదీ చూపించలేవు. డైలాగ్‌లు, ఎంపిక సాధనాలు, Cove తెరిచి ఉన్నప్పుడే పనిచేసే ఇతర మెథడ్‌లు `needs-foreground` లోపాన్ని ఇస్తాయి.

<a id="in-python"></a>

## Python స్క్రిప్ట్‌లు

`water/water.py` లెక్కను ఉంచి విడ్జెట్‌ను చూపిస్తుంది.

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

బటన్ నడిపే స్క్రిప్ట్ `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` లెక్క పెంచకుండా విడ్జెట్‌ను చూపిస్తుంది. విడ్జెట్‌ను సృష్టించడానికి దీన్ని ఒకసారి నడపండి. పైన ఉన్న `refresh` దీన్ని దాదాపు గంటకోసారి నడుపుతుంది. అందువల్ల కొత్త రోజు సున్నాతో మొదలవుతుంది.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node స్క్రిప్ట్‌లు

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

## JSXతో TypeScript స్క్రిప్ట్‌లు

`.tsx` ఫైల్‌లో లేఅవుట్‌ను JSXగా రాయవచ్చు. `VStack`, `Symbol`, `Text`, `Progress`, `Button` మొదలైనవి `cove` నుంచి వస్తాయి. ఒక్కొక్కటి పైన చూసిన రకమైన నోడ్‌నే సృష్టిస్తుంది. ఉదాహరణకు `<Text size={18}>Hi</Text>` అంటే `{ type: 'text', text: 'Hi', size: 18 }`. ఎడిటర్ వాటి ప్రాప్‌లను పూర్తి చేయడంలో సాయపడుతుంది, తప్పులను గుర్తు పెడుతుంది.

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

ఇక్కడ JSX పనిచేసే తీరు:

- మొదటి లైన్ `/** @jsxImportSource cove */` ఈ ఫైల్‌లోని JSX విడ్జెట్ లేఅవుట్‌లను సృష్టిస్తుందని TypeScriptకు, ఎడిటర్‌కు చెబుతుంది. ఆ లైన్ లేకపోయినా, `cove`ను దిగుమతి చేసుకుని Reactను పేర్కొనని `.tsx` ఫైల్‌ను Cove నడుపుతుంది. అయితే ఎడిటర్ లోపాలను చూపిస్తుంది. ఫోల్డర్ మొత్తానికి వర్తింపజేయాలంటే దాని `tsconfig.json`లో `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` పెట్టండి.
- `<Text>` లోపల రాసిందే దాని టెక్స్ట్. `<Button>` లేదా `<Link>` లోని టెక్స్ట్ దాని శీర్షిక అవుతుంది. మిగతా చైల్డ్ అంశాలు అది ఎలా కనిపిస్తుందో నిర్ణయిస్తాయి.
- స్టాక్‌లోని టెక్స్ట్ టెక్స్ట్ నోడ్‌గా మారుతుంది. `null`, `false`, `undefined` వదిలేస్తారు. కాబట్టి `{done && <Text>Done</Text>}` పనిచేస్తుంది. `map` ఇచ్చే జాబితాల్లోని అంశాలు ఒకే స్థాయికి వస్తాయి.
- మీ సొంత కాంపోనెంట్‌లు నోడ్‌ను ఇచ్చే ఫంక్షన్‌లు. ఉదాహరణకు `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSXతో ఆబ్జెక్టులను కలిపి వాడవచ్చు. ఉదాహరణకు చైల్డ్ అంశంగా `{ type: 'divider' }` ఇవ్వవచ్చు. JSX లేని `.mjs` ఫైల్‌లో కాంపోనెంట్‌లను నేరుగా పిలవండి. ఉదాహరణకు `Text({ children: 'Hi' })`.
- `date` నోడ్‌కు `DateText` పేరు ఉంది కాబట్టి JavaScriptలోని `Date` యథావిధిగా పనిచేస్తుంది. ఆ ఫైల్‌లో `Symbol` అనేది JavaScript సొంత `Symbol`ను కప్పివేస్తుంది. రెండూ కావాలంటే వేరే పేరుతో దిగుమతి చేసుకోండి. ఉదాహరణకు `import { Symbol as Icon } from 'cove'`.

## హోమ్ స్క్రీన్‌కు జోడించండి

1. Coveలో `water/show.py` (లేదా `water/show.mjs`, `water/show.ts`) ఒకసారి నడపండి. Run నొక్కండి లేదా Cove ఫోల్డర్ నుంచి టెర్మినల్‌లో `python3 water/show.py` టైప్ చేయండి.
2. హోమ్ స్క్రీన్‌ను నొక్కి పట్టుకుని ఎడిట్ నొక్కండి, ఆపై విడ్జెట్‌ను జోడించండి. Coveను వెతికి **Cove Script** ఎంచుకోండి. చిన్న పరిమాణాన్ని ఎంచుకుని జోడించండి.
3. కొత్త విడ్జెట్‌ను నొక్కి పట్టుకుని విడ్జెట్‌ను ఎడిట్ చేసే ఎంపికను నొక్కండి. **water** ఎంచుకోండి.
4. “+1 గ్లాసు” నొక్కండి. కాసేపట్లో సంఖ్య పెరుగుతుంది.

లేఅవుట్‌లోని స్క్రిప్ట్ పాత్‌లను (బటన్‌లోని `script`, `refresh`) Cove ఫోల్డర్‌కు సాపేక్షంగా లేదా పూర్తి పాత్‌గా ఇవ్వవచ్చు.

## లేఅవుట్ ప్రాథమిక అంశాలు

నోడ్ అంటే `{"type": ..., ...}`. స్టాక్‌లకు `children` ఉంటుంది. రకాలు `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbol పేరు), `image` (ఫైల్ పాత్. Cove దాన్ని కాపీ చేసి చిన్నదిగా చేస్తుంది), `spacer`, `divider`, `date` (మారుతూ ఉండే కౌంట్‌డౌన్ లేదా సాపేక్ష సమయం), `gauge`, `progress`, `button`, `link`. ప్రతి నోడ్‌కు `padding`, `frame`, `background`, `cornerRadius`, `opacity`, `foreground` ఇవ్వవచ్చు. రంగులను `#RRGGBB` రూపంలో లేదా `blue`, `secondary`, `accent` వంటి పేర్లతో ఇవ్వండి. రంగుల జాబితా గ్రేడియంట్ అవుతుంది.

JSXలో ఈ రకాలు అవే ప్రాప్‌లు తీసుకునే కాంపోనెంట్‌లు. అవి `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date` కోసం), `Gauge`, `Progress`, `Button`, `Link`.

వేర్వేరు పరిమాణాలకు `families` ఇవ్వండి. ఉదాహరణకు `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. సొంత నోడ్ లేని పరిమాణం `content`ను వాడుతుంది. పూర్తి జాబితా [extension.widget.set](../reference/extension.md#extension.widget.set)లో ఉంది.

## పరిమితులు

- ఒక్కో విడ్జెట్‌కు గరిష్ఠంగా 500 నోడ్‌లు, 24 స్థాయిల లోతు, 256 KB లేఅవుట్, 10 చిత్రాలు. ఇవి మించితే `invalid-input` లోపం వస్తుంది.
- రిఫ్రెష్ స్క్రిప్ట్ దాదాపు ప్రతి `minutes` నిమిషాలకు నడుస్తుంది (కనీసం 15). వాస్తవ సమయాన్ని iOS నిర్ణయిస్తుంది. తరచుగా ఆలస్యంగా నడుస్తుంది.
- స్క్రిప్ట్ `set`ను పిలిచినప్పుడే విడ్జెట్ మారుతుంది. గడియారాలు, కౌంట్‌డౌన్‌లకు `date` నోడ్ వాడండి. అది దానంతట అదే అప్‌డేట్ అవుతుంది.
- బటన్, రిఫ్రెష్ స్క్రిప్ట్‌లకు విండో ఉండదు. నోటిఫికేషన్‌లు, ఫైళ్లు, క్యాలెండర్ వంటి తెర అవసరం లేని మెథడ్‌లు పనిచేస్తాయి. `ui.*`, ఎంపిక సాధనాలు, హ్యాప్టిక్స్ పనిచేయవు.

## ఎదురయ్యే సమస్యలు

- చూపించడానికి ఏమీ లేదని విడ్జెట్ చెబితే `show.py`ను ఒకసారి నడపండి. ఆపై విడ్జెట్‌ను ఎడిట్ చేసి మళ్లీ `water` ఎంచుకోండి.
- నొక్కినప్పుడు ఏమీ జరగకపోతే బటన్‌లోని `script` పాత్ Cove ఫోల్డర్‌కు సాపేక్షంగా ఉన్న ఫైల్‌ను సూచిస్తుందో చూడండి. లోపాలు చూడటానికి టెర్మినల్‌లో `python3 water/add.py` నడపండి.
- `invalid-input` వస్తే idలో అక్షరాలు, అంకెలు, `.`, `_`, `-` కాకుండా ఇతర గుర్తులు ఉండవచ్చు లేదా లేఅవుట్ పై పరిమితుల్లో ఒకదాన్ని మించి ఉండవచ్చు. ఏది సమస్యో సందేశంలో తెలుస్తుంది.

## తర్వాత ఏమి చేయవచ్చు

- ఒకే ఫైల్ వెర్షన్ కోసం Cove ఉదాహరణల్లోని `cove-sdk` ఫోల్డర్‌లో `widget_counter.py` చూడండి. దాని +1 బటన్ అదే స్క్రిప్ట్‌ను నడుపుతుంది. అక్కడే ఉన్న `water_widget.tsx` ఈ విడ్జెట్‌ను ఒకే TSX ఫైల్‌లో చూపిస్తుంది. `countdown.mjs` లైవ్ యాక్టివిటీని చూపిస్తుంది.
- విడ్జెట్‌ల జాబితా కోసం, వాటిని తొలగించడానికి [extension.widget.list](../reference/extension.md#extension.widget.list), [extension.widget.remove](../reference/extension.md#extension.widget.remove) చూడండి.
- నీళ్లు తాగడం గుర్తుండేలా రోజువారీ నోటిఫికేషన్ కోసం [ఒక ఉదయపు నోటిఫికేషన్‌లో మీ రోజంతా](morning-agenda.md) చూడండి.
- విండో లేకుండా స్క్రిప్ట్‌లను నడపడం గురించి [ప్రాథమిక భావనలు](../concepts.md) చూడండి.

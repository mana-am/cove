# ବଟନ୍ ଥିବା ଏକ ୱାଟର୍ ୱିଜେଟ୍

ଏକ ସ୍କ୍ରିପ୍ଟ `extension.widget.set` ସହିତ ୱିଜେଟ୍‌ର ଲେଆଉଟ୍ ବର୍ଣ୍ଣନା କରେ; ୱିଜେଟ୍ ଏହାକୁ ହୋମ୍ ସ୍କ୍ରିନ୍‌ରେ ଦେଖାଏ, ଏବଂ ଏହାର ବଟନ୍ ଅନ୍ୟ ଏକ ସ୍କ୍ରିପ୍ଟ ଚଳାଏ ଯାହା Cove ନ ଖୋଲି ଏକ ଗ୍ଲାସ୍ ଗଣନା କରେ ଏବଂ ୱିଜେଟ୍‌କୁ ପୁଣିଥରେ ଆଙ୍କେ।

## ଆପଣ କ’ଣ ତିଆରି କରିବେ

ଏକ ଛୋଟ ୱିଜେଟ୍: ଏକ ବୁନ୍ଦା, "5 of 8 glasses", ଏକ ପ୍ରୋଗ୍ରେସ୍ ବାର୍ ଏବଂ ଏକ "+1 glass" ବଟନ୍। ପ୍ରତିଥର ଟ୍ୟାପ୍ କଲେ ଗୋଟିଏ ଗ୍ଲାସ୍ ଯୋଡ଼ି ହୁଏ। ପ୍ରତିଦିନ ଗଣନା ପୁଣିଥରେ ଆରମ୍ଭ ହୁଏ।

## ଆପଣଙ୍କୁ କ’ଣ ଦରକାର

- iPhone କିମ୍ବା iPad ରେ Cove। କୌଣସି ଅନୁମତି ଦରକାର ନାହିଁ: ୱିଜେଟ୍‌ଗୁଡ଼ିକୁ କୌଣସି ଅନୁମତିର ଆବଶ୍ୟକତା ନାହିଁ।
- Cove ର ଫୋଲ୍ଡର୍‌ରେ (On My iPhone › Cove › water) `water` ଫୋଲ୍ଡର୍ ଭିତରେ ତିନୋଟି ଛୋଟ ଫାଇଲ୍।

## ସ୍କ୍ରିପ୍ଟ ୱିଜେଟ୍ କିପରି କାମ କରେ

- ଆପଣଙ୍କ ସ୍କ୍ରିପ୍ଟ ଏକ ଲେଆଉଟ୍ ପଠାଏ: ଷ୍ଟାକ୍, ଟେକ୍ସଟ୍, ସିମ୍ବଲ୍, ଏକ ପ୍ରୋଗ୍ରେସ୍ ବାର୍, ବଟନ୍। Cove ଏହାକୁ ଷ୍ଟୋର୍ କରେ ଏବଂ "Cove Script" ୱିଜେଟ୍ ଏହାକୁ ଆଙ୍କେ।
- ୱିଜେଟ୍ ନିଜକୁ ଆଙ୍କିବା ପାଇଁ ଆପଣଙ୍କ ସ୍କ୍ରିପ୍ଟ ଚଳାଏ ନାହିଁ। ଏକ ସ୍କ୍ରିପ୍ଟ ପୁଣିଥରେ `set` କଲ୍ ନ କରିବା ପର୍ଯ୍ୟନ୍ତ ଏହା ଶେଷ ଲେଆଉଟ୍ ଦେଖାଏ।
- ଏକ ବଟନ୍ ଏକ ସ୍କ୍ରିପ୍ଟକୁ ନାମିତ କରେ। ଏହାକୁ ଟ୍ୟାପ୍ କଲେ ସେହି ସ୍କ୍ରିପ୍ଟ ବ୍ୟାକ୍‌ଗ୍ରାଉଣ୍ଡରେ ଚାଲେ, ତା’ପରେ ୱିଜେଟ୍ ପୁଣିଥରେ ଆଙ୍କାଯାଏ।
- ବଟନ୍‌ରୁ ଚାଲୁଥିବା ସ୍କ୍ରିପ୍ଟଗୁଡ଼ିକ ସ୍କ୍ରିନ୍‌ରେ କିଛି ଦେଖାଇ ପାରିବ ନାହିଁ: ଡାଏଲଗ୍, ପିକର୍ ଏବଂ କେବଳ Cove ଖୋଲାଥିବା ସମୟରେ କାମ କରୁଥିବା ଅନ୍ୟାନ୍ୟ ମେଥଡ୍‌ଗୁଡ଼ିକ `needs-foreground` ସହିତ ବିଫଳ ହୁଏ।

<a id="in-python"></a>

## Python ରେ ସ୍କ୍ରିପ୍ଟଗୁଡ଼ିକ

`water/water.py` ଗଣନା ରଖେ ଏବଂ ୱିଜେଟ୍ ଆଙ୍କେ:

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

ବଟନ୍ `water/add.py` କୁ ଚଳାଏ:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` ଗଣନା ନ କରି ୱିଜେଟ୍ ଆଙ୍କେ। ୱିଜେଟ୍ ତିଆରି କରିବା ପାଇଁ ଆପଣ ଏହାକୁ ଥରେ ଚଳାନ୍ତି; ଉପରୋକ୍ତ `refresh` ମଧ୍ୟ ଏହାକୁ ପ୍ରାୟ ପ୍ରତି ଘଣ୍ଟାରେ ଚଳାଏ, ତେଣୁ ଏକ ନୂଆ ଦିନ ଶୂନ୍ୟରୁ ଆରମ୍ଭ ହୁଏ।

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node ରେ ସ୍କ୍ରିପ୍ଟଗୁଡ଼ିକ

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

## TypeScript ରେ ସ୍କ୍ରିପ୍ଟଗୁଡ଼ିକ, JSX ସହିତ

ଏକ `.tsx` ଫାଇଲ୍‌ରେ ଆପଣ ଲେଆଉଟ୍‌କୁ JSX ଭାବରେ ଲେଖିପାରିବେ। `VStack`, `Symbol`, `Text`, `Progress`, `Button` ଏବଂ ଅନ୍ୟାନ୍ୟଗୁଡ଼ିକ `cove` ରୁ ଆସେ, ଏବଂ ପ୍ରତ୍ୟେକଟି ଉପରୋକ୍ତ ପରି ସମାନ ନୋଡ୍ ତିଆରି କରେ: `<Text size={18}>Hi</Text>` ହେଉଛି `{ type: 'text', text: 'Hi', size: 18 }`। ଏଡିଟର୍ ସେଗୁଡ଼ିକର ପ୍ରପ୍ସ ସମ୍ପୂର୍ଣ୍ଣ କରେ ଏବଂ ତ୍ରୁଟିଗୁଡ଼ିକୁ ଚିହ୍ନିତ କରେ।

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

ଏଠାରେ JSX କିପରି କାମ କରେ:

- ପ୍ରଥମ ଧାଡ଼ି, `/** @jsxImportSource cove */`, TypeScript ଏବଂ ଏଡିଟର୍‌କୁ କହେ ଯେ ଏହି ଫାଇଲ୍‌ରେ ଥିବା JSX ୱିଜେଟ୍ ଲେଆଉଟ୍ ତିଆରି କରେ। ଏହା ବିନା, Cove ତଥାପି ଏକ `.tsx` ଫାଇଲ୍ ଚଳାଏ ଯାହା `cove` ଇମ୍ପୋର୍ଟ କରେ ଏବଂ React କୁ ଉଲ୍ଲେଖ କରେ ନାହିଁ, କିନ୍ତୁ ଏଡିଟର୍ ତ୍ରୁଟି ଦେଖାଏ। ଏକ ସମ୍ପୂର୍ଣ୍ଣ ଫୋଲ୍ଡର୍ ପାଇଁ, ଏହାର `tsconfig.json` ରେ `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` ରଖନ୍ତୁ।
- `<Text>` ଭିତରେ ଥିବା ଟେକ୍ସଟ୍ ହେଉଛି ଏହାର ଟେକ୍ସଟ୍। `<Button>` କିମ୍ବା `<Link>` ଭିତରେ ଥିବା ଟେକ୍ସଟ୍ ହେଉଛି ଏହାର ଶୀର୍ଷକ; ଅନ୍ୟ ଚିଲ୍ଡ୍ରେନ୍‌ଗୁଡ଼ିକ ଏହା କିପରି ଦେଖାଯାଏ ତାହା ନିର୍ଦ୍ଧାରଣ କରେ।
- ଏକ ଷ୍ଟାକ୍‌ରେ ଥିବା ଟେକ୍ସଟ୍ ଏକ ଟେକ୍ସଟ୍ ନୋଡ୍ ହୋଇଯାଏ। `null`, `false` ଏବଂ `undefined` କୁ ଛାଡ଼ି ଦିଆଯାଏ, ତେଣୁ `{done && <Text>Done</Text>}` କାମ କରେ। `map` ରୁ ଆସୁଥିବା ତାଲିକାଗୁଡ଼ିକୁ ଫ୍ଲାଟେନ୍ କରାଯାଏ।
- ଆପଣଙ୍କ ନିଜସ୍ୱ କମ୍ପୋନେଣ୍ଟଗୁଡ଼ିକ ହେଉଛି ଫଙ୍କସନ୍ ଯାହା ଏକ ନୋଡ୍ ରିଟର୍ଣ୍ଣ କରେ: `function Drop() { return <Symbol name="drop.fill" />; }`।
- JSX ଏବଂ ଅବଜେକ୍ଟଗୁଡ଼ିକ ମିଶିଯାଏ: ଏକ ଚାଇଲ୍ଡ `{ type: 'divider' }` ହୋଇପାରେ। JSX ବିନା ଏକ `.mjs` ଫାଇଲ୍‌ରେ, କମ୍ପୋନେଣ୍ଟଗୁଡ଼ିକୁ କଲ୍ କରନ୍ତୁ: `Text({ children: 'Hi' })`।
- `date` ନୋଡ୍ ହେଉଛି `DateText`, ଯାହାଫଳରେ JavaScript ର ନିଜସ୍ୱ `Date` ତଥାପି କାମ କରେ। `Symbol` ସେହି ଫାଇଲ୍‌ରେ JavaScript ର ନିଜସ୍ୱ `Symbol` କୁ ଲୁଚାଇ ଦିଏ; ଯଦି ଆପଣଙ୍କୁ ଉଭୟ ଦରକାର ତେବେ ଏହାକୁ ଅନ୍ୟ ନାମରେ ଇମ୍ପୋର୍ଟ କରନ୍ତୁ: `import { Symbol as Icon } from 'cove'`।

## ଏହାକୁ ହୋମ୍ ସ୍କ୍ରିନ୍‌ରେ ରଖନ୍ତୁ

1. Cove ରେ ଥରେ `water/show.py` (କିମ୍ବା `water/show.mjs`, `water/show.ts`) ଚଳାନ୍ତୁ: Run ଟ୍ୟାପ୍ କରନ୍ତୁ, କିମ୍ବା Cove ର ଫୋଲ୍ଡର୍‌ରୁ ଟର୍ମିନାଲ୍‌ରେ `python3 water/show.py` ଟାଇପ୍ କରନ୍ତୁ।
2. ହୋମ୍ ସ୍କ୍ରିନ୍‌କୁ ସ୍ପର୍ଶ କରି ଧରି ରଖନ୍ତୁ, Edit ଟ୍ୟାପ୍ କରନ୍ତୁ, ତା’ପରେ Add Widget ଟ୍ୟାପ୍ କରନ୍ତୁ। Cove ଖୋଜନ୍ତୁ ଏବଂ **Cove Script** ବାଛନ୍ତୁ। ଛୋଟ ଆକାର ବାଛନ୍ତୁ ଏବଂ ଏହାକୁ ଯୋଡ଼ନ୍ତୁ।
3. ନୂଆ ୱିଜେଟ୍‌କୁ ସ୍ପର୍ଶ କରି ଧରି ରଖନ୍ତୁ ଏବଂ Edit Widget ଟ୍ୟାପ୍ କରନ୍ତୁ। **water** ବାଛନ୍ତୁ।
4. "+1 glass" ଟ୍ୟାପ୍ କରନ୍ତୁ। କିଛି ସମୟ ପରେ ସଂଖ୍ୟା ବଢ଼ିଯିବ।

ଏକ ଲେଆଉଟ୍‌ରେ ଥିବା ସ୍କ୍ରିପ୍ଟ ପାଥ୍‌ଗୁଡ଼ିକ (ଏକ ବଟନ୍‌ର `script`, `refresh`) Cove ର ଫୋଲ୍ଡର୍ ସହିତ ଆପେକ୍ଷିକ, କିମ୍ବା ସମ୍ପୂର୍ଣ୍ଣ।

## ଲେଆଉଟ୍ ମୌଳିକ ତଥ୍ୟ

ଏକ ନୋଡ୍ ହେଉଛି `{"type": ..., ...}` ଯେଉଁଥିରେ ଷ୍ଟାକ୍‌ଗୁଡ଼ିକ ପାଇଁ `children` ଥାଏ। ପ୍ରକାରଗୁଡ଼ିକ: `vstack`, `hstack`, `zstack`, `text`, `symbol` (ଏକ SF Symbol ନାମ), `image` (ଏକ ଫାଇଲ୍ ପାଥ୍; Cove ଏହାକୁ କପି କରେ ଏବଂ ଛୋଟ କରେ), `spacer`, `divider`, `date` (ଏକ ଲାଇଭ୍ କାଉଣ୍ଟଡାଉନ୍ କିମ୍ବା ଆପେକ୍ଷିକ ସମୟ), `gauge`, `progress`, `button` ଏବଂ `link`। ପ୍ରତ୍ୟେକ ନୋଡ୍ `padding`, `frame`, `background`, `cornerRadius`, `opacity` ଏବଂ `foreground` ଗ୍ରହଣ କରେ। ରଙ୍ଗଗୁଡ଼ିକ `#RRGGBB` କିମ୍ବା `blue`, `secondary` କିମ୍ବା `accent` ଭଳି ନାମ ଅଟେ; ରଙ୍ଗଗୁଡ଼ିକର ଏକ ତାଲିକା ହେଉଛି ଏକ ଗ୍ରାଡିଏଣ୍ଟ।

JSX ରେ ପ୍ରକାରଗୁଡ଼ିକ ସମାନ ପ୍ରପ୍ସ ଥିବା କମ୍ପୋନେଣ୍ଟ ଅଟେ: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date` ପାଇଁ), `Gauge`, `Progress`, `Button` ଏବଂ `Link`।

ବିଭିନ୍ନ ଆକାର ପାଇଁ, `families` ଦିଅନ୍ତୁ: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`। ନିଜସ୍ୱ ନୋଡ୍ ନଥିବା ଏକ ଆକାର `content` ବ୍ୟବହାର କରେ। ସମ୍ପୂର୍ଣ୍ଣ ତାଲିକା [extension.widget.set](../reference/extension.md#extension.widget.set) ରେ ଅଛି।

## ସୀମା

- ପ୍ରତି ୱିଜେଟ୍‌ରେ ସର୍ବାଧିକ 500 ନୋଡ୍, 24 ସ୍ତର ଗଭୀର, 256 KB ଲେଆଉଟ୍ ଏବଂ 10 ଟି ଇମେଜ୍। ବଡ଼ ଲେଆଉଟ୍‌ଗୁଡ଼ିକ `invalid-input` ସହିତ ବିଫଳ ହୁଏ।
- ଏକ ରିଫ୍ରେସ୍ ସ୍କ୍ରିପ୍ଟ ପ୍ରାୟ ପ୍ରତି `minutes` (ଅତିକମ୍‌ରେ 15) ରେ ଚାଲେ। iOS ପ୍ରକୃତ ସମୟ ସ୍ଥିର କରେ, ପ୍ରାୟତଃ ପରେ।
- କେବଳ ଏକ ସ୍କ୍ରିପ୍ଟ `set` କଲ୍ କଲେ ୱିଜେଟ୍ ପରିବର୍ତ୍ତନ ହୁଏ। ଘଣ୍ଟା ଏବଂ କାଉଣ୍ଟଡାଉନ୍ ପାଇଁ ଏକ `date` ନୋଡ୍ ବ୍ୟବହାର କରନ୍ତୁ: ଏହା ନିଜେ ଅପଡେଟ୍ ହୁଏ।
- ବଟନ୍ ଏବଂ ରିଫ୍ରେସ୍ ସ୍କ୍ରିପ୍ଟଗୁଡ଼ିକର କୌଣସି ୱିଣ୍ଡୋ ନଥାଏ। ନୋଟିଫିକେସନ୍, ଫାଇଲ୍, କ୍ୟାଲେଣ୍ଡର୍ ଏବଂ ଅନ୍ୟାନ୍ୟ ଶାନ୍ତ ମେଥଡ୍‌ଗୁଡ଼ିକ କାମ କରେ; `ui.*`, ପିକର୍ ଏବଂ ହାପ୍ଟିକ୍ସ କାମ କରେ ନାହିଁ।

## କ’ଣ ଭୁଲ୍ ହୋଇପାରେ

- ୱିଜେଟ୍ କହେ ଯେ ଦେଖାଇବାକୁ କିଛି ନାହିଁ: ଥରେ `show.py` ଚଳାନ୍ତୁ, ତା’ପରେ ୱିଜେଟ୍ ଏଡିଟ୍ କରନ୍ତୁ ଏବଂ ପୁଣିଥରେ `water` ବାଛନ୍ତୁ।
- ଟ୍ୟାପ୍ କଲେ କିଛି ହୁଏ ନାହିଁ: ବଟନ୍‌ର `script` ପାଥ୍ Cove ର ଫୋଲ୍ଡର୍ ସହିତ ଆପେକ୍ଷିକ ଏକ ବିଦ୍ୟମାନ ଫାଇଲ୍‌କୁ ସୂଚାଇବା ଆବଶ୍ୟକ। ତ୍ରୁଟି ଦେଖିବା ପାଇଁ ଟର୍ମିନାଲ୍‌ରେ `python3 water/add.py` ଚେଷ୍ଟା କରନ୍ତୁ।
- `invalid-input`: id ରେ ଅକ୍ଷର, ଅଙ୍କ, `.`, `_` ଏବଂ `-` ବ୍ୟତୀତ ଅନ୍ୟ ଅକ୍ଷର ଅଛି, କିମ୍ବା ଲେଆଉଟ୍ ଉପରୋକ୍ତ କୌଣସି ସୀମା ଭଙ୍ଗ କରେ। ବାର୍ତ୍ତା କେଉଁଟି ତାହା କହେ।

## ପରବର୍ତ୍ତୀ ପଦକ୍ଷେପ

- ଏକ ଏକକ-ଫାଇଲ୍ ସଂସ୍କରଣ: Cove ର Examples ର `cove-sdk` ଫୋଲ୍ଡର୍‌ରେ `widget_counter.py`, ଏକ କାଉଣ୍ଟର୍ ଯାହାର +1 ବଟନ୍ ସମାନ ସ୍କ୍ରିପ୍ଟ ଚଳାଏ; ସେଠାରେ `water_widget.tsx` ଗୋଟିଏ TSX ଫାଇଲ୍‌ରେ ଏହି ୱିଜେଟ୍ ଅଟେ। `countdown.mjs` ଏକ Live Activity ଦେଖାଏ।
- ୱିଜେଟ୍‌ଗୁଡ଼ିକୁ ତାଲିକାଭୁକ୍ତ କରନ୍ତୁ ଏବଂ ହଟାନ୍ତୁ: [extension.widget.list](../reference/extension.md#extension.widget.list) ଏବଂ [extension.widget.remove](../reference/extension.md#extension.widget.remove)।
- ଦୈନିକ ନୋଟିଫିକେସନ୍ ସହିତ ନିଜକୁ ପିଇବାକୁ ମନେ ପକାନ୍ତୁ: [ସକାଳର ଗୋଟିଏ ନୋଟିଫିକେସନ୍‌ରେ ଆପଣଙ୍କ ଦିନ](morning-agenda.md) ଦେଖନ୍ତୁ।
- ୱିଣ୍ଡୋ ବିନା ଚଳାଇବା ବିଷୟରେ ଅଧିକ: [ଧାରଣାଗୁଡ଼ିକ](../concepts.md)।

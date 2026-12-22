# ಬಟನ್ ಇರುವ ನೀರಿನ ಲೆಕ್ಕದ ವಿಜೆಟ್

ಸ್ಕ್ರಿಪ್ಟ್ `extension.widget.set` ಮೂಲಕ ವಿಜೆಟ್‌ನ ವಿನ್ಯಾಸವನ್ನು ಕಳುಹಿಸುತ್ತದೆ. ವಿಜೆಟ್ ಅದನ್ನು ಹೋಮ್ ಸ್ಕ್ರೀನ್‌ನಲ್ಲಿ ತೋರಿಸುತ್ತದೆ. ಅದರ ಬಟನ್ Cove ತೆರೆಯದೆ ಇನ್ನೊಂದು ಸ್ಕ್ರಿಪ್ಟ್ ಚಲಾಯಿಸುತ್ತದೆ. ಆ ಸ್ಕ್ರಿಪ್ಟ್ ಒಂದು ಲೋಟವನ್ನು ಲೆಕ್ಕಕ್ಕೆ ಸೇರಿಸಿ ವಿಜೆಟ್ ಅನ್ನು ಮತ್ತೆ ಬಿಡಿಸುತ್ತದೆ.

## ನೀವು ರಚಿಸುವುದು

ಈ ಚಿಕ್ಕ ವಿಜೆಟ್‌ನಲ್ಲಿ ಒಂದು ನೀರಿನ ಹನಿ, “8ರಲ್ಲಿ 5 ಲೋಟ”, ಪ್ರಗತಿ ಪಟ್ಟಿ ಮತ್ತು “+1 glass” ಬಟನ್ ಇರುತ್ತವೆ. ಪ್ರತಿ ಬಾರಿ ತಟ್ಟಿದಾಗ ಒಂದು ಲೋಟ ಸೇರುತ್ತದೆ. ಪ್ರತಿದಿನ ಎಣಿಕೆ ಮತ್ತೆ ಶುರುವಾಗುತ್ತದೆ.

## ನಿಮಗೆ ಬೇಕಾಗಿರುವುದು

- iPhone ಅಥವಾ iPad ನಲ್ಲಿ Cove. ವಿಜೆಟ್‌ಗಳಿಗೆ ಯಾವುದೇ ಅನುಮತಿ ಬೇಕಿಲ್ಲ.
- Cove ಫೋಲ್ಡರ್‌ನಲ್ಲಿರುವ `water` ಫೋಲ್ಡರ್‌ನಲ್ಲಿ ಮೂರು ಚಿಕ್ಕ ಫೈಲ್‌ಗಳು (ನನ್ನ iPhone ನಲ್ಲಿ › Cove › water).

## ಸ್ಕ್ರಿಪ್ಟ್ ವಿಜೆಟ್‌ಗಳು ಹೇಗೆ ಕೆಲಸ ಮಾಡುತ್ತವೆ

- ನಿಮ್ಮ ಸ್ಕ್ರಿಪ್ಟ್ ಸ್ಟ್ಯಾಕ್‌ಗಳು, ಪಠ್ಯ, ಚಿಹ್ನೆಗಳು, ಪ್ರಗತಿ ಪಟ್ಟಿ ಮತ್ತು ಬಟನ್‌ಗಳಿರುವ ವಿನ್ಯಾಸವನ್ನು ಕಳಿಸುತ್ತದೆ. Cove ಅದನ್ನು ಉಳಿಸುತ್ತದೆ ಮತ್ತು “Cove Script” ವಿಜೆಟ್ ಅದನ್ನು ಬಿಡಿಸುತ್ತದೆ.
- ವಿಜೆಟ್ ಬಿಡಿಸಲು ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸುವ ಅಗತ್ಯವಿಲ್ಲ. ಸ್ಕ್ರಿಪ್ಟ್ ಮತ್ತೊಮ್ಮೆ `set` ಕರೆಯುವವರೆಗೆ ವಿಜೆಟ್ ಕೊನೆಯ ವಿನ್ಯಾಸವನ್ನೇ ತೋರಿಸುತ್ತದೆ.
- ಬಟನ್‌ಗೆ ಒಂದು ಸ್ಕ್ರಿಪ್ಟ್ ಸೂಚಿಸಿ. ಬಟನ್ ತಟ್ಟಿದಾಗ ಸ್ಕ್ರಿಪ್ಟ್ ಹಿನ್ನೆಲೆಯಲ್ಲಿ ಚಲಿಸುತ್ತದೆ ಮತ್ತು ಆಮೇಲೆ ವಿಜೆಟ್ ಮತ್ತೆ ಬಿಡಿಸಲ್ಪಡುತ್ತದೆ.
- ಬಟನ್‌ನಿಂದ ಚಲಿಸುವ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು ಸ್ಕ್ರೀನ್‌ನಲ್ಲಿ ಏನನ್ನೂ ತೋರಿಸಲಾರವು. ಡೈಲಾಗ್‌ಗಳು, ಪಿಕ್ಕರ್‌ಗಳು ಮತ್ತು Cove ತೆರೆದಿರಬೇಕಾದ ಇತರ ಮೆಥಡ್‌ಗಳು `needs-foreground` ದೋಷ ಕೊಡುತ್ತವೆ.

<a id="in-python"></a>

## Python ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು

`water/water.py` ಎಣಿಕೆಯನ್ನು ಉಳಿಸುತ್ತದೆ ಮತ್ತು ವಿಜೆಟ್ ಬಿಡಿಸುತ್ತದೆ.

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

ಬಟನ್ `water/add.py` ಚಲಾಯಿಸುತ್ತದೆ.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` ಎಣಿಕೆ ಹೆಚ್ಚಿಸದೆ ವಿಜೆಟ್ ಬಿಡಿಸುತ್ತದೆ. ವಿಜೆಟ್ ರಚಿಸಲು ಇದನ್ನು ಒಮ್ಮೆ ಚಲಾಯಿಸಿ. ಮೇಲಿನ `refresh` ಸಹ ಇದನ್ನು ಸುಮಾರು ಗಂಟೆಗೊಮ್ಮೆ ಚಲಾಯಿಸುತ್ತದೆ. ಹೀಗಾಗಿ ಹೊಸ ದಿನದ ಎಣಿಕೆ ಸೊನ್ನೆಯಿಂದ ಆರಂಭವಾಗುತ್ತದೆ.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು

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

## JSX ಬಳಸುವ TypeScript ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು

`.tsx` ಫೈಲ್‌ನಲ್ಲಿ ವಿನ್ಯಾಸವನ್ನು JSX ಆಗಿ ಬರೆಯಬಹುದು. `VStack`, `Symbol`, `Text`, `Progress`, `Button` ಮತ್ತು ಇತರ ಕಾಂಪೊನೆಂಟ್‌ಗಳು `cove` ನಿಂದ ಬರುತ್ತವೆ. ಪ್ರತಿಯೊಂದೂ ಮೇಲಿನಂತೆಯೇ ನೋಡ್ ರಚಿಸುತ್ತದೆ. ಉದಾಹರಣೆಗೆ `<Text size={18}>Hi</Text>` ಎಂದರೆ `{ type: 'text', text: 'Hi', size: 18 }`. ಎಡಿಟರ್ ಅವುಗಳ ಪ್ರಾಪ್‌ಗಳನ್ನು ಪೂರ್ಣಗೊಳಿಸಲು ನೆರವಾಗುತ್ತದೆ ಮತ್ತು ತಪ್ಪುಗಳನ್ನು ಗುರುತಿಸುತ್ತದೆ.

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

ಇಲ್ಲಿ JSX ಹೀಗೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ.

- ಮೊದಲ ಸಾಲು `/** @jsxImportSource cove */` ಈ ಫೈಲ್‌ನ JSX ವಿಜೆಟ್ ವಿನ್ಯಾಸವನ್ನು ರಚಿಸುತ್ತದೆ ಎಂದು TypeScript ಮತ್ತು ಎಡಿಟರ್‌ಗೆ ತಿಳಿಸುತ್ತದೆ. ಆ ಸಾಲಿಲ್ಲದೆಯೂ `cove` ಆಮದು ಮಾಡಿಕೊಂಡಿರುವ ಮತ್ತು React ಉಲ್ಲೇಖಿಸದ `.tsx` ಫೈಲ್ ಅನ್ನು Cove ಚಲಾಯಿಸುತ್ತದೆ. ಆದರೆ ಎಡಿಟರ್ ದೋಷಗಳನ್ನು ತೋರಿಸುತ್ತದೆ. ಇಡೀ ಫೋಲ್ಡರ್‌ಗೆ ಇದನ್ನು ಅನ್ವಯಿಸಲು ಅದರ `tsconfig.json` ನಲ್ಲಿ `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` ಸೇರಿಸಿ.
- `<Text>` ಒಳಗಿನ ಬರಹ ಅದರ ಪಠ್ಯವಾಗುತ್ತದೆ. `<Button>` ಅಥವಾ `<Link>` ಒಳಗಿನ ಬರಹ ಅದರ ಶೀರ್ಷಿಕೆಯಾಗುತ್ತದೆ. ಉಳಿದ ಚೈಲ್ಡ್ ಅಂಶಗಳು ಅದರ ರೂಪವನ್ನು ನಿರ್ಧರಿಸುತ್ತವೆ.
- ಸ್ಟ್ಯಾಕ್‌ನಲ್ಲಿರುವ ಬರಹ ಪಠ್ಯ ನೋಡ್ ಆಗುತ್ತದೆ. `null`, `false` ಮತ್ತು `undefined` ಅನ್ನು ಬಿಟ್ಟುಬಿಡುವುದರಿಂದ `{done && <Text>Done</Text>}` ಕೆಲಸ ಮಾಡುತ್ತದೆ. `map` ಕೊಡುವ ಪಟ್ಟಿಗಳು ಒಂದೇ ಹಂತಕ್ಕೆ ಸೇರುತ್ತವೆ.
- ನಿಮ್ಮದೇ ಕಾಂಪೊನೆಂಟ್‌ಗಳು ನೋಡ್ ಕೊಡುವ ಫಂಕ್ಷನ್‌ಗಳು. ಉದಾಹರಣೆಗೆ `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX ಮತ್ತು ಆಬ್ಜೆಕ್ಟ್‌ಗಳನ್ನು ಒಟ್ಟಿಗೆ ಬಳಸಬಹುದು. ಚೈಲ್ಡ್ ಅಂಶವು `{ type: 'divider' }` ಆಗಿರಬಹುದು. JSX ಇಲ್ಲದ `.mjs` ಫೈಲ್‌ನಲ್ಲಿ `Text({ children: 'Hi' })` ನಂತೆ ಕಾಂಪೊನೆಂಟ್ ಕರೆ ಮಾಡಿ.
- `date` ನೋಡ್‌ಗೆ `DateText` ಬಳಸುವುದರಿಂದ JavaScript ನ ಸ್ವಂತ `Date` ಎಂದಿನಂತೆ ಕೆಲಸ ಮಾಡುತ್ತದೆ. `Symbol` ಆ ಫೈಲ್‌ನಲ್ಲಿ JavaScript ನ ಸ್ವಂತ `Symbol` ಅನ್ನು ಮರೆಮಾಡುತ್ತದೆ. ಎರಡೂ ಬೇಕಿದ್ದರೆ `import { Symbol as Icon } from 'cove'` ನಂತೆ ಬೇರೆ ಹೆಸರಿನಿಂದ ಆಮದು ಮಾಡಿ.

## ಹೋಮ್ ಸ್ಕ್ರೀನ್‌ಗೆ ಸೇರಿಸಿ

1. Cove ನಲ್ಲಿ `water/show.py` (ಅಥವಾ `water/show.mjs`, `water/show.ts`) ಒಮ್ಮೆ ಚಲಾಯಿಸಿ. Run ತಟ್ಟಿ ಅಥವಾ Cove ಫೋಲ್ಡರ್‌ನಿಂದ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ `python3 water/show.py` ಟೈಪ್ ಮಾಡಿ.
2. ಹೋಮ್ ಸ್ಕ್ರೀನ್ ಅನ್ನು ಒತ್ತಿ ಹಿಡಿದು, ಸಂಪಾದಿಸಿ ತಟ್ಟಿ, ನಂತರ ವಿಜೆಟ್ ಸೇರಿಸಿ ಆಯ್ಕೆ ಮಾಡಿ. Cove ಹುಡುಕಿ **Cove Script** ಆಯ್ಕೆ ಮಾಡಿ. ಚಿಕ್ಕ ಗಾತ್ರವನ್ನು ಆರಿಸಿ ಸೇರಿಸಿ.
3. ಹೊಸ ವಿಜೆಟ್ ಅನ್ನು ಒತ್ತಿ ಹಿಡಿದು ವಿಜೆಟ್ ಸಂಪಾದಿಸಿ ತಟ್ಟಿ. **water** ಆಯ್ಕೆ ಮಾಡಿ.
4. “+1 glass” ತಟ್ಟಿ. ಸ್ವಲ್ಪ ಹೊತ್ತಿನಲ್ಲಿ ಸಂಖ್ಯೆ ಹೆಚ್ಚುತ್ತದೆ.

ವಿನ್ಯಾಸದಲ್ಲಿರುವ ಸ್ಕ್ರಿಪ್ಟ್ ಪಾತ್‌ಗಳು (ಬಟನ್‌ನ `script`, `refresh`) Cove ಫೋಲ್ಡರ್‌ಗೆ ಸಾಪೇಕ್ಷವಾಗಿರಬಹುದು ಅಥವಾ ಪೂರ್ಣ ಪಾತ್ ಆಗಿರಬಹುದು.

## ವಿನ್ಯಾಸದ ಮೂಲಭೂತ ಅಂಶಗಳು

ನೋಡ್‌ನ ರೂಪ `{"type": ..., ...}`. ಸ್ಟ್ಯಾಕ್‌ಗಳಿಗೆ `children` ಇರುತ್ತದೆ. ಬಗೆಗಳು `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbol ಹೆಸರು), `image` (ಫೈಲ್ ಪಾತ್, Cove ನಕಲಿಸಿ ಗಾತ್ರ ಇಳಿಸುತ್ತದೆ), `spacer`, `divider`, `date` (ಚಲಿಸುತ್ತಿರುವ ಕೌಂಟ್‌ಡೌನ್ ಅಥವಾ ಸಾಪೇಕ್ಷ ಸಮಯ), `gauge`, `progress`, `button` ಮತ್ತು `link`. ಪ್ರತಿ ನೋಡ್ `padding`, `frame`, `background`, `cornerRadius`, `opacity` ಮತ್ತು `foreground` ಸ್ವೀಕರಿಸುತ್ತದೆ. ಬಣ್ಣಕ್ಕೆ `#RRGGBB` ಅಥವಾ `blue`, `secondary`, `accent` ನಂತಹ ಹೆಸರುಗಳನ್ನು ಬಳಸಿ. ಬಣ್ಣಗಳ ಪಟ್ಟಿ ಗ್ರೇಡಿಯಂಟ್ ರಚಿಸುತ್ತದೆ.

JSX ನಲ್ಲಿ ಇವೇ ಬಗೆಗಳು ಅದೇ ಪ್ರಾಪ್‌ಗಳಿರುವ ಕಾಂಪೊನೆಂಟ್‌ಗಳಾಗಿವೆ. ಅವು `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date` ಗಾಗಿ), `Gauge`, `Progress`, `Button` ಮತ್ತು `Link`.

ಬೇರೆ ಬೇರೆ ಗಾತ್ರಗಳಿಗೆ `families` ನೀಡಿ. ಉದಾಹರಣೆಗೆ `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. ಪ್ರತ್ಯೇಕ ನೋಡ್ ಇಲ್ಲದ ಗಾತ್ರಕ್ಕೆ `content` ಬಳಕೆಯಾಗುತ್ತದೆ. ಪೂರ್ಣ ಪಟ್ಟಿ [extension.widget.set](../reference/extension.md#extension.widget.set) ನಲ್ಲಿದೆ.

## ಮಿತಿಗಳು

- ಪ್ರತಿ ವಿಜೆಟ್‌ಗೆ ಗರಿಷ್ಠ 500 ನೋಡ್‌ಗಳು, 24 ಹಂತಗಳ ಆಳ, 256 KB ವಿನ್ಯಾಸ ಮತ್ತು 10 ಚಿತ್ರಗಳು. ಮಿತಿ ಮೀರಿದ ವಿನ್ಯಾಸಗಳಿಗೆ `invalid-input` ದೋಷ ಬರುತ್ತದೆ.
- ರಿಫ್ರೆಶ್ ಸ್ಕ್ರಿಪ್ಟ್ ಸುಮಾರು ಪ್ರತಿ `minutes` ನಿಮಿಷಕ್ಕೊಮ್ಮೆ ಚಲಿಸುತ್ತದೆ (ಕನಿಷ್ಠ 15). ನಿಜವಾದ ಸಮಯವನ್ನು iOS ನಿರ್ಧರಿಸುತ್ತದೆ ಮತ್ತು ಆಗಾಗ ತಡವಾಗುತ್ತದೆ.
- ಸ್ಕ್ರಿಪ್ಟ್ `set` ಕರೆದಾಗ ಮಾತ್ರ ವಿಜೆಟ್ ಬದಲಾಗುತ್ತದೆ. ಗಡಿಯಾರ ಮತ್ತು ಕೌಂಟ್‌ಡೌನ್‌ಗೆ `date` ನೋಡ್ ಬಳಸಿ. ಅದು ತಾನಾಗಿಯೇ ಅಪ್‌ಡೇಟ್ ಆಗುತ್ತದೆ.
- ಬಟನ್ ಮತ್ತು ರಿಫ್ರೆಶ್ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳಿಗೆ ವಿಂಡೋ ಇರುವುದಿಲ್ಲ. ಸೂಚನೆಗಳು, ಫೈಲ್‌ಗಳು, ಕ್ಯಾಲೆಂಡರ್ ಮತ್ತು ಇಂಟರ್‌ಫೇಸ್ ಬೇಕಿಲ್ಲದ ಇತರ ಮೆಥಡ್‌ಗಳು ಕೆಲಸ ಮಾಡುತ್ತವೆ. `ui.*`, ಪಿಕ್ಕರ್‌ಗಳು ಮತ್ತು ಹ್ಯಾಪ್ಟಿಕ್ಸ್ ಲಭ್ಯವಿಲ್ಲ.

## ಸಮಸ್ಯೆ ಎದುರಾದಾಗ

- ತೋರಿಸಲು ಏನೂ ಇಲ್ಲ ಎಂದು ವಿಜೆಟ್ ಹೇಳಿದರೆ `show.py` ಒಮ್ಮೆ ಚಲಾಯಿಸಿ. ನಂತರ ವಿಜೆಟ್ ಸಂಪಾದಿಸಿ ಮತ್ತೆ `water` ಆಯ್ಕೆ ಮಾಡಿ.
- ತಟ್ಟಿದಾಗ ಏನೂ ಆಗದಿದ್ದರೆ ಬಟನ್‌ನ `script` ಪಾತ್ Cove ಫೋಲ್ಡರ್‌ಗೆ ಸಾಪೇಕ್ಷವಾಗಿದೆಯೇ ಮತ್ತು ಅದು ಈಗಿರುವ ಫೈಲ್‌ಗೆ ಹೋಗುತ್ತದೆಯೇ ಎಂದು ನೋಡಿ. ದೋಷಗಳನ್ನು ನೋಡಲು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ `python3 water/add.py` ಚಲಾಯಿಸಿ.
- `invalid-input` ಬಂದರೆ ID ಯಲ್ಲಿ ಅಕ್ಷರಗಳು, ಅಂಕಿಗಳು, `.`, `_` ಮತ್ತು `-` ಹೊರತುಪಡಿಸಿ ಬೇರೆ ಚಿಹ್ನೆಗಳಿವೆ ಅಥವಾ ವಿನ್ಯಾಸ ಮೇಲಿನ ಯಾವುದಾದರೂ ಮಿತಿ ಮೀರಿದೆ. ಸಂದೇಶದಲ್ಲಿ ಕಾರಣ ಸಿಗುತ್ತದೆ.

## ಮುಂದಿನ ಹೆಜ್ಜೆಗಳು

- ಒಂದೇ ಫೈಲ್‌ನ ಆವೃತ್ತಿಗಳು Cove ನ Examples ವಿಭಾಗದ `cove-sdk` ಫೋಲ್ಡರ್‌ನಲ್ಲಿವೆ. `widget_counter.py` ನ +1 ಬಟನ್ ಅದೇ ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸುತ್ತದೆ. ಅಲ್ಲಿರುವ `water_widget.tsx` ಈ ವಿಜೆಟ್ ಅನ್ನು ಒಂದೇ TSX ಫೈಲ್‌ನಲ್ಲಿ ರಚಿಸುತ್ತದೆ. `countdown.mjs` ಒಂದು ಲೈವ್ ಆ್ಯಕ್ಟಿವಿಟಿ ತೋರಿಸುತ್ತದೆ.
- ವಿಜೆಟ್‌ಗಳ ಪಟ್ಟಿ ನೋಡಲು ಮತ್ತು ಅವನ್ನು ತೆಗೆದುಹಾಕಲು [extension.widget.list](../reference/extension.md#extension.widget.list) ಮತ್ತು [extension.widget.remove](../reference/extension.md#extension.widget.remove) ಬಳಸಿ.
- ನೀರು ಕುಡಿಯಲು ದಿನಕ್ಕೊಂದು ಸೂಚನೆ ಪಡೆಯಲು [ಬೆಳಗಿನ ಒಂದೇ ಸೂಚನೆಯಲ್ಲಿ ನಿಮ್ಮ ದಿನ](morning-agenda.md) ನೋಡಿ.
- ವಿಂಡೋ ಇಲ್ಲದೆ ಸ್ಕ್ರಿಪ್ಟ್ ಚಲಾಯಿಸುವ ಬಗ್ಗೆ ಇನ್ನಷ್ಟು ತಿಳಿಯಲು [ಪರಿಕಲ್ಪನೆಗಳು](../concepts.md) ನೋಡಿ.

# ਬਟਨ ਵਾਲਾ ਵਾਟਰ ਵਿਜੇਟ

ਇੱਕ ਸਕ੍ਰਿਪਟ `extension.widget.set` ਨਾਲ ਵਿਜੇਟ ਦਾ ਲੇਆਉਟ ਦੱਸਦੀ ਹੈ; ਵਿਜੇਟ ਇਸਨੂੰ ਹੋਮ ਸਕ੍ਰੀਨ 'ਤੇ ਦਿਖਾਉਂਦਾ ਹੈ, ਅਤੇ ਇਸਦਾ ਬਟਨ ਇੱਕ ਹੋਰ ਸਕ੍ਰਿਪਟ ਚਲਾਉਂਦਾ ਹੈ ਜੋ ਗਲਾਸ ਗਿਣਦੀ ਹੈ ਅਤੇ Cove ਖੋਲ੍ਹੇ ਬਿਨਾਂ ਵਿਜੇਟ ਨੂੰ ਦੁਬਾਰਾ ਬਣਾਉਂਦੀ ਹੈ।

## ਤੁਸੀਂ ਕੀ ਬਣਾਉਂਦੇ ਹੋ

ਇੱਕ ਛੋਟਾ ਵਿਜੇਟ: ਇੱਕ ਬੂੰਦ, "5 of 8 glasses", ਇੱਕ ਪ੍ਰੋਗਰੈਸ ਬਾਰ ਅਤੇ ਇੱਕ "+1 glass" ਬਟਨ। ਹਰ ਟੈਪ ਨਾਲ ਇੱਕ ਗਲਾਸ ਜੁੜਦਾ ਹੈ। ਗਿਣਤੀ ਹਰ ਰੋਜ਼ ਦੁਬਾਰਾ ਸ਼ੁਰੂ ਹੁੰਦੀ ਹੈ।

## ਤੁਹਾਨੂੰ ਕੀ ਚਾਹੀਦਾ ਹੈ

- iPhone ਜਾਂ iPad 'ਤੇ Cove। ਕੋਈ ਇਜਾਜ਼ਤ ਨਹੀਂ: ਵਿਜੇਟਸ ਨੂੰ ਕਿਸੇ ਇਜਾਜ਼ਤ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ।
- Cove ਦੇ ਫੋਲਡਰ (On My iPhone › Cove › water) ਵਿੱਚ `water` ਫੋਲਡਰ ਵਿੱਚ ਤਿੰਨ ਛੋਟੀਆਂ ਫਾਈਲਾਂ।

## ਸਕ੍ਰਿਪਟ ਵਿਜੇਟ ਕਿਵੇਂ ਕੰਮ ਕਰਦੇ ਹਨ

- ਤੁਹਾਡੀ ਸਕ੍ਰਿਪਟ ਇੱਕ ਲੇਆਉਟ ਭੇਜਦੀ ਹੈ: ਸਟੈਕ, ਟੈਕਸਟ, ਸਿੰਬਲ, ਇੱਕ ਪ੍ਰੋਗਰੈਸ ਬਾਰ, ਬਟਨ। Cove ਇਸਨੂੰ ਸਟੋਰ ਕਰਦਾ ਹੈ ਅਤੇ "Cove Script" ਵਿਜੇਟ ਇਸਨੂੰ ਦਿਖਾਉਂਦਾ ਹੈ।
- ਵਿਜੇਟ ਖੁਦ ਨੂੰ ਦਿਖਾਉਣ ਲਈ ਤੁਹਾਡੀ ਸਕ੍ਰਿਪਟ ਨਹੀਂ ਚਲਾਉਂਦਾ। ਇਹ ਆਖਰੀ ਲੇਆਉਟ ਉਦੋਂ ਤੱਕ ਦਿਖਾਉਂਦਾ ਹੈ ਜਦੋਂ ਤੱਕ ਕੋਈ ਸਕ੍ਰਿਪਟ ਦੁਬਾਰਾ `set` ਨੂੰ ਕਾਲ ਨਹੀਂ ਕਰਦੀ।
- ਇੱਕ ਬਟਨ ਕਿਸੇ ਸਕ੍ਰਿਪਟ ਦਾ ਨਾਮ ਦਿੰਦਾ ਹੈ। ਇਸ 'ਤੇ ਟੈਪ ਕਰਨ ਨਾਲ ਉਹ ਸਕ੍ਰਿਪਟ ਬੈਕਗ੍ਰਾਊਂਡ ਵਿੱਚ ਚੱਲਦੀ ਹੈ, ਫਿਰ ਵਿਜੇਟ ਦੁਬਾਰਾ ਬਣਦਾ ਹੈ।
- ਬਟਨ ਤੋਂ ਚੱਲਣ ਵਾਲੀਆਂ ਸਕ੍ਰਿਪਟਾਂ ਸਕ੍ਰੀਨ 'ਤੇ ਕੁਝ ਵੀ ਨਹੀਂ ਦਿਖਾ ਸਕਦੀਆਂ: ਡਾਇਲਾਗ, ਪਿਕਰ ਅਤੇ ਹੋਰ ਸਿਰਫ਼-Cove-ਖੁੱਲ੍ਹਣ-ਵਾਲੇ ਤਰੀਕੇ `needs-foreground` ਨਾਲ ਫੇਲ੍ਹ ਹੋ ਜਾਂਦੇ ਹਨ।

<a id="in-python"></a>

## Python ਵਿੱਚ ਸਕ੍ਰਿਪਟਾਂ

`water/water.py` ਗਿਣਤੀ ਰੱਖਦੀ ਹੈ ਅਤੇ ਵਿਜੇਟ ਬਣਾਉਂਦੀ ਹੈ:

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

`water/add.py` ਉਹ ਹੈ ਜੋ ਬਟਨ ਚਲਾਉਂਦਾ ਹੈ:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` ਬਿਨਾਂ ਗਿਣਤੀ ਕੀਤੇ ਵਿਜੇਟ ਬਣਾਉਂਦੀ ਹੈ। ਵਿਜੇਟ ਬਣਾਉਣ ਲਈ ਤੁਸੀਂ ਇਸਨੂੰ ਇੱਕ ਵਾਰ ਚਲਾਉਂਦੇ ਹੋ; ਉੱਪਰ ਦਿੱਤਾ `refresh` ਵੀ ਇਸਨੂੰ ਲਗਭਗ ਹਰ ਘੰਟੇ ਚਲਾਉਂਦਾ ਹੈ, ਤਾਂ ਜੋ ਨਵਾਂ ਦਿਨ ਸਿਫ਼ਰ ਤੋਂ ਸ਼ੁਰੂ ਹੋਵੇ।

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node ਵਿੱਚ ਸਕ੍ਰਿਪਟਾਂ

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

## JSX ਦੇ ਨਾਲ TypeScript ਵਿੱਚ ਸਕ੍ਰਿਪਟਾਂ

ਇੱਕ `.tsx` ਫਾਈਲ ਵਿੱਚ ਤੁਸੀਂ ਲੇਆਉਟ ਨੂੰ JSX ਵਜੋਂ ਲਿਖ ਸਕਦੇ ਹੋ। `VStack`, `Symbol`, `Text`, `Progress`, `Button` ਅਤੇ ਬਾਕੀ `cove` ਤੋਂ ਆਉਂਦੇ ਹਨ, ਅਤੇ ਹਰ ਇੱਕ ਉੱਪਰ ਵਾਂਗ ਹੀ ਨੋਡ ਬਣਾਉਂਦਾ ਹੈ: `<Text size={18}>Hi</Text>` ਦਾ ਮਤਲਬ `{ type: 'text', text: 'Hi', size: 18 }` ਹੈ। ਐਡੀਟਰ ਉਹਨਾਂ ਦੇ ਪ੍ਰੌਪਸ ਨੂੰ ਪੂਰਾ ਕਰਦਾ ਹੈ ਅਤੇ ਗਲਤੀਆਂ ਨੂੰ ਮਾਰਕ ਕਰਦਾ ਹੈ।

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

ਇੱਥੇ JSX ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ:

- ਪਹਿਲੀ ਲਾਈਨ, `/** @jsxImportSource cove */`, TypeScript ਅਤੇ ਐਡੀਟਰ ਨੂੰ ਦੱਸਦੀ ਹੈ ਕਿ ਇਸ ਫਾਈਲ ਵਿੱਚ JSX ਵਿਜੇਟ ਲੇਆਉਟ ਬਣਾਉਂਦਾ ਹੈ। ਇਸ ਤੋਂ ਬਿਨਾਂ ਵੀ, Cove ਇੱਕ `.tsx` ਫਾਈਲ ਚਲਾਉਂਦਾ ਹੈ ਜੋ `cove` ਨੂੰ ਇੰਪੋਰਟ ਕਰਦੀ ਹੈ ਅਤੇ React ਦਾ ਜ਼ਿਕਰ ਨਹੀਂ ਕਰਦੀ, ਪਰ ਐਡੀਟਰ ਗਲਤੀਆਂ ਦਿਖਾਉਂਦਾ ਹੈ। ਪੂਰੇ ਫੋਲਡਰ ਲਈ, ਇਸਦੇ `tsconfig.json` ਵਿੱਚ `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` ਪਾਓ।
- `<Text>` ਦੇ ਅੰਦਰ ਦਾ ਟੈਕਸਟ ਇਸਦਾ ਟੈਕਸਟ ਹੁੰਦਾ ਹੈ। `<Button>` ਜਾਂ `<Link>` ਦੇ ਅੰਦਰ ਦਾ ਟੈਕਸਟ ਇਸਦਾ ਸਿਰਲੇਖ ਹੁੰਦਾ ਹੈ; ਬਾਕੀ ਚਿਲਡਰਨ ਇਸਦੀ ਦਿੱਖ ਹੁੰਦੇ ਹਨ।
- ਸਟੈਕ ਵਿੱਚ ਟੈਕਸਟ ਇੱਕ ਟੈਕਸਟ ਨੋਡ ਬਣ ਜਾਂਦਾ ਹੈ। `null`, `false` ਅਤੇ `undefined` ਨੂੰ ਛੱਡ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ, ਇਸ ਲਈ `{done && <Text>Done</Text>}` ਕੰਮ ਕਰਦਾ ਹੈ। `map` ਤੋਂ ਆਉਣ ਵਾਲੀਆਂ ਲਿਸਟਾਂ ਨੂੰ ਫਲੈਟ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।
- ਤੁਹਾਡੇ ਆਪਣੇ ਕੰਪੋਨੈਂਟ ਉਹ ਫੰਕਸ਼ਨ ਹਨ ਜੋ ਇੱਕ ਨੋਡ ਵਾਪਸ ਕਰਦੇ ਹਨ: `function Drop() { return <Symbol name="drop.fill" />; }`।
- JSX ਅਤੇ ਆਬਜੈਕਟ ਆਪਸ ਵਿੱਚ ਮਿਲਦੇ ਹਨ: ਇੱਕ ਚਾਈਲਡ `{ type: 'divider' }` ਹੋ ਸਕਦਾ ਹੈ। JSX ਤੋਂ ਬਿਨਾਂ `.mjs` ਫਾਈਲ ਵਿੱਚ, ਕੰਪੋਨੈਂਟਸ ਨੂੰ ਕਾਲ ਕਰੋ: `Text({ children: 'Hi' })`।
- `date` ਨੋਡ `DateText` ਹੈ, ਤਾਂ ਜੋ JavaScript ਦਾ ਆਪਣਾ `Date` ਅਜੇ ਵੀ ਕੰਮ ਕਰੇ। `Symbol` ਉਸ ਫਾਈਲ ਵਿੱਚ JavaScript ਦੇ ਆਪਣੇ `Symbol` ਨੂੰ ਲੁਕਾ ਦਿੰਦਾ ਹੈ; ਜੇ ਤੁਹਾਨੂੰ ਦੋਵਾਂ ਦੀ ਲੋੜ ਹੈ ਤਾਂ ਇਸਨੂੰ ਕਿਸੇ ਹੋਰ ਨਾਮ ਹੇਠ ਇੰਪੋਰਟ ਕਰੋ: `import { Symbol as Icon } from 'cove'`।

## ਇਸਨੂੰ ਹੋਮ ਸਕ੍ਰੀਨ 'ਤੇ ਲਗਾਓ

1. Cove ਵਿੱਚ `water/show.py` (ਜਾਂ `water/show.mjs`, `water/show.ts`) ਨੂੰ ਇੱਕ ਵਾਰ ਚਲਾਓ: Run 'ਤੇ ਟੈਪ ਕਰੋ, ਜਾਂ Cove ਦੇ ਫੋਲਡਰ ਤੋਂ ਟਰਮੀਨਲ ਵਿੱਚ `python3 water/show.py` ਟਾਈਪ ਕਰੋ।
2. ਹੋਮ ਸਕ੍ਰੀਨ ਨੂੰ ਛੂਹ ਕੇ ਰੱਖੋ, Edit 'ਤੇ ਟੈਪ ਕਰੋ, ਫਿਰ Add Widget 'ਤੇ ਟੈਪ ਕਰੋ। Cove ਲੱਭੋ ਅਤੇ **Cove Script** ਚੁਣੋ। ਛੋਟਾ ਆਕਾਰ ਚੁਣੋ ਅਤੇ ਇਸਨੂੰ ਜੋੜੋ।
3. ਨਵੇਂ ਵਿਜੇਟ ਨੂੰ ਛੂਹ ਕੇ ਰੱਖੋ ਅਤੇ Edit Widget 'ਤੇ ਟੈਪ ਕਰੋ। **water** ਚੁਣੋ।
4. "+1 glass" 'ਤੇ ਟੈਪ ਕਰੋ। ਇੱਕ ਪਲ ਬਾਅਦ ਨੰਬਰ ਵਧ ਜਾਂਦਾ ਹੈ।

ਲੇਆਉਟ ਵਿੱਚ ਸਕ੍ਰਿਪਟ ਪਾਥ (ਬਟਨ ਦਾ `script`, `refresh`) Cove ਦੇ ਫੋਲਡਰ ਦੇ ਸਾਪੇਖਕ (relative) ਜਾਂ ਪੂਰੇ (absolute) ਹੁੰਦੇ ਹਨ।

## ਲੇਆਉਟ ਦੀਆਂ ਬੁਨਿਆਦੀ ਗੱਲਾਂ

ਇੱਕ ਨੋਡ `{"type": ..., ...}` ਹੁੰਦਾ ਹੈ ਜਿਸ ਵਿੱਚ ਸਟੈਕਾਂ ਲਈ `children` ਹੁੰਦੇ ਹਨ। ਕਿਸਮਾਂ: `vstack`, `hstack`, `zstack`, `text`, `symbol` (ਇੱਕ SF Symbol ਨਾਮ), `image` (ਇੱਕ ਫਾਈਲ ਪਾਥ; Cove ਇਸਨੂੰ ਕਾਪੀ ਅਤੇ ਛੋਟਾ ਕਰਦਾ ਹੈ), `spacer`, `divider`, `date` (ਇੱਕ ਲਾਈਵ ਕਾਊਂਟਡਾਊਨ ਜਾਂ ਸਾਪੇਖਕ ਸਮਾਂ), `gauge`, `progress`, `button` ਅਤੇ `link`। ਹਰ ਨੋਡ `padding`, `frame`, `background`, `cornerRadius`, `opacity` ਅਤੇ `foreground` ਲੈਂਦਾ ਹੈ। ਰੰਗ `#RRGGBB` ਜਾਂ `blue`, `secondary` ਜਾਂ `accent` ਵਰਗੇ ਨਾਮ ਹੁੰਦੇ ਹਨ; ਰੰਗਾਂ ਦੀ ਸੂਚੀ ਇੱਕ ਗ੍ਰੇਡੀਐਂਟ ਹੁੰਦੀ ਹੈ।

JSX ਵਿੱਚ ਕਿਸਮਾਂ ਉਹੀ ਪ੍ਰੌਪਸ ਵਾਲੇ ਕੰਪੋਨੈਂਟ ਹਨ: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date` ਲਈ), `Gauge`, `Progress`, `Button` ਅਤੇ `Link`।

ਵੱਖ-ਵੱਖ ਆਕਾਰਾਂ ਲਈ, `families` ਦਿਓ: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`। ਜਿਸ ਆਕਾਰ ਦਾ ਆਪਣਾ ਨੋਡ ਨਹੀਂ ਹੁੰਦਾ ਉਹ `content` ਵਰਤਦਾ ਹੈ। ਪੂਰੀ ਸੂਚੀ [extension.widget.set](../reference/extension.md#extension.widget.set) ਵਿੱਚ ਹੈ।

## ਸੀਮਾਵਾਂ

- ਪ੍ਰਤੀ ਵਿਜੇਟ ਵੱਧ ਤੋਂ ਵੱਧ 500 ਨੋਡ, 24 ਪੱਧਰ ਡੂੰਘੇ, 256 KB ਲੇਆਉਟ ਅਤੇ 10 ਚਿੱਤਰ। ਵੱਡੇ ਲੇਆਉਟ `invalid-input` ਨਾਲ ਫੇਲ੍ਹ ਹੋ ਜਾਂਦੇ ਹਨ।
- ਇੱਕ ਰਿਫ੍ਰੈਸ਼ ਸਕ੍ਰਿਪਟ ਲਗਭਗ ਹਰ `minutes` (ਘੱਟੋ-ਘੱਟ 15) ਵਿੱਚ ਚੱਲਦੀ ਹੈ। iOS ਅਸਲ ਸਮਾਂ ਤੈਅ ਕਰਦਾ ਹੈ, ਅਕਸਰ ਬਾਅਦ ਵਿੱਚ।
- ਵਿਜੇਟ ਉਦੋਂ ਹੀ ਬਦਲਦਾ ਹੈ ਜਦੋਂ ਕੋਈ ਸਕ੍ਰਿਪਟ `set` ਨੂੰ ਕਾਲ ਕਰਦੀ ਹੈ। ਘੜੀਆਂ ਅਤੇ ਕਾਊਂਟਡਾਊਨ ਲਈ `date` ਨੋਡ ਵਰਤੋ: ਇਹ ਆਪਣੇ ਆਪ ਅੱਪਡੇਟ ਹੁੰਦਾ ਹੈ।
- ਬਟਨ ਅਤੇ ਰਿਫ੍ਰੈਸ਼ ਸਕ੍ਰਿਪਟਾਂ ਦੀ ਕੋਈ ਵਿੰਡੋ ਨਹੀਂ ਹੁੰਦੀ। ਨੋਟੀਫਿਕੇਸ਼ਨ, ਫਾਈਲਾਂ, ਕੈਲੰਡਰ ਅਤੇ ਹੋਰ ਸ਼ਾਂਤ ਤਰੀਕੇ ਕੰਮ ਕਰਦੇ ਹਨ; `ui.*`, ਪਿਕਰ ਅਤੇ ਹੈਪਟਿਕਸ ਕੰਮ ਨਹੀਂ ਕਰਦੇ।

## ਕੀ ਗਲਤ ਹੋ ਸਕਦਾ ਹੈ

- ਵਿਜੇਟ ਕਹਿੰਦਾ ਹੈ ਕਿ ਇਸ ਕੋਲ ਦਿਖਾਉਣ ਲਈ ਕੁਝ ਨਹੀਂ ਹੈ: `show.py` ਨੂੰ ਇੱਕ ਵਾਰ ਚਲਾਓ, ਫਿਰ ਵਿਜੇਟ ਨੂੰ ਐਡਿਟ ਕਰੋ ਅਤੇ ਦੁਬਾਰਾ `water` ਚੁਣੋ।
- ਟੈਪ ਕਰਨ 'ਤੇ ਕੁਝ ਨਹੀਂ ਹੁੰਦਾ: ਬਟਨ ਦਾ `script` ਪਾਥ Cove ਦੇ ਫੋਲਡਰ ਦੇ ਸਾਪੇਖਕ ਕਿਸੇ ਮੌਜੂਦਾ ਫਾਈਲ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ। ਗਲਤੀਆਂ ਦੇਖਣ ਲਈ ਟਰਮੀਨਲ ਵਿੱਚ `python3 water/add.py` ਚਲਾ ਕੇ ਦੇਖੋ।
- `invalid-input`: id ਵਿੱਚ ਅੱਖਰਾਂ, ਅੰਕਾਂ, `.`, `_` ਅਤੇ `-` ਤੋਂ ਇਲਾਵਾ ਹੋਰ ਅੱਖਰ ਹਨ, ਜਾਂ ਲੇਆਉਟ ਉੱਪਰ ਦਿੱਤੀ ਕਿਸੇ ਸੀਮਾ ਨੂੰ ਤੋੜਦਾ ਹੈ। ਸੁਨੇਹਾ ਦੱਸਦਾ ਹੈ ਕਿ ਕਿਹੜੀ ਸੀਮਾ ਟੁੱਟੀ ਹੈ।

## ਅਗਲੇ ਕਦਮ

- ਇੱਕ-ਫਾਈਲ ਵਾਲਾ ਸੰਸਕਰਣ: Cove ਦੀਆਂ Examples ਦੇ `cove-sdk` ਫੋਲਡਰ ਵਿੱਚ `widget_counter.py`, ਇੱਕ ਕਾਊਂਟਰ ਜਿਸਦਾ +1 ਬਟਨ ਉਹੀ ਸਕ੍ਰਿਪਟ ਚਲਾਉਂਦਾ ਹੈ; ਉੱਥੇ `water_widget.tsx` ਇਹ ਵਿਜੇਟ ਇੱਕ TSX ਫਾਈਲ ਵਿੱਚ ਹੈ। `countdown.mjs` ਇੱਕ Live Activity ਦਿਖਾਉਂਦਾ ਹੈ।
- ਵਿਜੇਟਸ ਦੀ ਸੂਚੀ ਬਣਾਓ ਅਤੇ ਹਟਾਓ: [extension.widget.list](../reference/extension.md#extension.widget.list) ਅਤੇ [extension.widget.remove](../reference/extension.md#extension.widget.remove)।
- ਰੋਜ਼ਾਨਾ ਨੋਟੀਫਿਕੇਸ਼ਨ ਨਾਲ ਆਪਣੇ ਆਪ ਨੂੰ ਪਾਣੀ ਪੀਣ ਦੀ ਯਾਦ ਦਿਵਾਓ: [ਸਵੇਰ ਦੇ ਇੱਕ ਨੋਟੀਫਿਕੇਸ਼ਨ ਵਿੱਚ ਤੁਹਾਡਾ ਦਿਨ](morning-agenda.md) ਦੇਖੋ।
- ਬਿਨਾਂ ਵਿੰਡੋ ਦੇ ਚੱਲਣ ਬਾਰੇ ਹੋਰ ਜਾਣਕਾਰੀ: [ਸੰਕਲਪ](../concepts.md)।

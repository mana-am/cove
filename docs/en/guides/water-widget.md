# A water widget with a button

A script describes a widget's layout with `extension.widget.set`; the widget shows it on the home screen, and its button runs another script that counts a glass and draws the widget again, without opening Cove.

## What you build

A small widget: a drop, "5 of 8 glasses", a progress bar and a "+1 glass" button. Each tap adds a glass. The count starts again every day.

## What you need

- Cove on iPhone or iPad. No permissions: widgets need none.
- Three short files in a folder `water` in Cove's folder (On My iPhone › Cove › water).

## How script widgets work

- Your script sends a layout: stacks, text, symbols, a progress bar, buttons. Cove stores it and the "Cove Script" widget draws it.
- The widget does not run your script to draw itself. It shows the last layout until a script calls `set` again.
- A button names a script. Tapping it runs that script in the background, then the widget is drawn again.
- Scripts that run from a button cannot show anything on screen: dialogs, pickers and other Cove-open-only methods fail with `needs-foreground`.

<a id="in-python"></a>

## The scripts in Python

`water/water.py` keeps the count and draws the widget:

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

`water/add.py` is what the button runs:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` draws the widget without counting. You run it once to create the widget; the `refresh` above also runs it about every hour, so a new day starts at zero.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## The scripts in Node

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

## The scripts in TypeScript, with JSX

In a `.tsx` file you can write the layout as JSX. `VStack`, `Symbol`, `Text`, `Progress`, `Button` and the others come from `cove`, and each one makes the same node as above: `<Text size={18}>Hi</Text>` is `{ type: 'text', text: 'Hi', size: 18 }`. The editor completes their props and marks mistakes.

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

How JSX works here:

- The first line, `/** @jsxImportSource cove */`, tells TypeScript and the editor that the JSX in this file makes widget layouts. Without it, Cove still runs a `.tsx` file that imports `cove` and does not mention React, but the editor shows errors. For a whole folder, put `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` in its `tsconfig.json`.
- Text inside `<Text>` is its text. Text inside `<Button>` or `<Link>` is its title; other children are what it looks like.
- Text in a stack becomes a text node. `null`, `false` and `undefined` are left out, so `{done && <Text>Done</Text>}` works. Lists from `map` are flattened.
- Your own components are functions that return a node: `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX and objects mix: a child can be `{ type: 'divider' }`. In a `.mjs` file without JSX, call the components: `Text({ children: 'Hi' })`.
- The `date` node is `DateText`, so that JavaScript's own `Date` still works. `Symbol` hides JavaScript's own `Symbol` in that file; import it under another name if you need both: `import { Symbol as Icon } from 'cove'`.

## Put it on the home screen

1. Run `water/show.py` (or `water/show.mjs`, `water/show.ts`) once in Cove: tap Run, or type `python3 water/show.py` in the terminal from Cove's folder.
2. Touch and hold the home screen, tap Edit, then Add Widget. Find Cove and choose **Cove Script**. Pick the small size and add it.
3. Touch and hold the new widget and tap Edit Widget. Choose **water**.
4. Tap "+1 glass". The number goes up after a moment.

Script paths in a layout (`script` of a button, `refresh`) are relative to Cove's folder, or absolute.

## Layout basics

A node is `{"type": ..., ...}` with `children` for stacks. In addition to core nodes (`vstack`, `hstack`, `zstack`, `text`, `symbol`, `image`, `spacer`, `divider`, `date`, `gauge`, `progress`, `button`, `link`), Cove's SwiftUI widget renderer supports 28 components—including `Container`, `Grid`, `LazyVGrid`, shapes (`Circle`, `Rectangle`, `RoundedRectangle`, `Capsule`), gradients (`LinearGradient`, `AngularGradient`, `RadialGradient`), and charts (`BarChart`, `LineChart`, `AreaChart`, `PieChart`, `Chart`). Every node takes `padding`, `frame`, `background`, `cornerRadius`, `opacity` and `foreground`. Colors are `#RRGGBB` or names such as `blue`, `secondary` or `accent`; a list of colors is a gradient.

In JSX, import any of the 28 components from `'cove'` or `'@mana-sdk/widget'` (files named `*.widget.tsx` enable widget JSX automatically). You can also use `DataSource` builders (`calendar`, `reminders`, `weather`, `health`, `location`, `battery`, `network`, `contacts`, `clipboard`, `deviceInfo`, `storage`, `keychain`, `appGroup`, `fetch`, `static`, `timer`) and `validateWidgetSpec`.

For different sizes, pass `small`, `medium`, `large`, and `containerBackground` on `spec` (or `families`: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`). A size without its own node uses `content`. The full list is in [extension.widget.set](../reference/extension.md#extension.widget.set).

## Limits

- At most 500 nodes, 24 levels deep, 256 KB of layout and 10 images per widget. Larger layouts fail with `invalid-input`.
- A refresh script runs about every `minutes` (at least 15). iOS decides the real time, often later.
- The widget changes only when a script calls `set`. Use a `date` node for clocks and countdowns: it updates by itself.
- Button and refresh scripts have no window. Notifications, files, calendar and other quiet methods work; `ui.*`, pickers and haptics do not.

## What can go wrong

- The widget says it has nothing to show: run `show.py` once, then edit the widget and choose `water` again.
- Nothing happens on tap: the button's `script` path must point at an existing file, relative to Cove's folder. Try `python3 water/add.py` in the terminal to see errors.
- `invalid-input`: the id has characters other than letters, digits, `.`, `_` and `-`, or the layout breaks a limit above. The message says which.

## Next steps

- Multi-size dashboard & one-file examples: see `dashboard.widget.tsx` (gradients, `Gauge`, `BarChart`, `small` + `medium` layouts), `widget_counter.py`, `water_widget.tsx`, and `countdown.mjs` (Live Activity) in the `cove-sdk` folder of Cove's Examples.
- Build a full-screen interactive app alongside your widget: see [Interactive React Web Apps](web-apps.md).
- List and remove widgets: [extension.widget.list](../reference/extension.md#extension.widget.list) and [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Remind yourself to drink with a daily notification: see [Your day in one morning notification](morning-agenda.md).
- More about running without a window: [Concepts](../concepts.md).

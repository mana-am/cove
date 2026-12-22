# വെള്ളക്കണക്ക് രേഖപ്പെടുത്താൻ ബട്ടണുള്ള വിഡ്ജറ്റ്

`extension.widget.set` ഉപയോഗിച്ച് സ്ക്രിപ്റ്റ് വിഡ്ജറ്റിന്റെ ലേഔട്ട് നൽകുന്നു. വിഡ്ജറ്റ് അത് ഹോം സ്ക്രീനിൽ കാണിക്കും. ബട്ടൺ അമർത്തുമ്പോൾ മറ്റൊരു സ്ക്രിപ്റ്റ് ഗ്ലാസിന്റെ എണ്ണം കൂട്ടി വിഡ്ജറ്റ് പുതുക്കും. ഇതിനായി Cove തുറക്കേണ്ടതില്ല.

## ഉണ്ടാക്കാൻ പോകുന്ന വിഡ്ജറ്റ്

ഒരു ചെറിയ വിഡ്ജറ്റിൽ വെള്ളത്തുള്ളി, “8-ൽ 5 ഗ്ലാസ്”, പുരോഗതി ബാർ, “+1 ഗ്ലാസ്” ബട്ടൺ എന്നിവയുണ്ടാകും. ഓരോ ടാപ്പിലും ഒരു ഗ്ലാസ് കൂടും. എല്ലാ ദിവസവും കണക്ക് വീണ്ടും പൂജ്യത്തിൽ തുടങ്ങും.

## വേണ്ടത്

- iPhone-ലോ iPad-ലോ Cove. വിഡ്ജറ്റുകൾക്ക് അനുമതി ആവശ്യമില്ല.
- Cove-ന്റെ ഫോൾഡറിലെ `water` എന്ന ഫോൾഡറിൽ മൂന്ന് ചെറിയ ഫയലുകൾ (On My iPhone › Cove › water).

## സ്ക്രിപ്റ്റ് വിഡ്ജറ്റുകൾ എങ്ങനെ പ്രവർത്തിക്കുന്നു?

- സ്റ്റാക്കുകൾ, ടെക്സ്റ്റ്, ചിഹ്നങ്ങൾ, പുരോഗതി ബാർ, ബട്ടണുകൾ എന്നിവയുള്ള ലേഔട്ട് സ്ക്രിപ്റ്റ് അയയ്ക്കുന്നു. Cove അത് സൂക്ഷിക്കും. “Cove Script” വിഡ്ജറ്റ് അത് കാണിക്കും.
- സ്ക്രിപ്റ്റ് വീണ്ടും `set` വിളിക്കുന്നതുവരെ വിഡ്ജറ്റ് അവസാനമായി ലഭിച്ച ലേഔട്ട് കാണിക്കും.
- ബട്ടണിൽ ഒരു സ്ക്രിപ്റ്റിന്റെ പേര് നൽകാം. ടാപ്പ് ചെയ്താൽ സ്ക്രിപ്റ്റ് പശ്ചാത്തലത്തിൽ പ്രവർത്തിക്കും. തുടർന്ന് വിഡ്ജറ്റ് പുതുക്കും.
- ബട്ടൺ വഴി പ്രവർത്തിക്കുന്ന സ്ക്രിപ്റ്റുകൾക്ക് സ്ക്രീനിൽ ഒന്നും കാണിക്കാനാവില്ല. ഡയലോഗുകൾ, തിരഞ്ഞെടുക്കാനുള്ള നിയന്ത്രണങ്ങൾ, Cove തുറന്നിരിക്കേണ്ട മറ്റു മെതേഡുകൾ എന്നിവയ്ക്ക് `needs-foreground` ലഭിക്കും.

<a id="in-python"></a>

## Python സ്ക്രിപ്റ്റുകൾ

`water/water.py` കണക്ക് സൂക്ഷിക്കുകയും വിഡ്ജറ്റ് വരയ്ക്കുകയും ചെയ്യുന്നു.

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

ബട്ടൺ പ്രവർത്തിപ്പിക്കുന്നത് `water/add.py` ആണ്.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` കണക്ക് കൂട്ടാതെ വിഡ്ജറ്റ് വരയ്ക്കുന്നു. വിഡ്ജറ്റ് ഉണ്ടാക്കാൻ ഇത് ഒരിക്കൽ പ്രവർത്തിപ്പിക്കുക. മുകളിൽ നൽകിയ `refresh` ഏകദേശം ഓരോ മണിക്കൂറിലും ഇത് പ്രവർത്തിപ്പിക്കും. പുതിയ ദിവസം കണക്ക് പൂജ്യത്തിൽ തുടങ്ങും.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node സ്ക്രിപ്റ്റുകൾ

`water/water.mjs`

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

`water/add.mjs`

```js
import { load, save, show } from './water.mjs';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.mjs`

```js
import { load, show } from './water.mjs';

await show(load());
```

<a id="in-tsx"></a>

## JSX ഉപയോഗിക്കുന്ന TypeScript സ്ക്രിപ്റ്റുകൾ

`.tsx` ഫയലിൽ JSX ആയി ലേഔട്ട് എഴുതാം. `VStack`, `Symbol`, `Text`, `Progress`, `Button` തുടങ്ങിയവ `cove`-ൽനിന്ന് ലഭിക്കും. ഓരോന്നും മുകളിലെ അതേ നോഡ് ഉണ്ടാക്കും. ഉദാഹരണത്തിന് `<Text size={18}>Hi</Text>` എന്നത് `{ type: 'text', text: 'Hi', size: 18 }` ആണ്. അവയുടെ പ്രോപ്പുകൾ എഡിറ്റർ പൂരിപ്പിക്കുകയും പിശകുകൾ കാണിക്കുകയും ചെയ്യും.

`water/water.tsx`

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

`water/add.ts`

```ts
import { load, save, show } from './water.tsx';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.ts`

```ts
import { load, show } from './water.tsx';

await show(load());
```

ഇവിടെ JSX പ്രവർത്തിക്കുന്ന രീതി

- ആദ്യ വരിയായ `/** @jsxImportSource cove */` ഈ ഫയലിലെ JSX വിഡ്ജറ്റ് ലേഔട്ട് ഉണ്ടാക്കാനാണെന്ന് TypeScript-നെയും എഡിറ്ററിനെയും അറിയിക്കുന്നു. ഈ വരിയില്ലെങ്കിലും `cove` ഇമ്പോർട്ട് ചെയ്യുകയും React പരാമർശിക്കാതിരിക്കുകയും ചെയ്യുന്ന `.tsx` ഫയൽ Cove പ്രവർത്തിപ്പിക്കും. എഡിറ്റർ പിശകുകൾ കാണിക്കും. ഒരു ഫോൾഡർ മുഴുവൻ സജ്ജമാക്കാൻ അതിന്റെ `tsconfig.json`-ൽ `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` ചേർക്കുക.
- `<Text>`-നുള്ളിൽ നൽകുന്നതാണ് അത് കാണിക്കുന്ന ടെക്സ്റ്റ്. `<Button>` അല്ലെങ്കിൽ `<Link>`-നുള്ളിലെ ടെക്സ്റ്റാണ് തലക്കെട്ട്. മറ്റു ചൈൽഡ് ഘടകങ്ങൾ അതിന്റെ രൂപം നിശ്ചയിക്കും.
- സ്റ്റാക്കിലെ ടെക്സ്റ്റ് ഒരു ടെക്സ്റ്റ് നോഡായി മാറും. `null`, `false`, `undefined` എന്നിവ ഒഴിവാക്കും. അതുകൊണ്ട് `{done && <Text>Done</Text>}` പ്രവർത്തിക്കും. `map`-ൽനിന്നുള്ള ലിസ്റ്റുകൾ ഒരൊറ്റ തലത്തിലാക്കും.
- സ്വന്തമായി നോഡ് നൽകുന്ന ഫങ്ഷനുകൾ കോംപണന്റുകളാക്കാം. ഉദാഹരണം `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX-ഉം ഒബ്ജക്റ്റുകളും ഒരുമിച്ച് ഉപയോഗിക്കാം. ചൈൽഡ് ഘടകം `{ type: 'divider' }` ആകാം. JSX ഇല്ലാത്ത `.mjs` ഫയലിൽ `Text({ children: 'Hi' })` എന്നതുപോലെ കോംപണന്റുകൾ വിളിക്കുക.
- JavaScript-ന്റെ സ്വന്തം `Date` ഉപയോഗിക്കാൻ കഴിയുന്ന വിധത്തിൽ `date` നോഡിനെ `DateText` എന്നു വിളിക്കുന്നു. `Symbol` ആ ഫയലിൽ JavaScript-ന്റെ സ്വന്തം `Symbol` മറയ്ക്കും. രണ്ടും വേണമെങ്കിൽ മറ്റൊരു പേരിൽ ഇമ്പോർട്ട് ചെയ്യുക. ഉദാഹരണം `import { Symbol as Icon } from 'cove'`.

## ഹോം സ്ക്രീനിൽ ചേർക്കുക

1. Cove-ൽ `water/show.py` (അല്ലെങ്കിൽ `water/show.mjs`, `water/show.ts`) ഒരിക്കൽ പ്രവർത്തിപ്പിക്കുക. Run ടാപ്പ് ചെയ്യുകയോ Cove ഫോൾഡറിൽനിന്ന് ടെർമിനലിൽ `python3 water/show.py` നൽകുകയോ ചെയ്യാം.
2. ഹോം സ്ക്രീനിൽ തൊട്ടുപിടിച്ച് Edit ടാപ്പ് ചെയ്യുക. പിന്നെ Add Widget തിരഞ്ഞെടുക്കുക. Cove കണ്ടെത്തി **Cove Script** തിരഞ്ഞെടുക്കുക. ചെറിയ വലുപ്പം തിരഞ്ഞെടുത്ത് ചേർക്കുക.
3. പുതിയ വിഡ്ജറ്റ് തൊട്ടുപിടിച്ച് Edit Widget ടാപ്പ് ചെയ്യുക. **water** തിരഞ്ഞെടുക്കുക.
4. “+1 glass” ടാപ്പ് ചെയ്യുക. അൽപ്പസമയത്തിനുള്ളിൽ എണ്ണം കൂടും.

ലേഔട്ടിലെ സ്ക്രിപ്റ്റ് പാത്തുകൾ (ബട്ടണിന്റെ `script`, `refresh`) Cove-ന്റെ ഫോൾഡറിൽനിന്നുള്ള ആപേക്ഷിക പാത്തോ പൂർണ പാത്തോ ആവാം.

## ലേഔട്ടിന്റെ അടിസ്ഥാനങ്ങൾ

നോഡ് എന്നത് `{"type": ..., ...}` ആണ്. സ്റ്റാക്കുകൾക്ക് `children` ഉണ്ടായിരിക്കും. തരങ്ങൾ ഇവയാണ്: `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbol-ന്റെ പേര്), `image` (ഫയൽ പാത്ത്, Cove ചിത്രം പകർത്തി ചെറുതാക്കും), `spacer`, `divider`, `date` (തത്സമയ കൗണ്ട്ഡൗൺ അല്ലെങ്കിൽ ആപേക്ഷിക സമയം), `gauge`, `progress`, `button`, `link`. എല്ലാ നോഡുകൾക്കും `padding`, `frame`, `background`, `cornerRadius`, `opacity`, `foreground` എന്നിവ നൽകാം. നിറങ്ങൾ `#RRGGBB` ആകാം. `blue`, `secondary`, `accent` പോലുള്ള പേരുകളും ഉപയോഗിക്കാം. നിറങ്ങളുടെ ലിസ്റ്റ് നൽകിയാൽ ഗ്രേഡിയന്റ് കിട്ടും.

JSX-ൽ അതേ പ്രോപ്പുകളുള്ള കോംപണന്റുകളാണ് ഈ തരങ്ങൾ. അവ `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date`-ന്), `Gauge`, `Progress`, `Button`, `Link` എന്നിവയാണ്.

വലുപ്പം അനുസരിച്ച് ലേഔട്ട് നൽകാൻ `families` ഉപയോഗിക്കുക. ഉദാഹരണം `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. സ്വന്തം നോഡ് നൽകിയിട്ടില്ലാത്ത വലുപ്പം `content` ഉപയോഗിക്കും. പൂർണ ലിസ്റ്റ് [extension.widget.set](../reference/extension.md#extension.widget.set)-ലുണ്ട്.

## പരിധികൾ

- ഓരോ വിഡ്ജറ്റിനും പരമാവധി 500 നോഡുകൾ, 24 തലങ്ങൾ, 256 KB ലേഔട്ട്, 10 ചിത്രങ്ങൾ എന്നിവ അനുവദിക്കും. പരിധി കടന്നാൽ `invalid-input` ലഭിക്കും.
- റിഫ്രഷ് സ്ക്രിപ്റ്റ് ഏകദേശം ഓരോ `minutes` മിനിറ്റിലും പ്രവർത്തിക്കും (കുറഞ്ഞത് 15). കൃത്യസമയം iOS തീരുമാനിക്കും. പലപ്പോഴും കൂടുതൽ വൈകും.
- സ്ക്രിപ്റ്റ് `set` വിളിക്കുമ്പോഴാണ് വിഡ്ജറ്റ് മാറുക. ക്ലോക്കിനും കൗണ്ട്ഡൗണിനും തനിയെ പുതുക്കുന്ന `date` നോഡ് ഉപയോഗിക്കുക.
- ബട്ടൺ, റിഫ്രഷ് സ്ക്രിപ്റ്റുകൾക്ക് വിൻഡോ ഇല്ല. അറിയിപ്പുകൾ, ഫയലുകൾ, കലണ്ടർ തുടങ്ങിയവ പ്രവർത്തിക്കും. `ui.*`, തിരഞ്ഞെടുക്കാനുള്ള നിയന്ത്രണങ്ങൾ, ഹാപ്റ്റിക്സ് എന്നിവ ലഭ്യമല്ല.

## പ്രശ്നങ്ങൾ പരിഹരിക്കാം

- വിഡ്ജറ്റ് കാണിക്കാൻ ഒന്നുമില്ലെന്ന് പറഞ്ഞാൽ `show.py` ഒരിക്കൽ പ്രവർത്തിപ്പിക്കുക. പിന്നെ വിഡ്ജറ്റ് എഡിറ്റ് ചെയ്ത് `water` വീണ്ടും തിരഞ്ഞെടുക്കുക.
- ടാപ്പ് ചെയ്തിട്ടും ഒന്നും സംഭവിച്ചില്ലെങ്കിൽ ബട്ടണിന്റെ `script` പാത്ത് Cove-ന്റെ ഫോൾഡറിൽനിന്ന് നിലവിലുള്ള ഫയലിലേക്ക് എത്തുന്നുണ്ടോ എന്ന് നോക്കുക. പിശകുകൾ കാണാൻ ടെർമിനലിൽ `python3 water/add.py` പ്രവർത്തിപ്പിക്കുക.
- `invalid-input` വന്നാൽ ഐഡിയിൽ അക്ഷരങ്ങൾ, അക്കങ്ങൾ, `.`, `_`, `-` എന്നിവയ്ക്കു പുറമേയുള്ള ചിഹ്നമുണ്ടാകാം. ലേഔട്ട് മുകളിലെ പരിധികളിലൊന്ന് ലംഘിച്ചാലും ഈ പിശക് വരും. കൃത്യമായ കാരണം സന്ദേശത്തിൽ കാണാം.

## ഇനി ചെയ്യാവുന്നവ

- ഒറ്റ ഫയൽ പതിപ്പിന് Cove-ന്റെ Examples-ലെ `cove-sdk` ഫോൾഡറിലുള്ള `widget_counter.py` നോക്കുക. അതിലെ +1 ബട്ടൺ അതേ സ്ക്രിപ്റ്റാണ് പ്രവർത്തിപ്പിക്കുന്നത്. അതേ ഫോൾഡറിലെ `water_widget.tsx` ഈ വിഡ്ജറ്റിന്റെ ഒറ്റ TSX ഫയൽ പതിപ്പാണ്. `countdown.mjs` ഒരു ലൈവ് ആക്റ്റിവിറ്റി കാണിക്കും.
- വിഡ്ജറ്റുകൾ ലിസ്റ്റ് ചെയ്യാനും നീക്കാനും [extension.widget.list](../reference/extension.md#extension.widget.list), [extension.widget.remove](../reference/extension.md#extension.widget.remove) എന്നിവ ഉപയോഗിക്കുക.
- വെള്ളം കുടിക്കാൻ ദിവസേന അറിയിപ്പ് നൽകാം. [രാവിലത്തെ ഒരു അറിയിപ്പിൽ ഇന്നത്തെ കാര്യങ്ങൾ](morning-agenda.md) കാണുക.
- വിൻഡോ ഇല്ലാതെ പ്രവർത്തിപ്പിക്കുന്നതിനെക്കുറിച്ച് [അടിസ്ഥാന ആശയങ്ങൾ](../concepts.md) വായിക്കുക.

# ធាតុក្រាហ្វិករាប់កែវទឹកដែលមានប៊ូតុង

ស្គ្រីបកំណត់ប្លង់ធាតុក្រាហ្វិកដោយប្រើ `extension.widget.set`។ ធាតុក្រាហ្វិកបង្ហាញប្លង់នោះលើអេក្រង់ដើម។ ប៊ូតុងរបស់វាដំណើរការស្គ្រីបមួយទៀត ដើម្បីរាប់បន្ថែមមួយកែវ និងបង្ហាញធាតុក្រាហ្វិកឡើងវិញ ដោយមិនបាច់បើក Cove។

## អ្វីដែលអ្នកនឹងបង្កើត

ធាតុក្រាហ្វិកតូចមួយមានរូបដំណក់ទឹក អត្ថបទ «5 កែវ ក្នុងចំណោម 8 កែវ» របារវឌ្ឍនភាព និងប៊ូតុង «+1 កែវ»។ រាល់ពេលប៉ះ វារាប់បន្ថែមមួយកែវ។ ចំនួនចាប់ផ្ដើមពីដើមរាល់ថ្ងៃ។

## អ្វីដែលអ្នកត្រូវការ

- Cove លើ iPhone ឬ iPad។ ធាតុក្រាហ្វិកមិនត្រូវការសិទ្ធិទេ។
- ឯកសារខ្លីបីក្នុងថត `water` ដែលស្ថិតក្នុងថត Cove (On My iPhone › Cove › water)។

## របៀបដែលធាតុក្រាហ្វិកស្គ្រីបដំណើរការ

- ស្គ្រីបផ្ញើប្លង់ដែលមានក្រុមធាតុ អត្ថបទ និមិត្តសញ្ញា របារវឌ្ឍនភាព និងប៊ូតុង។ Cove រក្សាទុកប្លង់ ហើយធាតុក្រាហ្វិក «Cove Script» បង្ហាញវា។
- ធាតុក្រាហ្វិកបង្ហាញប្លង់ចុងក្រោយរហូតដល់មានស្គ្រីបហៅ `set` ម្ដងទៀត។ ការបង្ហាញប្លង់មិនចាំបាច់ដំណើរការស្គ្រីបទេ។
- ប៊ូតុងកំណត់ថាត្រូវដំណើរការស្គ្រីបមួយណា។ ពេលប៉ះ ស្គ្រីបនោះដំណើរការនៅផ្ទៃខាងក្រោយ រួចធាតុក្រាហ្វិកបង្ហាញឡើងវិញ។
- ស្គ្រីបដែលដំណើរការពីប៊ូតុងមិនអាចបង្ហាញអ្វីលើអេក្រង់ទេ។ ប្រអប់សន្ទនា ឧបករណ៍ជ្រើសរើស និងមេតូដដទៃដែលតម្រូវឱ្យបើក Cove នឹងបញ្ចេញ `needs-foreground`។

<a id="in-python"></a>

## ស្គ្រីប Python

`water/water.py` រក្សាចំនួនកែវ និងបង្ហាញធាតុក្រាហ្វិក។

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

ប៊ូតុងដំណើរការ `water/add.py`។

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` បង្ហាញធាតុក្រាហ្វិកដោយមិនបន្ថែមចំនួន។ ដំណើរការវាម្ដងដើម្បីបង្កើតធាតុក្រាហ្វិក។ `refresh` ខាងលើក៏ដំណើរការវាប្រហែលរាល់ម៉ោង ដើម្បីឱ្យថ្ងៃថ្មីចាប់ផ្ដើមពីសូន្យ។

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## ស្គ្រីប Node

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

## ស្គ្រីប TypeScript ជាមួយ JSX

ក្នុងឯកសារ `.tsx` អ្នកអាចសរសេរប្លង់ជា JSX។ `VStack`, `Symbol`, `Text`, `Progress`, `Button` និងសមាសភាគផ្សេងទៀតមកពី `cove`។ សមាសភាគនីមួយៗបង្កើតថ្នាំងដូចខាងលើ។ `<Text size={18}>Hi</Text>` ស្មើនឹង `{ type: 'text', text: 'Hi', size: 18 }`។ កម្មវិធីកែកូដបំពេញ props ដោយស្វ័យប្រវត្តិ និងសម្គាល់កំហុស។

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

របៀបប្រើ JSX នៅទីនេះ

- បន្ទាត់ដំបូង `/** @jsxImportSource cove */` ប្រាប់ TypeScript និងកម្មវិធីកែកូដថា JSX ក្នុងឯកសារនេះបង្កើតប្លង់ធាតុក្រាហ្វិក។ បើគ្មានបន្ទាត់នេះ Cove នៅតែអាចដំណើរការឯកសារ `.tsx` ដែលនាំចូល `cove` ហើយមិនប្រើ React ប៉ុន្តែកម្មវិធីកែកូដនឹងបង្ហាញកំហុស។ សម្រាប់ថតទាំងមូល សូមដាក់ `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` ក្នុង `tsconfig.json`។
- អត្ថបទក្នុង `<Text>` ជាខ្លឹមសាររបស់វា។ អត្ថបទក្នុង `<Button>` ឬ `<Link>` ជាចំណងជើង។ ធាតុកូនផ្សេងទៀតកំណត់រូបរាងរបស់វា។
- អត្ថបទក្នុងក្រុមក្លាយជាថ្នាំងអត្ថបទ។ តម្លៃ `null`, `false` និង `undefined` ត្រូវបានរំលង ដូច្នេះ `{done && <Text>Done</Text>}` អាចប្រើបាន។ បញ្ជីពី `map` ត្រូវបានបញ្ចូលគ្នាជាបញ្ជីតែមួយជាន់។
- សមាសភាគដែលអ្នកបង្កើតផ្ទាល់ជាអនុគមន៍ដែលផ្ដល់ថ្នាំងមកវិញ ដូចជា `function Drop() { return <Symbol name="drop.fill" />; }`។
- អាចលាយ JSX ជាមួយ object បាន។ ធាតុកូនអាចជា `{ type: 'divider' }`។ ក្នុងឯកសារ `.mjs` ដែលគ្មាន JSX សូមហៅសមាសភាគដោយផ្ទាល់ ដូចជា `Text({ children: 'Hi' })`។
- ថ្នាំង `date` ប្រើឈ្មោះ `DateText` ដើម្បីឱ្យ `Date` របស់ JavaScript នៅតែប្រើបាន។ `Symbol` បាំងឈ្មោះ `Symbol` របស់ JavaScript ក្នុងឯកសារនោះ។ បើត្រូវការទាំងពីរ សូមនាំចូលដោយប្រើឈ្មោះផ្សេង ដូចជា `import { Symbol as Icon } from 'cove'`។

## ដាក់លើអេក្រង់ដើម

1. ដំណើរការ `water/show.py` (ឬ `water/show.mjs`, `water/show.ts`) ម្ដងក្នុង Cove។ ប៉ះ Run ឬវាយ `python3 water/show.py` ក្នុងស្ថានីយពីថត Cove។
2. ប៉ះអេក្រង់ដើមឱ្យជាប់ រួចប៉ះ Edit ហើយប៉ះ Add Widget។ ស្វែងរក Cove រួចជ្រើស **Cove Script**។ ជ្រើសទំហំតូច ហើយបន្ថែមវា។
3. ប៉ះធាតុក្រាហ្វិកថ្មីឱ្យជាប់ រួចប៉ះ Edit Widget។ ជ្រើស **water**។
4. ប៉ះ «+1 glass»។ ចំនួននឹងកើនឡើងបន្តិចក្រោយមក។

ផ្លូវស្គ្រីបក្នុងប្លង់ (`script` របស់ប៊ូតុង និង `refresh`) អាចជាផ្លូវដែលគិតចាប់ពីថត Cove ឬជាផ្លូវពេញ។

## មូលដ្ឋាននៃប្លង់

ថ្នាំងមានទម្រង់ `{"type": ..., ...}`។ ថ្នាំងជាក្រុមមាន `children`។ ប្រភេទមាន `vstack`, `hstack`, `zstack`, `text`, `symbol` (ឈ្មោះ SF Symbol), `image` (ផ្លូវឯកសារដែល Cove ចម្លង និងបង្រួមទំហំ), `spacer`, `divider`, `date` (ការរាប់ថយក្រោយផ្ទាល់ ឬពេលវេលាធៀបនឹងបច្ចុប្បន្ន), `gauge`, `progress`, `button` និង `link`។ ថ្នាំងទាំងអស់ទទួល `padding`, `frame`, `background`, `cornerRadius`, `opacity` និង `foreground`។ ពណ៌អាចកំណត់ជា `#RRGGBB` ឬជាឈ្មោះដូចជា `blue`, `secondary` ឬ `accent`។ បញ្ជីពណ៌បង្កើតការដេញពណ៌។

ក្នុង JSX ប្រភេទទាំងនេះជាសមាសភាគដែលទទួល props ដូចគ្នា គឺ `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (សម្រាប់ `date`), `Gauge`, `Progress`, `Button` និង `Link`។

សម្រាប់ទំហំផ្សេងៗ សូមកំណត់ `families` ដូចជា `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`។ ទំហំដែលគ្មានថ្នាំងផ្ទាល់ខ្លួនប្រើ `content`។ មើលបញ្ជីពេញក្នុង [extension.widget.set](../reference/extension.md#extension.widget.set)។

## ដែនកំណត់

- ធាតុក្រាហ្វិកមួយអាចមានថ្នាំងច្រើនបំផុត 500 ថ្នាំង ជម្រៅ 24 ជាន់ ប្លង់ 256 KB និងរូបភាព 10។ បើលើសដែនកំណត់ វាបញ្ចេញ `invalid-input`។
- ស្គ្រីបធ្វើបច្ចុប្បន្នភាពដំណើរការប្រហែលរាល់ `minutes` នាទី (យ៉ាងតិច 15)។ iOS ជាអ្នកកំណត់ពេលជាក់ស្ដែង ដែលច្រើនតែយឺតជាងពេលដែលបានកំណត់។
- ធាតុក្រាហ្វិកផ្លាស់ប្ដូរតែពេលស្គ្រីបហៅ `set`។ សម្រាប់នាឡិកា និងការរាប់ថយក្រោយ សូមប្រើថ្នាំង `date` ដែលធ្វើបច្ចុប្បន្នភាពដោយខ្លួនឯង។
- ស្គ្រីបពីប៊ូតុង និងស្គ្រីបធ្វើបច្ចុប្បន្នភាពដំណើរការដោយគ្មានផ្ទាំងបង្ហាញ។ ការជូនដំណឹង ឯកសារ ប្រតិទិន និងមេតូដដទៃដែលមិនត្រូវការអន្តរកម្មអាចប្រើបាន។ `ui.*` ឧបករណ៍ជ្រើសរើស និងរំញ័រឆ្លើយតបមិនអាចប្រើបានទេ។

## បញ្ហាដែលអាចកើតឡើង

- បើធាតុក្រាហ្វិកប្រាប់ថាគ្មានអ្វីត្រូវបង្ហាញ សូមដំណើរការ `show.py` ម្ដង រួចកែធាតុក្រាហ្វិក ហើយជ្រើស `water` ម្ដងទៀត។
- បើប៉ះហើយគ្មានអ្វីកើតឡើង សូមពិនិត្យថាផ្លូវ `script` របស់ប៊ូតុងចង្អុលទៅឯកសារដែលមានស្រាប់ ដោយគិតចាប់ពីថត Cove។ សាកល្បងដំណើរការ `python3 water/add.py` ក្នុងស្ថានីយដើម្បីមើលកំហុស។
- `invalid-input` កើតឡើងពេលលេខសម្គាល់មានតួអក្សរផ្សេងពីអក្សរ ខ្ទង់លេខ `.`, `_` និង `-` ឬពេលប្លង់លើសដែនកំណត់ខាងលើ។ សារកំហុសប្រាប់ពីមូលហេតុ។

## ជំហានបន្ទាប់

- កំណែឯកសារតែមួយមានក្នុងថត `cove-sdk` នៃ Examples ក្នុង Cove។ `widget_counter.py` ជាឧបករណ៍រាប់ដែលប៊ូតុង +1 ដំណើរការស្គ្រីបដដែល។ `water_widget.tsx` ជាធាតុក្រាហ្វិកនេះក្នុងឯកសារ TSX តែមួយ។ `countdown.mjs` បង្ហាញ Live Activity។
- មើលបញ្ជី និងលុបធាតុក្រាហ្វិកតាម [extension.widget.list](../reference/extension.md#extension.widget.list) និង [extension.widget.remove](../reference/extension.md#extension.widget.remove)។
- កំណត់ការជូនដំណឹងរាល់ថ្ងៃដើម្បីរំលឹកខ្លួនឯងឱ្យផឹកទឹក។ មើល [កាលវិភាគថ្ងៃនេះក្នុងការជូនដំណឹងពេលព្រឹកតែមួយ](morning-agenda.md)។
- ស្វែងយល់បន្ថែមអំពីការដំណើរការដោយគ្មានផ្ទាំងបង្ហាញក្នុង [គោលគំនិត](../concepts.md)។

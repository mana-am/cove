# බොත්තමක් සහිත ජල විජට්ටුවක්

ස්ක්‍රිප්ටයක් `extension.widget.set` සමඟ විජට්ටුවක පිරිසැලසුම විස්තර කරයි; විජට්ටුව එය මුල් තිරයේ පෙන්වන අතර, එහි බොත්තම Cove විවෘත නොකර වීදුරුවක් ගණන් කර විජට්ටුව නැවත අඳින වෙනත් ස්ක්‍රිප්ටයක් ධාවනය කරයි.

## ඔබ සාදන දේ

කුඩා විජට්ටුවක්: බිංදුවක්, "වීදුරු 8 න් 5 ක්", ප්‍රගති තීරුවක් සහ "+1 glass" බොත්තමක්. සෑම තට්ටු කිරීමකින්ම වීදුරුවක් එකතු වේ. ගණන් කිරීම සෑම දිනකම නැවත ආරම්භ වේ.

## ඔබට අවශ්‍ය දේ

- iPhone හෝ iPad මත Cove. අවසර අවශ්‍ය නොවේ: විජට්ටු සඳහා කිසිවක් අවශ්‍ය නැත.
- Cove හි ෆෝල්ඩරයේ `water` ෆෝල්ඩරයක කෙටි ගොනු තුනක් (On My iPhone › Cove › water).

## ස්ක්‍රිප්ට් විජට්ටු ක්‍රියා කරන ආකාරය

- ඔබේ ස්ක්‍රිප්ටය පිරිසැලසුමක් යවයි: stacks, text, symbols, ප්‍රගති තීරුවක්, බොත්තම්. Cove එය ගබඩා කරන අතර "Cove Script" විජට්ටුව එය අඳියි.
- විජට්ටුව තමන් විසින්ම ඇඳීමට ඔබේ ස්ක්‍රිප්ටය ධාවනය නොකරයි. ස්ක්‍රිප්ටයක් නැවත `set` ඇමතුමක් කරන තුරු එය අවසන් පිරිසැලසුම පෙන්වයි.
- බොත්තමක් ස්ක්‍රිප්ටයක් නම් කරයි. එය තට්ටු කිරීමෙන් එම ස්ක්‍රිප්ටය පසුබිමේ ධාවනය වන අතර, පසුව විජට්ටුව නැවත අඳිනු ලැබේ.
- බොත්තමකින් ධාවනය වන ස්ක්‍රිප්ට් වලට තිරය මත කිසිවක් පෙන්විය නොහැක: dialogs, pickers සහ අනෙකුත් Cove-open-only ක්‍රම `needs-foreground` සමඟ අසාර්ථක වේ.

<a id="in-python"></a>

## Python හි ස්ක්‍රිප්ට්

`water/water.py` ගණන තබා ගනී සහ විජට්ටුව අඳියි:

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

`water/add.py` යනු බොත්තම ධාවනය කරන දෙයයි:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` ගණන් කිරීමකින් තොරව විජට්ටුව අඳියි. විජට්ටුව සෑදීමට ඔබ එය එක් වරක් ධාවනය කරයි; ඉහත `refresh` ද සෑම පැයකට වරක් පමණ එය ධාවනය කරයි, එබැවින් නව දිනයක් බිංදුවෙන් ආරම්භ වේ.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node හි ස්ක්‍රිප්ට්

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

## JSX සමඟ TypeScript හි ස්ක්‍රිප්ට්

`.tsx` ගොනුවක ඔබට පිරිසැලසුම JSX ලෙස ලිවිය හැක. `VStack`, `Symbol`, `Text`, `Progress`, `Button` සහ අනෙකුත් ඒවා `cove` වෙතින් පැමිණෙන අතර, සෑම එකක්ම ඉහත ආකාරයේම නෝඩයක් සාදයි: `<Text size={18}>Hi</Text>` යනු `{ type: 'text', text: 'Hi', size: 18 }` වේ. සංස්කාරකය ඒවායේ props සම්පූර්ණ කර වැරදි සලකුණු කරයි.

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

මෙහි JSX ක්‍රියා කරන ආකාරය:

- පළමු පේළිය වන `/** @jsxImportSource cove */`, මෙම ගොනුවේ ඇති JSX විජට් පිරිසැලසුම් සාදන බව TypeScript සහ සංස්කාරකයට පවසයි. එය නොමැතිව වුවද, Cove විසින් `cove` ආයාත කරන සහ React සඳහන් නොකරන `.tsx` ගොනුවක් ධාවනය කරයි, නමුත් සංස්කාරකය දෝෂ පෙන්වයි. සම්පූර්ණ ෆෝල්ඩරයක් සඳහා, එහි `tsconfig.json` හි `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` දමන්න.
- `<Text>` ඇතුළත ඇති පෙළ එහි පෙළයි. `<Button>` හෝ `<Link>` ඇතුළත ඇති පෙළ එහි මාතෘකාවයි; අනෙකුත් children එය පෙනෙන ආකාරයයි.
- stack එකක ඇති පෙළ පෙළ නෝඩයක් බවට පත්වේ. `null`, `false` සහ `undefined` ඉවත් කරනු ලැබේ, එබැවින් `{done && <Text>Done</Text>}` ක්‍රියා කරයි. `map` වෙතින් ලැබෙන ලැයිස්තු සමතලා (flattened) කරනු ලැබේ.
- ඔබේම සංරචක යනු නෝඩයක් ආපසු ලබා දෙන ශ්‍රිත වේ: `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX සහ objects මිශ්‍ර වේ: child එකක් `{ type: 'divider' }` විය හැක. JSX නොමැති `.mjs` ගොනුවක, සංරචක අමතන්න: `Text({ children: 'Hi' })`.
- `date` නෝඩය `DateText` වේ, එවිට JavaScript හිම `Date` තවමත් ක්‍රියා කරයි. `Symbol` එම ගොනුවේ JavaScript හිම `Symbol` සඟවයි; ඔබට දෙකම අවශ්‍ය නම් එය වෙනත් නමකින් ආයාත කරන්න: `import { Symbol as Icon } from 'cove'`.

## එය මුල් තිරයේ තබන්න

1. Cove හි `water/show.py` (හෝ `water/show.mjs`, `water/show.ts`) එක් වරක් ධාවනය කරන්න: Run තට්ටු කරන්න, නැතහොත් Cove හි ෆෝල්ඩරයෙන් ටර්මිනලයේ `python3 water/show.py` ටයිප් කරන්න.
2. මුල් තිරය ස්පර්ශ කර අල්ලාගෙන සිට, Edit තට්ටු කර, පසුව Add Widget තට්ටු කරන්න. Cove සොයා **Cove Script** තෝරන්න. කුඩා ප්‍රමාණය තෝරා එය එක් කරන්න.
3. නව විජට්ටුව ස්පර්ශ කර අල්ලාගෙන සිට Edit Widget තට්ටු කරන්න. **water** තෝරන්න.
4. "+1 glass" තට්ටු කරන්න. මොහොතකට පසු අංකය ඉහළ යයි.

පිරිසැලසුමක ඇති ස්ක්‍රිප්ට් මාර්ග (බොත්තමක `script`, `refresh`) Cove හි ෆෝල්ඩරයට සාපේක්ෂව හෝ නිරපේක්ෂ (absolute) වේ.

## පිරිසැලසුම් මූලික කරුණු

නෝඩයක් යනු stacks සඳහා `children` සහිත `{"type": ..., ...}` වේ. වර්ග: `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbol නමක්), `image` (ගොනු මාර්ගයක්; Cove එය පිටපත් කර කුඩා කරයි), `spacer`, `divider`, `date` (සජීවී ගණන් කිරීමක් හෝ සාපේක්ෂ වේලාවක්), `gauge`, `progress`, `button` සහ `link`. සෑම නෝඩයක්ම `padding`, `frame`, `background`, `cornerRadius`, `opacity` සහ `foreground` ලබා ගනී. වර්ණ `#RRGGBB` හෝ `blue`, `secondary` හෝ `accent` වැනි නම් වේ; වර්ණ ලැයිස්තුවක් gradient එකකි.

JSX හි වර්ග යනු එම props සහිත සංරචක වේ: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date` සඳහා), `Gauge`, `Progress`, `Button` සහ `Link`.

විවිධ ප්‍රමාණ සඳහා `families` දෙන්න: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. තමන්ගේම නෝඩයක් නොමැති ප්‍රමාණයක් `content` භාවිතා කරයි. සම්පූර්ණ ලැයිස්තුව [extension.widget.set](../reference/extension.md#extension.widget.set) හි ඇත.

## සීමාවන්

- විජට්ටුවකට උපරිම නෝඩ් 500 ක්, මට්ටම් 24 ක් ගැඹුරට, පිරිසැලසුම 256 KB ක් සහ රූප 10 ක්. විශාල පිරිසැලසුම් `invalid-input` සමඟ අසාර්ථක වේ.
- refresh ස්ක්‍රිප්ටයක් සෑම `minutes` (අවම වශයෙන් 15) කට වරක් පමණ ධාවනය වේ. සැබෑ වේලාව iOS තීරණය කරයි, බොහෝ විට පසුව.
- විජට්ටුව වෙනස් වන්නේ ස්ක්‍රිප්ටයක් `set` ඇමතූ විට පමණි. ඔරලෝසු සහ ගණන් කිරීම් සඳහා `date` නෝඩයක් භාවිතා කරන්න: එය තනිවම යාවත්කාලීන වේ.
- බොත්තම් සහ refresh ස්ක්‍රිප්ට් වලට කවුළුවක් නැත. Notifications, ගොනු, දින දර්ශනය සහ අනෙකුත් නිහඬ ක්‍රම ක්‍රියා කරයි; `ui.*`, pickers සහ haptics ක්‍රියා නොකරයි.

## වැරදිය හැකි දේ

- විජට්ටුව පෙන්වීමට කිසිවක් නැති බව පවසයි: `show.py` එක් වරක් ධාවනය කරන්න, ඉන්පසු විජට්ටුව සංස්කරණය කර නැවත `water` තෝරන්න.
- තට්ටු කළ විට කිසිවක් සිදු නොවේ: බොත්තමේ `script` මාර්ගය Cove හි ෆෝල්ඩරයට සාපේක්ෂව පවතින ගොනුවක් වෙත යොමු විය යුතුය. දෝෂ බැලීමට ටර්මිනලයේ `python3 water/add.py` උත්සාහ කරන්න.
- `invalid-input`: id හි අකුරු, ඉලක්කම්, `.`, `_` සහ `-` හැර වෙනත් අක්ෂර ඇත, නැතහොත් පිරිසැලසුම ඉහත සීමාවක් බිඳ දමයි. පණිවිඩය කුමක්දැයි පවසයි.

## ඊළඟ පියවර

- එක්-ගොනු අනුවාදයක්: Cove හි Examples හි `cove-sdk` ෆෝල්ඩරයේ `widget_counter.py`, එහි +1 බොත්තම එම ස්ක්‍රිප්ටයම ධාවනය කරන කවුන්ටරයකි; එහි ඇති `water_widget.tsx` යනු එක් TSX ගොනුවක ඇති මෙම විජට්ටුවයි. `countdown.mjs` සජීවී ක්‍රියාකාරකමක් පෙන්වයි.
- විජට්ටු ලැයිස්තුගත කර ඉවත් කරන්න: [extension.widget.list](../reference/extension.md#extension.widget.list) සහ [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- දෛනික දැනුම්දීමක් සමඟ පානය කිරීමට ඔබටම මතක් කරන්න: [එක් උදෑසන දැනුම්දීමකින් ඔබේ දවස](morning-agenda.md) බලන්න.
- කවුළුවක් නොමැතිව ධාවනය කිරීම පිළිබඳ වැඩි විස්තර: [සංකල්ප](../concepts.md).

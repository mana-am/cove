# አዝራር ያለው የውሃ መከታተያ ዊጄት

አንድ ስክሪፕት የዊጄቱን አቀማመጥ በ`extension.widget.set` ይገልጻል። ዊጄቱ በመነሻ ማያ ገጽ ላይ ይታያል። አዝራሩን ሲነኩ Cove ሳይከፈት ሌላ ስክሪፕት ይሄዳል፣ አንድ ብርጭቆ ይቆጥራል፣ ዊጄቱንም ያድሳል።

## የሚሠሩት

የውሃ ጠብታ፣ “ከ8 ብርጭቆ 5” የሚል ጽሑፍ፣ የሂደት አሞሌና “+1 glass” (አንድ ብርጭቆ ጨምር) የሚል አዝራር ያለው ትንሽ ዊጄት። አዝራሩን በነኩ ቁጥር አንድ ብርጭቆ ይጨመራል። ቆጠራው በየቀኑ እንደገና ይጀምራል።

## የሚያስፈልግዎት

- Cove በiPhone ወይም iPad ላይ። ዊጄቶች ፈቃድ አይጠይቁም።
- በCove አቃፊ ውስጥ `water` በሚባል አቃፊ የሚቀመጡ ሦስት አጫጭር ፋይሎች (On My iPhone › Cove › water)።

## የስክሪፕት ዊጄቶች እንዴት ይሠራሉ?

- ስክሪፕትዎ የተደረደሩ ክፍሎችን፣ ጽሑፍን፣ ምልክቶችን፣ የሂደት አሞሌንና አዝራሮችን የሚይዝ አቀማመጥ ይልካል። Cove ያስቀምጠዋል፣ “Cove Script” ዊጄትም ያሳየዋል።
- ዊጄቱ ራሱን ለማሳየት ስክሪፕቱን አያስኬድም። ስክሪፕት `set`ን እንደገና እስኪጠራ ድረስ የመጨረሻውን አቀማመጥ ያሳያል።
- እያንዳንዱ አዝራር የሚያስኬደውን ስክሪፕት ይጠቁማል። አዝራሩን ሲነኩ ስክሪፕቱ ከበስተጀርባ ይሄዳል፣ ዊጄቱም ይታደሳል።
- በአዝራር የሚነሱ ስክሪፕቶች ማያ ገጽ ላይ ምንም ማሳየት አይችሉም። መገናኛ ሳጥኖች፣ መራጮች እና Cove ክፍት መሆንን የሚጠይቁ ሌሎች ሜቶዶች `needs-foreground` ይመልሳሉ።

<a id="in-python"></a>

## ስክሪፕቶቹ በPython

`water/water.py` ቁጥሩን ያስቀምጣል፣ ዊጄቱንም ያሳያል።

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

አዝራሩ `water/add.py`ን ያስኬዳል።

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` ቁጥሩን ሳይጨምር ዊጄቱን ያሳያል። ዊጄቱን ለመፍጠር አንድ ጊዜ ያስኪዱት። ከላይ ያለው `refresh` በየሰዓቱ ገደማ ያስኬደዋል። ስለዚህ በአዲስ ቀን ቆጠራው ከዜሮ ይጀምራል።

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## ስክሪፕቶቹ በNode

`water/water.mjs` ፋይል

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

`water/add.mjs` ፋይል

```js
import { load, save, show } from './water.mjs';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.mjs` ፋይል

```js
import { load, show } from './water.mjs';

await show(load());
```

<a id="in-tsx"></a>

## ስክሪፕቶቹ በTypeScript እና JSX

በ`.tsx` ፋይል ውስጥ የዊጄቱን አቀማመጥ በJSX መጻፍ ይችላሉ። `VStack`፣ `Symbol`፣ `Text`፣ `Progress`፣ `Button` እና ሌሎቹ ከ`cove` ይመጣሉ። እያንዳንዳቸው ከላይ ከታዩት ጋር ተመሳሳይ ኖድ ይፈጥራሉ። ለምሳሌ `<Text size={18}>Hi</Text>` ከ`{ type: 'text', text: 'Hi', size: 18 }` ጋር አንድ ነው። አርታዒው propsን አጠናቆ ይጽፋል፣ ስህተቶችንም ያመለክታል።

`water/water.tsx` ፋይል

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

`water/add.ts` ፋይል

```ts
import { load, save, show } from './water.tsx';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.ts` ፋይል

```ts
import { load, show } from './water.tsx';

await show(load());
```

እዚህ JSX እንዲህ ይሠራል።

- የመጀመሪያው መስመር `/** @jsxImportSource cove */` በፋይሉ ውስጥ ያለው JSX የዊጄት አቀማመጥ እንደሚፈጥር ለTypeScript እና ለአርታዒው ይነግራል። ያለዚህም መስመር Cove `cove`ን የሚያስገባና Reactን የማይጠቅስ `.tsx` ፋይል ያስኬዳል፣ አርታዒው ግን ስህተቶችን ያሳያል። ቅንብሩ ለጠቅላላው አቃፊ እንዲሠራ `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}`ን በአቃፊው `tsconfig.json` ውስጥ ያስቀምጡ።
- በ`<Text>` ውስጥ የተጻፈው ጽሑፍ እንዳለ ይታያል። በ`<Button>` ወይም `<Link>` ውስጥ ያለ ጽሑፍ ርዕሱ ነው። ሌሎች ንዑስ ክፍሎች ገጽታውን ይወስናሉ።
- በተደራረቡ ክፍሎች ውስጥ ያለ ጽሑፍ የጽሑፍ ኖድ ይሆናል። `null`፣ `false` እና `undefined` ይታለፋሉ። ስለዚህ `{done && <Text>Done</Text>}` ይሠራል። ከ`map` የሚመጡ ዝርዝሮች በአንድ ደረጃ ይዘረጋሉ።
- የራስዎ ኮምፖነንቶች ኖድ የሚመልሱ ፋንክሽኖች ናቸው። ለምሳሌ `function Drop() { return <Symbol name="drop.fill" />; }`።
- JSXን ከኦብጀክቶች ጋር መቀላቀል ይችላሉ። ንዑስ ክፍል `{ type: 'divider' }` ሊሆን ይችላል። JSX በሌለው `.mjs` ፋይል ኮምፖነንቶቹን በቀጥታ ይጥሩ፣ ለምሳሌ `Text({ children: 'Hi' })`።
- የJavaScript `Date` መሥራቱን እንዲቀጥል የ`date` ኖድ `DateText` ይባላል። `Symbol` በዚያ ፋይል ውስጥ የJavaScriptን `Symbol` ይሸፍናል። ሁለቱንም ከፈለጉ የCoveን በሌላ ስም ያስገቡ፣ ለምሳሌ `import { Symbol as Icon } from 'cove'`።

## ወደ መነሻ ማያ ገጽ ያክሉት

1. `water/show.py` (ወይም `water/show.mjs`፣ `water/show.ts`) በCove አንድ ጊዜ ያስኪዱ። Runን ይንኩ ወይም በCove አቃፊ ውስጥ ሆነው በተርሚናል `python3 water/show.py` ይጻፉ።
2. መነሻ ማያ ገጹን ተጭነው ይቆዩ፣ Editን ከዚያ Add Widgetን ይንኩ። Coveን ያግኙና **Cove Script**ን ይምረጡ። ትንሹን መጠን መርጠው ያክሉት።
3. አዲሱን ዊጄት ተጭነው ይቆዩና Edit Widgetን ይንኩ። **water**ን ይምረጡ።
4. “+1 glass”ን ይንኩ። ቁጥሩ ትንሽ ቆይቶ ይጨምራል።

በአቀማመጥ ውስጥ ያሉ የስክሪፕት ዱካዎች (የአዝራር `script` እና `refresh`) ከCove አቃፊ ሊጀምሩ ወይም ሙሉ ዱካዎች ሊሆኑ ይችላሉ።

## የአቀማመጥ መሠረታዊ ነጥቦች

አንድ ኖድ በ`{"type": ..., ...}` ይጻፋል። የተደራረቡ ክፍሎች `children` ይይዛሉ። ዓይነቶቹ `vstack`፣ `hstack`፣ `zstack`፣ `text`፣ `symbol` (የSF Symbol ስም)፣ `image` (Cove ቀድቶ የሚያሳንሰው የፋይል ዱካ)፣ `spacer`፣ `divider`፣ `date` (የሚታደስ ቆጠራ ወይም አንጻራዊ ጊዜ)፣ `gauge`፣ `progress`፣ `button` እና `link` ናቸው። እያንዳንዱ ኖድ `padding`፣ `frame`፣ `background`፣ `cornerRadius`፣ `opacity` እና `foreground` ይቀበላል። ቀለሞች በ`#RRGGBB` ወይም እንደ `blue`፣ `secondary` ወይም `accent` ባሉ ስሞች ይጻፋሉ። የቀለም ዝርዝር ቀስ በቀስ የሚቀያየር ቀለም ይፈጥራል።

በJSX እነዚህ ዓይነቶች ተመሳሳይ props ያላቸው ኮምፖነንቶች ናቸው። `VStack`፣ `HStack`፣ `ZStack`፣ `Text`፣ `Symbol`፣ `Image`፣ `Spacer`፣ `Divider`፣ `DateText` (ለ`date`)፣ `Gauge`፣ `Progress`፣ `Button` እና `Link`።

ለተለያዩ መጠኖች `families`ን በ`{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}` ቅርጽ ይስጡ። የራሱ ኖድ የሌለው መጠን `content`ን ይጠቀማል። ሙሉ ዝርዝሩን በ[extension.widget.set](../reference/extension.md#extension.widget.set) ያገኛሉ።

## ገደቦች

- አንድ ዊጄት እስከ 500 ኖዶች፣ 24 የጥልቀት ደረጃዎች፣ 256 KB የአቀማመጥ ውሂብና 10 ምስሎች ሊኖሩት ይችላሉ። ከዚህ የሚበልጥ አቀማመጥ `invalid-input` ይመልሳል።
- የማደሻ ስክሪፕት በ`minutes` ላይ በተገለጸው የደቂቃ ክፍተት ገደማ ይሄዳል (ቢያንስ 15)። iOS ትክክለኛውን ጊዜ ይወስናል፣ ብዙውን ጊዜም ዘግይቶ ያስኬደዋል።
- ዊጄቱ የሚቀየረው ስክሪፕት `set`ን ሲጠራ ብቻ ነው። ለሰዓቶችና ለቀሪ ጊዜ ቆጣሪዎች ራሱን የሚያድሰውን `date` ኖድ ይጠቀሙ።
- የአዝራርና የማደሻ ስክሪፕቶች መስኮት ሳይከፍቱ ይሄዳሉ። ማሳወቂያዎች፣ ፋይሎች፣ ቀን መቁጠሪያና ሌሎች ከበስተጀርባ የሚሠሩ ሜቶዶች ይሠራሉ። `ui.*`፣ መራጮችና ንዝረት አይሠሩም።

## ሊያጋጥሙ የሚችሉ ችግሮች

- ዊጄቱ የሚያሳየው ነገር እንደሌለ ከገለጸ `show.py`ን አንድ ጊዜ ያስኪዱ። ከዚያ ዊጄቱን አርትዕ ያድርጉና `water`ን እንደገና ይምረጡ።
- አዝራሩን ሲነኩ ምንም ካልተከሰተ፣ የአዝራሩ `script` ዱካ ከCove አቃፊ ጀምሮ ወደሚገኝ ፋይል መጠቆሙን ያረጋግጡ። ስህተቶችን ለማየት በተርሚናል `python3 water/add.py`ን ይሞክሩ።
- `invalid-input` ካገኙ፣ መለያው ከፊደሎች፣ አኃዞች፣ `.`፣ `_` እና `-` ውጭ ቁምፊዎች ይዟል ወይም አቀማመጡ ከላይ ከተጠቀሱት ገደቦች አንዱን አልፏል። መልእክቱ የትኛው ችግር እንደተከሰተ ይገልጻል።

## ቀጣይ ደረጃዎች

- በCove ምሳሌዎች ውስጥ ባለው `cove-sdk` አቃፊ `widget_counter.py`ን ያገኛሉ። የ+1 አዝራሩ ያንኑ ስክሪፕት የሚያስኬድ ባለአንድ ፋይል ቆጣሪ ነው። `water_widget.tsx` ይህንኑ ዊጄት በአንድ TSX ፋይል ያሳያል። `countdown.mjs` ደግሞ Live Activity ያሳያል።
- ዊጄቶችን በ[extension.widget.list](../reference/extension.md#extension.widget.list) ይዘርዝሩ፣ በ[extension.widget.remove](../reference/extension.md#extension.widget.remove) ያስወግዱ።
- ውሃ ለመጠጣት በየቀኑ ማሳወቂያ ያዘጋጁ። [የዕለቱ ዕቅድ በአንድ የጠዋት ማሳወቂያ](morning-agenda.md) ይመልከቱ።
- ስክሪፕትን ያለ መስኮት ስለማስኬድ [መሠረታዊ ሐሳቦች](../concepts.md) ላይ ያንብቡ።

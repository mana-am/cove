# ခလုတ်ပါတဲ့ ရေသောက်မှတ်တမ်း widget

script က `extension.widget.set` နဲ့ widget ရဲ့ layout ကို သတ်မှတ်ပါတယ်။ widget က အဲဒီပုံစံကို Home Screen မှာ ပြပါတယ်။ ခလုတ်နှိပ်ရင် Cove ကို ဖွင့်စရာမလိုဘဲ တခြား script တစ်ခုက ရေတစ်ခွက် ထည့်ရေတွက်ပြီး widget ကို ပြန်ပုံဖော်ပါတယ်။

## ဘာလုပ်ရမလဲ

ရေစက်ပုံ၊ “8 ခွက်မှာ 5 ခွက်” ဆိုတဲ့ စာသား၊ တိုးတက်မှုဘားနဲ့ “+1 ခွက်” ခလုတ်ပါတဲ့ widget အငယ်တစ်ခု လုပ်ပါမယ်။ တစ်ချက်နှိပ်တိုင်း တစ်ခွက်တိုးပါတယ်။ နေ့တိုင်း သုညကနေ ပြန်စပါတယ်။

## ဘာတွေ လိုလဲ

- iPhone သို့မဟုတ် iPad ပေါ်က Cove။ widget အတွက် ခွင့်ပြုချက် မလိုပါဘူး။
- Cove ဖိုင်တွဲထဲက `water` ဖိုင်တွဲ (On My iPhone › Cove › water) ထဲမှာ ဖိုင်တို သုံးဖိုင်။

## script widget တွေ အလုပ်လုပ်ပုံ

- script က အစိတ်အပိုင်းအစုတွေ၊ စာသား၊ သင်္ကေတ၊ တိုးတက်မှုဘားနဲ့ ခလုတ်တွေ ပါတဲ့ layout ကို ပို့ပါတယ်။ Cove က သိမ်းထားပြီး “Cove Script” widget က ပုံဖော်ပါတယ်။
- widget က နောက်ဆုံးရထားတဲ့ layout ကို သုံးပြီး script တစ်ခုက `set` ထပ်ခေါ်တဲ့အထိ အဲဒီအတိုင်း ပြထားပါတယ်။
- ခလုတ်မှာ script အမည် သတ်မှတ်ပါတယ်။ နှိပ်လိုက်ရင် အဲဒီ script က နောက်ကွယ်မှာ အလုပ်လုပ်ပြီး widget ကို ပြန်ပုံဖော်ပါတယ်။
- ခလုတ်ကနေ ဖွင့်တဲ့ script တွေက ဖန်သားပြင်ပေါ် ဘာမှ ပြလို့မရပါဘူး။ dialog၊ ရွေးစရာနဲ့ Cove ဖွင့်ထားမှ သုံးနိုင်တဲ့ တခြားမက်သဒ်တွေက `needs-foreground` အမှား ပြပါတယ်။

<a id="in-python"></a>

## Python နဲ့ ရေးထားတဲ့ script များ

`water/water.py` က အရေအတွက်ကို မှတ်ထားပြီး widget ကို ပုံဖော်ပါတယ်။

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

ခလုတ်က `water/add.py` ကို ဖွင့်ပါတယ်။

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` က အရေအတွက် မတိုးဘဲ widget ကို ပုံဖော်ပါတယ်။ widget ဖန်တီးဖို့ တစ်ကြိမ် ဖွင့်ပါ။ အပေါ်က `refresh` က တစ်နာရီခြားလောက် ဖွင့်ပေးတဲ့အတွက် နေ့အသစ်မှာ သုညကနေ ပြန်စပါတယ်။

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node နဲ့ ရေးထားတဲ့ script များ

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

## TypeScript နဲ့ JSX သုံးထားတဲ့ script များ

`.tsx` ဖိုင်ထဲမှာ layout ကို JSX နဲ့ ရေးနိုင်ပါတယ်။ `VStack`၊ `Symbol`၊ `Text`၊ `Progress`၊ `Button` နဲ့ ကျန်တဲ့ component တွေကို `cove` က ပေးပါတယ်။ တစ်ခုစီက အပေါ်က node နဲ့ အတူတူပါပဲ။ `<Text size={18}>Hi</Text>` က `{ type: 'text', text: 'Hi', size: 18 }` နဲ့ တူပါတယ်။ တည်းဖြတ်စရာက prop တွေကို ဖြည့်ပေးပြီး အမှားတွေကို ပြပါတယ်။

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

ဒီမှာ JSX အလုပ်လုပ်ပုံ

- ပထမစာကြောင်း `/** @jsxImportSource cove */` က ဒီဖိုင်ထဲက JSX နဲ့ widget layout ဖန်တီးထားကြောင်း TypeScript နဲ့ တည်းဖြတ်စရာကို အသိပေးပါတယ်။ ဒီစာကြောင်း မပါလည်း `cove` ကို import လုပ်ထားပြီး React ကို မရည်ညွှန်းတဲ့ `.tsx` ဖိုင်ကို Cove က ဖွင့်ပေးပါတယ်။ တည်းဖြတ်စရာမှာတော့ အမှားတွေ ပြပါတယ်။ ဖိုင်တွဲတစ်ခုလုံးအတွက်ဆိုရင် ဖိုင်တွဲထဲက `tsconfig.json` မှာ `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` ထည့်ပါ။
- `<Text>` ထဲက စာသားကို ပြသပေးပါတယ်။ `<Button>` သို့မဟုတ် `<Link>` ထဲက စာသားက ခေါင်းစဉ်ဖြစ်ပြီး ကျန်တဲ့ child တွေက မြင်ရမယ့်ပုံစံ ဖြစ်ပါတယ်။
- stack ထဲက စာသားက text node ဖြစ်လာပါတယ်။ `null`၊ `false` နဲ့ `undefined` ကို ချန်ထားလို့ `{done && <Text>Done</Text>}` သုံးလို့ရပါတယ်။ `map` ကနေ ရတဲ့ စာရင်းတွေကို တစ်ဆင့်တည်း ဖြစ်အောင် ဖြန့်ပေးပါတယ်။
- ကိုယ်ပိုင် component တွေက node ပြန်ပေးတဲ့ function တွေပါ။ `function Drop() { return <Symbol name="drop.fill" />; }`။
- JSX နဲ့ object တွေကို ရောသုံးနိုင်ပါတယ်။ child တစ်ခုက `{ type: 'divider' }` ဖြစ်နိုင်ပါတယ်။ JSX မပါတဲ့ `.mjs` ဖိုင်ထဲမှာ component ကို ခေါ်ပါ။ ဥပမာ `Text({ children: 'Hi' })` ပါ။
- `date` node ကို `DateText` လို့ သုံးတဲ့အတွက် JavaScript ရဲ့ `Date` ကို ဆက်သုံးနိုင်ပါတယ်။ ဖိုင်ထဲမှာ `Symbol` က JavaScript ရဲ့ မူလ `Symbol` ကို ဖုံးသွားပါတယ်။ နှစ်ခုလုံးလိုရင် အမည်ပြောင်းပြီး import လုပ်ပါ။ `import { Symbol as Icon } from 'cove'`။

## Home Screen မှာ ထည့်ခြင်း

1. Cove မှာ `water/show.py` (သို့မဟုတ် `water/show.mjs`၊ `water/show.ts`) ကို တစ်ကြိမ် ဖွင့်ပါ။ Run ကို နှိပ်ပါ၊ သို့မဟုတ် Cove ဖိုင်တွဲထဲကနေ terminal မှာ `python3 water/show.py` ရိုက်ပါ။
2. Home Screen ကို ဖိထားပြီး Edit၊ ပြီးရင် Add Widget ကို နှိပ်ပါ။ Cove ကို ရှာပြီး **Cove Script** ကို ရွေးပါ။ အရွယ်အစား အသေးကို ရွေးပြီး ထည့်ပါ။
3. widget အသစ်ကို ဖိထားပြီး Edit Widget ကို နှိပ်ပါ။ **water** ကို ရွေးပါ။
4. “+1 glass” ကို နှိပ်ပါ။ ခဏနေရင် အရေအတွက် တိုးလာပါမယ်။

layout ထဲက script လမ်းကြောင်းတွေ (ခလုတ်ရဲ့ `script` နဲ့ `refresh`) ကို Cove ဖိုင်တွဲကနေ စတွက်နိုင်သလို လမ်းကြောင်းအပြည့်အစုံလည်း သုံးနိုင်ပါတယ်။

## Layout အခြေခံများ

node တစ်ခုရဲ့ ပုံစံက `{"type": ..., ...}` ပါ။ stack တွေအတွက် `children` ထည့်ပါ။ အမျိုးအစားတွေက `vstack`၊ `hstack`၊ `zstack`၊ `text`၊ `symbol` (SF Symbol အမည်)၊ `image` (ဖိုင်လမ်းကြောင်း၊ Cove က ကူးယူပြီး အရွယ်လျှော့ပါတယ်)၊ `spacer`၊ `divider`၊ `date` (အလိုအလျောက် ပြောင်းတဲ့ နောက်ပြန်ရေတွက်ချိန် သို့မဟုတ် နှိုင်းရအချိန်)၊ `gauge`၊ `progress`၊ `button` နဲ့ `link` တို့ပါ။ node တိုင်းမှာ `padding`၊ `frame`၊ `background`၊ `cornerRadius`၊ `opacity` နဲ့ `foreground` သတ်မှတ်နိုင်ပါတယ်။ အရောင်အတွက် `#RRGGBB` သို့မဟုတ် `blue`၊ `secondary`၊ `accent` လို အမည်တွေ သုံးပါ။ အရောင်စာရင်းပေးရင် အရောင် တဖြည်းဖြည်း ကူးပြောင်းသွားပါတယ်။

JSX မှာ အမျိုးအစားတွေက prop တူတဲ့ component တွေပါ။ `VStack`၊ `HStack`၊ `ZStack`၊ `Text`၊ `Symbol`၊ `Image`၊ `Spacer`၊ `Divider`၊ `DateText` (`date` အတွက်)၊ `Gauge`၊ `Progress`၊ `Button` နဲ့ `Link` တို့ပါ။

အရွယ်အစား အမျိုးမျိုးအတွက် `families` ပေးပါ။ `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`။ သီးသန့် node မပါတဲ့ အရွယ်အစားက `content` ကို သုံးပါတယ်။ စာရင်းအပြည့်အစုံကို [extension.widget.set](../reference/extension.md#extension.widget.set) မှာ ကြည့်ပါ။

## ကန့်သတ်ချက်များ

- widget တစ်ခုမှာ node 500၊ အဆင့် 24၊ layout 256 KB နဲ့ ပုံ 10 ပုံအထိ သုံးနိုင်ပါတယ်။ ကျော်ရင် `invalid-input` ပြပါတယ်။
- refresh script က `minutes` မိနစ်ခြားလောက် အလုပ်လုပ်ပါတယ် (အနည်းဆုံး 15 မိနစ်)။ အချိန်အတိအကျကို iOS က သတ်မှတ်ပြီး နောက်ကျတတ်ပါတယ်။
- script တစ်ခုက `set` ခေါ်တဲ့အခါမှ widget ပြောင်းပါတယ်။ နာရီနဲ့ နောက်ပြန်ရေတွက်ချိန်အတွက် အလိုအလျောက် ပြောင်းပေးတဲ့ `date` node ကို သုံးပါ။
- ခလုတ် script နဲ့ refresh script တွေမှာ ဝင်းဒိုး မရှိပါဘူး။ အသိပေးချက်၊ ဖိုင်၊ ပြက္ခဒိန်နဲ့ မျက်နှာပြင် မလိုတဲ့ မက်သဒ်တွေ သုံးလို့ရပါတယ်။ `ui.*`၊ ရွေးစရာနဲ့ တုန်ခါတုံ့ပြန်မှုတွေ သုံးလို့မရပါဘူး။

## ပြဿနာကြုံရင်

- ပြစရာမရှိဘူးလို့ widget မှာ ပေါ်ရင် `show.py` ကို တစ်ကြိမ် ဖွင့်ပါ။ ပြီးရင် widget ကို ပြင်ပြီး `water` ကို ပြန်ရွေးပါ။
- ခလုတ်နှိပ်လို့ ဘာမှ မဖြစ်ရင် ခလုတ်ရဲ့ `script` လမ်းကြောင်းက Cove ဖိုင်တွဲကနေ စတွက်ပြီး ရှိပြီးသားဖိုင်ကို ညွှန်ရပါမယ်။ အမှားတွေ ကြည့်ဖို့ terminal မှာ `python3 water/add.py` ဖွင့်ကြည့်ပါ။
- `invalid-input` ပေါ်ရင် ID မှာ အက္ခရာ၊ ဂဏန်း၊ `.`၊ `_` နဲ့ `-` တို့အပြင် တခြားသင်္ကေတ ပါနေတာ သို့မဟုတ် layout က အပေါ်က ကန့်သတ်ချက်တစ်ခု ကျော်နေတာ ဖြစ်နိုင်ပါတယ်။ အမှားစာမှာ အကြောင်းရင်းကို ပြပါတယ်။

## ဆက်လုပ်ရန်

- ဖိုင်တစ်ဖိုင်တည်း သုံးတဲ့ ဥပမာတွေကို Cove ရဲ့ Examples ထဲက `cove-sdk` ဖိုင်တွဲမှာ ကြည့်ပါ။ `widget_counter.py` က +1 ခလုတ်နှိပ်ရင် အဲဒီ script ကိုပဲ ပြန်ဖွင့်တဲ့ ရေတွက်စက်ပါ။ `water_widget.tsx` က ဒီ widget ကို TSX ဖိုင်တစ်ဖိုင်တည်းနဲ့ ရေးထားတာပါ။ `countdown.mjs` က Live Activity ကို ပြပါတယ်။
- widget စာရင်းကြည့်ဖို့နဲ့ ဖယ်ရှားဖို့ [extension.widget.list](../reference/extension.md#extension.widget.list) နဲ့ [extension.widget.remove](../reference/extension.md#extension.widget.remove) ကို ကြည့်ပါ။
- ရေသောက်ဖို့ နေ့တိုင်း အသိပေးချက် ရယူပါ။ [တစ်နေ့တာကို မနက်ခင်း အသိပေးချက်တစ်ခုနဲ့ ကြည့်ပါ](morning-agenda.md) မှာ ဖတ်ပါ။
- ဝင်းဒိုးမပါဘဲ ဖွင့်တာအကြောင်း [အခြေခံသဘောတရားများ](../concepts.md) မှာ ဆက်ဖတ်ပါ။

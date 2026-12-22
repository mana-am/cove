# বাটনসহ একটি ওয়াটার উইজেট

একটি স্ক্রিপ্ট `extension.widget.set` দিয়ে উইজেটের লেআউট বর্ণনা করে; উইজেটটি তা হোম স্ক্রিনে দেখায় এবং এর বাটনটি আরেকটি স্ক্রিপ্ট চালায় যা এক গ্লাস হিসাব করে এবং Cove না খুলেই উইজেটটি আবার আঁকে।

## আপনি যা তৈরি করবেন

একটি ছোট উইজেট: একটি পানির ফোঁটা, "5 of 8 glasses", একটি প্রোগ্রেস বার এবং একটি "+1 glass" বাটন। প্রতিটি ট্যাপে এক গ্লাস যোগ হয়। প্রতিদিন হিসাব আবার শুরু হয়।

## আপনার যা যা লাগবে

- iPhone বা iPad-এ Cove। কোনো অনুমতির প্রয়োজন নেই: উইজেটের কোনো অনুমতি লাগে না।
- Cove-এর ফোল্ডারে `water` নামের একটি ফোল্ডারে তিনটি ছোট ফাইল (On My iPhone › Cove › water)।

## স্ক্রিপ্ট উইজেট যেভাবে কাজ করে

- আপনার স্ক্রিপ্ট একটি লেআউট পাঠায়: স্ট্যাক, টেক্সট, সিম্বল, একটি প্রোগ্রেস বার, বাটন। Cove এটি সংরক্ষণ করে এবং "Cove Script" উইজেট এটি আঁকে।
- নিজেকে আঁকার জন্য উইজেটটি আপনার স্ক্রিপ্ট চালায় না। কোনো স্ক্রিপ্ট আবার `set` কল না করা পর্যন্ত এটি শেষ লেআউটটি দেখায়।
- একটি বাটন একটি স্ক্রিপ্টের নাম উল্লেখ করে। এতে ট্যাপ করলে সেই স্ক্রিপ্টটি ব্যাকগ্রাউন্ডে চলে, তারপর উইজেটটি আবার আঁকা হয়।
- বাটন থেকে চলা স্ক্রিপ্টগুলো স্ক্রিনে কিছু দেখাতে পারে না: ডায়ালগ, পিকার এবং অন্যান্য শুধুমাত্র Cove খোলা অবস্থায় কাজ করা মেথড `needs-foreground` দিয়ে ব্যর্থ হয়।

<a id="in-python"></a>

## Python-এ স্ক্রিপ্টসমূহ

`water/water.py` হিসাব রাখে এবং উইজেটটি আঁকে:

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

বাটনটি `water/add.py` চালায়:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` হিসাব না করেই উইজেটটি আঁকে। উইজেটটি তৈরি করতে আপনি এটি একবার চালাবেন; উপরের `refresh`-ও এটি প্রায় প্রতি ঘণ্টায় চালায়, যাতে নতুন দিন শূন্য থেকে শুরু হয়।

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node-এ স্ক্রিপ্টসমূহ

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

## JSX সহ TypeScript-এ স্ক্রিপ্টসমূহ

একটি `.tsx` ফাইলে আপনি লেআউটটি JSX হিসেবে লিখতে পারেন। `VStack`, `Symbol`, `Text`, `Progress`, `Button` এবং অন্যান্যগুলো `cove` থেকে আসে এবং প্রতিটিই উপরের মতো একই নোড তৈরি করে: `<Text size={18}>Hi</Text>` হলো `{ type: 'text', text: 'Hi', size: 18 }`। এডিটর তাদের প্রপস সম্পূর্ণ করে এবং ভুলগুলো চিহ্নিত করে।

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

এখানে JSX যেভাবে কাজ করে:

- প্রথম লাইন, `/** @jsxImportSource cove */`, TypeScript এবং এডিটরকে বলে যে এই ফাইলের JSX উইজেট লেআউট তৈরি করে। এটি ছাড়াও, Cove এমন একটি `.tsx` ফাইল চালায় যা `cove` ইম্পোর্ট করে এবং React উল্লেখ করে না, তবে এডিটর ত্রুটি দেখায়। পুরো ফোল্ডারের জন্য এর `tsconfig.json`-এ `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` রাখুন।
- `<Text>`-এর ভেতরের টেক্সট হলো এর টেক্সট। `<Button>` বা `<Link>`-এর ভেতরের টেক্সট হলো এর শিরোনাম; অন্যান্য চিলড্রেন হলো এটি দেখতে কেমন হবে।
- একটি স্ট্যাকের ভেতরের টেক্সট একটি টেক্সট নোড হয়ে যায়। `null`, `false` এবং `undefined` বাদ দেওয়া হয়, তাই `{done && <Text>Done</Text>}` কাজ করে। `map` থেকে পাওয়া তালিকাগুলো ফ্ল্যাটেন করা হয়।
- আপনার নিজের কম্পোনেন্টগুলো হলো এমন ফাংশন যা একটি নোড রিটার্ন করে: `function Drop() { return <Symbol name="drop.fill" />; }`।
- JSX এবং অবজেক্ট মিশ্রিত হতে পারে: একটি চাইল্ড `{ type: 'divider' }` হতে পারে। JSX ছাড়া একটি `.mjs` ফাইলে কম্পোনেন্টগুলো কল করুন: `Text({ children: 'Hi' })`।
- `date` নোডটি হলো `DateText`, যাতে JavaScript-এর নিজস্ব `Date` তখনও কাজ করে। `Symbol` সেই ফাইলে JavaScript-এর নিজস্ব `Symbol`-কে আড়াল করে; আপনার উভয়টির প্রয়োজন হলে এটিকে অন্য নামে ইম্পোর্ট করুন: `import { Symbol as Icon } from 'cove'`।

## এটি হোম স্ক্রিনে রাখুন

1. Cove-এ `water/show.py` (অথবা `water/show.mjs`, `water/show.ts`) একবার চালান: Run-এ ট্যাপ করুন, অথবা Cove-এর ফোল্ডার থেকে টার্মিনালে `python3 water/show.py` টাইপ করুন।
2. হোম স্ক্রিনে স্পর্শ করে ধরে রাখুন, Edit-এ ট্যাপ করুন, তারপর Add Widget-এ ট্যাপ করুন। Cove খুঁজুন এবং **Cove Script** বেছে নিন। ছোট আকারটি নির্বাচন করুন এবং এটি যোগ করুন।
3. নতুন উইজেটটি স্পর্শ করে ধরে রাখুন এবং Edit Widget-এ ট্যাপ করুন। **water** বেছে নিন।
4. "+1 glass"-এ ট্যাপ করুন। কিছুক্ষণ পর সংখ্যাটি বেড়ে যাবে।

একটি লেআউটে থাকা স্ক্রিপ্ট পাথগুলো (একটি বাটনের `script`, `refresh`) Cove-এর ফোল্ডারের সাপেক্ষে রিলেটিভ অথবা অ্যাবসোলিউট হয়।

## লেআউটের মৌলিক বিষয়

স্ট্যাকের জন্য `children` সহ একটি নোড হলো `{"type": ..., ...}`। টাইপসমূহ: `vstack`, `hstack`, `zstack`, `text`, `symbol` (একটি SF Symbol নাম), `image` (একটি ফাইল পাথ; Cove এটি কপি করে এবং ছোট করে), `spacer`, `divider`, `date` (একটি লাইভ কাউন্টডাউন বা আপেক্ষিক সময়), `gauge`, `progress`, `button` এবং `link`। প্রতিটি নোড `padding`, `frame`, `background`, `cornerRadius`, `opacity` এবং `foreground` গ্রহণ করে। রঙগুলো `#RRGGBB` অথবা `blue`, `secondary` বা `accent`-এর মতো নাম হয়; রঙের একটি তালিকা হলো একটি গ্রেডিয়েন্ট।

JSX-এ টাইপগুলো একই প্রপস সহ কম্পোনেন্ট: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, (`date`-এর জন্য) `DateText`, `Gauge`, `Progress`, `Button` এবং `Link`।

বিভিন্ন আকারের জন্য `families` দিন: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`। নিজের নোড ছাড়া একটি আকার `content` ব্যবহার করে। সম্পূর্ণ তালিকাটি [extension.widget.set](../reference/extension.md#extension.widget.set)-এ রয়েছে।

## সীমাবদ্ধতা

- প্রতি উইজেটে সর্বোচ্চ 500টি নোড, 24 স্তর গভীরতা, 256 KB লেআউট এবং 10টি ছবি। এর চেয়ে বড় লেআউট `invalid-input` দিয়ে ব্যর্থ হয়।
- একটি রিফ্রেশ স্ক্রিপ্ট প্রায় প্রতি `minutes` পর পর চলে (কমপক্ষে 15)। iOS আসল সময় নির্ধারণ করে, প্রায়ই পরে।
- কোনো স্ক্রিপ্ট `set` কল করলেই কেবল উইজেটটি পরিবর্তিত হয়। ঘড়ি এবং কাউন্টডাউনের জন্য একটি `date` নোড ব্যবহার করুন: এটি নিজে থেকেই আপডেট হয়।
- বাটন এবং রিফ্রেশ স্ক্রিপ্টের কোনো উইন্ডো থাকে না। নোটিফিকেশন, ফাইল, ক্যালেন্ডার এবং অন্যান্য নীরব মেথড কাজ করে; `ui.*`, পিকার এবং হ্যাপটিক্স কাজ করে না।

## কী ভুল হতে পারে

- উইজেট বলে যে এতে দেখানোর মতো কিছু নেই: `show.py` একবার চালান, তারপর উইজেটটি এডিট করুন এবং আবার `water` বেছে নিন।
- ট্যাপ করলে কিছুই হয় না: বাটনের `script` পাথটি Cove-এর ফোল্ডারের সাপেক্ষে একটি বিদ্যমান ফাইলের দিকে নির্দেশ করতে হবে। ত্রুটি দেখতে টার্মিনালে `python3 water/add.py` চেষ্টা করুন।
- `invalid-input`: id-তে অক্ষর, সংখ্যা, `.`, `_` এবং `-` ছাড়া অন্য অক্ষর রয়েছে, অথবা লেআউটটি উপরের কোনো সীমাবদ্ধতা ভঙ্গ করেছে। মেসেজটি বলে দেয় কোনটি।

## পরবর্তী ধাপ

- একটি একক-ফাইল সংস্করণ: Cove-এর Examples-এর `cove-sdk` ফোল্ডারে `widget_counter.py`, একটি কাউন্টার যার +1 বাটন একই স্ক্রিপ্ট চালায়; সেখানে `water_widget.tsx` হলো একটি TSX ফাইলে এই উইজেট। `countdown.mjs` একটি লাইভ অ্যাক্টিভিটি দেখায়।
- উইজেট তালিকাভুক্ত করুন এবং সরান: [extension.widget.list](../reference/extension.md#extension.widget.list) এবং [extension.widget.remove](../reference/extension.md#extension.widget.remove)।
- প্রতিদিনের নোটিফিকেশন দিয়ে নিজেকে পানি পান করার কথা মনে করিয়ে দিন: দেখুন [Your day in one morning notification](morning-agenda.md)।
- উইন্ডো ছাড়া চালানো সম্পর্কে আরও জানুন: [Concepts](../concepts.md)।

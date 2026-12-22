# წყლის აღრიცხვის ვიჯეტი ღილაკით

სკრიპტი `extension.widget.set`-ით აღწერს ვიჯეტის განლაგებას. ვიჯეტი მას მთავარ ეკრანზე აჩვენებს. ღილაკი უშვებს სხვა სკრიპტს, რომელიც ერთ ჭიქას ამატებს და ვიჯეტს Cove-ის გახსნის გარეშე განაახლებს.

## რას შექმნით

პატარა ვიჯეტს წვეთის სიმბოლოთი, წარწერით „8 ჭიქიდან 5“, პროგრესის ზოლითა და ღილაკით „+1 ჭიქა“. ყოველი შეხება ერთ ჭიქას ამატებს. ათვლა ყოველდღე თავიდან იწყება.

## რა დაგჭირდებათ

- Cove iPhone-ზე ან iPad-ზე. ვიჯეტებს ნებართვები არ სჭირდება.
- სამი მოკლე ფაილი Cove-ის `water` საქაღალდეში (On My iPhone › Cove › water).

## როგორ მუშაობს სკრიპტის ვიჯეტები

- თქვენი სკრიპტი აგზავნის განლაგებას ჯგუფებით, ტექსტით, სიმბოლოებით, პროგრესის ზოლითა და ღილაკებით. Cove მას ინახავს, „Cove Script“ ვიჯეტი კი აჩვენებს.
- ვიჯეტი ბოლო შენახულ განლაგებას აჩვენებს, ვიდრე რომელიმე სკრიპტი ხელახლა გამოიძახებს `set`-ს.
- ღილაკზე მითითებული სკრიპტი შეხებისას ფონურად ეშვება. შემდეგ ვიჯეტი ახლდება.
- ღილაკით გაშვებული სკრიპტები ეკრანზე ვერაფერს აჩვენებს. დიალოგები, არჩევის ფანჯრები და სხვა მეთოდები, რომლებსაც გახსნილი Cove სჭირდება, აბრუნებს შეცდომას `needs-foreground`.

<a id="in-python"></a>

## სკრიპტები Python-ში

`water/water.py` ინახავს ჭიქების რაოდენობას და აჩვენებს ვიჯეტს.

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

ღილაკი უშვებს `water/add.py`-ს.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` ვიჯეტს ჭიქის დამატების გარეშე აჩვენებს. ვიჯეტის შესაქმნელად ერთხელ გაუშვით. ზემოთ მითითებული `refresh` მას დაახლოებით საათში ერთხელაც უშვებს, რომ ახალ დღეს ათვლა ნულიდან დაიწყოს.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## სკრიპტები Node-ში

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

## სკრიპტები TypeScript-ში, JSX-ით

`.tsx` ფაილში განლაგება შეგიძლიათ JSX-ით დაწეროთ. `VStack`, `Symbol`, `Text`, `Progress`, `Button` და სხვა კომპონენტები `cove`-დან იტვირთება და იმავე კვანძებს ქმნის, რომლებიც ზემოთაა ნაჩვენები. მაგალითად, `<Text size={18}>Hi</Text>` შეესაბამება `{ type: 'text', text: 'Hi', size: 18 }`-ს. რედაქტორი თვისებებს ავტომატურად ავსებს და შეცდომებს მონიშნავს.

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

როგორ მუშაობს აქ JSX:

- პირველი ხაზი, `/** @jsxImportSource cove */`, TypeScript-სა და რედაქტორს ეუბნება, რომ ამ ფაილის JSX ვიჯეტის განლაგებას ქმნის. ამ ხაზის გარეშეც Cove გაუშვებს `.tsx` ფაილს, თუ ის `cove`-ს ტვირთავს და React-ს არ ახსენებს, მაგრამ რედაქტორი შეცდომებს აჩვენებს. მთელი საქაღალდისთვის მის `tsconfig.json` ფაილში ჩაწერეთ `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}`.
- `<Text>`-ში ჩაწერილი ტექსტი პირდაპირ ჩანს. `<Button>`-ში ან `<Link>`-ში ჩაწერილი ტექსტი სათაური ხდება, დანარჩენი ჩადგმული ელემენტები კი გარეგნობას განსაზღვრავს.
- ჯგუფში ჩაწერილი ტექსტი ტექსტურ კვანძად იქცევა. `null`, `false` და `undefined` გამოტოვებულია, ამიტომ `{done && <Text>Done</Text>}` მუშაობს. `map`-ით მიღებული ჩადგმული სიები ერთ დონეზე იშლება.
- საკუთარი კომპონენტები კვანძის დამბრუნებელი ფუნქციებია, მაგალითად `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX-ისა და ობიექტების შერევა შეგიძლიათ. მაგალითად, ჩადგმული ელემენტი შეიძლება იყოს `{ type: 'divider' }`. JSX-ის გარეშე `.mjs` ფაილში კომპონენტი პირდაპირ გამოიძახეთ: `Text({ children: 'Hi' })`.
- `date` კვანძის კომპონენტია `DateText`, ამიტომ JavaScript-ის საკუთარი `Date` კვლავ მუშაობს. `Symbol` კი იმ ფაილში JavaScript-ის საკუთარ `Symbol`-ს ფარავს. თუ ორივე გჭირდებათ, კომპონენტი სხვა სახელით შემოიტანეთ: `import { Symbol as Icon } from 'cove'`.

## დაამატეთ მთავარ ეკრანზე

1. Cove-ში ერთხელ გაუშვით `water/show.py` (ან `water/show.mjs`, `water/show.ts`). შეეხეთ Run-ს ან Cove-ის საქაღალდიდან ტერმინალში აკრიფეთ `python3 water/show.py`.
2. შეეხეთ მთავარ ეკრანს და თითი არ აუშვათ. შეეხეთ Edit-ს, შემდეგ Add Widget-ს. იპოვეთ Cove და აირჩიეთ **Cove Script**. აირჩიეთ პატარა ზომა და დაამატეთ ვიჯეტი.
3. შეეხეთ ახალ ვიჯეტს და თითი არ აუშვათ, შემდეგ შეეხეთ Edit Widget-ს. აირჩიეთ **water**.
4. შეეხეთ „+1 glass“-ს. ცოტა ხანში რიცხვი მოიმატებს.

განლაგებაში მითითებული სკრიპტების მისამართები (ღილაკის `script` და `refresh`) შეიძლება იყოს აბსოლუტური ან Cove-ის საქაღალდის მიმართ ფარდობითი.

## განლაგების საფუძვლები

კვანძია `{"type": ..., ...}`, სადაც ჯგუფებს `children` აქვთ. ტიპებია `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbol-ის სახელი), `image` (ფაილის მისამართი, რომელსაც Cove აკოპირებს და ზომას უმცირებს), `spacer`, `divider`, `date` (ცოცხალი უკუთვლა ან ფარდობითი დრო), `gauge`, `progress`, `button` და `link`. ყველა კვანძი იღებს `padding`, `frame`, `background`, `cornerRadius`, `opacity` და `foreground` თვისებებს. ფერები მიუთითეთ `#RRGGBB` ფორმატით ან სახელით, მაგალითად `blue`, `secondary` ან `accent`. ფერების სია გრადიენტს ქმნის.

JSX-ში ტიპები იმავე თვისებების მქონე კომპონენტებია: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date`-ისთვის), `Gauge`, `Progress`, `Button` და `Link`.

სხვადასხვა ზომისთვის მიუთითეთ `families`: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. ზომა, რომელსაც საკუთარი კვანძი არ აქვს, `content`-ს იყენებს. სრული სია მოცემულია [extension.widget.set](../reference/extension.md#extension.widget.set)-ის აღწერაში.

## შეზღუდვები

- ერთ ვიჯეტზე დასაშვებია მაქსიმუმ 500 კვანძი, ჩადგმის 24 დონე, 256 კბ განლაგება და 10 სურათი. ლიმიტის გადაჭარბებისას მიიღებთ `invalid-input` შეცდომას.
- განახლების სკრიპტი დაახლოებით ყოველ `minutes` წუთში ეშვება (მინიმუმ 15 წუთი). ზუსტ დროს iOS განსაზღვრავს და გაშვება ხშირად უფრო გვიან ხდება.
- ვიჯეტი მხოლოდ სკრიპტის მიერ `set`-ის გამოძახებისას იცვლება. საათისთვის ან უკუთვლისთვის გამოიყენეთ `date` კვანძი, რომელიც თავისით ახლდება.
- ღილაკისა და განახლების სკრიპტებს ფანჯარა არ აქვს. შეტყობინებები, ფაილები, კალენდარი და სხვა მეთოდები, რომლებსაც ფანჯარა არ სჭირდება, მუშაობს. `ui.*`, არჩევის ფანჯრები და ტაქტილური უკუკავშირი მიუწვდომელია.

## შესაძლო პრობლემები

- ვიჯეტი ამბობს, რომ საჩვენებელი არაფერია. ერთხელ გაუშვით `show.py`, შემდეგ გახსენით ვიჯეტის პარამეტრები და ისევ აირჩიეთ `water`.
- შეხებისას არაფერი ხდება. ღილაკის `script`-ში მიუთითეთ არსებული ფაილის მისამართი Cove-ის საქაღალდის მიმართ. შეცდომების სანახავად ტერმინალში სცადეთ `python3 water/add.py`.
- `invalid-input`. იდენტიფიკატორში ასოების, ციფრების, `.`-ის, `_`-ისა და `-`-ის გარდა სხვა ნიშანია, ან განლაგება ზემოთ აღწერილ ლიმიტს აღემატება. ზუსტ მიზეზს შეტყობინება გეტყვით.

## შემდეგი ნაბიჯები

- ერთფაილიანი ვერსია. Cove-ის Examples-ის `cove-sdk` საქაღალდეში `widget_counter.py` მრიცხველია, რომლის +1 ღილაკიც იმავე სკრიპტს უშვებს. იქვეა `water_widget.tsx`, ეს ვიჯეტი ერთი TSX ფაილით. `countdown.mjs` Live Activity-ს აჩვენებს.
- ვიჯეტების სიის სანახავად და მათ წასაშლელად გამოიყენეთ [extension.widget.list](../reference/extension.md#extension.widget.list) და [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- წყლის დასალევად ყოველდღიური შეხსენების დაყენება შეგიძლიათ ინსტრუქციით [თქვენი დღე დილის ერთ შეტყობინებაში](morning-agenda.md).
- ფანჯრის გარეშე გაშვების შესახებ იხილეთ [ძირითადი ცნებები](../concepts.md).

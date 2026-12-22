# Ջրի վիջեթ կոճակով

Սկրիպտը նկարագրում է վիջեթի դասավորությունը `extension.widget.set`-ի միջոցով. վիջեթը ցուցադրում է այն գլխավոր էկրանին, իսկ դրա կոճակը գործարկում է մեկ այլ սկրիպտ, որը հաշվում է բաժակը և նորից նկարում վիջեթը՝ առանց Cove-ը բացելու։

## Ինչ եք ստեղծելու

Փոքր վիջեթ՝ կաթիլ, «5 of 8 glasses», առաջընթացի սանդղակ և «+1 glass» կոճակ։ Յուրաքանչյուր հպում ավելացնում է մեկ բաժակ։ Հաշվարկը սկսվում է նորից ամեն օր։

## Ինչ է անհրաժեշտ

- Cove՝ iPhone-ի կամ iPad-ի վրա։ Թույլտվություններ պետք չեն. վիջեթներին դրանք անհրաժեշտ չեն։
- Երեք կարճ ֆայլ `water` պանակում՝ Cove-ի պանակի ներսում (Իմ iPhone-ում › Cove › water)։

## Ինչպես են աշխատում սկրիպտային վիջեթները

- Ձեր սկրիպտն ուղարկում է դասավորություն՝ շարվածքներ (stacks), տեքստ, սիմվոլներ, առաջընթացի սանդղակ, կոճակներ։ Cove-ը պահում է այն, և «Cove Script» վիջեթը նկարում է այն։
- Վիջեթը չի գործարկում ձեր սկրիպտը՝ ինքն իրեն նկարելու համար։ Այն ցուցադրում է վերջին դասավորությունը, մինչև սկրիպտը նորից չկանչի `set`։
- Կոճակը նշում է սկրիպտի անունը։ Դրան հպելիս սկրիպտը գործարկվում է ֆոնային ռեժիմում, ապա վիջեթը նորից է նկարվում։
- Կոճակից գործարկվող սկրիպտները չեն կարող որևէ բան ցուցադրել էկրանին. երկխոսության պատուհանները, ընտրիչները և միայն բաց Cove-ում աշխատող այլ մեթոդները ձախողվում են `needs-foreground` սխալով։

<a id="in-python"></a>

## Սկրիպտները Python-ով

`water/water.py`-ը պահում է հաշվարկը և նկարում վիջեթը.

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

`water/add.py`-ն այն է, ինչը գործարկում է կոճակը.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py`-ը նկարում է վիջեթը՝ առանց հաշվելու։ Դուք գործարկում եք այն մեկ անգամ՝ վիջեթը ստեղծելու համար. վերևի `refresh`-ը նույնպես գործարկում է այն մոտավորապես ամեն ժամ, որպեսզի նոր օրը սկսվի զրոյից։

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Սկրիպտները Node-ով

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

## Սկրիպտները TypeScript-ով՝ JSX-ի միջոցով

`.tsx` ֆայլում կարող եք գրել դասավորությունը որպես JSX։ `VStack`, `Symbol`, `Text`, `Progress`, `Button` և մյուս բաղադրիչները գալիս են `cove`-ից, և դրանցից յուրաքանչյուրը ստեղծում է նույն հանգույցը, ինչ վերևում. `<Text size={18}>Hi</Text>`-ը նույնն է, ինչ `{ type: 'text', text: 'Hi', size: 18 }`։ Խմբագրիչը լրացնում է դրանց հատկությունները (props) և նշում սխալները։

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

Ինչպես է JSX-ն աշխատում այստեղ.

- Առաջին տողը՝ `/** @jsxImportSource cove */`, TypeScript-ին և խմբագրիչին հայտնում է, որ այս ֆայլի JSX-ը ստեղծում է վիջեթի դասավորություններ։ Առանց դրա Cove-ը դեռևս գործարկում է `.tsx` ֆայլը, որը ներմուծում է `cove` և չի հիշատակում React-ը, բայց խմբագրիչը սխալներ է ցույց տալիս։ Ամբողջ պանակի համար տեղադրեք `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` դրա `tsconfig.json`-ում։
- `<Text>`-ի ներսի տեքստը դրա տեքստն է։ `<Button>`-ի կամ `<Link>`-ի ներսի տեքստը դրա վերնագիրն է, իսկ մյուս զավակները՝ դրա տեսքը։
- Շարվածքի (stack) ներսի տեքստը դառնում է տեքստային հանգույց։ `null`-ը, `false`-ը և `undefined`-ը բաց են թողնվում, այնպես որ `{done && <Text>Done</Text>}`-ը աշխատում է։ `map`-ից ստացված ցուցակները հարթեցվում են։
- Ձեր սեփական բաղադրիչները ֆունկցիաներ են, որոնք վերադարձնում են հանգույց. `function Drop() { return <Symbol name="drop.fill" />; }`։
- JSX-ը և օբյեկտները համատեղելի են. զավակը կարող է լինել `{ type: 'divider' }`։ Առանց JSX-ի `.mjs` ֆայլում կանչեք բաղադրիչները. `Text({ children: 'Hi' })`։
- `date` հանգույցը `DateText` է, որպեսզի JavaScript-ի սեփական `Date`-ը շարունակի աշխատել։ `Symbol`-ը թաքցնում է JavaScript-ի սեփական `Symbol`-ը այդ ֆայլում. ներմուծեք այն այլ անունով, եթե երկուսն էլ պետք են. `import { Symbol as Icon } from 'cove'`։

## Տեղադրեք այն գլխավոր էկրանին

1. Գործարկեք `water/show.py`-ը (կամ `water/show.mjs`, `water/show.ts`) մեկ անգամ Cove-ում. հպեք Run կամ տերմինալում Cove-ի պանակից մուտքագրեք `python3 water/show.py`։
2. Հպեք և պահեք գլխավոր էկրանը, հպեք Edit, ապա Add Widget։ Գտեք Cove-ը և ընտրեք **Cove Script**։ Ընտրեք փոքր չափը և ավելացրեք այն։
3. Հպեք և պահեք նոր վիջեթը և հպեք Edit Widget։ Ընտրեք **water**։
4. Հպեք «+1 glass»։ Թիվը մի պահ անց կավելանա։

Դասավորության մեջ սկրիպտների ուղիները (կոճակի `script`-ը, `refresh`-ը) հարաբերական են Cove-ի պանակի նկատմամբ կամ բացարձակ են։

## Դասավորության հիմունքներ

Հանգույցը `{"type": ..., ...}` է՝ շարվածքների համար `children`-ով։ Տեսակները՝ `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbol-ի անուն), `image` (ֆայլի ուղի. Cove-ը պատճենում և փոքրացնում է այն), `spacer`, `divider`, `date` (կենդանի հետհաշվարկ կամ հարաբերական ժամանակ), `gauge`, `progress`, `button` և `link`։ Յուրաքանչյուր հանգույց ընդունում է `padding`, `frame`, `background`, `cornerRadius`, `opacity` և `foreground`։ Գույները `#RRGGBB` են կամ անուններ, ինչպիսիք են `blue`, `secondary` կամ `accent`. գույների ցուցակը գրադիենտ է։

JSX-ում տեսակները բաղադրիչներ են՝ նույն հատկություններով (props). `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date`-ի համար), `Gauge`, `Progress`, `Button` և `Link`։

Տարբեր չափերի համար տվեք `families`. `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`։ Առանց սեփական հանգույցի չափը օգտագործում է `content`-ը։ Ամբողջական ցուցակը գտնվում է [extension.widget.set](../reference/extension.md#extension.widget.set)-ում։

## Սահմանափակումներ

- Առավելագույնը 500 հանգույց, 24 մակարդակ խորություն, 256 ԿԲ դասավորություն և 10 պատկեր մեկ վիջեթի համար։ Ավելի մեծ դասավորությունները ձախողվում են `invalid-input` սխալով։
- Թարմացման սկրիպտը գործարկվում է մոտավորապես ամեն `minutes`-ը մեկ (առնվազն 15)։ iOS-ն է որոշում իրական ժամանակը, հաճախ՝ ավելի ուշ։
- Վիջեթը փոխվում է միայն այն ժամանակ, երբ սկրիպտը կանչում է `set`։ Օգտագործեք `date` հանգույցը ժամացույցների և հետհաշվարկների համար. այն թարմացվում է ինքնուրույն։
- Կոճակի և թարմացման սկրիպտները պատուհան չունեն։ Ծանուցումները, ֆայլերը, օրացույցը և այլ ֆոնային մեթոդները աշխատում են. `ui.*`-ը, ընտրիչները և հապտիկ արձագանքը՝ ոչ։

## Ինչը կարող է սխալ ընթանալ

- Վիջեթն ասում է, որ ցուցադրելու ոչինչ չունի. գործարկեք `show.py`-ը մեկ անգամ, ապա խմբագրեք վիջեթը և նորից ընտրեք `water`։
- Հպելիս ոչինչ չի պատահում. կոճակի `script` ուղին պետք է ցույց տա գոյություն ունեցող ֆայլ՝ հարաբերական Cove-ի պանակի նկատմամբ։ Սխալները տեսնելու համար տերմինալում փորձեք `python3 water/add.py`։
- `invalid-input`. id-ն պարունակում է տառերից, թվանշաններից, `.`, `_` և `-` նշաններից բացի այլ նիշեր, կամ դասավորությունը խախտում է վերևի սահմանափակումներից մեկը։ Հաղորդագրությունը նշում է, թե որը։

## Հաջորդ քայլերը

- Մեկ ֆայլից բաղկացած տարբերակ՝ `widget_counter.py`-ը Cove-ի Examples-ի `cove-sdk` պանակում՝ հաշվիչ, որի +1 կոճակը գործարկում է նույն սկրիպտը. այնտեղի `water_widget.tsx`-ը այս վիջեթն է մեկ TSX ֆայլում։ `countdown.mjs`-ը ցուցադրում է Կենդանի գործողություն (Live Activity)։
- Վիջեթների ցուցակագրում և հեռացում՝ [extension.widget.list](../reference/extension.md#extension.widget.list) և [extension.widget.remove](../reference/extension.md#extension.widget.remove)։
- Հիշեցրեք ինքներդ ձեզ ջուր խմել ամենօրյա ծանուցմամբ. տեսեք [Ձեր օրը մեկ առավոտյան ծանուցման մեջ](morning-agenda.md)։
- Ավելին առանց պատուհանի գործարկման մասին՝ [Հասկացություններ](../concepts.md)։

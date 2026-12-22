# பட்டனுடன் ஒரு தண்ணீர்க் கணக்கு விட்ஜெட்

ஸ்கிரிப்ட் `extension.widget.set` மூலம் விட்ஜெட்டின் தளவமைப்பை விவரிக்கும். விட்ஜெட் அதை முகப்புத் திரையில் காட்டும். அதன் பட்டனைத் தட்டினால் மற்றொரு ஸ்கிரிப்ட் ஒரு கிளாஸைக் கணக்கில் சேர்த்து விட்ஜெட்டைப் புதுப்பிக்கும். இதற்கு Cove-ஐத் திறக்கத் தேவையில்லை.

## நீங்கள் உருவாக்குவது

ஒரு சிறிய விட்ஜெட்டில் நீர்த்துளி, “8-இல் 5 கிளாஸ்” என்ற உரை, முன்னேற்றப் பட்டை, “+1 கிளாஸ்” பட்டன் இருக்கும். ஒவ்வொரு முறை தட்டும்போதும் ஒரு கிளாஸ் சேரும். தினமும் எண்ணிக்கை பூஜ்ஜியத்திலிருந்து தொடங்கும்.

## தேவையானவை

- iPhone அல்லது iPad-இல் Cove. விட்ஜெட்களுக்கு அனுமதி தேவையில்லை.
- Cove கோப்புறைக்குள் `water` என்ற கோப்புறையில் மூன்று சிறிய கோப்புகள் (எனது iPhone-இல் › Cove › water).

## ஸ்கிரிப்ட் விட்ஜெட்கள் எப்படிச் செயல்படுகின்றன?

- உங்கள் ஸ்கிரிப்ட் அடுக்குகள், உரை, சின்னங்கள், முன்னேற்றப் பட்டை, பட்டன்கள் கொண்ட ஒரு தளவமைப்பை அனுப்பும். Cove அதைச் சேமிக்கும். “Cove Script” விட்ஜெட் அதைக் காட்டும்.
- விட்ஜெட் ஏற்கெனவே சேமித்த தளவமைப்பைப் பயன்படுத்தும். ஒரு ஸ்கிரிப்ட் மீண்டும் `set` அழைக்கும் வரை அதுவே தெரியும்.
- பட்டனுடன் ஒரு ஸ்கிரிப்ட்டின் பெயர் இணைக்கப்படும். பட்டனைத் தட்டினால் அந்த ஸ்கிரிப்ட் பின்னணியில் இயங்கும். பிறகு விட்ஜெட் புதுப்பிக்கப்படும்.
- பட்டன் மூலம் இயங்கும் ஸ்கிரிப்ட்களால் திரையில் எதையும் காட்ட முடியாது. உரையாடல் பெட்டிகள், தேர்விகள் போன்ற Cove திறந்திருக்க வேண்டிய முறைகள் `needs-foreground` பிழையைத் தரும்.

<a id="in-python"></a>

## Python ஸ்கிரிப்ட்கள்

`water/water.py` எண்ணிக்கையைச் சேமித்து விட்ஜெட்டைக் காட்டும்.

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

பட்டன் `water/add.py`-ஐ இயக்கும்.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` எண்ணிக்கையை அதிகரிக்காமல் விட்ஜெட்டைக் காட்டும். விட்ஜெட்டை உருவாக்க இதை ஒருமுறை இயக்குங்கள். மேலுள்ள `refresh` இதை ஏறத்தாழ ஒரு மணி நேரத்துக்கு ஒருமுறை இயக்கும். அதனால் புதிய நாளில் எண்ணிக்கை பூஜ்ஜியமாகும்.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node ஸ்கிரிப்ட்கள்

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

## JSX பயன்படுத்தும் TypeScript ஸ்கிரிப்ட்கள்

`.tsx` கோப்பில் தளவமைப்பை JSX-ஆக எழுதலாம். `VStack`, `Symbol`, `Text`, `Progress`, `Button` போன்றவை `cove`-இலிருந்து வருகின்றன. ஒவ்வொன்றும் மேலே பார்த்த அதே வகைக் கூறை உருவாக்கும். `<Text size={18}>Hi</Text>` என்பது `{ type: 'text', text: 'Hi', size: 18 }` ஆகும். எடிட்டர் அவற்றின் பண்புகளைத் தானாகப் பூர்த்திசெய்ய உதவும், பிழைகளையும் குறிக்கும்.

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

இங்கு JSX செயல்படும் விதம்

- முதல் வரியான `/** @jsxImportSource cove */`, இந்தக் கோப்பின் JSX விட்ஜெட் தளவமைப்புகளை உருவாக்குவதாக TypeScript-க்கும் எடிட்டருக்கும் தெரிவிக்கும். அந்த வரி இல்லாமலும், `cove`-ஐ இறக்குமதி செய்யும், React-ஐக் குறிப்பிடாத `.tsx` கோப்பை Cove இயக்கும். ஆனால் எடிட்டர் பிழைகளைக் காட்டும். கோப்புறை முழுவதற்கும் அதன் `tsconfig.json`-இல் `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` சேருங்கள்.
- `<Text>` உள்ளே இருப்பதுதான் அதன் உரை. `<Button>` அல்லது `<Link>` உள்ளே உள்ள உரை அதன் தலைப்பாகும். மற்ற உட்கூறுகள் அதன் தோற்றத்தை நிர்ணயிக்கும்.
- அடுக்கிலுள்ள உரை, உரைக் கூறாக மாறும். `null`, `false`, `undefined` ஆகியவை தவிர்க்கப்படுவதால் `{done && <Text>Done</Text>}` செயல்படும். `map` மூலம் வரும் பட்டியல்கள் ஒரே மட்டத்துக்குக் கொண்டுவரப்படும்.
- உங்கள் சொந்தக் கூறுகள், ஒரு கூறைத் திருப்பித் தரும் சார்புகள். உதாரணம் `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX-உடன் ஆப்ஜெக்ட்களையும் சேர்க்கலாம். உட்கூறாக `{ type: 'divider' }` கொடுக்கலாம். JSX இல்லாத `.mjs` கோப்பில் கூறுகளை நேரடியாக அழையுங்கள். உதாரணம் `Text({ children: 'Hi' })`.
- `date` கூறுக்கு `DateText` என்ற பெயர் இருப்பதால் JavaScript-இன் `Date` வழக்கம்போல் செயல்படும். `Symbol` அந்தக் கோப்பில் JavaScript-இன் `Symbol`-ஐ மறைக்கும். இரண்டுமே தேவைப்பட்டால் வேறு பெயரில் இறக்குமதி செய்யுங்கள். உதாரணம் `import { Symbol as Icon } from 'cove'`.

## முகப்புத் திரையில் சேருங்கள்

1. `water/show.py` (அல்லது `water/show.mjs`, `water/show.ts`) கோப்பை Cove-இல் ஒருமுறை இயக்குங்கள். Run-ஐத் தட்டலாம் அல்லது டெர்மினலில் Cove கோப்புறையிலிருந்து `python3 water/show.py` இயக்கலாம்.
2. முகப்புத் திரையைத் தொட்டுப் பிடியுங்கள். திருத்து என்பதைத் தட்டி விட்ஜெட்டைச் சேர்ப்பதற்கான விருப்பத்தைத் தேர்ந்தெடுங்கள். Cove-ஐக் கண்டுபிடித்து **Cove Script** என்பதைத் தேர்ந்தெடுங்கள். சிறிய அளவைத் தேர்ந்தெடுத்துச் சேருங்கள்.
3. புதிய விட்ஜெட்டைத் தொட்டுப் பிடித்து, விட்ஜெட்டைத் திருத்தும் விருப்பத்தைத் தட்டுங்கள். **water** என்பதைத் தேர்ந்தெடுங்கள்.
4. “+1 glass” என்பதைத் தட்டுங்கள். சிறிது நேரத்தில் எண்ணிக்கை உயரும்.

தளவமைப்பில் உள்ள ஸ்கிரிப்ட் பாதைகள் (பட்டனின் `script`, `refresh`) Cove கோப்புறையைச் சார்ந்த பாதைகளாகவோ முழுப் பாதைகளாகவோ இருக்கலாம்.

## தளவமைப்பின் அடிப்படைகள்

ஒரு கூறு என்பது `{"type": ..., ...}`. அடுக்குகளுக்கு `children` இருக்கும். கூறு வகைகள் `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbol பெயர்), `image` (கோப்பின் பாதை, படத்தை Cove நகலெடுத்துச் சுருக்கும்), `spacer`, `divider`, `date` (நிகழ்நேரக் கவுண்ட்டவுன் அல்லது சார்பு நேரம்), `gauge`, `progress`, `button`, `link`. ஒவ்வொரு கூறும் `padding`, `frame`, `background`, `cornerRadius`, `opacity`, `foreground` ஆகியவற்றை ஏற்கும். நிறங்களை `#RRGGBB` வடிவிலோ `blue`, `secondary`, `accent` போன்ற பெயர்களிலோ கொடுக்கலாம். நிறங்களின் பட்டியல் படிப்படியான நிறமாற்றத்தை உருவாக்கும்.

JSX-இல் அதே பண்புகளைக் கொண்ட கூறுகள் `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date`-க்கு), `Gauge`, `Progress`, `Button`, `Link`.

வெவ்வேறு அளவுகளுக்கு `families` கொடுங்கள். உதாரணம் `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. தனிக் கூறு இல்லாத அளவு `content`-ஐப் பயன்படுத்தும். முழுப் பட்டியல் [extension.widget.set](../reference/extension.md#extension.widget.set) பக்கத்தில் உள்ளது.

## வரம்புகள்

- ஒரு விட்ஜெட்டுக்கு அதிகபட்சம் 500 கூறுகள், 24 அடுக்கு ஆழம், 256 KB தளவமைப்பு, 10 படங்கள். இதை மீறினால் `invalid-input` பிழை வரும்.
- புதுப்பிப்பு ஸ்கிரிப்ட் ஏறத்தாழ ஒவ்வொரு `minutes` நிமிடத்துக்கும் (குறைந்தது 15) இயங்கும். சரியான நேரத்தை iOS முடிவு செய்யும். பெரும்பாலும் சற்றுத் தாமதமாகும்.
- ஸ்கிரிப்ட் `set` அழைக்கும்போதுதான் விட்ஜெட் மாறும். கடிகாரம், கவுண்ட்டவுன் ஆகியவற்றுக்கு `date` கூறைப் பயன்படுத்துங்கள். அது தானாகப் புதுப்பிக்கப்படும்.
- பட்டன் மற்றும் புதுப்பிப்பு ஸ்கிரிப்ட்களுக்கு சாளரம் கிடையாது. அறிவிப்புகள், கோப்புகள், காலெண்டர் போன்ற திரை தேவையில்லாத முறைகள் செயல்படும். `ui.*`, தேர்விகள், அதிர்வுப் பின்னூட்டம் ஆகியவை செயல்படாது.

## சிக்கல் ஏற்பட்டால்

- காட்டுவதற்கு எதுவும் இல்லை என்று விட்ஜெட் சொன்னால், `show.py`-ஐ ஒருமுறை இயக்குங்கள். பிறகு விட்ஜெட்டைத் திருத்தி மீண்டும் `water`-ஐத் தேர்ந்தெடுங்கள்.
- தட்டினால் எதுவும் நடக்கவில்லை என்றால், பட்டனின் `script` பாதை Cove கோப்புறையிலிருந்து ஏற்கெனவே உள்ள கோப்பைச் சுட்ட வேண்டும். பிழைகளைப் பார்க்க டெர்மினலில் `python3 water/add.py` இயக்குங்கள்.
- `invalid-input` வந்தால், ID-யில் எழுத்துகள், எண்கள், `.`, `_`, `-` தவிர வேறு எழுத்துக்குறிகள் உள்ளன அல்லது தளவமைப்பு மேலுள்ள வரம்புகளில் ஒன்றை மீறுகிறது. பிழைச் செய்தி காரணத்தைக் காட்டும்.

## அடுத்த படிகள்

- ஒரே கோப்பிலுள்ள பதிப்பைப் பார்க்க Cove உதாரணங்களில் `cove-sdk` கோப்புறையைத் திறங்கள். `widget_counter.py` என்பது +1 பட்டன் மூலம் அதே ஸ்கிரிப்ட்டை இயக்கும் எண்ணி. அங்குள்ள `water_widget.tsx` இந்த விட்ஜெட்டை ஒரே TSX கோப்பில் உருவாக்கும். `countdown.mjs` ஒரு நேரலைச் செயல்பாட்டைக் காட்டும்.
- விட்ஜெட்களைப் பட்டியலிடவும் நீக்கவும் [extension.widget.list](../reference/extension.md#extension.widget.list), [extension.widget.remove](../reference/extension.md#extension.widget.remove) ஆகியவற்றைப் பாருங்கள்.
- தண்ணீர் குடிக்கத் தினசரி அறிவிப்பை அமைக்க [ஒரே காலை அறிவிப்பில் இன்றைய நிகழ்வுகள்](morning-agenda.md) பக்கத்தைப் பாருங்கள்.
- சாளரமின்றி ஸ்கிரிப்ட்களை இயக்குவது பற்றி [அடிப்படைக் கருத்துகள்](../concepts.md) பக்கத்தில் மேலும் படிக்கலாம்.

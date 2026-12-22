# બટનવાળું પાણીની ગણતરીનું વિજેટ

સ્ક્રિપ્ટ `extension.widget.set` વડે વિજેટનું લેઆઉટ મોકલે છે. વિજેટ તે હોમ સ્ક્રીન પર બતાવે છે. તેનું બટન Cove ખોલ્યા વિના બીજી સ્ક્રિપ્ટ ચલાવે છે, જે એક ગ્લાસ ગણે છે અને વિજેટ ફરી દોરે છે.

## તમે શું બનાવશો

નાના વિજેટમાં પાણીનું ટીપું, “8 માંથી 5 ગ્લાસ”, પ્રગતિ બતાવતો બાર અને “+1 glass” બટન હશે. દરેક ટૅપથી એક ગ્લાસ ઉમેરાય છે. દરરોજ ગણતરી નવેસરથી શરૂ થાય છે.

## શું જોઈએ

- iPhone કે iPad પર Cove. વિજેટ માટે કોઈ પરવાનગીની જરૂર નથી.
- Cove ના ફોલ્ડરમાં `water` ફોલ્ડરની અંદર ત્રણ નાની ફાઇલ (મારા iPhone પર › Cove › water).

## સ્ક્રિપ્ટ વિજેટ કેવી રીતે કામ કરે છે

- તમારી સ્ક્રિપ્ટ સ્ટૅક, ટેક્સ્ટ, ચિહ્નો, પ્રગતિ બાર અને બટન ધરાવતું લેઆઉટ મોકલે છે. Cove તેને સાચવે છે અને “Cove Script” વિજેટ તેને દોરે છે.
- સ્ક્રિપ્ટ ફરી `set` કૉલ કરે ત્યાં સુધી વિજેટ છેલ્લું લેઆઉટ બતાવે છે. તેને દોરવા માટે વિજેટે જાતે સ્ક્રિપ્ટ ચલાવવી પડતી નથી.
- બટનમાં સ્ક્રિપ્ટનું નામ આપો. બટન પર ટૅપ કરતાં સ્ક્રિપ્ટ બૅકગ્રાઉન્ડમાં ચાલે છે અને પછી વિજેટ ફરી દોરાય છે.
- બટનથી ચાલતી સ્ક્રિપ્ટ સ્ક્રીન પર કંઈ બતાવી શકતી નથી. ડાયલૉગ, પિકર અને Cove ખુલ્લું હોવું જરૂરી હોય તેવી બીજી મેથડ `needs-foreground` આપે છે.

<a id="in-python"></a>

## Python સ્ક્રિપ્ટ

`water/water.py` ગણતરી સાચવે છે અને વિજેટ દોરે છે.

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

બટન `water/add.py` ચલાવે છે.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` ગણતરી વધાર્યા વિના વિજેટ દોરે છે. વિજેટ બનાવવા તેને એક વાર ચલાવો. ઉપરનું `refresh` પણ તેને લગભગ દર કલાકે ચલાવે છે, જેથી નવા દિવસે ગણતરી શૂન્યથી શરૂ થાય.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node સ્ક્રિપ્ટ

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

## JSX સાથે TypeScript સ્ક્રિપ્ટ

`.tsx` ફાઇલમાં લેઆઉટ JSX માં લખી શકો છો. `VStack`, `Symbol`, `Text`, `Progress`, `Button` અને બીજા કૉમ્પોનન્ટ `cove` માંથી આવે છે. દરેક ઉપર જેવો જ નોડ બનાવે છે. ઉદાહરણ તરીકે `<Text size={18}>Hi</Text>` એટલે `{ type: 'text', text: 'Hi', size: 18 }`. એડિટર તેમના પ્રોપ્સ પૂરાં કરવામાં મદદ કરે છે અને ભૂલો બતાવે છે.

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

અહીં JSX આ રીતે કામ કરે છે.

- પહેલી લાઇન `/** @jsxImportSource cove */` TypeScript અને એડિટરને જણાવે છે કે આ ફાઇલનું JSX વિજેટ લેઆઉટ બનાવે છે. તેના વિના પણ Cove એવી `.tsx` ફાઇલ ચલાવે છે જે `cove` ઇમ્પોર્ટ કરે છે અને React નો ઉલ્લેખ કરતી નથી. જોકે એડિટર ભૂલો બતાવે છે. આખા ફોલ્ડર માટે તેના `tsconfig.json` માં `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` મૂકો.
- `<Text>` ની અંદરનું લખાણ તેનો ટેક્સ્ટ બને છે. `<Button>` અથવા `<Link>` ની અંદરનું લખાણ તેનું શીર્ષક બને છે. બાકીનાં ચાઇલ્ડ એલિમેન્ટ તેનો દેખાવ નક્કી કરે છે.
- સ્ટૅકમાં લખાણ ટેક્સ્ટ નોડ બને છે. `null`, `false` અને `undefined` છોડી દેવાય છે, એટલે `{done && <Text>Done</Text>}` કામ કરે છે. `map` થી બનેલી સૂચિઓ એક સ્તરે ગોઠવાય છે.
- પોતાના કૉમ્પોનન્ટ માટે નોડ આપતું ફંક્શન લખો, જેમ કે `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX અને ઑબ્જેક્ટ સાથે વાપરી શકાય છે. ચાઇલ્ડ એલિમેન્ટ `{ type: 'divider' }` હોઈ શકે છે. JSX વિનાની `.mjs` ફાઇલમાં કૉમ્પોનન્ટને `Text({ children: 'Hi' })` ની જેમ કૉલ કરો.
- `date` નોડનું કૉમ્પોનન્ટ `DateText` છે, એટલે JavaScript નું પોતાનું `Date` પણ કામ કરે છે. `Symbol` તે ફાઇલમાં JavaScript ના પોતાના `Symbol` ને ઢાંકી દે છે. બંને જોઈએ તો તેને અલગ નામથી ઇમ્પોર્ટ કરો, જેમ કે `import { Symbol as Icon } from 'cove'`.

## હોમ સ્ક્રીન પર ઉમેરો

1. Cove માં `water/show.py` (અથવા `water/show.mjs`, `water/show.ts`) એક વાર ચલાવો. Run પર ટૅપ કરો અથવા Cove ના ફોલ્ડરમાંથી ટર્મિનલમાં `python3 water/show.py` લખો.
2. હોમ સ્ક્રીનને દબાવી રાખો, સંપાદિત કરો અને પછી વિજેટ ઉમેરો પર ટૅપ કરો. Cove શોધીને **Cove Script** પસંદ કરો. નાનું કદ પસંદ કરીને ઉમેરો.
3. નવા વિજેટને દબાવી રાખો અને વિજેટ સંપાદિત કરો પર ટૅપ કરો. **water** પસંદ કરો.
4. “+1 glass” પર ટૅપ કરો. થોડી વારમાં ગણતરી વધશે.

લેઆઉટમાં સ્ક્રિપ્ટના પાથ (બટનનો `script`, `refresh`) Cove ના ફોલ્ડરની સાપેક્ષ અથવા સંપૂર્ણ હોઈ શકે છે.

## લેઆઉટની મૂળભૂત બાબતો

નોડ `{"type": ..., ...}` સ્વરૂપે લખાય છે. સ્ટૅકમાં `children` હોય છે. ઉપલબ્ધ પ્રકારો `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbol નું નામ), `image` (ફાઇલનો પાથ, Cove તેની નાની નકલ બનાવે છે), `spacer`, `divider`, `date` (ચાલુ કાઉન્ટડાઉન કે સાપેક્ષ સમય), `gauge`, `progress`, `button` અને `link` છે. દરેક નોડ `padding`, `frame`, `background`, `cornerRadius`, `opacity` અને `foreground` સ્વીકારે છે. રંગ `#RRGGBB` અથવા `blue`, `secondary` કે `accent` જેવાં નામથી આપો. રંગોની સૂચિ ગ્રેડિયન્ટ બનાવે છે.

JSX માં આ પ્રકારો એ જ પ્રોપ્સ ધરાવતા કૉમ્પોનન્ટ છે. તેમાં `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date` માટે), `Gauge`, `Progress`, `Button` અને `Link` સામેલ છે.

જુદાં કદ માટે `families` આપો, જેમ કે `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. જે કદ માટે પોતાનો નોડ ન હોય તે `content` વાપરે છે. સંપૂર્ણ સૂચિ [extension.widget.set](../reference/extension.md#extension.widget.set) માં છે.

## મર્યાદાઓ

- દરેક વિજેટ માટે વધુમાં વધુ 500 નોડ, 24 સ્તરની ઊંડાઈ, 256 KB નું લેઆઉટ અને 10 ચિત્ર માન્ય છે. મોટું લેઆઉટ `invalid-input` આપે છે.
- રિફ્રેશ સ્ક્રિપ્ટ લગભગ દર `minutes` મિનિટે ચાલે છે (ઓછામાં ઓછી 15). ખરેખર ક્યારે ચલાવવી તે iOS નક્કી કરે છે અને ઘણી વાર મોડું થાય છે.
- સ્ક્રિપ્ટ `set` કૉલ કરે ત્યારે જ વિજેટ બદલાય છે. ઘડિયાળ અને કાઉન્ટડાઉન માટે `date` નોડ વાપરો, જે જાતે અપડેટ થાય છે.
- બટન અને રિફ્રેશ સ્ક્રિપ્ટ વિન્ડો વિના ચાલે છે. સૂચનાઓ, ફાઇલો, કૅલેન્ડર અને ઇન્ટરફેસની જરૂર ન હોય તેવી મેથડ કામ કરે છે. `ui.*`, પિકર અને હૅપ્ટિક્સ ઉપલબ્ધ નથી.

## મુશ્કેલી પડે ત્યારે

- વિજેટ કહે કે બતાવવા માટે કંઈ નથી તો `show.py` એક વાર ચલાવો, પછી વિજેટ સંપાદિત કરીને ફરી `water` પસંદ કરો.
- ટૅપ કરતાં કંઈ ન થાય તો ખાતરી કરો કે બટનનો `script` પાથ Cove ના ફોલ્ડરની સાપેક્ષ છે અને ફાઇલ ખરેખર ત્યાં છે. ભૂલો જોવા ટર્મિનલમાં `python3 water/add.py` ચલાવી જુઓ.
- `invalid-input` આવે તો ID માં અક્ષરો, અંકો, `.`, `_` અને `-` સિવાયનાં ચિહ્નો છે અથવા લેઆઉટ ઉપરની કોઈ મર્યાદા વટાવે છે. ચોક્કસ કારણ મેસેજમાં મળે છે.

## આગળ શું?

- એક જ ફાઇલનું સંસ્કરણ Cove ના ઉદાહરણોના `cove-sdk` ફોલ્ડરમાં છે. `widget_counter.py` નું +1 બટન એ જ સ્ક્રિપ્ટ ચલાવે છે. ત્યાંનું `water_widget.tsx` આ વિજેટને એક TSX ફાઇલમાં બનાવે છે. `countdown.mjs` લાઇવ ઍક્ટિવિટી બતાવે છે.
- વિજેટની સૂચિ જોવા અને વિજેટ દૂર કરવા [extension.widget.list](../reference/extension.md#extension.widget.list) અને [extension.widget.remove](../reference/extension.md#extension.widget.remove) વાપરો.
- પાણી પીવાનું રોજ યાદ અપાવવા માટે [એક સવારની સૂચનામાં તમારો આખો દિવસ](morning-agenda.md) જુઓ.
- વિન્ડો વિના સ્ક્રિપ્ટ ચલાવવા વિશે વધુ જાણવા [મૂળભૂત ખ્યાલો](../concepts.md) જુઓ.

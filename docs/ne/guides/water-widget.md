# पानीको हिसाब राख्ने बटनसहितको विजेट

एउटा स्क्रिप्टले `extension.widget.set` बाट विजेटको लेआउट पठाउँछ। विजेट होम स्क्रिनमा देखिन्छ। त्यसको बटनले Cove नखोली अर्को स्क्रिप्ट चलाउँछ, जसले एक गिलास थपेर विजेट फेरि देखाउँछ।

## तपाईंले बनाउने विजेट

सानो विजेटमा पानीको थोपा, “८ मध्ये ५ गिलास”, प्रगति पट्टी र “+१ गिलास” बटन हुन्छ। हरेक पटक बटन थिच्दा एक गिलास थपिन्छ। हरेक दिन गन्ती फेरि शून्यबाट सुरु हुन्छ।

## चाहिने कुरा

- iPhone वा iPad मा Cove। विजेटलाई कुनै अनुमति चाहिँदैन।
- Cove को फोल्डरभित्रको `water` फोल्डरमा तीनवटा छोटा फाइल (On My iPhone › Cove › water)।

## स्क्रिप्ट विजेटले कसरी काम गर्छ

- स्क्रिप्टले स्ट्याक, पाठ, चिह्न, प्रगति पट्टी र बटनसहितको लेआउट पठाउँछ। Cove ले त्यसलाई सेभ गर्छ र “Cove Script” विजेटले देखाउँछ।
- स्क्रिप्टले फेरि `set` कल नगरेसम्म विजेटले अघिल्लो लेआउट देखाइरहन्छ। विजेट देखाउन हरेक पटक स्क्रिप्ट चल्दैन।
- बटनमा स्क्रिप्टको नाम तोकिएको हुन्छ। बटन थिच्दा स्क्रिप्ट पृष्ठभूमिमा चल्छ र विजेट फेरि देखाइन्छ।
- बटनबाट चल्ने स्क्रिप्टले स्क्रिनमा केही देखाउन सक्दैन। संवाद बाकस, फाइल छान्ने सुविधा र Cove खुला हुँदा मात्र चल्ने अरू मेथडले `needs-foreground` त्रुटि दिन्छन्।

<a id="in-python"></a>

## Python का स्क्रिप्ट

`water/water.py` ले गन्ती राख्छ र विजेट देखाउँछ।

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

बटनले `water/add.py` चलाउँछ।

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` ले गन्ती नबढाई विजेट देखाउँछ। विजेट बनाउन यसलाई एक पटक चलाउनुहोस्। माथिको `refresh` ले पनि करिब हरेक घण्टा यही स्क्रिप्ट चलाउँछ, त्यसैले नयाँ दिनमा गन्ती शून्यबाट सुरु हुन्छ।

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node का स्क्रिप्ट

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

## JSX प्रयोग गर्ने TypeScript स्क्रिप्ट

`.tsx` फाइलमा लेआउट JSX मा लेख्न मिल्छ। `VStack`, `Symbol`, `Text`, `Progress`, `Button` र अरू कम्पोनेन्ट `cove` बाट आउँछन्। हरेकले माथिकै जस्तो नोड बनाउँछ। `<Text size={18}>Hi</Text>` भनेको `{ type: 'text', text: 'Hi', size: 18 }` हो। एडिटरले तिनका props पूरा गर्न सुझाव दिन्छ र गल्ती देखाउँछ।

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

यहाँ JSX ले यसरी काम गर्छ।

- पहिलो लाइन `/** @jsxImportSource cove */` ले यस फाइलको JSX बाट विजेटको लेआउट बन्छ भनेर TypeScript र एडिटरलाई बताउँछ। त्यो लाइन नभए पनि `cove` इम्पोर्ट गर्ने र React उल्लेख नगर्ने `.tsx` फाइल Cove मा चल्छ, तर एडिटरले त्रुटि देखाउँछ। पूरै फोल्डरका लागि त्यसको `tsconfig.json` मा `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` राख्नुहोस्।
- `<Text>` भित्र लेखिएको कुरा त्यसको पाठ हो। `<Button>` वा `<Link>` भित्रको पाठ त्यसको शीर्षक हो। अरू चाइल्ड नोडले त्यसको स्वरूप तय गर्छन्।
- स्ट्याकभित्रको पाठ टेक्स्ट नोड बन्छ। `null`, `false` र `undefined` छोडिन्छन्, त्यसैले `{done && <Text>Done</Text>}` चल्छ। `map` बाट आएका सूची एउटै तहमा मिलाइन्छन्।
- आफ्नै कम्पोनेन्ट बनाउन नोड फर्काउने फङ्सन लेख्नुहोस्। जस्तै, `function Drop() { return <Symbol name="drop.fill" />; }`।
- JSX र अब्जेक्ट सँगै राख्न मिल्छ। चाइल्ड नोड `{ type: 'divider' }` हुन सक्छ। JSX नभएको `.mjs` फाइलमा कम्पोनेन्टलाई यसरी कल गर्नुहोस्: `Text({ children: 'Hi' })`।
- `date` नोडको कम्पोनेन्ट `DateText` हो। यसले JavaScript कै `Date` चलाउन दिन्छ। `Symbol` ले त्यस फाइलमा JavaScript को `Symbol` लाई छोप्छ। दुवै चाहिन्छ भने अर्को नाममा इम्पोर्ट गर्नुहोस्: `import { Symbol as Icon } from 'cove'`।

## होम स्क्रिनमा राख्नुहोस्

1. Cove मा `water/show.py` (वा `water/show.mjs`, `water/show.ts`) एक पटक चलाउनुहोस्। Run थिच्नुहोस् वा टर्मिनलमा Cove को फोल्डरबाट `python3 water/show.py` चलाउनुहोस्।
2. होम स्क्रिन छोएर थिचिराख्नुहोस्। Edit अनि Add Widget थिच्नुहोस्। Cove खोजेर **Cove Script** रोज्नुहोस्। सानो आकार छानेर थप्नुहोस्।
3. नयाँ विजेट छोएर थिचिराख्नुहोस् र Edit Widget थिच्नुहोस्। **water** छान्नुहोस्।
4. “+1 glass” थिच्नुहोस्। एकछिनमा गन्ती बढ्छ।

लेआउटमा स्क्रिप्टको पथ (बटनको `script` वा `refresh`) Cove को फोल्डरबाट सुरु हुने सापेक्ष पथ वा पूर्ण पथ हुन सक्छ।

## लेआउटका आधारभूत कुरा

नोड भनेको `{"type": ..., ...}` हो। स्ट्याकमा `children` पनि हुन्छ। नोडका प्रकार हुन् `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbol को नाम), `image` (फाइलको पथ, Cove ले त्यसलाई कपी गरेर सानो बनाउँछ), `spacer`, `divider`, `date` (चलिरहने काउन्टडाउन वा सापेक्ष समय), `gauge`, `progress`, `button` र `link`। हरेक नोडमा `padding`, `frame`, `background`, `cornerRadius`, `opacity` र `foreground` दिन मिल्छ। रङ `#RRGGBB` वा `blue`, `secondary` र `accent` जस्ता नाममा दिन सकिन्छ। रङको सूचीले ग्रेडियन्ट बनाउँछ।

JSX मा यी प्रकार उही props लिने कम्पोनेन्ट हुन्। `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date` का लागि), `Gauge`, `Progress`, `Button` र `Link`।

फरक आकारका लागि `families` दिनुहोस्: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`। आफ्नै नोड नतोकिएको आकारले `content` प्रयोग गर्छ। पूरा सूची [extension.widget.set](../reference/extension.md#extension.widget.set) मा छ।

## सीमाहरू

- हरेक विजेटमा बढीमा ५०० नोड, २४ तह, २५६ KB को लेआउट र १० तस्बिर राख्न मिल्छ। सीमा नाघ्दा `invalid-input` आउँछ।
- रिफ्रेस स्क्रिप्ट करिब हरेक `minutes` मिनेटमा चल्छ (कम्तीमा १५)। चल्ने वास्तविक समय iOS ले तय गर्छ र प्रायः केही ढिलो हुन्छ।
- स्क्रिप्टले `set` कल गरेपछि मात्र विजेट बदलिन्छ। घडी र काउन्टडाउनका लागि आफैँ अपडेट हुने `date` नोड प्रयोग गर्नुहोस्।
- बटन र रिफ्रेसका स्क्रिप्टको विन्डो हुँदैन। सूचना, फाइल, क्यालेन्डर र स्क्रिनमा केही नदेखाउने अरू मेथड चल्छन्। `ui.*`, छान्ने संवाद बाकस र स्पर्श प्रतिक्रिया चल्दैनन्।

## समस्या आइपर्दा

- विजेटले देखाउने केही छैन भन्छ भने `show.py` एक पटक चलाउनुहोस्। त्यसपछि विजेट सम्पादन गरेर फेरि `water` छान्नुहोस्।
- बटन थिच्दा केही भएन भने त्यसको `script` पथ Cove को फोल्डरबाट सुरु हुने र अवस्थित फाइलमा पुग्ने हुनुपर्छ। त्रुटि हेर्न टर्मिनलमा `python3 water/add.py` चलाएर हेर्नुहोस्।
- `invalid-input` आएमा ID मा अक्षर, अङ्क, `.`, `_` र `-` बाहेकका चिह्न छन् वा लेआउटले माथिको कुनै सीमा नाघेको छ। कुन समस्या हो भन्ने सन्देशमा देखिन्छ।

## अब के गर्ने

- एउटै फाइलको संस्करण Cove को Examples भित्रको `cove-sdk` फोल्डरमा छ। `widget_counter.py` को +1 बटनले उही स्क्रिप्ट चलाउँछ। `water_widget.tsx` मा यही विजेट एउटै TSX फाइलमा छ। `countdown.mjs` ले Live Activity देखाउँछ।
- विजेटको सूची हेर्न र हटाउन [extension.widget.list](../reference/extension.md#extension.widget.list) र [extension.widget.remove](../reference/extension.md#extension.widget.remove) प्रयोग गर्नुहोस्।
- पानी पिउने दैनिक सूचना राख्न [बिहानको एउटै सूचनामा आजको तालिका](morning-agenda.md) हेर्नुहोस्।
- विन्डोबिना स्क्रिप्ट चलाउनेबारे [आधारभूत कुरा](../concepts.md) हेर्नुहोस्।

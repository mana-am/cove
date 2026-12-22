# पाण्याचे ग्लास मोजणारे बटण असलेले विजेट

स्क्रिप्ट `extension.widget.set` ने विजेटचा लेआउट ठरवते. विजेट तो होम स्क्रीनवर दाखवते. त्याचे बटण दाबल्यावर दुसरी स्क्रिप्ट Cove न उघडता एक ग्लास मोजते आणि विजेट पुन्हा दाखवते.

## तुम्ही काय बनवाल

एक छोटे विजेट. त्यात पाण्याचा थेंब, “8 पैकी 5 ग्लास”, प्रगतीची पट्टी आणि “+1 ग्लास” बटण असेल. प्रत्येक टॅपने एक ग्लास वाढतो. दररोज मोजणी पुन्हा सुरू होते.

## काय लागेल

- iPhone किंवा iPad वर Cove. विजेटना कोणत्याही परवानग्या लागत नाहीत.
- Cove च्या फोल्डरमधील `water` फोल्डरमध्ये तीन छोट्या फाइल्स (माझ्या iPhone वर › Cove › water).

## स्क्रिप्ट विजेट कसे चालतात

- तुमची स्क्रिप्ट स्टॅक, मजकूर, चिन्हे, प्रगतीची पट्टी आणि बटणे असलेला लेआउट पाठवते. Cove तो साठवते आणि “Cove Script” विजेट तो दाखवते.
- विजेट स्वतःचा लेआउट दाखवण्यासाठी तुमची स्क्रिप्ट चालवत नाही. एखादी स्क्रिप्ट पुन्हा `set` कॉल करेपर्यंत शेवटचा लेआउट दिसतो.
- बटणात स्क्रिप्टचे नाव दिलेले असते. बटण टॅप केल्यावर ती स्क्रिप्ट पार्श्वभूमीत चालते आणि नंतर विजेट पुन्हा दाखवले जाते.
- बटणाने चालणाऱ्या स्क्रिप्ट स्क्रीनवर काहीही दाखवू शकत नाहीत. डायलॉग, निवड साधने आणि Cove उघडे असणे आवश्यक असलेल्या इतर मेथड `needs-foreground` एरर देतात.

<a id="in-python"></a>

## Python मधील स्क्रिप्ट

`water/water.py` मोजणी ठेवते आणि विजेट दाखवते.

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

बटण `water/add.py` चालवते.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` मोजणी न वाढवता विजेट दाखवते. विजेट तयार करण्यासाठी ती एकदा चालवा. वरचे `refresh` ती साधारण दर तासाला चालवते, त्यामुळे नवीन दिवसाची मोजणी शून्यापासून सुरू होते.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node मधील स्क्रिप्ट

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

## JSX वापरून TypeScript मधील स्क्रिप्ट

`.tsx` फाइलमध्ये लेआउट JSX मध्ये लिहिता येतो. `VStack`, `Symbol`, `Text`, `Progress`, `Button` आणि इतर कंपोनंट `cove` मधून येतात. प्रत्येक कंपोनंट वरच्या उदाहरणातल्याच प्रकारचा नोड तयार करतो. उदा. `<Text size={18}>Hi</Text>` म्हणजे `{ type: 'text', text: 'Hi', size: 18 }`. एडिटर त्यांचे प्रॉप्स पूर्ण करायला मदत करतो आणि चुका दाखवतो.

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

इथे JSX असे काम करते.

- पहिली ओळ, `/** @jsxImportSource cove */`, या फाइलमधील JSX विजेट लेआउट तयार करते हे TypeScript आणि एडिटरला सांगते. ती ओळ नसली तरी `cove` इंपोर्ट करणारी आणि React चा उल्लेख नसलेली `.tsx` फाइल Cove चालवते. मात्र एडिटर एरर दाखवतो. संपूर्ण फोल्डरसाठी त्याच्या `tsconfig.json` मध्ये `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` ठेवा.
- `<Text>` मधील मजकूर तसाच दिसतो. `<Button>` किंवा `<Link>` मधील मजकूर त्याचे शीर्षक बनतो. इतर चाइल्ड घटक त्याचे रूप ठरवतात.
- स्टॅकमधील मजकुराचा टेक्स्ट नोड होतो. `null`, `false` आणि `undefined` वगळले जातात, त्यामुळे `{done && <Text>Done</Text>}` चालते. `map` मधून आलेल्या याद्यांतील घटक एका पातळीवर आणले जातात.
- स्वतःचे कंपोनंट नोड परत देणारी फंक्शन असतात. उदा. `function Drop() { return <Symbol name="drop.fill" />; }`.
- JSX आणि ऑब्जेक्ट एकत्र वापरता येतात. चाइल्ड घटक `{ type: 'divider' }` असू शकतो. JSX नसलेल्या `.mjs` फाइलमध्ये कंपोनंटला थेट कॉल करा. उदा. `Text({ children: 'Hi' })`.
- `date` नोडसाठी `DateText` नाव आहे, त्यामुळे JavaScript चे स्वतःचे `Date` चालत राहते. त्या फाइलमध्ये `Symbol` हे नाव JavaScript च्या `Symbol` ला झाकते. दोन्ही लागल्यास दुसरे नाव देऊन इंपोर्ट करा. उदा. `import { Symbol as Icon } from 'cove'`.

## होम स्क्रीनवर जोडा

1. Cove मध्ये `water/show.py` (किंवा `water/show.mjs`, `water/show.ts`) एकदा चालवा. Run टॅप करा किंवा Cove च्या फोल्डरमधून टर्मिनलमध्ये `python3 water/show.py` टाइप करा.
2. होम स्क्रीनला स्पर्श करून धरून ठेवा. संपादित करण्याचा पर्याय टॅप करा, मग विजेट जोडण्याचा पर्याय निवडा. Cove शोधा आणि **Cove Script** निवडा. छोटा आकार निवडून विजेट जोडा.
3. नवीन विजेटला स्पर्श करून धरून ठेवा, मग विजेट संपादित करण्याचा पर्याय टॅप करा. **water** निवडा.
4. “+1 ग्लास” टॅप करा. थोड्या वेळात आकडा वाढेल.

लेआउटमधील स्क्रिप्ट पाथ (बटणाचे `script`, `refresh`) Cove च्या फोल्डरच्या संदर्भात किंवा पूर्ण पाथ म्हणून द्या.

## लेआउटची मूलतत्त्वे

नोड `{"type": ..., ...}` असा असतो. स्टॅकसाठी `children` असते. उपलब्ध प्रकार `vstack`, `hstack`, `zstack`, `text`, `symbol` (SF Symbol चे नाव), `image` (फाइलचा पाथ. Cove प्रतिमा कॉपी करून लहान करते), `spacer`, `divider`, `date` (चालू काउंटडाउन किंवा सापेक्ष वेळ), `gauge`, `progress`, `button` आणि `link` आहेत. प्रत्येक नोड `padding`, `frame`, `background`, `cornerRadius`, `opacity` आणि `foreground` स्वीकारतो. रंगासाठी `#RRGGBB` किंवा `blue`, `secondary`, `accent` यांसारखी नावे वापरा. रंगांची यादी दिल्यास ग्रेडियंट तयार होतो.

JSX मध्ये हे प्रकार त्याच प्रॉप्सचे कंपोनंट आहेत. ते म्हणजे `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date` साठी), `Gauge`, `Progress`, `Button` आणि `Link`.

वेगवेगळ्या आकारांसाठी `families` द्या. उदा. `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. ज्या आकाराला स्वतंत्र नोड दिलेला नाही, तो `content` वापरतो. पूर्ण यादी [extension.widget.set](../reference/extension.md#extension.widget.set) मध्ये आहे.

## मर्यादा

- एका विजेटमध्ये कमाल 500 नोड, 24 पातळ्यांपर्यंत खोली, 256 KB चा लेआउट आणि 10 प्रतिमा असू शकतात. यापेक्षा मोठ्या लेआउटसाठी `invalid-input` येतो.
- रिफ्रेश स्क्रिप्ट साधारण दर `minutes` मिनिटांनी (किमान 15) चालते. नेमकी वेळ iOS ठरवते आणि अनेकदा स्क्रिप्ट उशिरा चालते.
- स्क्रिप्ट `set` कॉल करते तेव्हाच विजेट बदलते. घड्याळ आणि काउंटडाउनसाठी `date` नोड वापरा. तो आपोआप अपडेट होतो.
- बटण आणि रिफ्रेश स्क्रिप्टना विंडो नसते. सूचना, फाइल्स, कॅलेंडर आणि स्क्रीनची गरज नसलेल्या इतर मेथड चालतात. `ui.*`, निवड साधने आणि हॅप्टिक्स उपलब्ध नसतात.

## अडचण आल्यास

- विजेटमध्ये दाखवायला काही नाही असे दिसल्यास `show.py` एकदा चालवा. मग विजेट संपादित करून `water` पुन्हा निवडा.
- टॅप केल्यावर काहीच होत नसेल तर बटणाचे `script` मूल्य Cove च्या फोल्डरपासून मोजलेल्या, अस्तित्वात असलेल्या फाइलचा पाथ आहे का ते पाहा. एरर पाहण्यासाठी टर्मिनलमध्ये `python3 water/add.py` चालवून पाहा.
- `invalid-input` आल्यास ID मध्ये अक्षरे, अंक, `.`, `_` आणि `-` यांखेरीज इतर चिन्हे असू शकतात किंवा लेआउटने वरची एखादी मर्यादा ओलांडली असेल. नेमके कारण संदेशात दिसते.

## पुढे काय पाहावे

- एकाच फाइलमधील आवृत्तीसाठी Cove च्या उदाहरणांतील `cove-sdk` फोल्डर पाहा. त्यातील `widget_counter.py` हा काउंटर आहे, ज्याचे +1 बटण तीच स्क्रिप्ट चालवते. तिथली `water_widget.tsx` हेच विजेट एका TSX फाइलमध्ये देते. `countdown.mjs` लाइव्ह अ‍ॅक्टिव्हिटी दाखवते.
- विजेटची यादी पाहण्यासाठी आणि ती काढण्यासाठी [extension.widget.list](../reference/extension.md#extension.widget.list) आणि [extension.widget.remove](../reference/extension.md#extension.widget.remove) वापरा.
- पाणी पिण्याची रोजची सूचना लावण्यासाठी [सकाळच्या एका सूचनेत तुमचा दिवस](morning-agenda.md) पाहा.
- विंडोशिवाय स्क्रिप्ट चालवण्याबद्दल अधिक माहिती [मूलभूत संकल्पनांमध्ये](../concepts.md) आहे.

# बटन वाला वॉटर विजेट

एक स्क्रिप्ट `extension.widget.set` के साथ विजेट का लेआउट बताती है; विजेट इसे होम स्क्रीन पर दिखाता है, और इसका बटन एक दूसरी स्क्रिप्ट चलाता है जो एक गिलास गिनती है और Cove को खोले बिना विजेट को फिर से बनाती है।

## आप क्या बनाएंगे

एक छोटा विजेट: एक बूंद, "5 of 8 glasses", एक प्रोग्रेस बार और एक "+1 glass" बटन। हर टैप पर एक गिलास जुड़ जाता है। गिनती हर दिन फिर से शुरू होती है।

## आपको क्या चाहिए

- iPhone या iPad पर Cove। कोई अनुमति नहीं: विजेट्स को किसी अनुमति की ज़रूरत नहीं होती।
- Cove के फ़ोल्डर (मेरे iPhone पर › Cove › water) में `water` नाम के फ़ोल्डर में तीन छोटी फ़ाइलें।

## स्क्रिप्ट विजेट कैसे काम करते हैं

- आपकी स्क्रिप्ट एक लेआउट भेजती है: स्टैक, टेक्स्ट, सिंबल, एक प्रोग्रेस बार, बटन। Cove इसे स्टोर करता है और "Cove Script" विजेट इसे ड्रॉ करता है।
- विजेट खुद को ड्रॉ करने के लिए आपकी स्क्रिप्ट नहीं चलाता। यह तब तक पिछला लेआउट दिखाता है जब तक कोई स्क्रिप्ट फिर से `set` कॉल नहीं करती।
- बटन में एक स्क्रिप्ट का नाम होता है। उस पर टैप करने से वह स्क्रिप्ट बैकग्राउंड में चलती है, और फिर विजेट को दोबारा ड्रॉ किया जाता है।
- बटन से चलने वाली स्क्रिप्ट्स स्क्रीन पर कुछ भी नहीं दिखा सकतीं: डायलॉग, पिकर और केवल Cove खुलने पर चलने वाले दूसरे मेथड `needs-foreground` के साथ फ़ेल हो जाते हैं।

<a id="in-python"></a>

## Python में स्क्रिप्ट्स

`water/water.py` गिनती रखता है और विजेट को ड्रॉ करता है:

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

`water/add.py` वह स्क्रिप्ट है जिसे बटन चलाता है:

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

`water/show.py` बिना गिनती किए विजेट को ड्रॉ करता है। विजेट बनाने के लिए आप इसे एक बार चलाते हैं; ऊपर दिया गया `refresh` भी इसे लगभग हर घंटे चलाता है, ताकि नया दिन शून्य से शुरू हो।

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Node में स्क्रिप्ट्स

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

## JSX के साथ TypeScript में स्क्रिप्ट्स

`.tsx` फ़ाइल में आप लेआउट को JSX के रूप में लिख सकते हैं। `VStack`, `Symbol`, `Text`, `Progress`, `Button` और अन्य कंपोनेंट `cove` से आते हैं, और इनमें से हर एक ऊपर जैसा ही नोड बनाता है: `<Text size={18}>Hi</Text>` का मतलब `{ type: 'text', text: 'Hi', size: 18 }` है। एडिटर उनके प्रॉप्स को पूरा करता है और गलतियों को चिह्नित करता है।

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

यहां JSX कैसे काम करता है:

- पहली लाइन, `/** @jsxImportSource cove */`, TypeScript और एडिटर को बताती है कि इस फ़ाइल में मौजूद JSX विजेट लेआउट बनाता है। इसके बिना भी, Cove ऐसी `.tsx` फ़ाइल को चलाता है जो `cove` को इम्पोर्ट करती है और React का ज़िक्र नहीं करती, लेकिन एडिटर त्रुटियां दिखाता है। पूरे फ़ोल्डर के लिए, इसके `tsconfig.json` में `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` डालें।
- `<Text>` के अंदर का टेक्स्ट इसका टेक्स्ट होता है। `<Button>` या `<Link>` के अंदर का टेक्स्ट इसका टाइटल होता है; अन्य चिल्ड्रेन यह तय करते हैं कि यह कैसा दिखता है।
- स्टैक में मौजूद टेक्स्ट एक टेक्स्ट नोड बन जाता है। `null`, `false` और `undefined` को छोड़ दिया जाता है, इसलिए `{done && <Text>Done</Text>}` काम करता है। `map` से आने वाली लिस्ट को फ़्लैट कर दिया जाता है।
- आपके अपने कंपोनेंट ऐसे फ़ंक्शन होते हैं जो एक नोड रिटर्न करते हैं: `function Drop() { return <Symbol name="drop.fill" />; }`।
- JSX और ऑब्जेक्ट्स को मिलाया जा सकता है: कोई चाइल्ड `{ type: 'divider' }` हो सकता है। बिना JSX वाली `.mjs` फ़ाइल में, कंपोनेंट्स को कॉल करें: `Text({ children: 'Hi' })`।
- `date` नोड को `DateText` कहा जाता है, ताकि JavaScript का अपना `Date` काम करता रहे। `Symbol` उस फ़ाइल में JavaScript के अपने `Symbol` को छिपा देता है; अगर आपको दोनों की ज़रूरत हो तो इसे किसी दूसरे नाम से इम्पोर्ट करें: `import { Symbol as Icon } from 'cove'`।

## इसे होम स्क्रीन पर लगाएं

1. Cove में `water/show.py` (या `water/show.mjs`, `water/show.ts`) को एक बार चलाएं: Run पर टैप करें, या Cove के फ़ोल्डर से टर्मिनल में `python3 water/show.py` टाइप करें।
2. होम स्क्रीन को टच करके होल्ड करें, संपादित करें (Edit) पर टैप करें, फिर विजेट जोड़ें (Add Widget) पर टैप करें। Cove ढूंढें और **Cove Script** चुनें। छोटा साइज़ चुनें और इसे जोड़ें।
3. नए विजेट को टच करके होल्ड करें और विजेट संपादित करें (Edit Widget) पर टैप करें। **water** चुनें।
4. "+1 glass" पर टैप करें। कुछ ही देर में नंबर बढ़ जाएगा।

लेआउट में स्क्रिप्ट के पाथ (बटन का `script`, `refresh`) Cove के फ़ोल्डर के सापेक्ष (relative) या पूर्ण (absolute) होते हैं।

## लेआउट की बुनियादी बातें

एक नोड `{"type": ..., ...}` होता है जिसमें स्टैक के लिए `children` होते हैं। प्रकार: `vstack`, `hstack`, `zstack`, `text`, `symbol` (एक SF Symbol नाम), `image` (एक फ़ाइल पाथ; Cove इसे कॉपी करके छोटा कर देता है), `spacer`, `divider`, `date` (एक लाइव काउंटडाउन या रिलेटिव टाइम), `gauge`, `progress`, `button` और `link`। हर नोड `padding`, `frame`, `background`, `cornerRadius`, `opacity` और `foreground` लेता है। रंग `#RRGGBB` या `blue`, `secondary` या `accent` जैसे नाम होते हैं; रंगों की एक लिस्ट एक ग्रेडिएंट बनाती है।

JSX में ये प्रकार समान प्रॉप्स वाले कंपोनेंट होते हैं: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (`date` के लिए), `Gauge`, `Progress`, `Button` और `Link`।

अलग-अलग साइज़ के लिए, `families` दें: `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`। जिस साइज़ का अपना नोड नहीं होता, वह `content` का उपयोग करता है। पूरी लिस्ट [extension.widget.set](../reference/extension.md#extension.widget.set) में है।

## सीमाएं

- प्रति विजेट अधिकतम 500 नोड्स, 24 लेवल की गहराई, 256 KB लेआउट और 10 इमेज। बड़े लेआउट `invalid-input` के साथ फ़ेल हो जाते हैं।
- एक रिफ्रेश स्क्रिप्ट लगभग हर `minutes` (कम से कम 15) में चलती है। वास्तविक समय iOS तय करता है, जो अक्सर बाद में होता है।
- विजेट तभी बदलता है जब कोई स्क्रिप्ट `set` को कॉल करती है। घड़ियों और काउंटडाउन के लिए `date` नोड का उपयोग करें: यह अपने आप अपडेट होता है।
- बटन और रिफ्रेश स्क्रिप्ट्स की कोई विंडो नहीं होती। नोटिफिकेशन, फ़ाइलें, कैलेंडर और अन्य शांत मेथड काम करते हैं; `ui.*`, पिकर और हैप्टिक्स काम नहीं करते।

## क्या गलत हो सकता है

- विजेट कहता है कि उसके पास दिखाने के लिए कुछ नहीं है: `show.py` को एक बार चलाएं, फिर विजेट को संपादित करें और फिर से `water` चुनें।
- टैप करने पर कुछ नहीं होता: बटन का `script` पाथ Cove के फ़ोल्डर के सापेक्ष किसी मौजूदा फ़ाइल की ओर इंगित करना चाहिए। त्रुटियां देखने के लिए टर्मिनल में `python3 water/add.py` चलाकर देखें।
- `invalid-input`: id में अक्षरों, अंकों, `.`, `_` और `-` के अलावा अन्य कैरेक्टर हैं, या लेआउट ऊपर दी गई किसी सीमा को तोड़ता है। संदेश बताता है कि कौन सी सीमा टूटी है।

## अगले कदम

- एक फ़ाइल वाला संस्करण: Cove के Examples के `cove-sdk` फ़ोल्डर में `widget_counter.py`, एक काउंटर जिसका +1 बटन उसी स्क्रिप्ट को चलाता है; वहां `water_widget.tsx` एक ही TSX फ़ाइल में यह विजेट है। `countdown.mjs` एक लाइव गतिविधि दिखाता है।
- विजेट्स की लिस्ट देखें और उन्हें हटाएं: [extension.widget.list](../reference/extension.md#extension.widget.list) और [extension.widget.remove](../reference/extension.md#extension.widget.remove)।
- रोज़ाना के नोटिफिकेशन के साथ खुद को पानी पीने की याद दिलाएं: [सुबह के एक नोटिफिकेशन में आपका दिन](morning-agenda.md) देखें।
- बिना विंडो के चलाने के बारे में अधिक जानकारी: [कॉन्सेप्ट्स](../concepts.md)।

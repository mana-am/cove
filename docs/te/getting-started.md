# ప్రారంభించండి

మీ మొదటి Cove SDK స్క్రిప్ట్‌కు కొన్ని నిమిషాలు మాత్రమే పడుతుంది: ఇది ఒక నోటిఫికేషన్ పంపుతుంది మరియు బిగ్గరగా హలో చెబుతుంది. మీకు Cove ఉంటే సరిపోతుంది, మరేమీ అవసరం లేదు: `cove` మాడ్యూల్ (మీ స్క్రిప్ట్‌లు మాట్లాడే Cove భాగం) ముందే అంతర్నిర్మితంగా ఉంటుంది, కాబట్టి ఏమీ ఇన్‌స్టాల్ చేయాల్సిన పని లేదు.

## Python

Coveలో మీరు తెరిచిన ఏదైనా ఫోల్డర్‌లో `hello.py` అనే ఫైల్‌ను రూపొందించండి:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

ఎడిటర్ కుడి ఎగువన ఉన్న ▶ (రన్) నొక్కండి లేదా Cove టెర్మినల్‌లో `python3 hello.py` అని టైప్ చేయండి. మొదటిసారి, Cove నోటిఫికేషన్‌లు పంపవచ్చా అని iOS అడుగుతుంది: అనుమతించు ట్యాప్ చేయండి. ఆ తర్వాత నోటిఫికేషన్ కనిపిస్తుంది, మరియు మీ డివైస్ "Hello from Cove" అని చెబుతుంది.

Pythonలో ప్రతి కాల్ అది పూర్తయ్యే వరకు వేచి ఉండి, ఫలితాన్ని తిరిగి ఇస్తుంది. పేర్లలో అండర్‌స్కోర్‌లు ఉంటాయి మరియు ప్రతి పారామీటర్ (మీరు కాల్‌కు ఇచ్చే విలువ) పేరుతో ఉంటుంది: `title="..."`.

### Cove Python మరియు Linux Python

Coveలో రెండు Python ఎన్విరాన్‌మెంట్‌లు ఉన్నాయి, మరియు `cove` మాడ్యూల్ రెండింటిలోనూ పనిచేస్తుంది:

- **Cove Python (`python3`, `pip`, ▶ రన్ బటన్, నోట్‌బుక్‌లు మరియు షార్ట్‌కట్‌లు)**: యాప్ లోపలే నేటివ్‌గా రన్ అయ్యే Python 3.14. ఇది మిల్లీసెకన్లలో ప్రారంభమవుతుంది, NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` మరియు `apple_fm_sdk` ముందే అంతర్నిర్మితంగా ఉండటంతో ఆఫ్‌లైన్‌లో పనిచేస్తుంది, మరియు `pip install` తో ప్యూర్-Python ప్యాకేజీలను ఇన్‌స్టాల్ చేయడానికి మిమ్మల్ని అనుమతిస్తుంది.
- **Linux Python (`python3-linux`, `pip-linux`, లేదా `COVE_PYTHON_DISABLE=1`)**: Cove టెర్మినల్ ఎన్విరాన్‌మెంట్ లోపల ఉండే పూర్తి Linux Python. ఒక ప్యాకేజీకి నేటివ్ C/Rust కంపైలేషన్ లేదా Linux సిస్టమ్ లైబ్రరీలు అవసరమైనప్పుడు, లేదా Cove ఫోల్డర్‌ల వెలుపల ఉన్న ఫైల్‌లతో పనిచేస్తున్నప్పుడు దీనిని ఉపయోగించండి.

## JavaScript మరియు TypeScript

`hello.mjs` అనే ఫైల్‌ను రూపొందించండి:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (రన్) నొక్కండి లేదా టెర్మినల్‌లో `node hello.mjs` అని టైప్ చేయండి. Nodeలో ప్రతి కాల్ ఒక Promise ను తిరిగి ఇస్తుంది: "సమాధానం కొంచెం తర్వాత వస్తుంది" అని చెప్పడానికి JavaScript విధానం ఇది. దాని కోసం వేచి ఉండటానికి కాల్ ముందు `await` రాయండి. పారామీటర్‌లు ఒకే ఆబ్జెక్ట్‌గా ఉంటాయి, `{ title: '...' }`. `.mjs` ఎండింగ్ ఫైల్ పైభాగంలో `await` ఉపయోగించడానికి మిమ్మల్ని అనుమతిస్తుంది. `.js` ఫైల్‌లో, `async` ఫంక్షన్ లోపల `const { notify } = require('cove')` ఉపయోగించండి. TypeScript కావాలా? ఫైల్‌కు `hello.ts` అని పేరు పెట్టండి: Cove దానిని అలాగే రన్ చేస్తుంది, మరియు ఎడిటర్‌కు ప్రతి మెథడ్ రకాలు తెలుసు.

## టెర్మినల్

Cove టెర్మినల్‌లోని ఏ ప్రోగ్రామ్ అయినా `cove call` తో SDK ను ఉపయోగించగలదు, కాబట్టి ఇది Bash, PHP, Ruby మరియు Linux ప్రోగ్రామ్‌ల నుండి కూడా పనిచేస్తుంది:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` మెథడ్ పూర్తి పేరును మరియు దాని పారామీటర్‌లను JSON గా (`{"text":"Hi"}` వంటి టెక్స్ట్‌గా రాసిన డేటా) తీసుకుంటుంది మరియు ఫలితాన్ని JSON గా ప్రింట్ చేస్తుంది. ఫలితం లేనప్పుడు (`null`, ఉదాహరణకు రద్దు చేసిన తర్వాత), అది ఏమీ ప్రింట్ చేయదు. `cove methods` ప్రతి మెథడ్‌ను మరియు దానిని ఇప్పుడు ఉపయోగించవచ్చో లేదో జాబితా చేస్తుంది.

## ప్రశ్న అడగండి

డైలాగ్‌లు కూడా అదే విధంగా పనిచేస్తాయి. ఈ స్క్రిప్ట్ మీ పేరు అడిగి మిమ్మల్ని పలకరిస్తుంది:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

మీరు రద్దు ట్యాప్ చేసినప్పుడు, కాల్ Pythonలో `None` మరియు Nodeలో `null` ను తిరిగి ఇస్తుంది. అది ఎర్రర్ కాదు.

## ఏదైనా తప్పు జరిగినప్పుడు

పనిచేయని కాల్ ఎందుకు పనిచేయలేదో చెప్పే కోడ్‌తో ఎర్రర్‌ను ఇస్తుంది:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

అత్యంత సాధారణ కోడ్‌లు: `permission-denied` (మీరు అనుమతికి వద్దు అన్నారు; దీనిని సెట్టింగ్‌లు › యాప్‌లు › Coveలో మార్చండి) మరియు `needs-foreground` (మెథడ్ స్క్రీన్‌పై ఏదో చూపిస్తుంది, కాబట్టి Cove తెరిచి ఉండాలి). ప్రతి కోడ్, సాధారణ మాటల్లో మరియు ఏమి చేయాలో: [ఏదైనా తప్పు జరిగినప్పుడు](troubleshooting.md).

## రన్ చేయడానికి సిద్ధంగా ఉన్న ఉదాహరణలు

SDK లోని ప్రతి భాగానికి Cove చిన్న ఉదాహరణ స్క్రిప్ట్‌లతో వస్తుంది. Coveలో **File › Open Examples** ఎంచుకోండి (లేదా Cove ఐకాన్‌ను తాకి పట్టుకుని **Examples & Courses** ఎంచుకోండి), `cove-sdk` ఫోల్డర్‌ను తెరవండి, ఒక ఫైల్‌ను తెరిచి ▶ నొక్కండి. [ఉదాహరణలు](examples.md) వాటన్నింటినీ, ప్రతి ఒక్కటి ఏమి చేస్తుందో మరియు అది అడగగల అనుమతిని జాబితా చేస్తుంది.

- `hello_device.py`: పైన ఉన్న స్క్రిప్ట్‌లు ఒకే ఫైల్‌లో: డివైస్ సమాచారం, మీరు అనుభూతి చెందగల ట్యాప్, బిగ్గరగా ఒక వాక్యం.
- `dialogs.py`: టెక్స్ట్ ఫీల్డ్‌లు, జాబితాలు, తేదీలు, అలర్ట్‌లు మరియు బ్యానర్‌లు.
- `notifications.py`: మీరు ట్యాప్ చేసినప్పుడు స్క్రిప్ట్‌ను మళ్ళీ రన్ చేసే బటన్లతో కూడిన నోటిఫికేషన్.
- `device_status.sh`: `cove call` మరియు `jq` తో bash నుండి అదే విధంగా.

ప్రతి ఉదాహరణ డివైస్‌లో లేని ఫీచర్‌ను (సిమ్యులేటర్‌కు కెమెరా ఉండదు) ఒక చిన్న సందేశంతో హ్యాండిల్ చేస్తుంది, కాబట్టి మీరు వాటన్నింటినీ రన్ చేయవచ్చు.

## తదుపరి దశలు

- హోమ్ స్క్రీన్ విడ్జెట్‌ను రూపొందించండి: [వాటర్ విడ్జెట్](guides/water-widget.md).
- ప్రతి ఉదయం నేటి ఈవెంట్‌లను పొందండి: [ఉదయం ఎజెండా](guides/morning-agenda.md).
- షార్ట్‌కట్‌లు లేదా సిరి నుండి స్క్రిప్ట్‌ను రన్ చేయండి: [షార్ట్‌కట్‌లు](guides/shortcuts.md).
- Apple సొంత Python ప్యాకేజీతో Apple ఆన్-డివైస్ మోడల్‌తో మాట్లాడండి, Macలో ఉన్న అదే కోడ్: [Apple Python ప్యాకేజీ (apple_fm_sdk)](apple-foundation-models.md).
- AI అసిస్టెంట్‌తో మీ కోసం స్క్రిప్ట్‌లు రాయించండి: Command Palette నుండి **Cove SDK: Add Instructions for AI to This Project** రన్ చేయండి, లేదా [AI అసిస్టెంట్‌లతో ఉపయోగించండి](ai-assistants.md) చూడండి.
- Cove నుండి ఈ డాక్స్‌ను తెరవండి: Command Palette లేదా Help మెను నుండి **Cove SDK: Open Documentation** రన్ చేయండి. ఇది వెబ్‌సైట్‌లో మీ భాషలో తెరుస్తుంది, లేదా మీరు ఆఫ్‌లైన్‌లో ఉన్నప్పుడు Coveలో అంతర్నిర్మితంగా ఉన్న ఇంగ్లీష్ కాపీని తెరుస్తుంది.
- ప్రతి మెథడ్‌ను చూడండి: [రిఫరెన్స్](reference/index.md).

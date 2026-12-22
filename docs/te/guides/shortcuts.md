# షార్ట్‌కట్స్, లింకుల నుంచి స్క్రిప్ట్‌లను రన్ చేయండి

Cove తెరవకుండానే దాని షార్ట్‌కట్స్ చర్యలు మీ Python, Node లేదా షెల్ స్క్రిప్ట్‌లను రన్ చేస్తాయి. టెక్స్ట్‌ను తీసుకోవడానికి `shortcuts.getInput`, పంపడానికి `shortcuts.setOutput` వాడండి. స్క్రిప్ట్ నుంచి షార్ట్‌కట్‌ను రన్ చేయడానికి `shortcuts.run` వాడండి. `cove://run` లింకులతో ఎక్కడి నుంచైనా స్క్రిప్ట్‌ను ప్రారంభించవచ్చు.

## షార్ట్‌కట్స్‌లో Cove చర్యలు

| చర్య | ఏం చేస్తుంది |
| --- | --- |
| **Run Python Code** | మీరు టైప్ చేసిన కోడ్‌ను Cove తెరవకుండానే Cove Pythonలో రన్ చేస్తుంది. ఆర్గ్యుమెంట్‌లు `sys.argv[1:]`లోకి వస్తాయి. కోడ్ ప్రింట్ చేసిన దాన్ని అందిస్తుంది. |
| **Run Python Script** | Cove ఫోల్డర్‌లోని `Scripts/report.py` వంటి `.py` ఫైల్‌ను Cove తెరవకుండానే రన్ చేస్తుంది. ఆర్గ్యుమెంట్‌లు `sys.argv[1:]`లోకి వస్తాయి. |
| **Run Shell Command** | Cove తెరవకుండానే దాని Linux వాతావరణంలో, Cove ఫోల్డర్ నుంచి కమాండ్‌ను రన్ చేస్తుంది. ఇన్‌పుట్ స్టాండర్డ్ ఇన్‌పుట్‌గా వస్తుంది. Node (`node Scripts/tool.mjs`), Bash, ఇతర భాషలకు దీన్ని వాడండి. |
| **Run Command in Cove** | Cove తెరిచి, కొత్త టెర్మినల్‌లో కమాండ్‌ను రన్ చేస్తుంది. అవుట్‌పుట్ అక్కడే కనిపిస్తుంది. |

ఈ చర్యలన్నీ వ్యక్తిగత ఆటోమేషన్లలో, Siriతో పనిచేస్తాయి. మొదటి మూడు చర్యల్లో Stop if It Fails ఆన్ చేయవచ్చు. అప్పుడు స్క్రిప్ట్ లోపంతో ముగిస్తే షార్ట్‌కట్ ఆగిపోతుంది.

## ఇన్‌పుట్, అవుట్‌పుట్

`shortcuts.getInput()` ఈ రన్‌కు షార్ట్‌కట్ పంపిన టెక్స్ట్‌ను, అంటే **Run Shell Command** ఇన్‌పుట్‌ను అందిస్తుంది. షార్ట్‌కట్స్ నుంచి రన్ కాకపోతే `None` (Nodeలో `null`) వస్తుంది. Python చర్యలకు టెక్స్ట్‌ను ఆర్గ్యుమెంట్‌లుగా పంపి `sys.argv` నుంచి చదవండి.

`shortcuts.setOutput`తో చర్య ఏ ఫలితాన్ని అందించాలో సెట్ చేయవచ్చు. అప్పుడు స్క్రిప్ట్ ప్రింట్ చేసినదంతా ఫలితంలోకి రాదు. టెక్స్ట్ యథాతథంగా వస్తుంది. జాబితాలు, ఆబ్జెక్ట్‌లు JSON టెక్స్ట్‌గా వస్తాయి. షార్ట్‌కట్స్ నుంచి రన్ కాకపోతే false వస్తుంది.

**Run Shell Command** కోసం Python స్క్రిప్ట్. కమాండ్‌గా `python3 Scripts/words.py` ఇచ్చి, ఇన్‌పుట్‌గా కొంత టెక్స్ట్ ఇవ్వండి:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

షార్ట్‌కట్‌కు `{"words": 12, "characters": 64}` వస్తుంది. విలువలను చదవడానికి Get Dictionary from Input వాడండి.

Nodeలో అదే ఉదాహరణకు `node Scripts/words.mjs` కమాండ్ వాడండి:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bashలో టెర్మినల్ కమాండ్ ద్వారా ఇలా చేయవచ్చు:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## విండో లేకుండా ఏవి పనిచేస్తాయి?

పైనున్న చర్యలు, విడ్జెట్ బటన్‌లు, x-callback-url లింకులు Cove తెరవకుండానే స్క్రిప్ట్‌ను రన్ చేస్తాయి. అప్పుడు:

- విండో అవసరం లేని మెథడ్‌లు పనిచేస్తాయి. వీటిలో నోటిఫికేషన్‌లు, క్యాలెండర్, రిమైండర్‌లు, కాంటాక్ట్‌లు, ఫైళ్లు, కీచైన్, iCloud, `web.evaluate`, పరికరంలోని మోడల్, విడ్జెట్‌లు ఉన్నాయి.
- స్క్రీన్‌పై ఏదైనా చూపించే లేదా Cove తెరిచి ఉండాల్సిన మెథడ్‌లు `needs-foreground` లోపంతో ఆగుతాయి. వీటిలో `ui.*`, ఎంపిక విండోలు, కెమెరా, షేర్ షీట్, క్లిప్‌బోర్డ్ చదవడం, ప్రస్తుత లొకేషన్, హ్యాప్టిక్స్, `shortcuts.run` ఉన్నాయి.
- Cove తెరిచి ఉన్నప్పుడు మాత్రమే అనుమతి అడుగుతుంది. ఆటోమేషన్ పెట్టే ముందు స్క్రిప్ట్‌ను ఒకసారి Coveలో రన్ చేసి అనుమతులకు స్పందించండి.
- బ్యాక్‌గ్రౌండ్ యాప్‌లకు తక్కువ మెమరీ లభిస్తుంది. పెద్ద NumPy అరేలు లేదా Pandas టేబుళ్లు వాడే స్క్రిప్ట్‌లను సిస్టమ్ ఆపవచ్చు. వాటికి **Run Command in Cove** వాడండి.

రన్ చేసే ముందే చూసుకోవచ్చు. విండో లేకపోతే `cove.app.capabilities.get()["methods"]["ui.alert"]` నుంచి `{"available": false, "reason": "needs-foreground"}` వస్తుంది.

## స్క్రిప్ట్ నుంచి షార్ట్‌కట్‌ను రన్ చేయండి

`shortcuts.run` షార్ట్‌కట్స్ యాప్‌ను తెరిచి, మీరు ఇచ్చిన పేరుతో సరిగ్గా సరిపోయే షార్ట్‌కట్‌ను రన్ చేస్తుంది. ఆపై Coveకు తిరిగి వచ్చి షార్ట్‌కట్ అవుట్‌పుట్‌ను టెక్స్ట్‌గా అందిస్తుంది. Cove స్క్రీన్‌పై తెరిచి ఉండాలి.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

షార్ట్‌కట్ అవుట్‌పుట్ ఇవ్వకపోయినా, మీరు దాన్ని ఆపినా `None` (`null`) వస్తుంది. షార్ట్‌కట్స్ నుంచి తిరిగి రాకపోతే `timeout` సెకన్ల తర్వాత (డిఫాల్ట్‌గా 300) `timeout` లోపం వస్తుంది. `shortcuts.open(name="Log Water")` షార్ట్‌కట్‌ను చూపిస్తుంది.

## లింకుతో స్క్రిప్ట్‌ను ప్రారంభించండి

ఏ యాప్, వెబ్ పేజీ లేదా షార్ట్‌కట్ (Open URLs) నుంచైనా Cove ఫోల్డర్‌లోని స్క్రిప్ట్‌ను ప్రారంభించవచ్చు:

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` అనేది పూర్తి పాత్ లేదా Cove ఫోల్డర్‌కు సంబంధించిన పాత్. Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby, షెల్ స్క్రిప్ట్‌లు పనిచేస్తాయి.
- ప్రతి `arg` ఒక ఆర్గ్యుమెంట్ అవుతుంది (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=`తో పంపిన టెక్స్ట్ స్క్రిప్ట్‌కు `cove.context["input"]`లో దొరుకుతుంది.
- Cove తెరుచుకుని కొత్త టెర్మినల్‌లో స్క్రిప్ట్‌ను రన్ చేస్తుంది. మొదటిసారి Run, Always Allow లేదా Cancel ఎంచుకోమని అడుగుతుంది. ఏ వెబ్ పేజీ అయినా ఇలాంటి లింకును తెరవగలదు కాబట్టి, మీకు నమ్మకం ఉన్న స్క్రిప్ట్‌లకే అనుమతి ఇవ్వండి.

టెర్మినల్ తెరవకుండానే స్క్రిప్ట్‌ను రన్ చేసి అవుట్‌పుట్ పొందడానికి x-callback-url రూపాన్ని వాడండి:

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

స్క్రిప్ట్ స్టేటస్ 0తో ముగిస్తే Cove `result=<what it printed>`తో `x-success`ను తెరుస్తుంది. లేకపోతే `errorMessage`, `errorCode`తో `x-error`ను తెరుస్తుంది.

## స్క్రిప్ట్ ఎలా మొదలైందో తెలుసుకోండి

స్క్రిప్ట్ ఎలా మొదలైందో `cove.context` (Python), `context` (Node) తెలియజేస్తాయి. మీరు నేరుగా రన్ చేసినప్పుడు, షార్ట్‌కట్స్ చర్యల నుంచి రన్ చేసినప్పుడు అవి `{}`గా ఉంటాయి. షార్ట్‌కట్స్ చర్యలకు `shortcuts.getInput()` వాడండి.

| `source` | ఎలా మొదలైంది | కాంటెక్స్ట్‌లో ఇంకా ఏముంటుంది |
| --- | --- | --- |
| `link` | `cove://run` లింక్ | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run` లింక్ | `url`, `input` |
| `notification` | `run`తో పంపిన నోటిఫికేషన్‌ను నొక్కడం | `notification`: `{id, action}` (`open` లేదా బటన్ id) |
| `widget` | విడ్జెట్ బటన్ లేదా రిఫ్రెష్ స్క్రిప్ట్ | `widget` (దాని id), `action` (`button` లేదా `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

కాంటెక్స్ట్ `COVE_CONTEXT` ఎన్విరాన్‌మెంట్ వేరియబుల్‌లో JSONగా ఉంటుంది. కాబట్టి షెల్ స్క్రిప్ట్‌లు, ఇతర భాషలు కూడా దాన్ని చదవగలవు.

## ఎదురయ్యే సమస్యలు

- చర్య నుంచి ఫలితం రాకపోతే, స్క్రిప్ట్ ఏమీ ప్రింట్ చేయలేదు, `setOutput`నూ కాల్ చేయలేదు. ఏం జరిగిందో Coveలోని Recent Runsలో చూడండి. ఇది విడ్జెట్‌గా కూడా అందుబాటులో ఉంది.
- `needs-foreground` అంటే స్క్రిప్ట్ వాడిన మెథడ్‌కు Cove స్క్రీన్‌పై తెరిచి ఉండాలి. పైనున్న జాబితా చూడండి.
- `permission-denied` అంటే అనుమతి నిరాకరించారు. సెట్టింగ్‌లు › యాప్‌లు › Coveలో దాన్ని ఆన్ చేయండి.
- లింక్ నొక్కినా ఏమీ జరగకపోతే, `script` పాత్ Cove ఫోల్డర్‌లో లేదు లేదా మీరు రద్దు నొక్కారు.

## తదుపరి దశలు

- నేరుగా రన్ చేయగల ఉదాహరణలు Cove ఉదాహరణల్లోని `cove-sdk` ఫోల్డర్‌లో ఉన్నాయి. `shortcuts_io.sh` Run Shell Commandతో ఇన్‌పుట్, అవుట్‌పుట్ చూపిస్తుంది. `run_from_link.py`, `cove://run` లింక్ లేదా Spotlight అంశం నుంచి స్క్రిప్ట్ ఎలా మొదలవుతుందో, `cove.context`లో ఏముంటుందో చూపిస్తుంది.
- [ఉదయం ఒకే నోటిఫికేషన్‌లో మీ రోజు](morning-agenda.md) ప్రతిరోజూ ఉదయం ఆటోమేషన్ నుంచి రన్ అవుతుంది.
- [వెబ్ పేజీని Markdownగా సేవ్ చేయండి](save-web-page.md) Safari షేర్ మెను నుంచి షార్ట్‌కట్ ద్వారా రన్ అవుతుంది.
- [ముఖ్య భావనలు](../concepts.md)లో అనుమతులు, బ్యాక్‌గ్రౌండ్‌లో రన్ చేయడం, లోపాల గురించి వివరాలున్నాయి.

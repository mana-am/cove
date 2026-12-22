# పరికరంలోని మోడల్‌తో క్లిప్‌బోర్డ్ టెక్స్ట్‌ను సంగ్రహించండి

`ai.local.generate` Apple పరికరంలోని మోడల్‌తో ప్రాంప్ట్‌కు సమాధానం ఇస్తుంది. దాంతో స్క్రిప్ట్ మీరు కాపీ చేసిన టెక్స్ట్‌ను చదివి, సంగ్రహించి, సారాంశాన్ని తిరిగి క్లిప్‌బోర్డ్‌లో పెట్టగలదు. ఇదంతా పరికరంలోనే ఆఫ్‌లైన్‌లో జరుగుతుంది.

## మీరు తయారు చేసేది

ఒక కథనాన్ని లేదా పొడవైన సందేశాన్ని కాపీ చేసి స్క్రిప్ట్‌ను రన్ చేయండి. మూడు వాక్యాల సారాంశం అలర్ట్‌లో కనిపిస్తుంది. Copy నొక్కితే క్లిప్‌బోర్డ్‌లోని టెక్స్ట్ స్థానంలో సారాంశం వస్తుంది.

## మీకు కావాల్సినవి

- iOS లేదా iPadOS 26 లేదా ఆ తర్వాతి వెర్షన్, Apple Intelligenceకు మద్దతిచ్చే పరికరం. సెట్టింగ్‌లలో Apple Intelligence ఆన్ చేసి ఉండాలి.
- Cove స్క్రీన్‌పై తెరిచి ఉండాలి. క్లిప్‌బోర్డ్ చదవడానికి, అలర్ట్ చూపించడానికి ఇది అవసరం.
- ఇంటర్నెట్, API కీ అవసరం లేదు. పరికరం నుంచి ఏ సమాచారమూ బయటకు వెళ్లదు.

ఇది చిన్న మోడల్. ఇచ్చిన టెక్స్ట్‌ను సంగ్రహించడం, తిరగరాయడం, వివరాలను వెలికితీయడం బాగా చేస్తుంది. సొంత పరిజ్ఞానంతో వాస్తవాలు చెప్పే పనికి దీని సామర్థ్యం పరిమితం.

## మోడల్ అందుబాటులో ఉందో చూడండి

```python
import cove

print(cove.ai.local.get_status())
```

మోడల్‌ను వాడగలిగితే `available` trueగా ఉంటుంది. లేకపోతే `reason` కారణాన్ని తెలియజేస్తుంది: `os` (సిస్టమ్ వెర్షన్ 26 కంటే పాతది) లేదా `device`. `detail`లో `appleIntelligenceNotEnabled` లేదా `modelNotReady` (ఇంకా డౌన్‌లోడ్ అవుతోంది) వంటి వివరాలు ఉంటాయి. `message`లో చూపించదగిన సందేశం ఉంటుంది.

<a id="in-python"></a>

## Python స్క్రిప్ట్

దీన్ని `Scripts/summarize.py`గా సేవ్ చేయండి.

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()`, `cove.copy()` వరుసగా `cove.data.clipboard.read()`, `cove.data.clipboard.write()`కు సంక్షిప్త పేర్లు.
- `ui.alert` నొక్కిన బటన్ ఇండెక్స్‌ను అందిస్తుంది. 0 అంటే Copy. ఏదీ ఎంచుకోకుండా అలర్ట్‌ను మూసేస్తే `None` వస్తుంది.
- మొదటి 12,000 అక్షరాలను మాత్రమే తీసుకుంటుంది. మోడల్ ఒకేసారి చదవగల టెక్స్ట్‌కు పరిమితి ఉంది. మరీ పొడవైన టెక్స్ట్‌తో కాల్ విఫలమవుతుంది.

<a id="in-node"></a>

## Node స్క్రిప్ట్

దీన్ని `Scripts/summarize.mjs`గా సేవ్ చేయండి.

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## రన్ చేయండి

కొంత టెక్స్ట్ కాపీ చేసి Coveకు మారండి. Run నొక్కండి లేదా టెర్మినల్‌లో ఇలా టైప్ చేయండి:

```sh
python3 Scripts/summarize.py
```

మరో యాప్ నుంచి Cove పేస్ట్ చేయవచ్చా అని సిస్టమ్ అడగవచ్చు. పేస్ట్ చేయడానికి అనుమతించే ఎంపికను నొక్కండి.

## నిర్దిష్ట నిర్మాణంలో సమాధానాలు

`ai.local.generate_object` (Nodeలో `ai.local.generateObject`) ఇచ్చిన JSON Schema నిర్మాణంలో డేటాను అందిస్తుంది. ఉదాహరణకు సందేశంలోని చేయాల్సిన పనులను ఇలా తీసుకోవచ్చు:

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

సమాధానం ఎప్పుడూ అదే నిర్మాణంలో ఉంటుంది. ప్రతి ప్రాపర్టీలోని `description` మోడల్‌కు ఏం ఇవ్వాలో తెలియజేస్తుంది.

## ఎదురయ్యే సమస్యలు

- `capability-unavailable` అంటే మోడల్‌ను ఇక్కడ వాడలేం. కారణాన్ని `ai.local.getStatus()` తెలియజేస్తుంది.
- `needs-foreground` అంటే క్లిప్‌బోర్డ్ చదవడానికి, అలర్ట్ చూపించడానికి Cove స్క్రీన్‌పై తెరిచి ఉండాలి. అందువల్ల విడ్జెట్ బటన్ లేదా బ్యాక్‌గ్రౌండ్ షార్ట్‌కట్ నుంచి ఈ స్క్రిప్ట్ రన్ కాదు. షార్ట్‌కట్ ఇన్‌పుట్‌గా టెక్స్ట్ ఇచ్చి, సారాంశాన్ని నోటిఫికేషన్‌గా పంపండి.
- `invalid-input` అంటే ప్రాంప్ట్, సమాధానం మోడల్ పరిమితిని దాటాయి లేదా టెక్స్ట్ ఉన్న భాషకు మద్దతు లేదు. మద్దతున్న భాషలు `status["languages"]`లో ఉంటాయి.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## తదుపరి దశలు

- నేరుగా రన్ చేయగల ఉదాహరణలు Cove ఉదాహరణల్లోని `cove-sdk` ఫోల్డర్‌లో ఉన్నాయి. `web_summary.mjs` వెబ్ పేజీని సంగ్రహిస్తుంది లేదా మోడల్ ఎందుకు అందుబాటులో లేదో చెబుతుంది. `clipboard.mjs` కాపీ చేసిన టెక్స్ట్‌ను చక్కదిద్దుతుంది.
- సారాంశాన్ని [ai.translate.translate](../reference/ai.md#ai.translate.translate)తో ఆఫ్‌లైన్‌లో అనువదించండి.
- సారాంశాన్ని చదివి వినిపించండి: `cove.speak(text=summary)`.
- వెబ్ పేజీలను సంగ్రహించండి: [వెబ్ పేజీని Markdownగా సేవ్ చేయండి](save-web-page.md).

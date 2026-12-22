# डिव्हाइसवरील मॉडेलने क्लिपबोर्डचा सारांश करा

`ai.local.generate` Apple च्या डिव्हाइसवरील मॉडेलने दिलेल्या सूचनेला उत्तर देते. त्यामुळे स्क्रिप्ट तुम्ही कॉपी केलेला मजकूर वाचू शकते, त्याचा सारांश काढू शकते आणि तो पुन्हा क्लिपबोर्डवर ठेवू शकते. सगळं डिव्हाइसवरच, ऑफलाइन होतं.

## तुम्ही काय तयार कराल

एखादा लेख किंवा लांबलचक मेसेज कॉपी करून स्क्रिप्ट चालवा. स्क्रीनवर तीन वाक्यांचा सारांश दिसेल. Copy वर टॅप केल्यावर क्लिपबोर्डवर सारांश येईल.

## काय लागेल

- iOS किंवा iPadOS 26 किंवा त्यानंतरची आवृत्ती, Apple Intelligence ला सपोर्ट असलेलं डिव्हाइस आणि सेटिंग्जमध्ये Apple Intelligence सुरू असणं.
- Cove स्क्रीनवर उघडं असावं. क्लिपबोर्ड वाचण्यासाठी आणि अलर्ट दाखवण्यासाठी ते आवश्यक आहे.
- इंटरनेट किंवा API की लागत नाही. कोणतीही माहिती डिव्हाइसच्या बाहेर जात नाही.

हे लहान मॉडेल सारांश, पुनर्लेखन आणि मजकुरातले तपशील शोधण्यासाठी चांगलं आहे. स्वतःच्या ज्ञानातून तथ्यं सांगण्यात त्याला मर्यादा आहेत.

## मॉडेल उपलब्ध आहे का ते तपासा

```python
import cove

print(cove.ai.local.get_status())
```

मॉडेल वापरता येत असेल तर `available` true असतं. एरवी `reason` कारण सांगते. `os` म्हणजे सिस्टमची आवृत्ती २६ पेक्षा जुनी आहे, तर `device` म्हणजे डिव्हाइसची मर्यादा. `detail` मध्ये `appleIntelligenceNotEnabled` किंवा `modelNotReady` (अजून डाउनलोड होत आहे) यासारखा अधिक तपशील असतो. `message` वापरकर्त्याला दाखवता येईल असं वाक्य देते.

<a id="in-python"></a>

## Python मधील स्क्रिप्ट

`Scripts/summarize.py` या नावाने सेव्ह करा.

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

- `cove.paste()` आणि `cove.copy()` ही अनुक्रमे `cove.data.clipboard.read()` आणि `cove.data.clipboard.write()` यांची छोटी नावं आहेत.
- `ui.alert` टॅप केलेल्या बटणाचा इंडेक्स देते. ० म्हणजे Copy. बटण न निवडता अलर्ट बंद केल्यास `None` मिळतं.
- मजकूर पहिल्या १२,००० अक्षरांपुरता घेतला जातो. मॉडेल एका वेळी मर्यादित मजकूर वाचू शकतं. खूप लांब मजकूर दिल्यास त्रुटी येते.

<a id="in-node"></a>

## Node मधील स्क्रिप्ट

`Scripts/summarize.mjs` या नावाने सेव्ह करा.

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

## स्क्रिप्ट चालवा

काही मजकूर कॉपी करा, Cove वर या आणि Run वर टॅप करा किंवा टर्मिनलमध्ये पुढील कमांड टाइप करा.

```sh
python3 Scripts/summarize.py
```

Cove ला दुसऱ्या अ‍ॅपमधून मजकूर पेस्ट करू द्यायचा का, हे सिस्टम विचारू शकते. पेस्ट करण्याची परवानगी द्या.

## ठरावीक रचनेत उत्तरं

`ai.local.generate_object` (Node मध्ये `ai.local.generateObject`) उत्तर JSON Schema नुसार रचलेल्या डेटाच्या स्वरूपात देते. उदाहरणार्थ, मेसेजमधून करायच्या कामांची यादी घेता येते.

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

उत्तर नेहमी त्याच रचनेत मिळतं. प्रत्येक प्रॉपर्टीमधलं `description` मॉडेलला मार्गदर्शन करतं.

## कोणत्या अडचणी येऊ शकतात

- `capability-unavailable` — मॉडेल इथे वापरता येत नाही. `ai.local.getStatus()` त्याचं कारण सांगते.
- `needs-foreground` — क्लिपबोर्ड आणि अलर्टसाठी Cove स्क्रीनवर उघडं असावं लागतं. त्यामुळे विजेटच्या बटणावरून किंवा बॅकग्राउंडमध्ये चालणाऱ्या शॉर्टकटमधून ही स्क्रिप्ट चालत नाही. शॉर्टकटच्या इनपुटमधून मजकूर पाठवा आणि सारांश सूचना म्हणून दाखवा.
- `invalid-input` — प्रॉम्प्ट आणि उत्तर मिळून मॉडेलच्या मर्यादेपेक्षा मोठे आहेत किंवा मॉडेलला मजकुराची भाषा समर्थित नाही (`status["languages"]` मध्ये समर्थित भाषांची यादी आहे).

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## पुढील पावले

- Cove मधील उदाहरणांच्या `cove-sdk` फोल्डरमध्ये `web_summary.mjs` (वेबपेजचा सारांश देते किंवा मॉडेल उपलब्ध नसण्याचं कारण सांगते) आणि `clipboard.mjs` (कॉपी केलेला मजकूर नीट करते) या स्क्रिप्ट थेट चालवता येतात.
- सारांशाचं ऑफलाइन भाषांतर करण्यासाठी [ai.translate.translate](../reference/ai.md#ai.translate.translate) वापरा.
- सारांश मोठ्याने वाचण्यासाठी `cove.speak(text=summary)` वापरा.
- वेबपेजचा सारांश करण्यासाठी [वेबपेज Markdown म्हणून सेव्ह करा](save-web-page.md) पाहा.

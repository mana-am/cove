# ऑन-डिवाइस मॉडल से क्लिपबोर्ड का सारांश बनाएँ

`ai.local.generate` Apple के ऑन-डिवाइस मॉडल से प्रॉम्प्ट का जवाब देता है। स्क्रिप्ट कॉपी किया हुआ टेक्स्ट पढ़ सकती है, उसका सारांश बना सकती है और उसे वापस क्लिपबोर्ड पर रख सकती है। सब कुछ डिवाइस पर ऑफ़लाइन होता है।

## आप क्या बनाएँगे

कोई लेख या लंबा संदेश कॉपी करके स्क्रिप्ट चलाएँ। एक अलर्ट में तीन वाक्यों का सारांश दिखेगा। Copy पर टैप करें और सारांश क्लिपबोर्ड के पुराने टेक्स्ट की जगह ले लेगा।

## आपको क्या चाहिए

- iOS या iPadOS 26 या बाद का वर्शन, Apple Intelligence का समर्थन करने वाला डिवाइस और सेटिंग्ज़ में Apple Intelligence चालू।
- Cove स्क्रीन पर खुला होना चाहिए। क्लिपबोर्ड पढ़ने और अलर्ट दिखाने, दोनों के लिए यह ज़रूरी है।
- नेटवर्क और API कुंजी की ज़रूरत नहीं है। डिवाइस से कोई डेटा बाहर नहीं जाता।

यह छोटा मॉडल सारांश बनाने, टेक्स्ट दोबारा लिखने और उसमें से जानकारी निकालने में अच्छा है। अपने ज्ञान से तथ्य बताने वाले सवालों के लिए यह उपयुक्त नहीं है।

## देखें कि मॉडल उपलब्ध है या नहीं

```python
import cove

print(cove.ai.local.get_status())
```

मॉडल इस्तेमाल किया जा सके तो `available` का मान true होता है। वरना `reason` वजह बताता है: `os` (सिस्टम का वर्शन 26 से पुराना है) या `device`। `detail` में और जानकारी मिलती है, जैसे `appleIntelligenceNotEnabled` या `modelNotReady` (डाउनलोड अभी जारी है)। `message` में दिखाने के लिए एक वाक्य मिलता है।

<a id="in-python"></a>

## Python स्क्रिप्ट

इसे `Scripts/summarize.py` नाम से सहेजें।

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

- `cove.paste()` और `cove.copy()`, `cove.data.clipboard.read()` और `cove.data.clipboard.write()` के छोटे नाम हैं।
- `ui.alert` टैप किए गए बटन का इंडेक्स देता है, इसलिए Copy के लिए 0 मिलता है। बटन चुने बिना अलर्ट बंद करने पर `None` मिलता है।
- स्क्रिप्ट टेक्स्ट के पहले 12,000 वर्ण लेती है। मॉडल एक बार में सीमित टेक्स्ट पढ़ सकता है। बहुत लंबा टेक्स्ट देने पर कॉल विफल हो जाती है।

<a id="in-node"></a>

## Node स्क्रिप्ट

इसे `Scripts/summarize.mjs` नाम से सहेजें।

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

## स्क्रिप्ट चलाएँ

कुछ टेक्स्ट कॉपी करें, Cove पर जाएँ और Run पर टैप करें या टर्मिनल में यह लिखें:

```sh
python3 Scripts/summarize.py
```

सिस्टम पूछ सकता है कि क्या Cove दूसरे ऐप से पेस्ट कर सकता है। पेस्ट की अनुमति दें पर टैप करें।

## तय ढाँचे में जवाब

`ai.local.generate_object` (Node में `ai.local.generateObject`) सादे टेक्स्ट की जगह JSON Schema के ढाँचे में डेटा देता है। जैसे किसी संदेश से उन कामों की सूची निकालें जिन्हें करना है:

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

जवाब हमेशा उसी ढाँचे में होता है। हर प्रॉपर्टी का `description` मॉडल को निर्देश देता है।

## क्या दिक्कत आ सकती है

- `capability-unavailable`: मॉडल यहाँ इस्तेमाल नहीं किया जा सकता। `ai.local.getStatus()` वजह बताता है।
- `needs-foreground`: क्लिपबोर्ड और अलर्ट के लिए Cove का स्क्रीन पर खुला होना ज़रूरी है, इसलिए यह स्क्रिप्ट विजेट के बटन या बैकग्राउंड में चल रहे शॉर्टकट से नहीं चल सकती। ऐसे में टेक्स्ट को शॉर्टकट का इनपुट बनाएँ और सारांश सूचना के रूप में भेजें।
- `invalid-input`: प्रॉम्प्ट और जवाब मॉडल के लिए बहुत लंबे हैं या टेक्स्ट ऐसी भाषा में है जिसका मॉडल समर्थन नहीं करता। समर्थित भाषाएँ `status["languages"]` में हैं।

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## आगे क्या करें

- Cove के उदाहरणों में `cove-sdk` फ़ोल्डर से सीधे चलाकर देखें: `web_summary.mjs` वेब पेज का सारांश बनाता है या मॉडल की अनुपलब्धता की वजह बताता है, और `clipboard.mjs` कॉपी किए टेक्स्ट को साफ़-सुथरा करता है।
- [ai.translate.translate](../reference/ai.md#ai.translate.translate) से सारांश का ऑफ़लाइन अनुवाद करें।
- सारांश सुनें: `cove.speak(text=summary)`।
- वेब पेजों का सारांश बनाएँ: [वेब पेज को Markdown के रूप में सहेजें](save-web-page.md)।

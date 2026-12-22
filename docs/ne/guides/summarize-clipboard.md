# उपकरणमै चल्ने मोडेलले क्लिपबोर्डको सारांश बनाउनुहोस्

`ai.local.generate` ले Apple को उपकरणमै चल्ने मोडेलबाट निर्देशनको जवाफ दिन्छ। स्क्रिप्टले तपाईंले कपी गरेको पाठ पढ्छ, सारांश बनाउँछ र क्लिपबोर्डमा फर्काउँछ। सबै काम उपकरणमै अफलाइन हुन्छ।

## के बनाउनुहुन्छ

लेख वा लामो सन्देश कपी गरेर स्क्रिप्ट चलाउनुहोस्। अलर्टमा तीन वाक्यको सारांश देखिन्छ। Copy थिच्दा क्लिपबोर्डमा सारांश बस्छ।

## के चाहिन्छ

- iOS वा iPadOS 26 वा पछिल्लो संस्करण, Apple Intelligence चल्ने उपकरण र Settings मा Apple Intelligence चालु भएको हुनुपर्छ।
- Cove स्क्रिनमा खुला हुनुपर्छ। क्लिपबोर्ड पढ्न र अलर्ट देखाउन दुवैका लागि यो चाहिन्छ।
- नेटवर्क र API कुञ्जी चाहिँदैन। उपकरणबाट कुनै डेटा बाहिर जाँदैन।

यो सानो मोडेल सारांश बनाउन, फेरि लेख्न र विवरण निकाल्न राम्रो छ। बाहिरी तथ्य चाहिने प्रश्नका लागि यो कम भरपर्दो छ।

## मोडेल उपलब्ध छ कि जाँच्नुहोस्

```python
import cove

print(cove.ai.local.get_status())
```

चलाउन मिल्दा `available` को मान true हुन्छ। नमिल्दा `reason` मा `os` (सिस्टम 26 भन्दा पुरानो छ) वा `device` आउँछ। `detail` मा `appleIntelligenceNotEnabled` वा `modelNotReady` (डाउनलोड हुँदै छ) जस्ता थप विवरण आउँछन्। `message` देखाउन मिल्ने वाक्य हो।

<a id="in-python"></a>

## Python स्क्रिप्ट

`Scripts/summarize.py` का रूपमा सेभ गर्नुहोस्।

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

- `cove.paste()` र `cove.copy()` क्रमशः `cove.data.clipboard.read()` र `cove.data.clipboard.write()` का छोटा नाम हुन्।
- `ui.alert` ले थिचिएको बटनको इन्डेक्स फर्काउँछ। त्यसैले 0 को अर्थ Copy हो। बटन नछानी अलर्ट बन्द गर्दा `None` फर्काउँछ।
- पाठ पहिलो १२,००० वर्णमा सीमित हुन्छ। मोडेलले एकपटकमा सीमित पाठ पढ्छ। धेरै लामो पाठ दिँदा कल असफल हुन्छ।

<a id="in-node"></a>

## Node स्क्रिप्ट

`Scripts/summarize.mjs` का रूपमा सेभ गर्नुहोस्।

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

## चलाउनुहोस्

केही पाठ कपी गरेर Cove खोल्नुहोस्। त्यसपछि Run थिच्नुहोस् वा टर्मिनलमा यो कमान्ड चलाउनुहोस्।

```sh
python3 Scripts/summarize.py
```

सिस्टमले Cove लाई अर्को एपबाट पेस्ट गर्न दिने कि भनेर सोध्न सक्छ। Allow Paste थिच्नुहोस्।

## संरचित जवाफ

`ai.local.generate_object` (Node मा `ai.local.generateObject`) ले JSON Schema अनुसार संरचित डेटा फर्काउँछ। उदाहरणका लागि, सन्देशमा गर्न भनिएका कामहरूको सूची निकाल्न सक्नुहुन्छ।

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

जवाफ सधैँ त्यही संरचनामा आउँछ। हरेक प्रपर्टीको `description` ले मोडेललाई निर्देशन दिन्छ।

## समस्या आएमा

- `capability-unavailable` — मोडेल यहाँ चलाउन मिल्दैन। कारण `ai.local.getStatus()` बाट थाहा हुन्छ।
- `needs-foreground` — क्लिपबोर्ड र अलर्टका लागि Cove स्क्रिनमा खुला चाहिन्छ। त्यसैले यो स्क्रिप्ट विजेटको बटन वा पृष्ठभूमिमा चल्ने सर्टकटबाट चल्दैन। सर्टकटको इनपुटमा पाठ दिनुहोस् र सारांश सूचनाका रूपमा पठाउनुहोस्।
- `invalid-input` — निर्देशन र जवाफ मोडेलका लागि धेरै लामा छन् वा मोडेलले पाठको भाषा बुझ्दैन। उपलब्ध भाषा `status["languages"]` मा छन्।

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## अब के गर्ने

- Cove को Examples भित्रको `cove-sdk` फोल्डरमा चलाउन तयार उदाहरण छन्। `web_summary.mjs` ले वेब पृष्ठको सारांश बनाउँछ वा मोडेल अनुपलब्ध हुनुको कारण बताउँछ। `clipboard.mjs` ले कपी गरेको पाठ मिलाउँछ।
- [ai.translate.translate](../reference/ai.md#ai.translate.translate) बाट सारांश अफलाइन अनुवाद गर्नुहोस्।
- ठूलो स्वरमा पढ्न `cove.speak(text=summary)` चलाउनुहोस्।
- वेब पृष्ठको सारांश बनाउन [वेब पृष्ठ Markdown मा सेभ गर्नुहोस्](save-web-page.md)।

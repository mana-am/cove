# சாதனத்திலேயே நகலெடுத்த உரையைச் சுருக்குதல்

`ai.local.generate` Apple சாதனத்திலேயே இயங்கும் மாதிரியைப் பயன்படுத்திப் பதிலளிக்கும். நகலெடுத்த உரையைப் படித்து, சுருக்கி, சுருக்கத்தை மீண்டும் கிளிப்போர்டில் வைக்கலாம். இவை அனைத்தும் இணையமின்றி சாதனத்திலேயே நடக்கும்.

## என்ன உருவாக்குவீர்கள்?

ஒரு கட்டுரையையோ நீண்ட செய்தியையோ நகலெடுத்து ஸ்கிரிப்டை இயக்குங்கள். மூன்று வாக்கியச் சுருக்கம் திரையில் தோன்றும். நகலெடு என்பதைத் தட்டினால் கிளிப்போர்டில் சுருக்கம் சேமிக்கப்படும்.

## தேவையானவை

- iOS அல்லது iPadOS 26 அல்லது அதற்குப் பிந்தைய பதிப்பு, Apple Intelligence ஆதரிக்கும் சாதனம், அமைப்புகளில் Apple Intelligence இயக்கப்பட்டிருக்க வேண்டும்.
- Cove திரையில் திறந்திருக்க வேண்டும். கிளிப்போர்டைப் படிக்கவும் விழிப்பூட்டலைக் காட்டவும் இது தேவை.
- இணையமோ API விசையோ தேவையில்லை. சாதனத்திலிருந்து எந்தத் தரவும் வெளியேறாது.

இது ஒரு சிறிய மாதிரி. உரையைச் சுருக்கவும், மாற்றி எழுதவும், விவரங்களைப் பிரித்தெடுக்கவும் ஏற்றது. ஏற்கெனவே தெரிந்திருக்க வேண்டிய உண்மைத் தகவல்களைச் சொல்ல இது ஏற்றதல்ல.

## மாதிரி கிடைக்கிறதா எனச் சரிபார்த்தல்

```python
import cove

print(cove.ai.local.get_status())
```

மாதிரியைப் பயன்படுத்த முடியுமானால் `available` மதிப்பு true. இல்லையெனில் `reason` காரணத்தைக் காட்டும். அது `os` (26-க்கு முந்தைய பதிப்பு) அல்லது `device` ஆக இருக்கலாம். `detail` கூடுதல் விவரம் தரும். உதாரணமாக `appleIntelligenceNotEnabled` அல்லது `modelNotReady` (பதிவிறக்கம் இன்னும் முடியவில்லை). பயனருக்குக் காட்டக்கூடிய வாக்கியம் `message` இல் கிடைக்கும்.

<a id="in-python"></a>

## Python ஸ்கிரிப்ட்

`Scripts/summarize.py` எனச் சேமிக்கவும்.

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

- `cove.paste()`, `cove.copy()` ஆகியவை முறையே `cove.data.clipboard.read()`, `cove.data.clipboard.write()` ஆகியவற்றின் சுருக்கப் பெயர்கள்.
- `ui.alert` தட்டிய பொத்தானின் குறியீட்டைத் தரும். 0 என்பது நகலெடு. பொத்தானைத் தேர்ந்தெடுக்காமல் விழிப்பூட்டலை மூடினால் `None` கிடைக்கும்.
- உரையின் முதல் 12,000 எழுத்துகள் மட்டுமே அனுப்பப்படும். மாதிரியால் ஒரே நேரத்தில் குறிப்பிட்ட அளவு உரையைத்தான் படிக்க முடியும். மிக நீளமான உரை பிழையை ஏற்படுத்தும்.

<a id="in-node"></a>

## Node ஸ்கிரிப்ட்

`Scripts/summarize.mjs` எனச் சேமிக்கவும்.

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

## இயக்குதல்

உரையை நகலெடுத்து Cove-க்குச் சென்று இயக்கு என்பதைத் தட்டவும் அல்லது டெர்மினலில் இதைத் தட்டச்சு செய்யவும்.

```sh
python3 Scripts/summarize.py
```

வேறொரு செயலியிலிருந்து ஒட்ட Cove-க்கு அனுமதி வேண்டுமா என இயங்குதளம் கேட்கலாம். ஒட்ட அனுமதி என்பதைத் தட்டவும்.

## கட்டமைக்கப்பட்ட பதில்கள்

`ai.local.generate_object` (Node-இல் `ai.local.generateObject`) உரைக்குப் பதிலாக JSON Schema குறிப்பிடும் வடிவில் தரவைத் தரும். உதாரணமாக, ஒரு செய்தியிலிருந்து செய்ய வேண்டியவற்றைப் பிரித்தெடுக்கலாம்.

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

பதில் எப்போதும் அந்த வடிவிலேயே வரும். ஒவ்வொரு பண்பின் `description` மதிப்பும் மாதிரிக்கு வழிகாட்டும்.

## பொதுவான சிக்கல்கள்

- `capability-unavailable` என்றால் மாதிரியை இங்கு பயன்படுத்த முடியாது. காரணத்தை `ai.local.getStatus()` தெரிவிக்கும்.
- `needs-foreground` என்றால் கிளிப்போர்டைப் படிக்கவும் விழிப்பூட்டலைக் காட்டவும் Cove திரையில் திறந்திருக்க வேண்டும். அதனால் விட்ஜெட் பொத்தானிலிருந்தோ பின்னணியில் இயங்கும் ஷார்ட்கட்டிலிருந்தோ இந்த ஸ்கிரிப்டை இயக்க முடியாது. ஷார்ட்கட்டின் உள்ளீடாக உரையைக் கொடுத்து, சுருக்கத்தை அறிவிப்பாக அனுப்பலாம்.
- `invalid-input` என்றால் கோரிக்கையும் பதிலும் மாதிரிக்குக் கையாள முடியாத அளவு நீளமாக உள்ளன அல்லது உரையின் மொழியை மாதிரி ஆதரிக்கவில்லை. ஆதரிக்கும் மொழிகள் `status["languages"]` இல் உள்ளன.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## அடுத்த படிகள்

- Cove எடுத்துக்காட்டுகளின் `cove-sdk` கோப்புறையில் உடனே இயக்கக்கூடிய எடுத்துக்காட்டுகள் உள்ளன. `web_summary.mjs` இணையப் பக்கத்தைச் சுருக்கிக் காட்டும் அல்லது மாதிரி ஏன் கிடைக்கவில்லை என்பதைத் தெரிவிக்கும். `clipboard.mjs` நகலெடுத்த உரையைச் சீரமைக்கும்.
- [ai.translate.translate](../reference/ai.md#ai.translate.translate) மூலம் இணையமின்றிச் சுருக்கத்தை மொழிபெயர்க்கலாம்.
- `cove.speak(text=summary)` மூலம் உரக்க வாசிக்கலாம்.
- இணையப் பக்கங்களைச் சுருக்க [இணையப் பக்கத்தை Markdown ஆகச் சேமித்தல்](save-web-page.md) வழிகாட்டியைப் பார்க்கவும்.

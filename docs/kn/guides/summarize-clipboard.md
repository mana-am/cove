# ಸಾಧನದಲ್ಲೇ ಚಲಿಸುವ ಮಾಡೆಲ್‌ನಿಂದ ಕ್ಲಿಪ್‌ಬೋರ್ಡ್ ಸಾರಾಂಶ ಪಡೆಯಿರಿ

`ai.local.generate` ನಿಮ್ಮ ಸೂಚನೆಗೆ Apple‌ನ ಮಾಡೆಲ್ ಬಳಸಿ ಸಾಧನದಲ್ಲೇ ಉತ್ತರಿಸುತ್ತದೆ. ಹಾಗಾಗಿ ನೀವು ನಕಲಿಸಿದ ಪಠ್ಯವನ್ನು ಸ್ಕ್ರಿಪ್ಟ್ ಓದಿ, ಅದರ ಸಾರಾಂಶ ಮಾಡಿ ಮತ್ತೆ ಕ್ಲಿಪ್‌ಬೋರ್ಡ್‌ಗೆ ಹಾಕಬಹುದು. ಎಲ್ಲವೂ ಸಾಧನದಲ್ಲೇ, ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ನಡೆಯುತ್ತದೆ.

## ನೀವು ರಚಿಸುವುದು

ಲೇಖನ ಅಥವಾ ಉದ್ದ ಸಂದೇಶವನ್ನು ನಕಲಿಸಿ ಸ್ಕ್ರಿಪ್ಟ್ ಚಲಾಯಿಸಿ. ಮೂರು ವಾಕ್ಯಗಳ ಸಾರಾಂಶ ಎಚ್ಚರಿಕೆ ವಿಂಡೋದಲ್ಲಿ ಕಾಣಿಸುತ್ತದೆ. ನಕಲಿಸಿ ಅನ್ನು ಟ್ಯಾಪ್ ಮಾಡಿದರೆ ಕ್ಲಿಪ್‌ಬೋರ್ಡ್‌ನಲ್ಲಿದ್ದ ಪಠ್ಯದ ಜಾಗಕ್ಕೆ ಸಾರಾಂಶ ಬರುತ್ತದೆ.

## ಬೇಕಾಗಿರುವುದು

- iOS ಅಥವಾ iPadOS 26 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ, Apple Intelligence ಬೆಂಬಲಿಸುವ ಸಾಧನ ಮತ್ತು ಸೆಟ್ಟಿಂಗ್‌ಗಳಲ್ಲಿ Apple Intelligence ಆನ್ ಆಗಿರಬೇಕು.
- Cove ಪರದೆಯಲ್ಲಿ ತೆರೆದಿರಬೇಕು. ಕ್ಲಿಪ್‌ಬೋರ್ಡ್ ಓದಲು ಮತ್ತು ಎಚ್ಚರಿಕೆ ವಿಂಡೋ ತೋರಿಸಲು ಅದು ಬೇಕು.
- ನೆಟ್‌ವರ್ಕ್ ಅಥವಾ API ಕೀ ಬೇಕಿಲ್ಲ. ಯಾವುದೇ ಮಾಹಿತಿ ಸಾಧನದಿಂದ ಹೊರಗೆ ಹೋಗುವುದಿಲ್ಲ.

ಇದು ಚಿಕ್ಕ ಮಾಡೆಲ್. ಕೊಟ್ಟ ಪಠ್ಯದಿಂದ ಸಾರಾಂಶ ಮಾಡುವುದು, ಮರುಬರೆಯುವುದು ಮತ್ತು ವಿವರಗಳನ್ನು ಹೆಕ್ಕುವುದು ಇದಕ್ಕೆ ಚೆನ್ನಾಗಿ ಬರುತ್ತದೆ. ಹೊರಗಿನ ವಾಸ್ತವಾಂಶಗಳನ್ನು ತಿಳಿಸುವಲ್ಲಿ ಇದರ ಸಾಮರ್ಥ್ಯ ಸೀಮಿತ.

## ಮಾಡೆಲ್ ಲಭ್ಯವಿದೆಯೇ ನೋಡಿ

```python
import cove

print(cove.ai.local.get_status())
```

ಮಾಡೆಲ್ ಬಳಸಬಹುದಾದರೆ `available` ಮೌಲ್ಯ true ಆಗಿರುತ್ತದೆ. ಇಲ್ಲದಿದ್ದರೆ `reason` ಕಾರಣ ತಿಳಿಸುತ್ತದೆ. ಅದು `os` (ಸಿಸ್ಟಮ್ ಆವೃತ್ತಿ 26 ಕ್ಕಿಂತ ಹಳೆಯದು) ಅಥವಾ `device` ಆಗಿರಬಹುದು. `detail` ಹೆಚ್ಚಿನ ಮಾಹಿತಿ ಕೊಡುತ್ತದೆ, ಉದಾಹರಣೆಗೆ `appleIntelligenceNotEnabled` ಅಥವಾ `modelNotReady` (ಇನ್ನೂ ಡೌನ್‌ಲೋಡ್ ಆಗುತ್ತಿದೆ). `message` ಬಳಕೆದಾರರಿಗೆ ತೋರಿಸಬಹುದಾದ ವಾಕ್ಯ.

<a id="in-python"></a>

## Python ಸ್ಕ್ರಿಪ್ಟ್

`Scripts/summarize.py` ಎಂದು ಉಳಿಸಿ.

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

- `cove.paste()` ಮತ್ತು `cove.copy()` ಕ್ರಮವಾಗಿ `cove.data.clipboard.read()` ಮತ್ತು `cove.data.clipboard.write()` ಕರೆಯ ಚಿಕ್ಕ ಹೆಸರುಗಳು.
- `ui.alert` ಟ್ಯಾಪ್ ಮಾಡಿದ ಬಟನ್‌ನ ಸೂಚ್ಯಂಕ ಹಿಂದಿರುಗಿಸುತ್ತದೆ. 0 ಎಂದರೆ ನಕಲಿಸಿ. ಯಾವುದನ್ನೂ ಆಯ್ಕೆಮಾಡದೆ ವಿಂಡೋ ಮುಚ್ಚಿದರೆ `None` ಹಿಂದಿರುಗುತ್ತದೆ.
- ಪಠ್ಯವನ್ನು ಮೊದಲ 12,000 ಅಕ್ಷರಗಳಿಗೆ ಸೀಮಿತಗೊಳಿಸಲಾಗಿದೆ. ಮಾಡೆಲ್ ಒಮ್ಮೆಗೇ ಸೀಮಿತ ಪ್ರಮಾಣದ ಪಠ್ಯ ಓದಬಲ್ಲದು. ಬಹಳ ಉದ್ದದ ಪಠ್ಯ ಕೊಟ್ಟರೆ ಕರೆ ವಿಫಲವಾಗುತ್ತದೆ.

<a id="in-node"></a>

## Node ಸ್ಕ್ರಿಪ್ಟ್

`Scripts/summarize.mjs` ಎಂದು ಉಳಿಸಿ.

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

## ಚಲಾಯಿಸಿ

ಸ್ವಲ್ಪ ಪಠ್ಯ ನಕಲಿಸಿ, Cove‌ಗೆ ಬಂದು ಚಲಾಯಿಸಿ ಅನ್ನು ಟ್ಯಾಪ್ ಮಾಡಿ ಅಥವಾ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಈ ಕಮಾಂಡ್ ನಮೂದಿಸಿ.

```sh
python3 Scripts/summarize.py
```

ಬೇರೆ ಆ್ಯಪ್‌ನಿಂದ ಪಠ್ಯ ಅಂಟಿಸಲು Cove‌ಗೆ ಅನುಮತಿ ನೀಡಬೇಕೇ ಎಂದು ಸಿಸ್ಟಮ್ ಕೇಳಬಹುದು. ಅಂಟಿಸಲು ಅನುಮತಿಸಿ ಅನ್ನು ಟ್ಯಾಪ್ ಮಾಡಿ.

## ನಿಗದಿತ ರಚನೆಯ ಉತ್ತರಗಳು

`ai.local.generate_object` (Node‌ನಲ್ಲಿ `ai.local.generateObject`) JSON Schema ಪ್ರಕಾರ ರಚನೆಯಾದ ಡೇಟಾ ಹಿಂದಿರುಗಿಸುತ್ತದೆ. ಉದಾಹರಣೆಗೆ, ಸಂದೇಶದಲ್ಲಿರುವ ಮಾಡಬೇಕಾದ ಕೆಲಸಗಳನ್ನು ಪಟ್ಟಿಯಾಗಿ ಪಡೆಯಬಹುದು.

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

ಉತ್ತರ ಯಾವಾಗಲೂ ಆ ರಚನೆಯಲ್ಲೇ ಬರುತ್ತದೆ. ಪ್ರತಿ ಪ್ರಾಪರ್ಟಿಯ `description` ಮಾಡೆಲ್‌ಗೆ ಮಾರ್ಗದರ್ಶನ ನೀಡುತ್ತದೆ.

## ಎದುರಾಗಬಹುದಾದ ಸಮಸ್ಯೆಗಳು

- `capability-unavailable` — ಇಲ್ಲಿ ಮಾಡೆಲ್ ಬಳಸಲು ಸಾಧ್ಯವಾಗುತ್ತಿಲ್ಲ. ಕಾರಣವನ್ನು `ai.local.getStatus()` ತಿಳಿಸುತ್ತದೆ.
- `needs-foreground` — ಕ್ಲಿಪ್‌ಬೋರ್ಡ್ ಮತ್ತು ಎಚ್ಚರಿಕೆಗಳಿಗೆ Cove ಪರದೆಯಲ್ಲಿ ತೆರೆದಿರಬೇಕು. ಹಾಗಾಗಿ ವಿಜೆಟ್ ಬಟನ್ ಅಥವಾ ಹಿನ್ನೆಲೆಯಲ್ಲಿ ಚಲಿಸುವ ಶಾರ್ಟ್‌ಕಟ್‌ನಿಂದ ಈ ಸ್ಕ್ರಿಪ್ಟ್ ಚಲಾಯಿಸಲಾಗುವುದಿಲ್ಲ. ಶಾರ್ಟ್‌ಕಟ್‌ಗೆ ಇನ್‌ಪುಟ್ ಆಗಿ ಪಠ್ಯ ಕೊಟ್ಟು ಸಾರಾಂಶವನ್ನು ಅಧಿಸೂಚನೆಯಾಗಿ ಕಳುಹಿಸಬಹುದು.
- `invalid-input` — ಸೂಚನೆ ಮತ್ತು ಉತ್ತರ ಮಾಡೆಲ್‌ಗೆ ತುಂಬಾ ಉದ್ದವಾಗಿವೆ ಅಥವಾ ಪಠ್ಯದ ಭಾಷೆಗೆ ಬೆಂಬಲವಿಲ್ಲ. ಬೆಂಬಲಿತ ಭಾಷೆಗಳ ಪಟ್ಟಿಯನ್ನು `status["languages"]` ಕೊಡುತ್ತದೆ.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## ಮುಂದಿನ ಹೆಜ್ಜೆಗಳು

- Cove‌ನ ಉದಾಹರಣೆಗಳಲ್ಲಿರುವ `cove-sdk` ಫೋಲ್ಡರ್‌ನ `web_summary.mjs` ವೆಬ್ ಪುಟದ ಸಾರಾಂಶ ಮಾಡುತ್ತದೆ ಅಥವಾ ಮಾಡೆಲ್ ಲಭ್ಯವಿಲ್ಲದ ಕಾರಣ ತಿಳಿಸುತ್ತದೆ. `clipboard.mjs` ನಕಲಿಸಿದ ಪಠ್ಯವನ್ನು ಸರಿಪಡಿಸುತ್ತದೆ.
- ಸಾರಾಂಶವನ್ನು ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ಅನುವಾದಿಸಿ. [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- ಸಾರಾಂಶವನ್ನು ಜೋರಾಗಿ ಓದಿಸಲು `cove.speak(text=summary)` ಬಳಸಿ.
- ವೆಬ್ ಪುಟಗಳ ಸಾರಾಂಶ ಪಡೆಯಿರಿ. [ವೆಬ್ ಪುಟವನ್ನು Markdown ಆಗಿ ಉಳಿಸಿ](save-web-page.md).

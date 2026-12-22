# ਡਿਵਾਈਸ ਦੇ ਮਾਡਲ ਨਾਲ ਕਲਿੱਪਬੋਰਡ ਦਾ ਸਾਰ ਬਣਾਓ

`ai.local.generate` Apple ਦੇ ਡਿਵਾਈਸ ’ਤੇ ਚੱਲਣ ਵਾਲੇ ਮਾਡਲ ਨਾਲ ਪ੍ਰੌਂਪਟ ਦਾ ਜਵਾਬ ਦਿੰਦਾ ਹੈ। ਇਸ ਨਾਲ ਸਕ੍ਰਿਪਟ ਕਾਪੀ ਕੀਤਾ ਟੈਕਸਟ ਪੜ੍ਹ ਕੇ ਉਸ ਦਾ ਸਾਰ ਮੁੜ ਕਲਿੱਪਬੋਰਡ ’ਤੇ ਰੱਖ ਸਕਦੀ ਹੈ। ਸਾਰਾ ਕੰਮ ਡਿਵਾਈਸ ਉੱਤੇ ਹੀ, ਆਫ਼ਲਾਈਨ ਹੁੰਦਾ ਹੈ।

## ਤੁਸੀਂ ਕੀ ਬਣਾਓਗੇ

ਕੋਈ ਲੇਖ ਜਾਂ ਲੰਮਾ ਸੁਨੇਹਾ ਕਾਪੀ ਕਰਕੇ ਸਕ੍ਰਿਪਟ ਚਲਾਓ। ਅਲਰਟ ਵਿੱਚ ਤਿੰਨ ਵਾਕਾਂ ਦਾ ਸਾਰ ਦਿਸੇਗਾ। ਕਾਪੀ ਕਰੋ ’ਤੇ ਟੈਪ ਕਰਨ ਨਾਲ ਕਲਿੱਪਬੋਰਡ ਵਿੱਚ ਸਾਰ ਆ ਜਾਵੇਗਾ।

## ਤੁਹਾਨੂੰ ਕੀ ਚਾਹੀਦਾ ਹੈ

- iOS ਜਾਂ iPadOS 26 ਜਾਂ ਬਾਅਦ ਦਾ ਵਰਜਨ, Apple Intelligence ਦਾ ਸਮਰਥਨ ਕਰਨ ਵਾਲਾ ਡਿਵਾਈਸ ਅਤੇ ਸੈਟਿੰਗਾਂ ਵਿੱਚ Apple Intelligence ਚਾਲੂ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ।
- Cove ਸਕ੍ਰੀਨ ’ਤੇ ਖੁੱਲ੍ਹੀ ਹੋਵੇ। ਕਲਿੱਪਬੋਰਡ ਪੜ੍ਹਨ ਅਤੇ ਅਲਰਟ ਦਿਖਾਉਣ ਲਈ ਇਹ ਜ਼ਰੂਰੀ ਹੈ।
- ਨੈੱਟਵਰਕ ਜਾਂ API ਕੁੰਜੀ ਦੀ ਲੋੜ ਨਹੀਂ। ਕੁਝ ਵੀ ਡਿਵਾਈਸ ਤੋਂ ਬਾਹਰ ਨਹੀਂ ਜਾਂਦਾ।

ਇਹ ਛੋਟਾ ਮਾਡਲ ਸਾਰ ਬਣਾਉਣ, ਮੁੜ ਲਿਖਣ ਅਤੇ ਵੇਰਵੇ ਕੱਢਣ ਵਿੱਚ ਚੰਗਾ ਹੈ। ਅਜਿਹੇ ਤੱਥ ਪੁੱਛਣ ਲਈ ਇਹ ਢੁਕਵਾਂ ਨਹੀਂ ਜੋ ਇਸ ਨੂੰ ਪਹਿਲਾਂ ਤੋਂ ਪਤਾ ਹੋਣੇ ਚਾਹੀਦੇ ਹਨ।

## ਮਾਡਲ ਦੀ ਉਪਲਬਧਤਾ ਜਾਂਚੋ

```python
import cove

print(cove.ai.local.get_status())
```

ਮਾਡਲ ਵਰਤਣਯੋਗ ਹੋਵੇ ਤਾਂ `available` ਦੀ ਕੀਮਤ true ਹੁੰਦੀ ਹੈ। ਨਹੀਂ ਤਾਂ `reason` ਕਾਰਨ ਦੱਸਦਾ ਹੈ, ਜਿਵੇਂ `os` (ਸਿਸਟਮ 26 ਤੋਂ ਪੁਰਾਣਾ ਹੈ) ਜਾਂ `device`। `detail` ਹੋਰ ਜਾਣਕਾਰੀ ਦਿੰਦਾ ਹੈ, ਜਿਵੇਂ `appleIntelligenceNotEnabled` ਜਾਂ `modelNotReady` (ਹਾਲੇ ਡਾਊਨਲੋਡ ਹੋ ਰਿਹਾ ਹੈ)। `message` ਵਿੱਚ ਦਿਖਾਉਣ ਲਈ ਇੱਕ ਵਾਕ ਹੁੰਦਾ ਹੈ।

<a id="in-python"></a>

## Python ਵਿੱਚ ਸਕ੍ਰਿਪਟ

ਇਸ ਨੂੰ `Scripts/summarize.py` ਵਜੋਂ ਸੰਭਾਲੋ।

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

- `cove.paste()` ਅਤੇ `cove.copy()` ਕ੍ਰਮਵਾਰ `cove.data.clipboard.read()` ਅਤੇ `cove.data.clipboard.write()` ਦੇ ਛੋਟੇ ਨਾਂ ਹਨ।
- `ui.alert` ਟੈਪ ਕੀਤੇ ਬਟਨ ਦਾ ਇੰਡੈਕਸ ਵਾਪਸ ਦਿੰਦਾ ਹੈ। ਇਸ ਲਈ 0 ਦਾ ਮਤਲਬ Copy ਹੈ। ਬਿਨਾਂ ਕੋਈ ਚੋਣ ਕੀਤੇ ਅਲਰਟ ਬੰਦ ਕਰਨ ’ਤੇ `None` ਮਿਲਦਾ ਹੈ।
- ਟੈਕਸਟ ਦੇ ਪਹਿਲੇ 12,000 ਅੱਖਰ ਹੀ ਲਏ ਜਾਂਦੇ ਹਨ। ਮਾਡਲ ਇੱਕ ਵਾਰ ਵਿੱਚ ਸੀਮਤ ਟੈਕਸਟ ਪੜ੍ਹ ਸਕਦਾ ਹੈ। ਬਹੁਤ ਲੰਮਾ ਟੈਕਸਟ ਦੇਣ ’ਤੇ ਕਾਲ ਅਸਫਲ ਹੋ ਜਾਂਦੀ ਹੈ।

<a id="in-node"></a>

## Node ਵਿੱਚ ਸਕ੍ਰਿਪਟ

ਇਸ ਨੂੰ `Scripts/summarize.mjs` ਵਜੋਂ ਸੰਭਾਲੋ।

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

## ਸਕ੍ਰਿਪਟ ਚਲਾਓ

ਕੁਝ ਟੈਕਸਟ ਕਾਪੀ ਕਰੋ, Cove ਖੋਲ੍ਹੋ ਅਤੇ ਚਲਾਓ ’ਤੇ ਟੈਪ ਕਰੋ ਜਾਂ ਟਰਮੀਨਲ ਵਿੱਚ ਇਹ ਲਿਖੋ।

```sh
python3 Scripts/summarize.py
```

ਸਿਸਟਮ ਪੁੱਛ ਸਕਦਾ ਹੈ ਕਿ Cove ਨੂੰ ਕਿਸੇ ਹੋਰ ਐਪ ਤੋਂ ਪੇਸਟ ਕਰਨ ਦੀ ਇਜਾਜ਼ਤ ਹੈ ਜਾਂ ਨਹੀਂ। ਪੇਸਟ ਕਰਨ ਦਿਓ ’ਤੇ ਟੈਪ ਕਰੋ।

## ਨਿਰਧਾਰਤ ਢਾਂਚੇ ਵਾਲੇ ਜਵਾਬ

`ai.local.generate_object` (Node ਵਿੱਚ `ai.local.generateObject`) ਟੈਕਸਟ ਦੀ ਥਾਂ JSON Schema ਦੇ ਢਾਂਚੇ ਵਿੱਚ ਡਾਟਾ ਵਾਪਸ ਦਿੰਦਾ ਹੈ। ਮਿਸਾਲ ਵਜੋਂ, ਇਹ ਸੁਨੇਹੇ ਵਿੱਚੋਂ ਕਰਨ ਵਾਲੇ ਕੰਮ ਕੱਢ ਸਕਦਾ ਹੈ।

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

ਜਵਾਬ ਹਮੇਸ਼ਾ ਉਸੇ ਢਾਂਚੇ ਵਿੱਚ ਹੁੰਦਾ ਹੈ। ਹਰ ਫ਼ੀਲਡ ਦਾ `description` ਮਾਡਲ ਨੂੰ ਦੱਸਦਾ ਹੈ ਕਿ ਉਸ ਵਿੱਚ ਕੀ ਪਾਉਣਾ ਹੈ।

## ਕਿਹੜੀਆਂ ਸਮੱਸਿਆਵਾਂ ਆ ਸਕਦੀਆਂ ਹਨ

- `capability-unavailable` ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਮਾਡਲ ਇੱਥੇ ਵਰਤਿਆ ਨਹੀਂ ਜਾ ਸਕਦਾ। `ai.local.getStatus()` ਕਾਰਨ ਦੱਸਦਾ ਹੈ।
- `needs-foreground` ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਕਲਿੱਪਬੋਰਡ ਅਤੇ ਅਲਰਟ ਲਈ Cove ਸਕ੍ਰੀਨ ’ਤੇ ਖੁੱਲ੍ਹੀ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ। ਇਸ ਲਈ ਸਕ੍ਰਿਪਟ ਵਿਜੇਟ ਦੇ ਬਟਨ ਜਾਂ ਬੈਕਗ੍ਰਾਊਂਡ ਸ਼ਾਰਟਕੱਟ ਤੋਂ ਨਹੀਂ ਚੱਲ ਸਕਦੀ। ਟੈਕਸਟ ਸ਼ਾਰਟਕੱਟ ਦੇ ਇਨਪੁੱਟ ਵਜੋਂ ਦਿਓ ਅਤੇ ਸਾਰ ਸੂਚਨਾ ਵਜੋਂ ਭੇਜੋ।
- `invalid-input` ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਪ੍ਰੌਂਪਟ ਅਤੇ ਜਵਾਬ ਮਾਡਲ ਲਈ ਬਹੁਤ ਲੰਮੇ ਹਨ ਜਾਂ ਟੈਕਸਟ ਅਜਿਹੀ ਭਾਸ਼ਾ ਵਿੱਚ ਹੈ ਜਿਸ ਦਾ ਮਾਡਲ ਸਮਰਥਨ ਨਹੀਂ ਕਰਦਾ। `status["languages"]` ਸਮਰਥਿਤ ਭਾਸ਼ਾਵਾਂ ਦੀ ਸੂਚੀ ਦਿੰਦਾ ਹੈ।

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## ਅਗਲੇ ਕਦਮ

- Cove ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਦੇ `cove-sdk` ਫੋਲਡਰ ਵਿੱਚ ਤਿਆਰ ਸਕ੍ਰਿਪਟਾਂ ਹਨ। `web_summary.mjs` ਵੈੱਬ ਪੰਨੇ ਦਾ ਸਾਰ ਦਿੰਦੀ ਹੈ ਜਾਂ ਮਾਡਲ ਉਪਲਬਧ ਨਾ ਹੋਣ ਦਾ ਕਾਰਨ ਦੱਸਦੀ ਹੈ। `clipboard.mjs` ਕਾਪੀ ਕੀਤੇ ਟੈਕਸਟ ਨੂੰ ਸੰਵਾਰਦੀ ਹੈ।
- ਸਾਰ ਦਾ ਆਫ਼ਲਾਈਨ ਅਨੁਵਾਦ ਕਰੋ। [ai.translate.translate](../reference/ai.md#ai.translate.translate)
- ਸਾਰ ਉੱਚੀ ਆਵਾਜ਼ ਵਿੱਚ ਸੁਣਨ ਲਈ `cove.speak(text=summary)` ਵਰਤੋ।
- ਵੈੱਬ ਪੰਨਿਆਂ ਦਾ ਸਾਰ ਬਣਾਓ। [ਵੈੱਬ ਪੰਨੇ ਨੂੰ Markdown ਵਜੋਂ ਸੰਭਾਲੋ](save-web-page.md)

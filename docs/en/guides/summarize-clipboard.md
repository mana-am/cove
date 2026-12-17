# Summarize the clipboard with the on-device model

`ai.local.generate` answers a prompt with Apple's on-device model, so a script can read what you copied, summarize it and put the summary back on the clipboard, all on the device and offline.

## What you build

Copy an article or a long message, run the script, and an alert shows a three-sentence summary. Tap Copy and the summary replaces the clipboard.

## What you need

- iOS or iPadOS 26 or later, a device that supports Apple Intelligence, and Apple Intelligence turned on in Settings.
- Cove open on screen: reading the clipboard and showing an alert both need it.
- No network and no API key. Nothing leaves the device.

The model is small. It is good at summaries, rewriting and pulling out details, not at facts it would have to know.

## Check that the model is there

```python
import cove

print(cove.ai.local.get_status())
```

`available` is true when it can be used. Otherwise `reason` says why: `os` (the system is older than 26) or `device`; `detail` says more, such as `appleIntelligenceNotEnabled` or `modelNotReady` (still downloading). `message` is a sentence you can show.

<a id="in-python"></a>

## The script in Python

Save it as `Scripts/summarize.py`.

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

- `cove.paste()` and `cove.copy()` are short names for `cove.data.clipboard.read()` and `cove.data.clipboard.write()`.
- `ui.alert` returns the index of the tapped button, so 0 is Copy. It returns `None` when the alert is closed without a choice.
- The text is cut to 12,000 characters. The model reads only a limited amount at once; very long texts fail.

<a id="in-node"></a>

## The script in Node

Save it as `Scripts/summarize.mjs`.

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

## Run it

Copy some text, switch to Cove, then tap Run, or type in the terminal:

```sh
python3 Scripts/summarize.py
```

The system may ask whether Cove may paste from another app. Tap Allow Paste.

## Structured answers

`ai.local.generate_object` (Node: `ai.local.generateObject`) returns data in the shape of a JSON Schema instead of text, for example the action items in a message:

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

The answer always has that shape. Each property's `description` guides the model.

## What can go wrong

- `capability-unavailable`: the model cannot be used here; `ai.local.getStatus()` says why.
- `needs-foreground`: the clipboard and alerts need Cove on screen, so this script cannot run from a widget button or a background shortcut. Pass the text as the shortcut's input instead and send the summary as a notification.
- `invalid-input`: the prompt and answer are too long for the model, or the text is in a language it does not support (`status["languages"]` lists those it does).

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Next steps

- Ready-to-run examples in the `cove-sdk` folder of Cove's Examples: `web_summary.mjs` (summarize a web page, or explain why the model is not available) and `clipboard.mjs` (tidy the copied text).
- Translate the summary offline with [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Read it aloud: `cove.speak(text=summary)`.
- Summarize web pages: [Save a web page as Markdown](save-web-page.md).

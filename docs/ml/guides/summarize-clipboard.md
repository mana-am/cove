# ഉപകരണത്തിലെ മോഡൽ ഉപയോഗിച്ച് ക്ലിപ്പ്ബോർഡിലെ എഴുത്ത് ചുരുക്കുക

`ai.local.generate` Apple-ന്റെ ഓൺ-ഡിവൈസ് മോഡൽ ഉപയോഗിച്ച് പ്രോംപ്റ്റിന് മറുപടി നൽകുന്നു. അതുവഴി പകർത്തിയ എഴുത്ത് വായിക്കാനും ചുരുക്കാനും സംഗ്രഹം തിരികെ ക്ലിപ്പ്ബോർഡിലേക്ക് പകർത്താനും സ്ക്രിപ്റ്റിന് കഴിയും. എല്ലാം ഉപകരണത്തിൽത്തന്നെ ഓഫ്‌ലൈനായി നടക്കും.

## നിങ്ങൾ തയ്യാറാക്കുന്നത്

ഒരു ലേഖനമോ നീണ്ട സന്ദേശമോ പകർത്തി സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുക. മൂന്ന് വാക്യത്തിലുള്ള സംഗ്രഹം ഒരു അലേർട്ടിൽ കാണാം. Copy ടാപ്പ് ചെയ്താൽ ക്ലിപ്പ്ബോർഡിൽ സംഗ്രഹം വരും.

## വേണ്ടത്

- Apple Intelligence പിന്തുണയ്ക്കുന്ന ഉപകരണത്തിൽ iOS അല്ലെങ്കിൽ iPadOS 26 അല്ലെങ്കിൽ അതിനു ശേഷമുള്ള പതിപ്പ്. Settings-ൽ Apple Intelligence ഓണാക്കിയിരിക്കണം.
- Cove സ്ക്രീനിൽ തുറന്നിരിക്കണം. ക്ലിപ്പ്ബോർഡ് വായിക്കാനും അലേർട്ട് കാണിക്കാനും ഇത് ആവശ്യമാണ്.
- നെറ്റ്‌വർക്കോ API കീയോ വേണ്ട. വിവരങ്ങൾ ഉപകരണത്തിന് പുറത്തുപോകില്ല.

ഇതൊരു ചെറിയ മോഡലാണ്. എഴുത്ത് ചുരുക്കാനും മാറ്റിയെഴുതാനും അതിൽനിന്ന് വിവരങ്ങൾ കണ്ടെത്താനും ഇത് അനുയോജ്യമാണ്. എഴുത്തിൽ നൽകിയിട്ടില്ലാത്ത വസ്തുതകൾക്കായി ഇതിനെ ആശ്രയിക്കാനാവില്ല.

## മോഡൽ ലഭ്യമാണോ എന്ന് പരിശോധിക്കുക

```python
import cove

print(cove.ai.local.get_status())
```

മോഡൽ ഉപയോഗിക്കാനാവുമെങ്കിൽ `available` true ആയിരിക്കും. അല്ലെങ്കിൽ `reason` കാരണം നൽകും. അത് `os` (സിസ്റ്റം പതിപ്പ് 26-ന് മുമ്പുള്ളതാണ്) അല്ലെങ്കിൽ `device` ആയിരിക്കാം. `detail` കൂടുതൽ വിവരങ്ങൾ നൽകും, ഉദാഹരണത്തിന് `appleIntelligenceNotEnabled` അല്ലെങ്കിൽ `modelNotReady` (ഡൗൺലോഡ് പുരോഗമിക്കുന്നു). ഉപയോക്താവിന് കാണിക്കാവുന്ന വാക്യമാണ് `message`.

<a id="in-python"></a>

## Python സ്ക്രിപ്റ്റ്

`Scripts/summarize.py` എന്ന പേരിൽ സേവ് ചെയ്യുക.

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

- `cove.paste()`, `cove.copy()` എന്നിവ യഥാക്രമം `cove.data.clipboard.read()`, `cove.data.clipboard.write()` എന്നിവയുടെ ചുരുക്കപ്പേരുകളാണ്.
- `ui.alert` ടാപ്പ് ചെയ്ത ബട്ടണിന്റെ ഇൻഡക്സ് നൽകും. 0 എന്നത് Copy ആണ്. ഒരു ബട്ടണും തിരഞ്ഞെടുക്കാതെ അലേർട്ട് അടച്ചാൽ `None` നൽകും.
- എഴുത്ത് 12,000 പ്രതീകങ്ങളായി ചുരുക്കും. മോഡലിന് ഒരേസമയം വായിക്കാവുന്ന അളവിന് പരിധിയുണ്ട്. വളരെ നീണ്ട എഴുത്ത് നൽകിയാൽ കോൾ പരാജയപ്പെടും.

<a id="in-node"></a>

## Node സ്ക്രിപ്റ്റ്

`Scripts/summarize.mjs` എന്ന പേരിൽ സേവ് ചെയ്യുക.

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

## പ്രവർത്തിപ്പിക്കുക

കുറച്ച് എഴുത്ത് പകർത്തിയശേഷം Cove-ലേക്ക് മാറി Run ടാപ്പ് ചെയ്യുക. ടെർമിനലിൽ ഇങ്ങനെയും പ്രവർത്തിപ്പിക്കാം.

```sh
python3 Scripts/summarize.py
```

മറ്റൊരു ആപ്പിൽനിന്ന് Cove-ലേക്ക് പേസ്റ്റ് ചെയ്യാൻ സിസ്റ്റം അനുമതി ചോദിച്ചേക്കാം. Allow Paste ടാപ്പ് ചെയ്യുക.

## നിശ്ചിത ഘടനയിലുള്ള മറുപടികൾ

`ai.local.generate_object` (Node-ൽ `ai.local.generateObject`) JSON Schema അനുസരിച്ചുള്ള ഡാറ്റ നൽകുന്നു. ഒരു സന്ദേശത്തിൽ പറഞ്ഞിരിക്കുന്ന ചെയ്യേണ്ട കാര്യങ്ങൾ ഇതുപോലെ വേർതിരിച്ചെടുക്കാം.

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

മറുപടിക്ക് എപ്പോഴും ആ ഘടനയായിരിക്കും. ഓരോ പ്രോപ്പർട്ടിയുടെയും `description` മോഡലിന് നിർദേശം നൽകുന്നു.

## പ്രശ്നങ്ങൾ വന്നാൽ

- `capability-unavailable` വന്നാൽ ഇവിടെ മോഡൽ ഉപയോഗിക്കാനാവില്ല. കാരണം `ai.local.getStatus()` നൽകും.
- `needs-foreground` വന്നാൽ ക്ലിപ്പ്ബോർഡും അലേർട്ടും ഉപയോഗിക്കാൻ Cove സ്ക്രീനിൽ തുറക്കുക. വിഡ്ജറ്റ് ബട്ടണിൽനിന്നോ പശ്ചാത്തല ഷോർട്ട്കട്ടിൽനിന്നോ ഈ സ്ക്രിപ്റ്റ് നേരിട്ട് പ്രവർത്തിക്കില്ല. ഷോർട്ട്കട്ടിന്റെ ഇൻപുട്ടായി എഴുത്ത് നൽകി സംഗ്രഹം അറിയിപ്പായി അയക്കാം.
- `invalid-input` വന്നാൽ പ്രോംപ്റ്റും മറുപടിയും മോഡലിന് കൈകാര്യം ചെയ്യാവുന്നതിലും നീണ്ടതാകാം. എഴുത്തിന്റെ ഭാഷ പിന്തുണയ്ക്കുന്നില്ലെങ്കിലും ഈ പിശക് വരാം. പിന്തുണയ്ക്കുന്ന ഭാഷകൾ `status["languages"]` നൽകും.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## അടുത്തതായി

- നേരിട്ട് പ്രവർത്തിപ്പിക്കാവുന്ന ഉദാഹരണങ്ങൾ Cove-ലെ Examples വിഭാഗത്തിലെ `cove-sdk` ഫോൾഡറിലുണ്ട്. `web_summary.mjs` ഒരു വെബ് പേജ് ചുരുക്കും. മോഡൽ ലഭ്യമല്ലെങ്കിൽ കാരണം പറയും. `clipboard.mjs` പകർത്തിയ എഴുത്ത് വൃത്തിയാക്കും.
- സംഗ്രഹം ഓഫ്‌ലൈനായി വിവർത്തനം ചെയ്യാൻ [ai.translate.translate](../reference/ai.md#ai.translate.translate) ഉപയോഗിക്കുക.
- സംഗ്രഹം ശബ്ദത്തിൽ വായിക്കാൻ `cove.speak(text=summary)` ഉപയോഗിക്കുക.
- വെബ് പേജുകൾ ചുരുക്കാൻ [വെബ് പേജ് Markdown ആയി സേവ് ചെയ്യുക](save-web-page.md) കാണുക.

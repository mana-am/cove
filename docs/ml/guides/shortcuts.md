# Shortcuts വഴിയും ലിങ്കുകൾ വഴിയും സ്ക്രിപ്റ്റുകൾ പ്രവർത്തിപ്പിക്കുക

Cove-ന്റെ Shortcuts ആക്ഷനുകൾ Cove തുറക്കാതെ Python, Node, ഷെൽ സ്ക്രിപ്റ്റുകൾ പ്രവർത്തിപ്പിക്കും. `shortcuts.getInput` വഴി ടെക്സ്റ്റ് സ്വീകരിക്കാം, `shortcuts.setOutput` വഴി തിരികെ നൽകാം. `shortcuts.run` ഒരു സ്ക്രിപ്റ്റിൽനിന്ന് ഷോർട്ട്കട്ട് വിളിക്കുന്നു. `cove://run` ലിങ്കുകൾ വഴി എവിടെനിന്നും സ്ക്രിപ്റ്റ് തുടങ്ങാം.

## Shortcuts-ലെ Cove ആക്ഷനുകൾ

| ആക്ഷൻ | ചെയ്യുന്നത് |
| --- | --- |
| **Run Python Code** | നിങ്ങൾ എഴുതുന്ന കോഡ് Cove തുറക്കാതെ Cove Python-ൽ പ്രവർത്തിപ്പിക്കും. Arguments `sys.argv[1:]` ആയി ലഭിക്കും. കോഡ് പ്രിന്റ് ചെയ്തത് തിരികെ നൽകും. |
| **Run Python Script** | Cove ഫോൾഡറിലുള്ള `Scripts/report.py` പോലുള്ള ഒരു `.py` ഫയൽ Cove തുറക്കാതെ പ്രവർത്തിപ്പിക്കും. Arguments `sys.argv[1:]` ആയി ലഭിക്കും. |
| **Run Shell Command** | Cove തുറക്കാതെ Cove-ന്റെ Linux പരിസരത്തിൽ, Cove ഫോൾഡറിൽനിന്ന് കമാൻഡ് പ്രവർത്തിപ്പിക്കും. Input സ്റ്റാൻഡേർഡ് ഇൻപുട്ടായി ലഭിക്കും. Node (`node Scripts/tool.mjs`), Bash, മറ്റു ഭാഷകൾ എന്നിവയ്ക്ക് ഉപയോഗിക്കാം. |
| **Run Command in Cove** | Cove തുറന്ന് പുതിയ ടെർമിനലിൽ കമാൻഡ് പ്രവർത്തിപ്പിച്ച് ഔട്ട്പുട്ട് കാണിക്കും. |

എല്ലാ ആക്ഷനുകളും വ്യക്തിഗത ഓട്ടോമേഷനുകളിലും Siri വഴിയും പ്രവർത്തിക്കും. ആദ്യത്തെ മൂന്നിലും Stop if It Fails ഓണാക്കാം. സ്ക്രിപ്റ്റ് പിശകോടെ അവസാനിക്കുമ്പോൾ ഷോർട്ട്കട്ടും നിൽക്കും.

## ഇൻപുട്ടും ഔട്ട്പുട്ടും

ഈ റണ്ണിന് ഷോർട്ട്കട്ട് നൽകിയ ടെക്സ്റ്റ് `shortcuts.getInput()` നൽകും. അത് **Run Shell Command**-ന്റെ Input ആണ്. Shortcuts വഴിയല്ല റൺ തുടങ്ങിയതെങ്കിൽ `None` (Node-ൽ `null`) ലഭിക്കും. Python ആക്ഷനുകളിൽ ടെക്സ്റ്റ് Arguments ആയി നൽകി `sys.argv` വഴി വായിക്കുക.

ആക്ഷൻ എന്ത് തിരികെ നൽകണമെന്ന് `shortcuts.setOutput` നിശ്ചയിക്കും. സ്ക്രിപ്റ്റ് പ്രിന്റ് ചെയ്തതിന് പകരം ആ മൂല്യമാണ് ലഭിക്കുക. ടെക്സ്റ്റ് അതേപടി ലഭിക്കും. ലിസ്റ്റുകളും ഒബ്ജക്റ്റുകളും JSON ടെക്സ്റ്റായി ലഭിക്കും. Shortcuts വഴിയല്ല റൺ തുടങ്ങിയതെങ്കിൽ false നൽകും.

**Run Shell Command**-ൽ `python3 Scripts/words.py` എന്ന കമാൻഡും കുറച്ച് ടെക്സ്റ്റ് Input ആയും നൽകി ഉപയോഗിക്കാവുന്ന Python സ്ക്രിപ്റ്റ്.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

ഷോർട്ട്കട്ടിന് `{"words": 12, "characters": 64}` ലഭിക്കും. മൂല്യങ്ങൾ വായിക്കാൻ Get Dictionary from Input ഉപയോഗിക്കുക.

`node Scripts/words.mjs` എന്ന കമാൻഡ് ഉപയോഗിക്കുന്ന Node പതിപ്പ്.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

ടെർമിനൽ കമാൻഡ് ഉപയോഗിക്കുന്ന Bash പതിപ്പ്.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## ജാലകമില്ലാതെ പ്രവർത്തിക്കുന്നത്

മുകളിലെ ആക്ഷനുകളും വിഡ്ജറ്റ് ബട്ടണുകളും x-callback-url ലിങ്കുകളും Cove അടഞ്ഞിരിക്കുമ്പോഴും സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കും. അപ്പോൾ ബാധകമായ കാര്യങ്ങൾ താഴെ.

- ജാലകം ആവശ്യമില്ലാത്ത മെതേഡുകൾ പ്രവർത്തിക്കും. അറിയിപ്പുകൾ, കലണ്ടർ, ഓർമ്മപ്പെടുത്തലുകൾ, കോൺടാക്റ്റുകൾ, ഫയലുകൾ, Keychain, iCloud, `web.evaluate`, ഉപകരണത്തിലെ മോഡൽ, വിഡ്ജറ്റുകൾ എന്നിവ ഇതിൽപ്പെടും.
- സ്ക്രീനിൽ എന്തെങ്കിലും കാണിക്കുകയോ Cove തുറന്നിരിക്കേണ്ടിവരുകയോ ചെയ്യുന്ന മെതേഡുകൾക്ക് `needs-foreground` ലഭിക്കും. `ui.*`, തിരഞ്ഞെടുക്കാനുള്ള ജാലകങ്ങൾ, ക്യാമറ, ഷെയർ ഷീറ്റ്, ക്ലിപ്പ്ബോർഡ് വായിക്കൽ, ഇപ്പോഴത്തെ സ്ഥലം, ഹാപ്റ്റിക്സ്, `shortcuts.run` എന്നിവ ഇതിൽപ്പെടും.
- Cove തുറന്നിരിക്കുമ്പോൾ മാത്രമേ അനുമതി ചോദിക്കൂ. Cove-ൽ ഒരിക്കൽ സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിച്ച് അനുമതി ചോദ്യങ്ങൾക്ക് മറുപടി നൽകിയശേഷം ഓട്ടോമേഷൻ സജ്ജമാക്കുക.
- പശ്ചാത്തലത്തിൽ പ്രവർത്തിക്കുന്ന ആപ്പുകൾക്ക് മെമ്മറി കുറവാണ്. വലിയ NumPy അറേകളോ Pandas പട്ടികകളോ ഉപയോഗിക്കുന്ന സ്ക്രിപ്റ്റുകൾ സിസ്റ്റം നിർത്തിയേക്കാം. അവയ്ക്ക് **Run Command in Cove** ഉപയോഗിക്കുക.

പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ് പരിശോധിക്കാം. ജാലകമില്ലെങ്കിൽ `cove.app.capabilities.get()["methods"]["ui.alert"]` നൽകുന്നത് `{"available": false, "reason": "needs-foreground"}` ആണ്.

## സ്ക്രിപ്റ്റിൽനിന്ന് ഒരു ഷോർട്ട്കട്ട് പ്രവർത്തിപ്പിക്കുക

`shortcuts.run` Shortcuts ആപ്പ് തുറന്ന് നൽകിയ കൃത്യമായ പേരിലുള്ള ഷോർട്ട്കട്ട് പ്രവർത്തിപ്പിക്കും. തുടർന്ന് Cove-ലേക്ക് മടങ്ങി ഷോർട്ട്കട്ടിന്റെ ഔട്ട്പുട്ട് ടെക്സ്റ്റായി നൽകും. Cove സ്ക്രീനിൽ തുറന്നിരിക്കണം.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

ഷോർട്ട്കട്ട് ഔട്ട്പുട്ട് നൽകിയില്ലെങ്കിലോ നിങ്ങൾ നിർത്തിയാലോ `None` (`null`) നൽകും. Shortcuts-ൽനിന്ന് തിരിച്ചെത്തിയില്ലെങ്കിൽ `timeout` സെക്കൻഡിനു ശേഷം (സ്ഥിരമായി 300) `timeout` പിശക് ലഭിക്കും. `shortcuts.open(name="Log Water")` ഷോർട്ട്കട്ട് കാണിക്കുക മാത്രമേ ചെയ്യൂ.

## ലിങ്ക് വഴി സ്ക്രിപ്റ്റ് തുടങ്ങുക

ഏത് ആപ്പിനും വെബ് പേജിനും ഷോർട്ട്കട്ടിനും (Open URLs) Cove ഫോൾഡറിലുള്ള സ്ക്രിപ്റ്റ് തുടങ്ങാം.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` ആയി പൂർണ്ണ പാത്തോ Cove ഫോൾഡറിനെ അടിസ്ഥാനമാക്കിയുള്ള പാത്തോ നൽകാം. Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby, ഷെൽ സ്ക്രിപ്റ്റുകൾ പ്രവർത്തിക്കും.
- ഓരോ `arg`-ഉം ഓരോ ആർഗ്യുമെന്റാകും (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` വഴി നൽകുന്ന ടെക്സ്റ്റ് സ്ക്രിപ്റ്റിന് `cove.context["input"]`-ൽ ലഭിക്കും.
- Cove തുറന്ന് പുതിയ ടെർമിനലിൽ സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കും. ആദ്യ തവണ Run, Always Allow, Cancel എന്നിവയിൽ ഒന്ന് തിരഞ്ഞെടുക്കാൻ ആവശ്യപ്പെടും. ഏതു വെബ് പേജിനും ഇത്തരമൊരു ലിങ്ക് തുറക്കാനാകുന്നതിനാൽ വിശ്വസിക്കുന്ന സ്ക്രിപ്റ്റുകൾക്ക് മാത്രം ഈ അനുമതി നൽകുക.

ടെർമിനൽ തുറക്കാതെ സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിച്ച് ഔട്ട്പുട്ട് തിരികെ ലഭിക്കാൻ x-callback-url രൂപം ഉപയോഗിക്കുക.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

സ്ക്രിപ്റ്റ് സ്റ്റാറ്റസ് 0-ൽ അവസാനിച്ചാൽ Cove `result=<what it printed>` സഹിതം `x-success` തുറക്കും. മറ്റൊരു സ്റ്റാറ്റസാണെങ്കിൽ `errorMessage`, `errorCode` എന്നിവ സഹിതം `x-error` തുറക്കും.

## സ്ക്രിപ്റ്റ് എവിടെനിന്ന് തുടങ്ങി എന്നറിയുക

സ്ക്രിപ്റ്റ് എങ്ങനെ തുടങ്ങി എന്ന് Python-ൽ `cove.context`, Node-ൽ `context` എന്നിവ നൽകും. നിങ്ങൾ നേരിട്ട് പ്രവർത്തിപ്പിക്കുമ്പോഴും Shortcuts ആക്ഷനുകൾ വഴിയും അവ `{}` ആയിരിക്കും. Shortcuts ആക്ഷനുകൾക്ക് `shortcuts.getInput()` ഉപയോഗിക്കുക.

| `source` | തുടങ്ങിയത് | കോൺടെക്സ്റ്റിൽ കൂടിയുള്ളത് |
| --- | --- | --- |
| `link` | ഒരു `cove://run` ലിങ്ക് | `url`, `input` |
| `x-callback-url` | ഒരു `cove://x-callback-url/run` ലിങ്ക് | `url`, `input` |
| `notification` | `run` ഉപയോഗിച്ച് അയച്ച അറിയിപ്പ് ടാപ്പ് ചെയ്തത് | `notification` എന്നതിൽ `{id, action}` (`open` അല്ലെങ്കിൽ ബട്ടണിന്റെ ID) |
| `widget` | വിഡ്ജറ്റിലെ ബട്ടൺ അല്ലെങ്കിൽ പുതുക്കൽ സ്ക്രിപ്റ്റ് | `widget` (വിഡ്ജറ്റിന്റെ ID), `action` (`button` അല്ലെങ്കിൽ `refresh`) |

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

കോൺടെക്സ്റ്റ് `COVE_CONTEXT` എന്ന എൻവയൺമെന്റ് വേരിയബിളിൽ JSON ആയി ലഭിക്കും. ഷെൽ സ്ക്രിപ്റ്റുകൾക്കും മറ്റു ഭാഷകൾക്കും അത് വായിക്കാം.

## പ്രശ്നങ്ങൾ വന്നാൽ

- ആക്ഷൻ ഫലമൊന്നും നൽകുന്നില്ലെങ്കിൽ സ്ക്രിപ്റ്റ് ഒന്നും പ്രിന്റ് ചെയ്തിട്ടില്ല, `setOutput` വിളിച്ചിട്ടുമില്ല. എന്താണ് സംഭവിച്ചതെന്ന് Cove-ലെ Recent Runs-ൽ പരിശോധിക്കുക. അതൊരു വിഡ്ജറ്റായും ലഭ്യമാണ്.
- `needs-foreground` ലഭിച്ചാൽ Cove സ്ക്രീനിൽ ആവശ്യമായ ഒരു മെതേഡ് സ്ക്രിപ്റ്റ് ഉപയോഗിച്ചു. മുകളിലെ പട്ടിക കാണുക.
- `permission-denied` ലഭിച്ചാൽ ഒരു അനുമതി നിരസിച്ചിട്ടുണ്ട്. Settings › Apps › Cove എന്നിടത്ത് അത് ഓണാക്കുക.
- ലിങ്ക് പ്രവർത്തിക്കുന്നില്ലെങ്കിൽ `script` പാത്ത് Cove ഫോൾഡറിൽ ഇല്ലായിരിക്കാം, അല്ലെങ്കിൽ Cancel ടാപ്പ് ചെയ്തിരിക്കാം.

## അടുത്തതായി

- Cove-ലെ Examples വിഭാഗത്തിലെ `cove-sdk` ഫോൾഡറിൽ `shortcuts_io.sh` (Run Shell Command വഴിയുള്ള ഇൻപുട്ടും ഔട്ട്പുട്ടും), `run_from_link.py` (സ്ക്രിപ്റ്റ് തുടങ്ങുന്ന `cove://run` ലിങ്ക്, Spotlight ഇനം, അവയ്ക്കുള്ള `cove.context` മൂല്യങ്ങൾ) എന്നിവ നേരിട്ട് പ്രവർത്തിപ്പിക്കാം.
- [ഇന്നത്തെ പരിപാടികൾ ഒറ്റ പ്രഭാത അറിയിപ്പിൽ](morning-agenda.md) എന്ന സ്ക്രിപ്റ്റ് ഒരു ഓട്ടോമേഷൻ വഴി എല്ലാ രാവിലെയും പ്രവർത്തിക്കും.
- [വെബ് പേജ് Markdown ആയി സേവ് ചെയ്യുക](save-web-page.md) എന്ന സ്ക്രിപ്റ്റ് Safari-യുടെ ഷെയർ മെനുവിൽനിന്ന് ഒരു ഷോർട്ട്കട്ട് വഴി പ്രവർത്തിക്കും.
- അനുമതികൾ, പശ്ചാത്തല പ്രവർത്തനം, പിശകുകൾ എന്നിവയെക്കുറിച്ച് [അടിസ്ഥാന ആശയങ്ങൾ](../concepts.md) കാണുക.

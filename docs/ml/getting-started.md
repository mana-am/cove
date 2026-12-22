# ആരംഭിക്കാം

നിങ്ങളുടെ ആദ്യ Cove SDK സ്ക്രിപ്റ്റ് തയ്യാറാക്കാൻ ഏതാനും മിനിറ്റുകൾ മതി: ഇത് ഒരു അറിയിപ്പ് അയയ്ക്കുകയും ഉറക്കെ ഹലോ പറയുകയും ചെയ്യുന്നു. നിങ്ങൾക്ക് Cove മാത്രം മതി, മറ്റൊന്നും ആവശ്യമില്ല: `cove` മൊഡ്യൂൾ (നിങ്ങളുടെ സ്ക്രിപ്റ്റുകൾ സംസാരിക്കുന്ന Cove-ന്റെ ഭാഗം) ഇതിൽ ഉൾപ്പെടുത്തിയിട്ടുള്ളതിനാൽ ഒന്നും ഇൻസ്റ്റാൾ ചെയ്യേണ്ടതില്ല.

## Python

Cove-ൽ തുറന്നിട്ടുള്ള ഏതെങ്കിലും ഫോൾഡറിൽ `hello.py` എന്ന പേരിൽ ഒരു ഫയൽ ഉണ്ടാക്കുക:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

എഡിറ്ററിന്റെ മുകളിൽ വലതുവശത്തുള്ള ▶ (Run) അമർത്തുക, അല്ലെങ്കിൽ Cove-ന്റെ ടെർമിനലിൽ `python3 hello.py` എന്ന് ടൈപ്പ് ചെയ്യുക. ആദ്യമായി ഉപയോഗിക്കുമ്പോൾ, Cove-ന് അറിയിപ്പുകൾ അയയ്ക്കാമോ എന്ന് iOS ചോദിക്കും: Allow ടാപ്പ് ചെയ്യുക. തുടർന്ന് അറിയിപ്പ് ദൃശ്യമാകും, നിങ്ങളുടെ ഉപകരണം "Hello from Cove" എന്ന് പറയുകയും ചെയ്യും.

Python-ൽ ഓരോ കോളും അത് പൂർത്തിയാകുന്നതുവരെ കാത്തിരിക്കുകയും ഫലം തിരികെ നൽകുകയും ചെയ്യുന്നു. പേരുകളിൽ അണ്ടർസ്‌കോറുകൾ ഉപയോഗിക്കുന്നു, കൂടാതെ എല്ലാ പാരാമീറ്ററുകൾക്കും (നിങ്ങൾ കോളിന് നൽകുന്ന മൂല്യം) പേരുണ്ട്: `title="..."`.

### Cove Python-ഉം Linux Python-ഉം

Cove-ൽ രണ്ട് Python എൻവയോൺമെന്റുകൾ ഉൾപ്പെടുന്നു, രണ്ടിനുമൊപ്പം `cove` മൊഡ്യൂൾ പ്രവർത്തിക്കുന്നു:

- **Cove Python (`python3`, `pip`, ▶ Run ബട്ടൺ, നോട്ട്ബുക്കുകൾ, Shortcuts എന്നിവ)**: ആപ്പിനുള്ളിൽ നേറ്റീവായി പ്രവർത്തിക്കുന്ന Python 3.14. ഇത് മില്ലിസെക്കൻഡുകൾക്കുള്ളിൽ ആരംഭിക്കുന്നു, NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame`, `apple_fm_sdk` എന്നിവ ഇതിനകം ഉൾപ്പെടുത്തിയിട്ടുള്ളതിനാൽ ഓഫ്‌ലൈനായി പ്രവർത്തിക്കുന്നു, കൂടാതെ `pip install` ഉപയോഗിച്ച് പ്യുവർ-Python പാക്കേജുകൾ ഇൻസ്റ്റാൾ ചെയ്യാനും നിങ്ങളെ അനുവദിക്കുന്നു.
- **Linux Python (`python3-linux`, `pip-linux`, അല്ലെങ്കിൽ `COVE_PYTHON_DISABLE=1`)**: Cove-ന്റെ ടെർമിനൽ എൻവയോൺമെന്റിനുള്ളിലെ പൂർണ്ണ Linux Python. ഒരു പാക്കേജിന് നേറ്റീവ് C/Rust കംപൈലേഷനോ Linux സിസ്റ്റം ലൈബ്രറികളോ ആവശ്യമുള്ളപ്പോഴോ Cove-ന്റെ ഫോൾഡറുകൾക്ക് പുറത്തുള്ള ഫയലുകളുമായി പ്രവർത്തിക്കുമ്പോഴോ ഇത് ഉപയോഗിക്കുക.

## JavaScript-ഉം TypeScript-ഉം

`hello.mjs` എന്ന പേരിൽ ഒരു ഫയൽ ഉണ്ടാക്കുക:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (Run) അമർത്തുക, അല്ലെങ്കിൽ ടെർമിനലിൽ `node hello.mjs` എന്ന് ടൈപ്പ് ചെയ്യുക. Node-ൽ ഓരോ കോളും ഒരു Promise നൽകുന്നു: "ഉത്തരം അല്പം കഴിഞ്ഞ് വരും" എന്ന് പറയാനുള്ള JavaScript-ന്റെ രീതി. അതിനായി കാത്തിരിക്കാൻ കോളിന് മുന്നിൽ `await` എഴുതുക. പാരാമീറ്ററുകൾ ഒരു ഒബ്ജക്റ്റാണ്, `{ title: '...' }`. ഫയലിന്റെ മുകളിൽ `await` ഉപയോഗിക്കാൻ `.mjs` എൻഡിംഗ് നിങ്ങളെ അനുവദിക്കുന്നു. ഒരു `.js` ഫയലിൽ, ഒരു `async` ഫംഗ്ഷനുള്ളിൽ `const { notify } = require('cove')` ഉപയോഗിക്കുക. TypeScript ആണോ താല്പര്യം? ഫയലിന് `hello.ts` എന്ന് പേരിടുക: Cove അത് അതേപടി പ്രവർത്തിപ്പിക്കുന്നു, കൂടാതെ എഡിറ്ററിന് എല്ലാ മെത്തേഡുകളുടെയും ടൈപ്പുകൾ അറിയാം.

## ടെർമിനൽ

Cove-ന്റെ ടെർമിനലിലുള്ള ഏത് പ്രോഗ്രാമിനും `cove call` ഉപയോഗിച്ച് SDK ഉപയോഗിക്കാം, അതിനാൽ ഇത് Bash, PHP, Ruby, Linux പ്രോഗ്രാമുകളിൽ നിന്നും പ്രവർത്തിക്കുന്നു:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` മെത്തേഡിന്റെ മുഴുവൻ പേരും അതിന്റെ പാരാമീറ്ററുകളും JSON ആയി (`{"text":"Hi"}` പോലെ ടെക്സ്റ്റായി എഴുതിയ ഡാറ്റ) സ്വീകരിക്കുകയും ഫലം JSON ആയി പ്രിന്റ് ചെയ്യുകയും ചെയ്യുന്നു. ഫലമൊന്നും ഇല്ലാത്തപ്പോൾ (`null`, ഉദാഹരണത്തിന് Cancel ചെയ്ത ശേഷം), അത് ഒന്നും പ്രിന്റ് ചെയ്യുന്നില്ല. `cove methods` എല്ലാ മെത്തേഡുകളും അവ ഇപ്പോൾ ഉപയോഗിക്കാൻ കഴിയുമോ എന്നതും ലിസ്റ്റ് ചെയ്യുന്നു.

## ഒരു ചോദ്യം ചോദിക്കുക

ഡയലോഗുകളും ഇതേ രീതിയിലാണ് പ്രവർത്തിക്കുന്നത്. ഈ സ്ക്രിപ്റ്റ് നിങ്ങളുടെ പേര് ചോദിക്കുകയും നിങ്ങളെ അഭിവാദ്യം ചെയ്യുകയും ചെയ്യുന്നു:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

നിങ്ങൾ Cancel ടാപ്പ് ചെയ്യുമ്പോൾ, കോൾ Python-ൽ `None`-ഉം Node-ൽ `null`-ഉം നൽകുന്നു. അതൊരു പിശകല്ല.

## എന്തെങ്കിലും തെറ്റ് സംഭവിക്കുമ്പോൾ

പ്രവർത്തിക്കാത്ത ഒരു കോൾ എന്തുകൊണ്ടാണെന്ന് പറയുന്ന ഒരു കോഡിനൊപ്പം ഒരു പിശക് നൽകുന്നു:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

ഏറ്റവും സാധാരണമായ കോഡുകൾ: `permission-denied` (നിങ്ങൾ ഒരു അനുമതി നിരസിച്ചു; Settings › Apps › Cove എന്നതിൽ അത് മാറ്റുക), `needs-foreground` (മെത്തേഡ് സ്ക്രീനിൽ എന്തെങ്കിലും കാണിക്കുന്നു, അതിനാൽ Cove തുറന്നിരിക്കണം). എല്ലാ കോഡുകളും ലളിതമായ വാക്കുകളിലും എന്താണ് ചെയ്യേണ്ടതെന്നും സഹിതം: [എന്തെങ്കിലും തെറ്റ് സംഭവിക്കുമ്പോൾ](troubleshooting.md).

## പ്രവർത്തിപ്പിക്കാൻ തയ്യാറായ ഉദാഹരണങ്ങൾ

SDK-യുടെ എല്ലാ ഭാഗങ്ങൾക്കുമുള്ള ചെറിയ ഉദാഹരണ സ്ക്രിപ്റ്റുകളുമായാണ് Cove വരുന്നത്. Cove-ൽ **File › Open Examples** തിരഞ്ഞെടുക്കുക (അല്ലെങ്കിൽ Cove-ന്റെ ഐക്കണിൽ തൊട്ടുപിടിച്ച് **Examples & Courses** തിരഞ്ഞെടുക്കുക), `cove-sdk` ഫോൾഡർ തുറക്കുക, ഒരു ഫയൽ തുറന്ന് ▶ അമർത്തുക. [ഉദാഹരണങ്ങൾ](examples.md) അവയെല്ലാം ലിസ്റ്റ് ചെയ്യുന്നു, ഓരോന്നും എന്താണ് ചെയ്യുന്നതെന്നും അത് ചോദിച്ചേക്കാവുന്ന അനുമതിയെക്കുറിച്ചും അതിലുണ്ട്.

- `hello_device.py`: മുകളിലുള്ള സ്ക്രിപ്റ്റുകൾ ഒരു ഫയലിൽ: ഉപകരണ വിവരങ്ങൾ, നിങ്ങൾക്ക് അനുഭവപ്പെടുന്ന ഒരു ടാപ്പ്, ഉറക്കെ വായിക്കുന്ന ഒരു വാചകം.
- `dialogs.py`: ടെക്സ്റ്റ് ഫീൽഡുകൾ, ലിസ്റ്റുകൾ, തീയതികൾ, അലേർട്ടുകൾ, ബാനറുകൾ.
- `notifications.py`: നിങ്ങൾ ടാപ്പ് ചെയ്യുമ്പോൾ സ്ക്രിപ്റ്റ് വീണ്ടും പ്രവർത്തിപ്പിക്കുന്ന ബട്ടണുകളുള്ള ഒരു അറിയിപ്പ്.
- `device_status.sh`: `cove call`-ഉം `jq`-ഉം ഉപയോഗിച്ച് bash-ൽ നിന്നുള്ള അതേ കാര്യം.

ഉപകരണത്തിൽ ഇല്ലാത്ത ഒരു ഫീച്ചർ (ഒരു സിമുലേറ്ററിന് ക്യാമറ ഇല്ല) ഓരോ ഉദാഹരണവും ഒരു ചെറിയ സന്ദേശത്തിലൂടെ കൈകാര്യം ചെയ്യുന്നു, അതിനാൽ നിങ്ങൾക്ക് അവയെല്ലാം പ്രവർത്തിപ്പിക്കാനാകും.

## അടുത്ത ഘട്ടങ്ങൾ

- ഒരു ഹോം സ്ക്രീൻ വിജറ്റ് നിർമ്മിക്കുക: [വാട്ടർ വിജറ്റ്](guides/water-widget.md).
- എല്ലാ ദിവസവും രാവിലെ ഇന്നത്തെ ഇവന്റുകൾ നേടുക: [രാവിലത്തെ അജണ്ട](guides/morning-agenda.md).
- Shortcuts-ൽ നിന്നോ Siri-യിൽ നിന്നോ ഒരു സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുക: [Shortcuts](guides/shortcuts.md).
- Mac-ലേതിന് സമാനമായ കോഡ് ഉപയോഗിച്ച്, Apple-ന്റെ സ്വന്തം Python പാക്കേജിലൂടെ Apple-ന്റെ ഓൺ-ഡിവൈസ് മോഡലുമായി സംസാരിക്കുക: [Apple-ന്റെ Python പാക്കേജ് (apple_fm_sdk)](apple-foundation-models.md).
- ഒരു AI അസിസ്റ്റന്റിനെക്കൊണ്ട് നിങ്ങൾക്കായി സ്ക്രിപ്റ്റുകൾ എഴുതിക്കുക: Command Palette-ൽ നിന്ന് **Cove SDK: Add Instructions for AI to This Project** പ്രവർത്തിപ്പിക്കുക, അല്ലെങ്കിൽ [AI അസിസ്റ്റന്റുകൾക്കൊപ്പം ഉപയോഗിക്കുക](ai-assistants.md) കാണുക.
- Cove-ൽ നിന്ന് ഈ ഡോക്യുമെന്റേഷൻ തുറക്കുക: Command Palette-ൽ നിന്നോ Help മെനുവിൽ നിന്നോ **Cove SDK: Open Documentation** പ്രവർത്തിപ്പിക്കുക. ഇത് വെബ്‌സൈറ്റിൽ നിങ്ങളുടെ ഭാഷയിൽ തുറക്കുന്നു, അല്ലെങ്കിൽ നിങ്ങൾ ഓഫ്‌ലൈനായിരിക്കുമ്പോൾ Cove-ൽ ഉൾപ്പെടുത്തിയിട്ടുള്ള ഇംഗ്ലീഷ് പതിപ്പ് തുറക്കുന്നു.
- എല്ലാ മെത്തേഡുകളും കാണുക: [റഫറൻസ്](reference/index.md).

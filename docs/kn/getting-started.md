# ಪ್ರಾರಂಭಿಸಿ

ನಿಮ್ಮ ಮೊದಲ Cove SDK ಸ್ಕ್ರಿಪ್ಟ್ ಕೆಲವೇ ನಿಮಿಷಗಳಲ್ಲಿ ಸಿದ್ಧವಾಗುತ್ತದೆ: ಇದು ನೋಟಿಫಿಕೇಶನ್ ಕಳುಹಿಸುತ್ತದೆ ಮತ್ತು ಗಟ್ಟಿಯಾಗಿ ಹಲೋ ಎಂದು ಹೇಳುತ್ತದೆ. ನಿಮಗೆ Cove ಮಾತ್ರ ಸಾಕು, ಬೇರೆ ಏನೂ ಬೇಕಿಲ್ಲ: `cove` ಮಾಡ್ಯೂಲ್ (ನಿಮ್ಮ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು ಸಂವಹನ ನಡೆಸುವ Cove ನ ಭಾಗ) ಅಂತರ್ನಿರ್ಮಿತವಾಗಿದೆ, ಆದ್ದರಿಂದ ಏನನ್ನೂ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡುವ ಅಗತ್ಯವಿಲ್ಲ.

## Python

Cove ನಲ್ಲಿ ನೀವು ತೆರೆದಿರುವ ಯಾವುದೇ ಫೋಲ್ಡರ್‌ನಲ್ಲಿ `hello.py` ಎಂಬ ಫೈಲ್ ರಚಿಸಿ:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

ಎಡಿಟರ್‌ನ ಮೇಲಿನ ಬಲಭಾಗದಲ್ಲಿ ▶ (Run) ಒತ್ತಿರಿ, ಅಥವಾ Cove ನ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ `python3 hello.py` ಎಂದು ಟೈಪ್ ಮಾಡಿ. ಮೊದಲ ಬಾರಿಗೆ, Cove ನೋಟಿಫಿಕೇಶನ್‌ಗಳನ್ನು ಕಳುಹಿಸಬಹುದೇ ಎಂದು iOS ಕೇಳುತ್ತದೆ: Allow ಟ್ಯಾಪ್ ಮಾಡಿ. ನಂತರ ನೋಟಿಫಿಕೇಶನ್ ಕಾಣಿಸಿಕೊಳ್ಳುತ್ತದೆ, ಮತ್ತು ನಿಮ್ಮ ಸಾಧನವು "Hello from Cove" ಎಂದು ಹೇಳುತ್ತದೆ.

Python ನಲ್ಲಿ ಪ್ರತಿಯೊಂದು ಕರೆಯೂ ಅದು ಪೂರ್ಣಗೊಳ್ಳುವವರೆಗೆ ಕಾಯುತ್ತದೆ ಮತ್ತು ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಹೆಸರುಗಳು ಅಂಡರ್‌ಸ್ಕೋರ್‌ಗಳನ್ನು ಬಳಸುತ್ತವೆ, ಮತ್ತು ಪ್ರತಿಯೊಂದು ಪ್ಯಾರಾಮೀಟರ್ (ನೀವು ಕರೆಗೆ ನೀಡುವ ಮೌಲ್ಯ) ಹೆಸರನ್ನು ಹೊಂದಿರುತ್ತದೆ: `title="..."`.

### Cove Python ಮತ್ತು Linux Python

Cove ಎರಡು Python ಪರಿಸರಗಳನ್ನು ಒಳಗೊಂಡಿದೆ, ಮತ್ತು `cove` ಮಾಡ್ಯೂಲ್ ಎರಡರಲ್ಲೂ ಕೆಲಸ ಮಾಡುತ್ತದೆ:

- **Cove Python (`python3`, `pip`, ▶ Run ಬಟನ್, ನೋಟ್‌ಬುಕ್‌ಗಳು ಮತ್ತು Shortcuts)**: ಆ್ಯಪ್‌ನ ಒಳಗೆ ಸ್ಥಳೀಯವಾಗಿ (natively) ರನ್ ಆಗುವ Python 3.14. ಇದು ಮಿಲಿಸೆಕೆಂಡ್‌ಗಳಲ್ಲಿ ಪ್ರಾರಂಭವಾಗುತ್ತದೆ, ಈಗಾಗಲೇ ಅಂತರ್ನಿರ್ಮಿತವಾಗಿರುವ NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` ಮತ್ತು `apple_fm_sdk` ಜೊತೆ ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ಕೆಲಸ ಮಾಡುತ್ತದೆ, ಮತ್ತು `pip install` ಮೂಲಕ pure-Python ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಲು ನಿಮಗೆ ಅನುಮತಿಸುತ್ತದೆ.
- **Linux Python (`python3-linux`, `pip-linux`, ಅಥವಾ `COVE_PYTHON_DISABLE=1`)**: Cove ನ ಟರ್ಮಿನಲ್ ಪರಿಸರದೊಳಗಿನ ಪೂರ್ಣ Linux Python. ಪ್ಯಾಕೇಜ್‌ಗೆ ಸ್ಥಳೀಯ C/Rust ಕಂಪೈಲೇಶನ್ ಅಥವಾ Linux ಸಿಸ್ಟಮ್ ಲೈಬ್ರರಿಗಳು ಬೇಕಾದಾಗ, ಅಥವಾ Cove ನ ಫೋಲ್ಡರ್‌ಗಳ ಹೊರಗಿನ ಫೈಲ್‌ಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುವಾಗ ಇದನ್ನು ಬಳಸಿ.

## JavaScript ಮತ್ತು TypeScript

`hello.mjs` ಎಂಬ ಫೈಲ್ ರಚಿಸಿ:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (Run) ಒತ್ತಿರಿ, ಅಥವಾ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ `node hello.mjs` ಎಂದು ಟೈಪ್ ಮಾಡಿ. Node ನಲ್ಲಿ ಪ್ರತಿಯೊಂದು ಕರೆಯೂ Promise ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ: "ಉತ್ತರ ಸ್ವಲ್ಪ ಸಮಯದ ನಂತರ ಬರುತ್ತದೆ" ಎಂದು ಹೇಳುವ JavaScript ನ ವಿಧಾನ ಇದಾಗಿದೆ. ಅದಕ್ಕಾಗಿ ಕಾಯಲು ಕರೆಯ ಮುಂದೆ `await` ಬರೆಯಿರಿ. ಪ್ಯಾರಾಮೀಟರ್‌ಗಳು ಒಂದು ಆಬ್ಜೆಕ್ಟ್ ಆಗಿರುತ್ತವೆ, `{ title: '...' }`. `.mjs` ಎಂಡಿಂಗ್ ಫೈಲ್‌ನ ಮೇಲ್ಭಾಗದಲ್ಲಿ `await` ಬಳಸಲು ನಿಮಗೆ ಅನುಮತಿಸುತ್ತದೆ. `.js` ಫೈಲ್‌ನಲ್ಲಿ, `async` ಫಂಕ್ಷನ್ ಒಳಗೆ `const { notify } = require('cove')` ಬಳಸಿ. TypeScript ಬೇಕೇ? ಫೈಲ್‌ಗೆ `hello.ts` ಎಂದು ಹೆಸರಿಡಿ: Cove ಅದನ್ನು ಹಾಗೆಯೇ ರನ್ ಮಾಡುತ್ತದೆ, ಮತ್ತು ಎಡಿಟರ್‌ಗೆ ಪ್ರತಿಯೊಂದು ಮೆಥಡ್‌ನ ಟೈಪ್‌ಗಳು ತಿಳಿದಿರುತ್ತವೆ.

## ಟರ್ಮಿನಲ್

Cove ನ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿರುವ ಯಾವುದೇ ಪ್ರೋಗ್ರಾಂ `cove call` ಮೂಲಕ SDK ಅನ್ನು ಬಳಸಬಹುದು, ಆದ್ದರಿಂದ ಇದು Bash, PHP, Ruby ಮತ್ತು Linux ಪ್ರೋಗ್ರಾಂಗಳಿಂದಲೂ ಕೆಲಸ ಮಾಡುತ್ತದೆ:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` ಮೆಥಡ್‌ನ ಪೂರ್ಣ ಹೆಸರು ಮತ್ತು ಅದರ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು JSON ಆಗಿ (`{"text":"Hi"}` ನಂತಹ ಪಠ್ಯವಾಗಿ ಬರೆದ ಡೇಟಾ) ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ, ಮತ್ತು ಫಲಿತಾಂಶವನ್ನು JSON ಆಗಿ ಪ್ರಿಂಟ್ ಮಾಡುತ್ತದೆ. ಯಾವುದೇ ಫಲಿತಾಂಶ ಇಲ್ಲದಿದ್ದಾಗ (`null`, ಉದಾಹರಣೆಗೆ Cancel ನಂತರ), ಅದು ಏನನ್ನೂ ಪ್ರಿಂಟ್ ಮಾಡುವುದಿಲ್ಲ. `cove methods` ಪ್ರತಿಯೊಂದು ಮೆಥಡ್ ಅನ್ನು ಮತ್ತು ಅದನ್ನು ಈಗಲೇ ಬಳಸಬಹುದೇ ಎಂಬುದನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ.

## ಪ್ರಶ್ನೆ ಕೇಳಿ

ಡೈಲಾಗ್‌ಗಳು ಕೂಡ ಅದೇ ರೀತಿ ಕೆಲಸ ಮಾಡುತ್ತವೆ. ಈ ಸ್ಕ್ರಿಪ್ಟ್ ನಿಮ್ಮ ಹೆಸರನ್ನು ಕೇಳುತ್ತದೆ ಮತ್ತು ನಿಮಗೆ ಶುಭಾಶಯ ಕೋರುತ್ತದೆ:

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

ನೀವು Cancel ಟ್ಯಾಪ್ ಮಾಡಿದಾಗ, ಕರೆಯು Python ನಲ್ಲಿ `None` ಮತ್ತು Node ನಲ್ಲಿ `null` ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಅದು ದೋಷವಲ್ಲ.

## ಏನಾದರೂ ತಪ್ಪಾದಾಗ

ಕೆಲಸ ಮಾಡದ ಕರೆಯು ಏಕೆ ಎಂಬುದನ್ನು ಹೇಳುವ ಕೋಡ್‌ನೊಂದಿಗೆ ದೋಷವನ್ನು (error) ನೀಡುತ್ತದೆ:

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

ಅತ್ಯಂತ ಸಾಮಾನ್ಯ ಕೋಡ್‌ಗಳು: `permission-denied` (ನೀವು ಅನುಮತಿಗೆ ನಿರಾಕರಿಸಿದ್ದೀರಿ; Settings › Apps › Cove ನಲ್ಲಿ ಅದನ್ನು ಬದಲಾಯಿಸಿ) ಮತ್ತು `needs-foreground` (ಮೆಥಡ್ ಪರದೆಯ ಮೇಲೆ ಏನನ್ನಾದರೂ ತೋರಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ Cove ತೆರೆದಿರಬೇಕು). ಪ್ರತಿಯೊಂದು ಕೋಡ್, ಸರಳ ಪದಗಳಲ್ಲಿ ಮತ್ತು ಏನು ಮಾಡಬೇಕು ಎಂಬುದರೊಂದಿಗೆ: [ಏನಾದರೂ ತಪ್ಪಾದಾಗ](troubleshooting.md).

## ರನ್ ಮಾಡಲು ಸಿದ್ಧವಿರುವ ಉದಾಹರಣೆಗಳು

Cove SDK ನ ಪ್ರತಿಯೊಂದು ಭಾಗಕ್ಕೂ ಸಣ್ಣ ಉದಾಹರಣೆ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳೊಂದಿಗೆ ಬರುತ್ತದೆ. Cove ನಲ್ಲಿ **File › Open Examples** ಆಯ್ಕೆಮಾಡಿ (ಅಥವಾ Cove ನ ಐಕಾನ್ ಅನ್ನು ಟಚ್ ಮಾಡಿ ಹಿಡಿದಿಟ್ಟು **Examples & Courses** ಆಯ್ಕೆಮಾಡಿ), `cove-sdk` ಫೋಲ್ಡರ್ ತೆರೆಯಿರಿ, ಫೈಲ್ ತೆರೆಯಿರಿ ಮತ್ತು ▶ ಒತ್ತಿರಿ. [ಉದಾಹರಣೆಗಳು](examples.md) ಅವೆಲ್ಲವನ್ನೂ, ಪ್ರತಿಯೊಂದೂ ಏನು ಮಾಡುತ್ತದೆ ಮತ್ತು ಅದು ಕೇಳಬಹುದಾದ ಅನುಮತಿಯೊಂದಿಗೆ ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ.

- `hello_device.py`: ಮೇಲಿನ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು ಒಂದೇ ಫೈಲ್‌ನಲ್ಲಿ: ಸಾಧನದ ಮಾಹಿತಿ, ನೀವು ಅನುಭವಿಸಬಹುದಾದ ಟ್ಯಾಪ್, ಗಟ್ಟಿಯಾಗಿ ಹೇಳುವ ವಾಕ್ಯ.
- `dialogs.py`: ಟೆಕ್ಸ್ಟ್ ಫೀಲ್ಡ್‌ಗಳು, ಪಟ್ಟಿಗಳು, ದಿನಾಂಕಗಳು, ಅಲರ್ಟ್‌ಗಳು ಮತ್ತು ಬ್ಯಾನರ್‌ಗಳು.
- `notifications.py`: ನೀವು ಟ್ಯಾಪ್ ಮಾಡಿದಾಗ ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು ಮತ್ತೆ ರನ್ ಮಾಡುವ ಬಟನ್‌ಗಳನ್ನು ಹೊಂದಿರುವ ನೋಟಿಫಿಕೇಶನ್.
- `device_status.sh`: `cove call` ಮತ್ತು `jq` ಜೊತೆ bash ನಿಂದ ಅದೇ ಕೆಲಸ.

ಪ್ರತಿಯೊಂದು ಉದಾಹರಣೆಯೂ ಸಾಧನದಲ್ಲಿಲ್ಲದ ವೈಶಿಷ್ಟ್ಯವನ್ನು (ಸಿಮ್ಯುಲೇಟರ್‌ನಲ್ಲಿ ಕ್ಯಾಮೆರಾ ಇರುವುದಿಲ್ಲ) ಸಣ್ಣ ಸಂದೇಶದೊಂದಿಗೆ ನಿರ್ವಹಿಸುತ್ತದೆ, ಆದ್ದರಿಂದ ನೀವು ಅವೆಲ್ಲವನ್ನೂ ರನ್ ಮಾಡಬಹುದು.

## ಮುಂದಿನ ಹಂತಗಳು

- ಹೋಮ್ ಸ್ಕ್ರೀನ್ ವಿಜೆಟ್ ರಚಿಸಿ: [Water ವಿಜೆಟ್](guides/water-widget.md).
- ಪ್ರತಿದಿನ ಬೆಳಿಗ್ಗೆ ಇಂದಿನ ಈವೆಂಟ್‌ಗಳನ್ನು ಪಡೆಯಿರಿ: [ಬೆಳಗಿನ ಕಾರ್ಯಸೂಚಿ](guides/morning-agenda.md).
- Shortcuts ಅಥವಾ Siri ಯಿಂದ ಸ್ಕ್ರಿಪ್ಟ್ ರನ್ ಮಾಡಿ: [Shortcuts](guides/shortcuts.md).
- Apple ನ ಸ್ವಂತ Python ಪ್ಯಾಕೇಜ್‌ನೊಂದಿಗೆ Apple ನ ಆನ್-ಡಿವೈಸ್ ಮಾಡೆಲ್‌ನೊಂದಿಗೆ ಮಾತನಾಡಿ, Mac ನಲ್ಲಿರುವ ಅದೇ ಕೋಡ್: [Apple ನ Python ಪ್ಯಾಕೇಜ್ (apple_fm_sdk)](apple-foundation-models.md).
- AI ಅಸಿಸ್ಟೆಂಟ್ ನಿಮಗಾಗಿ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ಬರೆಯಲು ಬಿಡಿ: Command Palette ನಿಂದ **Cove SDK: Add Instructions for AI to This Project** ರನ್ ಮಾಡಿ, ಅಥವಾ [AI ಅಸಿಸ್ಟೆಂಟ್‌ಗಳೊಂದಿಗೆ ಬಳಸಿ](ai-assistants.md) ನೋಡಿ.
- Cove ನಿಂದ ಈ ಡಾಕ್ಸ್ ತೆರೆಯಿರಿ: Command Palette ಅಥವಾ Help ಮೆನುವಿನಿಂದ **Cove SDK: Open Documentation** ರನ್ ಮಾಡಿ. ಇದು ವೆಬ್‌ಸೈಟ್‌ನಲ್ಲಿ ನಿಮ್ಮ ಭಾಷೆಯಲ್ಲಿ, ಅಥವಾ ನೀವು ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿರುವಾಗ Cove ನಲ್ಲಿ ಅಂತರ್ನಿರ್ಮಿತವಾಗಿರುವ ಇಂಗ್ಲಿಷ್ ಪ್ರತಿಯನ್ನು ತೆರೆಯುತ್ತದೆ.
- ಪ್ರತಿಯೊಂದು ಮೆಥಡ್ ನೋಡಿ: [ಉಲ್ಲೇಖ](reference/index.md).

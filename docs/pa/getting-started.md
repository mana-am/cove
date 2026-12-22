# ਸ਼ੁਰੂਆਤ

ਤੁਹਾਡੀ ਪਹਿਲੀ Cove SDK ਸਕ੍ਰਿਪਟ ਨੂੰ ਕੁਝ ਮਿੰਟ ਲੱਗਦੇ ਹਨ: ਇਹ ਇੱਕ ਨੋਟੀਫਿਕੇਸ਼ਨ ਭੇਜਦੀ ਹੈ ਅਤੇ ਉੱਚੀ ਆਵਾਜ਼ ਵਿੱਚ ਹੈਲੋ ਕਹਿੰਦੀ ਹੈ। ਤੁਹਾਨੂੰ ਸਿਰਫ਼ Cove ਦੀ ਲੋੜ ਹੈ ਅਤੇ ਹੋਰ ਕੁਝ ਨਹੀਂ: `cove` ਮੋਡੀਊਲ (Cove ਦਾ ਉਹ ਹਿੱਸਾ ਜਿਸ ਨਾਲ ਤੁਹਾਡੀਆਂ ਸਕ੍ਰਿਪਟਾਂ ਗੱਲ ਕਰਦੀਆਂ ਹਨ) ਪਹਿਲਾਂ ਤੋਂ ਹੀ ਅੰਦਰ ਮੌਜੂਦ ਹੈ, ਇਸ ਲਈ ਕੁਝ ਵੀ ਇੰਸਟਾਲ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

## Python

Cove ਵਿੱਚ ਖੁੱਲ੍ਹੇ ਕਿਸੇ ਵੀ ਫੋਲਡਰ ਵਿੱਚ `hello.py` ਨਾਮ ਦੀ ਇੱਕ ਫਾਈਲ ਬਣਾਓ:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

ਐਡੀਟਰ ਦੇ ਉੱਪਰ ਸੱਜੇ ਪਾਸੇ ▶ (Run) ਦਬਾਓ, ਜਾਂ Cove ਦੇ ਟਰਮੀਨਲ ਵਿੱਚ `python3 hello.py` ਟਾਈਪ ਕਰੋ। ਪਹਿਲੀ ਵਾਰ, iOS ਪੁੱਛੇਗਾ ਕਿ ਕੀ Cove ਨੋਟੀਫਿਕੇਸ਼ਨ ਭੇਜ ਸਕਦਾ ਹੈ: Allow 'ਤੇ ਟੈਪ ਕਰੋ। ਫਿਰ ਨੋਟੀਫਿਕੇਸ਼ਨ ਦਿਖਾਈ ਦੇਵੇਗਾ, ਅਤੇ ਤੁਹਾਡੀ ਡਿਵਾਈਸ "Hello from Cove" ਬੋਲੇਗੀ।

Python ਵਿੱਚ ਹਰ ਕਾਲ ਪੂਰੀ ਹੋਣ ਤੱਕ ਉਡੀਕ ਕਰਦੀ ਹੈ ਅਤੇ ਨਤੀਜਾ ਵਾਪਸ ਦਿੰਦੀ ਹੈ। ਨਾਮਾਂ ਵਿੱਚ ਅੰਡਰਸਕੋਰ ਵਰਤੇ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਹਰ ਪੈਰਾਮੀਟਰ (ਉਹ ਮੁੱਲ ਜੋ ਤੁਸੀਂ ਕਾਲ ਨੂੰ ਦਿੰਦੇ ਹੋ) ਦਾ ਨਾਮ ਹੁੰਦਾ ਹੈ: `title="..."`।

### Cove Python ਅਤੇ Linux Python

Cove ਵਿੱਚ ਦੋ Python ਵਾਤਾਵਰਣ ਸ਼ਾਮਲ ਹਨ, ਅਤੇ `cove` ਮੋਡੀਊਲ ਦੋਵਾਂ ਵਿੱਚ ਕੰਮ ਕਰਦਾ ਹੈ:

- **Cove Python (`python3`, `pip`, ▶ Run ਬਟਨ, ਨੋਟਬੁੱਕਾਂ ਅਤੇ Shortcuts)**: Python 3.14 ਜੋ ਐਪ ਦੇ ਅੰਦਰ ਨੇਟਿਵ ਤੌਰ 'ਤੇ ਚੱਲਦਾ ਹੈ। ਇਹ ਮਿਲੀਸਕਿੰਟਾਂ ਵਿੱਚ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ, NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` ਅਤੇ `apple_fm_sdk` ਦੇ ਨਾਲ ਆਫ਼ਲਾਈਨ ਕੰਮ ਕਰਦਾ ਹੈ ਜੋ ਪਹਿਲਾਂ ਤੋਂ ਹੀ ਅੰਦਰ ਮੌਜੂਦ ਹਨ, ਅਤੇ ਤੁਹਾਨੂੰ `pip install` ਨਾਲ ਸ਼ੁੱਧ-Python ਪੈਕੇਜ ਇੰਸਟਾਲ ਕਰਨ ਦਿੰਦਾ ਹੈ।
- **Linux Python (`python3-linux`, `pip-linux`, ਜਾਂ `COVE_PYTHON_DISABLE=1`)**: Cove ਦੇ ਟਰਮੀਨਲ ਵਾਤਾਵਰਣ ਦੇ ਅੰਦਰ ਪੂਰਾ Linux Python। ਇਸਦੀ ਵਰਤੋਂ ਉਦੋਂ ਕਰੋ ਜਦੋਂ ਕਿਸੇ ਪੈਕੇਜ ਨੂੰ ਨੇਟਿਵ C/Rust ਕੰਪਾਈਲੇਸ਼ਨ ਜਾਂ Linux ਸਿਸਟਮ ਲਾਇਬ੍ਰੇਰੀਆਂ ਦੀ ਲੋੜ ਹੋਵੇ, ਜਾਂ ਜਦੋਂ Cove ਦੇ ਫੋਲਡਰਾਂ ਤੋਂ ਬਾਹਰ ਦੀਆਂ ਫਾਈਲਾਂ ਨਾਲ ਕੰਮ ਕਰ ਰਹੇ ਹੋਵੋ।

## JavaScript ਅਤੇ TypeScript

`hello.mjs` ਨਾਮ ਦੀ ਇੱਕ ਫਾਈਲ ਬਣਾਓ:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (Run) ਦਬਾਓ, ਜਾਂ ਟਰਮੀਨਲ ਵਿੱਚ `node hello.mjs` ਟਾਈਪ ਕਰੋ। Node ਵਿੱਚ ਹਰ ਕਾਲ ਇੱਕ Promise ਵਾਪਸ ਕਰਦੀ ਹੈ: ਇਹ ਕਹਿਣ ਦਾ JavaScript ਦਾ ਤਰੀਕਾ ਕਿ "ਜਵਾਬ ਥੋੜ੍ਹੀ ਦੇਰ ਬਾਅਦ ਆਵੇਗਾ"। ਇਸਦੀ ਉਡੀਕ ਕਰਨ ਲਈ ਕਾਲ ਦੇ ਸਾਹਮਣੇ `await` ਲਿਖੋ। ਪੈਰਾਮੀਟਰ ਇੱਕ ਆਬਜੈਕਟ ਹੁੰਦੇ ਹਨ, `{ title: '...' }`। `.mjs` ਐਕਸਟੈਂਸ਼ਨ ਤੁਹਾਨੂੰ ਫਾਈਲ ਦੇ ਸਿਖਰ 'ਤੇ `await` ਵਰਤਣ ਦਿੰਦੀ ਹੈ। `.js` ਫਾਈਲ ਵਿੱਚ, ਇੱਕ `async` ਫੰਕਸ਼ਨ ਦੇ ਅੰਦਰ `const { notify } = require('cove')` ਦੀ ਵਰਤੋਂ ਕਰੋ। TypeScript ਪਸੰਦ ਕਰਦੇ ਹੋ? ਫਾਈਲ ਨੂੰ `hello.ts` ਨਾਮ ਦਿਓ: Cove ਇਸਨੂੰ ਜਿਵੇਂ ਹੈ ਉਵੇਂ ਹੀ ਚਲਾਉਂਦਾ ਹੈ, ਅਤੇ ਐਡੀਟਰ ਨੂੰ ਹਰ ਮੈਥਡ ਦੀਆਂ ਟਾਈਪਾਂ ਦਾ ਪਤਾ ਹੁੰਦਾ ਹੈ।

## ਟਰਮੀਨਲ

Cove ਦੇ ਟਰਮੀਨਲ ਵਿੱਚ ਕੋਈ ਵੀ ਪ੍ਰੋਗਰਾਮ `cove call` ਨਾਲ SDK ਦੀ ਵਰਤੋਂ ਕਰ ਸਕਦਾ ਹੈ, ਇਸ ਲਈ ਇਹ Bash, PHP, Ruby ਅਤੇ Linux ਪ੍ਰੋਗਰਾਮਾਂ ਤੋਂ ਵੀ ਕੰਮ ਕਰਦਾ ਹੈ:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` ਮੈਥਡ ਦਾ ਪੂਰਾ ਨਾਮ ਅਤੇ ਇਸਦੇ ਪੈਰਾਮੀਟਰ JSON (ਟੈਕਸਟ ਵਜੋਂ ਲਿਖਿਆ ਡੇਟਾ, ਜਿਵੇਂ ਕਿ `{"text":"Hi"}`) ਵਜੋਂ ਲੈਂਦਾ ਹੈ, ਅਤੇ ਨਤੀਜੇ ਨੂੰ JSON ਵਜੋਂ ਪ੍ਰਿੰਟ ਕਰਦਾ ਹੈ। ਜਦੋਂ ਕੋਈ ਨਤੀਜਾ ਨਹੀਂ ਹੁੰਦਾ (`null`, ਉਦਾਹਰਨ ਲਈ Cancel ਤੋਂ ਬਾਅਦ), ਤਾਂ ਇਹ ਕੁਝ ਵੀ ਪ੍ਰਿੰਟ ਨਹੀਂ ਕਰਦਾ। `cove methods` ਹਰ ਮੈਥਡ ਦੀ ਸੂਚੀ ਦਿੰਦਾ ਹੈ ਅਤੇ ਦੱਸਦਾ ਹੈ ਕਿ ਕੀ ਇਸਨੂੰ ਹੁਣੇ ਵਰਤਿਆ ਜਾ ਸਕਦਾ ਹੈ।

## ਸਵਾਲ ਪੁੱਛੋ

ਡਾਇਲਾਗ ਵੀ ਇਸੇ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰਦੇ ਹਨ। ਇਹ ਸਕ੍ਰਿਪਟ ਤੁਹਾਡਾ ਨਾਮ ਪੁੱਛਦੀ ਹੈ ਅਤੇ ਤੁਹਾਡਾ ਸਵਾਗਤ ਕਰਦੀ ਹੈ:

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

ਜਦੋਂ ਤੁਸੀਂ Cancel 'ਤੇ ਟੈਪ ਕਰਦੇ ਹੋ, ਤਾਂ ਕਾਲ Python ਵਿੱਚ `None` ਅਤੇ Node ਵਿੱਚ `null` ਵਾਪਸ ਕਰਦੀ ਹੈ। ਇਹ ਕੋਈ ਗਲਤੀ ਨਹੀਂ ਹੈ।

## ਜਦੋਂ ਕੁਝ ਗਲਤ ਹੋ ਜਾਵੇ

ਜੋ ਕਾਲ ਕੰਮ ਨਹੀਂ ਕਰਦੀ, ਉਹ ਇੱਕ ਕੋਡ ਦੇ ਨਾਲ ਗਲਤੀ (error) ਦਿੰਦੀ ਹੈ ਜੋ ਦੱਸਦਾ ਹੈ ਕਿ ਕਿਉਂ:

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

ਸਭ ਤੋਂ ਆਮ ਕੋਡ: `permission-denied` (ਤੁਸੀਂ ਕਿਸੇ ਇਜਾਜ਼ਤ ਲਈ ਨਾਂਹ ਕਰ ਦਿੱਤੀ; ਇਸਨੂੰ Settings › Apps › Cove ਵਿੱਚ ਬਦਲੋ) ਅਤੇ `needs-foreground` (ਮੈਥਡ ਸਕ੍ਰੀਨ 'ਤੇ ਕੁਝ ਦਿਖਾਉਂਦਾ ਹੈ, ਇਸ ਲਈ Cove ਖੁੱਲ੍ਹਾ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ)। ਹਰ ਕੋਡ, ਸਰਲ ਸ਼ਬਦਾਂ ਵਿੱਚ ਅਤੇ ਕੀ ਕਰਨਾ ਹੈ, ਇੱਥੇ ਦੇਖੋ: [ਜਦੋਂ ਕੁਝ ਗਲਤ ਹੋ ਜਾਵੇ](troubleshooting.md)।

## ਚਲਾਉਣ ਲਈ ਤਿਆਰ ਉਦਾਹਰਨਾਂ

Cove SDK ਦੇ ਹਰ ਹਿੱਸੇ ਲਈ ਛੋਟੀਆਂ ਉਦਾਹਰਨ ਸਕ੍ਰਿਪਟਾਂ ਦੇ ਨਾਲ ਆਉਂਦਾ ਹੈ। Cove ਵਿੱਚ **File › Open Examples** ਚੁਣੋ (ਜਾਂ Cove ਦੇ ਆਈਕਨ ਨੂੰ ਛੂਹ ਕੇ ਦਬਾ ਕੇ ਰੱਖੋ ਅਤੇ **Examples & Courses** ਚੁਣੋ), `cove-sdk` ਫੋਲਡਰ ਖੋਲ੍ਹੋ, ਇੱਕ ਫਾਈਲ ਖੋਲ੍ਹੋ ਅਤੇ ▶ ਦਬਾਓ। [ਉਦਾਹਰਨਾਂ](examples.md) ਵਿੱਚ ਇਹਨਾਂ ਸਾਰਿਆਂ ਦੀ ਸੂਚੀ ਹੈ, ਜਿਸ ਵਿੱਚ ਦੱਸਿਆ ਗਿਆ ਹੈ ਕਿ ਹਰ ਇੱਕ ਕੀ ਕਰਦੀ ਹੈ ਅਤੇ ਇਹ ਕਿਹੜੀ ਇਜਾਜ਼ਤ ਮੰਗ ਸਕਦੀ ਹੈ।

- `hello_device.py`: ਉੱਪਰ ਦਿੱਤੀਆਂ ਸਕ੍ਰਿਪਟਾਂ ਇੱਕ ਫਾਈਲ ਵਿੱਚ: ਡਿਵਾਈਸ ਦੀ ਜਾਣਕਾਰੀ, ਇੱਕ ਟੈਪ ਜੋ ਤੁਸੀਂ ਮਹਿਸੂਸ ਕਰ ਸਕਦੇ ਹੋ, ਉੱਚੀ ਆਵਾਜ਼ ਵਿੱਚ ਇੱਕ ਵਾਕ।
- `dialogs.py`: ਟੈਕਸਟ ਫੀਲਡ, ਸੂਚੀਆਂ, ਤਾਰੀਖਾਂ, ਅਲਰਟ ਅਤੇ ਬੈਨਰ।
- `notifications.py`: ਬਟਨਾਂ ਵਾਲਾ ਇੱਕ ਨੋਟੀਫਿਕੇਸ਼ਨ ਜੋ ਟੈਪ ਕਰਨ 'ਤੇ ਸਕ੍ਰਿਪਟ ਨੂੰ ਦੁਬਾਰਾ ਚਲਾਉਂਦਾ ਹੈ।
- `device_status.sh`: ਇਹੀ ਸਭ bash ਤੋਂ, `cove call` ਅਤੇ `jq` ਨਾਲ।

ਹਰ ਉਦਾਹਰਨ ਅਜਿਹੀ ਵਿਸ਼ੇਸ਼ਤਾ ਨੂੰ ਇੱਕ ਛੋਟੇ ਸੁਨੇਹੇ ਨਾਲ ਸੰਭਾਲਦੀ ਹੈ ਜੋ ਡਿਵਾਈਸ ਵਿੱਚ ਨਹੀਂ ਹੈ (ਜਿਵੇਂ ਸਿਮੂਲੇਟਰ ਵਿੱਚ ਕੈਮਰਾ ਨਹੀਂ ਹੁੰਦਾ), ਇਸ ਲਈ ਤੁਸੀਂ ਉਹਨਾਂ ਸਾਰਿਆਂ ਨੂੰ ਚਲਾ ਸਕਦੇ ਹੋ।

## ਅਗਲੇ ਕਦਮ

- ਹੋਮ ਸਕ੍ਰੀਨ ਵਿਜੇਟ ਬਣਾਓ: [ਵਾਟਰ ਵਿਜੇਟ](guides/water-widget.md)।
- ਹਰ ਸਵੇਰੇ ਅੱਜ ਦੇ ਇਵੈਂਟ ਪ੍ਰਾਪਤ ਕਰੋ: [ਸਵੇਰ ਦਾ ਏਜੰਡਾ](guides/morning-agenda.md)।
- Shortcuts ਜਾਂ Siri ਤੋਂ ਸਕ੍ਰਿਪਟ ਚਲਾਓ: [Shortcuts](guides/shortcuts.md)।
- Apple ਦੇ ਆਪਣੇ Python ਪੈਕੇਜ ਨਾਲ Apple ਦੇ ਆਨ-ਡਿਵਾਈਸ ਮਾਡਲ ਨਾਲ ਗੱਲ ਕਰੋ, ਉਹੀ ਕੋਡ ਜੋ Mac 'ਤੇ ਚੱਲਦਾ ਹੈ: [Apple ਦਾ Python ਪੈਕੇਜ (apple_fm_sdk)](apple-foundation-models.md)।
- AI ਸਹਾਇਕ ਨੂੰ ਤੁਹਾਡੇ ਲਈ ਸਕ੍ਰਿਪਟਾਂ ਲਿਖਣ ਦਿਓ: Command Palette ਤੋਂ **Cove SDK: Add Instructions for AI to This Project** ਚਲਾਓ, ਜਾਂ [AI ਸਹਾਇਕਾਂ ਨਾਲ ਵਰਤੋਂ](ai-assistants.md) ਦੇਖੋ।
- Cove ਤੋਂ ਇਹ ਦਸਤਾਵੇਜ਼ ਖੋਲ੍ਹੋ: Command Palette ਜਾਂ Help ਮੀਨੂ ਤੋਂ **Cove SDK: Open Documentation** ਚਲਾਓ। ਇਹ ਉਹਨਾਂ ਨੂੰ ਵੈੱਬਸਾਈਟ 'ਤੇ ਤੁਹਾਡੀ ਭਾਸ਼ਾ ਵਿੱਚ ਖੋਲ੍ਹਦਾ ਹੈ, ਜਾਂ ਜਦੋਂ ਤੁਸੀਂ ਆਫ਼ਲਾਈਨ ਹੁੰਦੇ ਹੋ ਤਾਂ Cove ਵਿੱਚ ਮੌਜੂਦ ਅੰਗਰੇਜ਼ੀ ਕਾਪੀ ਖੋਲ੍ਹਦਾ ਹੈ।
- ਹਰ ਮੈਥਡ ਦੇਖੋ: [ਰੈਫਰੈਂਸ](reference/index.md)।

# Shortcuts ਅਤੇ ਲਿੰਕਾਂ ਤੋਂ ਸਕ੍ਰਿਪਟਾਂ ਚਲਾਓ

Shortcuts ਵਿੱਚ Cove ਦੀਆਂ ਕਾਰਵਾਈਆਂ Cove ਖੋਲ੍ਹੇ ਬਿਨਾਂ ਤੁਹਾਡੀਆਂ Python, Node ਜਾਂ ਸ਼ੈੱਲ ਸਕ੍ਰਿਪਟਾਂ ਚਲਾਉਂਦੀਆਂ ਹਨ। `shortcuts.getInput` ਅਤੇ `shortcuts.setOutput` ਨਾਲ ਲਿਖਤ ਲੈ ਜਾਂ ਦੇ ਸਕਦੇ ਹੋ। `shortcuts.run` ਸਕ੍ਰਿਪਟ ਤੋਂ ਸ਼ਾਰਟਕੱਟ ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ `cove://run` ਲਿੰਕ ਕਿਤੋਂ ਵੀ ਸਕ੍ਰਿਪਟ ਸ਼ੁਰੂ ਕਰਦੇ ਹਨ।

## Shortcuts ਵਿੱਚ Cove ਦੀਆਂ ਕਾਰਵਾਈਆਂ

| ਕਾਰਵਾਈ | ਕੰਮ |
| --- | --- |
| **Python ਕੋਡ ਚਲਾਓ** | ਤੁਹਾਡਾ ਲਿਖਿਆ ਕੋਡ Cove Python ਵਿੱਚ Cove ਖੋਲ੍ਹੇ ਬਿਨਾਂ ਚਲਾਉਂਦੀ ਹੈ। ਆਰਗੂਮੈਂਟ `sys.argv[1:]` ਵਿੱਚ ਮਿਲਦੇ ਹਨ। ਕੋਡ ਨੇ ਜੋ ਪ੍ਰਿੰਟ ਕੀਤਾ ਉਹ ਵਾਪਸ ਦਿੰਦੀ ਹੈ। |
| **Python ਸਕ੍ਰਿਪਟ ਚਲਾਓ** | Cove ਦੇ ਫੋਲਡਰ ਦੀ `.py` ਫ਼ਾਈਲ, ਜਿਵੇਂ `Scripts/report.py`, Cove ਖੋਲ੍ਹੇ ਬਿਨਾਂ ਚਲਾਉਂਦੀ ਹੈ। ਆਰਗੂਮੈਂਟ `sys.argv[1:]` ਵਿੱਚ ਮਿਲਦੇ ਹਨ। |
| **ਸ਼ੈੱਲ ਕਮਾਂਡ ਚਲਾਓ** | Cove ਦੇ Linux ਵਿੱਚ, Cove ਦੇ ਫੋਲਡਰ ਤੋਂ, ਐਪ ਖੋਲ੍ਹੇ ਬਿਨਾਂ ਕਮਾਂਡ ਚਲਾਉਂਦੀ ਹੈ। ਦਿੱਤਾ ਇਨਪੁੱਟ ਸਟੈਂਡਰਡ ਇਨਪੁੱਟ ਬਣ ਜਾਂਦਾ ਹੈ। Node (`node Scripts/tool.mjs`), Bash ਅਤੇ ਹੋਰ ਭਾਸ਼ਾਵਾਂ ਲਈ ਵਰਤੋ। |
| **Cove ਵਿੱਚ ਕਮਾਂਡ ਚਲਾਓ** | Cove ਖੋਲ੍ਹ ਕੇ ਨਵੇਂ ਟਰਮੀਨਲ ਵਿੱਚ ਕਮਾਂਡ ਚਲਾਉਂਦੀ ਹੈ। ਨਤੀਜਾ ਉੱਥੇ ਦਿਖਦਾ ਹੈ। |

ਸਾਰੀਆਂ ਕਾਰਵਾਈਆਂ ਨਿੱਜੀ ਆਟੋਮੇਸ਼ਨਾਂ ਅਤੇ Siri ਨਾਲ ਚੱਲਦੀਆਂ ਹਨ। ਪਹਿਲੀਆਂ ਤਿੰਨ ਲਈ «ਅਸਫਲ ਹੋਣ ’ਤੇ ਰੋਕੋ» ਚਾਲੂ ਕਰ ਸਕਦੇ ਹੋ, ਤਾਂ ਜੋ ਸਕ੍ਰਿਪਟ ਗਲਤੀ ਨਾਲ ਬੰਦ ਹੋਵੇ ਤਾਂ ਸ਼ਾਰਟਕੱਟ ਵੀ ਰੁਕ ਜਾਵੇ।

## ਇਨਪੁੱਟ ਅਤੇ ਆਊਟਪੁੱਟ

`shortcuts.getInput()` ਉਹ ਲਿਖਤ ਦਿੰਦਾ ਹੈ ਜੋ ਸ਼ਾਰਟਕੱਟ ਨੇ ਇਸ ਵਾਰ **ਸ਼ੈੱਲ ਕਮਾਂਡ ਚਲਾਓ** ਦੇ ਇਨਪੁੱਟ ਵਜੋਂ ਦਿੱਤੀ। ਜੇ ਸਕ੍ਰਿਪਟ Shortcuts ਤੋਂ ਨਹੀਂ ਚੱਲੀ ਤਾਂ ਇਹ `None` (Node ਵਿੱਚ `null`) ਦਿੰਦਾ ਹੈ। Python ਕਾਰਵਾਈਆਂ ਵਿੱਚ ਲਿਖਤ ਆਰਗੂਮੈਂਟ ਵਜੋਂ ਦਿਓ ਅਤੇ `sys.argv` ਪੜ੍ਹੋ।

`shortcuts.setOutput` ਤੈਅ ਕਰਦਾ ਹੈ ਕਿ ਕਾਰਵਾਈ ਕਿਹੜਾ ਨਤੀਜਾ ਦੇਵੇ। ਇਸ ਨਾਲ ਸਕ੍ਰਿਪਟ ਦੀ ਸਾਰੀ ਪ੍ਰਿੰਟ ਕੀਤੀ ਲਿਖਤ ਦੀ ਥਾਂ ਦਿੱਤਾ ਮੁੱਲ ਵਾਪਸ ਆਉਂਦਾ ਹੈ। ਲਿਖਤ ਜਿਉਂ ਦੀ ਤਿਉਂ ਅਤੇ ਸੂਚੀਆਂ ਤੇ ਆਬਜੈਕਟ JSON ਲਿਖਤ ਵਜੋਂ ਵਾਪਸ ਆਉਂਦੇ ਹਨ। ਜੇ ਸਕ੍ਰਿਪਟ Shortcuts ਤੋਂ ਸ਼ੁਰੂ ਨਹੀਂ ਹੋਈ, ਤਾਂ ਇਹ false ਦਿੰਦਾ ਹੈ।

**ਸ਼ੈੱਲ ਕਮਾਂਡ ਚਲਾਓ** ਲਈ ਇਹ Python ਸਕ੍ਰਿਪਟ ਵਰਤੋ। ਕਮਾਂਡ `python3 Scripts/words.py` ਦਿਓ ਅਤੇ ਇਨਪੁੱਟ ਵਿੱਚ ਕੁਝ ਲਿਖਤ ਪਾਓ।

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

ਸ਼ਾਰਟਕੱਟ ਨੂੰ `{"words": 12, "characters": 64}` ਮਿਲਦਾ ਹੈ। ਮੁੱਲ ਪੜ੍ਹਨ ਲਈ «ਇਨਪੁੱਟ ਤੋਂ ਡਿਕਸ਼ਨਰੀ ਲਵੋ» ਕਾਰਵਾਈ ਵਰਤੋ।

Node ਵਿੱਚ ਇਹੋ ਕੰਮ `node Scripts/words.mjs` ਨਾਲ ਕਰੋ।

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bash ਵਿੱਚ ਟਰਮੀਨਲ ਦੀ ਕਮਾਂਡ ਰਾਹੀਂ ਇਹ ਕਰੋ।

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## ਵਿੰਡੋ ਤੋਂ ਬਿਨਾਂ ਕੀ ਚੱਲਦਾ ਹੈ

ਉੱਪਰਲੀਆਂ ਕਾਰਵਾਈਆਂ, ਵਿਜੇਟ ਬਟਨ ਅਤੇ x-callback-url ਲਿੰਕ Cove ਬੰਦ ਹੋਣ ਵੇਲੇ ਵੀ ਸਕ੍ਰਿਪਟ ਚਲਾਉਂਦੇ ਹਨ।

- ਸੂਚਨਾਵਾਂ, ਕੈਲੰਡਰ, ਰਿਮਾਈਂਡਰ, ਸੰਪਰਕ, ਫ਼ਾਈਲਾਂ, Keychain, iCloud, `web.evaluate`, ਡਿਵਾਈਸ ਉੱਤੇ ਮਾਡਲ ਅਤੇ ਵਿਜੇਟ ਚੱਲਦੇ ਹਨ।
- ਸਕ੍ਰੀਨ ’ਤੇ ਕੁਝ ਦਿਖਾਉਣ ਜਾਂ Cove ਖੁੱਲ੍ਹਾ ਰੱਖਣ ਵਾਲੇ ਮੈਥਡ `needs-foreground` ਨਾਲ ਫੇਲ੍ਹ ਹੁੰਦੇ ਹਨ। ਇਨ੍ਹਾਂ ਵਿੱਚ `ui.*`, ਚੋਣ ਵਿੰਡੋਆਂ, ਕੈਮਰਾ, ਸ਼ੇਅਰ ਸ਼ੀਟ, ਕਲਿੱਪਬੋਰਡ ਪੜ੍ਹਨਾ, ਮੌਜੂਦਾ ਟਿਕਾਣਾ, ਹੈਪਟਿਕਸ ਅਤੇ `shortcuts.run` ਸ਼ਾਮਲ ਹਨ।
- ਇਜਾਜ਼ਤ ਸਿਰਫ਼ Cove ਖੁੱਲ੍ਹੇ ਹੋਣ ਵੇਲੇ ਮੰਗੀ ਜਾਂਦੀ ਹੈ। ਸਕ੍ਰਿਪਟ ਇੱਕ ਵਾਰ Cove ਵਿੱਚ ਚਲਾਓ, ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦਿਓ ਅਤੇ ਫਿਰ ਆਟੋਮੇਸ਼ਨ ਲਾਓ।
- ਬੈਕਗ੍ਰਾਊਂਡ ਐਪਾਂ ਨੂੰ ਘੱਟ ਮੈਮੋਰੀ ਮਿਲਦੀ ਹੈ। ਸਿਸਟਮ ਵੱਡੀਆਂ NumPy ਐਰੇ ਜਾਂ Pandas ਟੇਬਲਾਂ ਵਰਤਣ ਵਾਲੀਆਂ ਸਕ੍ਰਿਪਟਾਂ ਰੋਕ ਸਕਦਾ ਹੈ। ਇਨ੍ਹਾਂ ਲਈ **Cove ਵਿੱਚ ਕਮਾਂਡ ਚਲਾਓ** ਵਰਤੋ।

ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਵੇਖੋ। ਵਿੰਡੋ ਨਾ ਹੋਵੇ ਤਾਂ `cove.app.capabilities.get()["methods"]["ui.alert"]` ਤੋਂ `{"available": false, "reason": "needs-foreground"}` ਮਿਲਦਾ ਹੈ।

## ਸਕ੍ਰਿਪਟ ਤੋਂ ਸ਼ਾਰਟਕੱਟ ਚਲਾਓ

`shortcuts.run` Shortcuts ਐਪ ਖੋਲ੍ਹਦਾ ਹੈ, ਤੁਹਾਡੇ ਸ਼ਾਰਟਕੱਟ ਨੂੰ ਉਸ ਦੇ ਸਹੀ ਨਾਮ ਨਾਲ ਚਲਾਉਂਦਾ ਹੈ, Cove ’ਤੇ ਵਾਪਸ ਆਉਂਦਾ ਹੈ ਅਤੇ ਨਤੀਜਾ ਲਿਖਤ ਵਜੋਂ ਦਿੰਦਾ ਹੈ। Cove ਸਕ੍ਰੀਨ ’ਤੇ ਖੁੱਲ੍ਹਾ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ।

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

ਜੇ ਸ਼ਾਰਟਕੱਟ ਨੇ ਕੋਈ ਨਤੀਜਾ ਨਹੀਂ ਦਿੱਤਾ ਜਾਂ ਤੁਸੀਂ ਉਸ ਨੂੰ ਰੋਕ ਦਿੱਤਾ, ਤਾਂ `None` (`null`) ਮਿਲਦਾ ਹੈ। ਜੇ Shortcuts ਤੋਂ ਕੰਟਰੋਲ ਵਾਪਸ ਨਾ ਆਵੇ ਤਾਂ `timeout` ਸਕਿੰਟਾਂ (ਡਿਫ਼ਾਲਟ 300) ਬਾਅਦ `timeout` ਗਲਤੀ ਮਿਲਦੀ ਹੈ। `shortcuts.open(name="Log Water")` ਸਿਰਫ਼ ਸ਼ਾਰਟਕੱਟ ਦਿਖਾਉਂਦਾ ਹੈ।

## ਲਿੰਕ ਨਾਲ ਸਕ੍ਰਿਪਟ ਸ਼ੁਰੂ ਕਰੋ

ਕੋਈ ਵੀ ਐਪ, ਵੈੱਬ ਪੰਨਾ ਜਾਂ ਸ਼ਾਰਟਕੱਟ («URL ਖੋਲ੍ਹੋ») Cove ਦੇ ਫੋਲਡਰ ਵਿੱਚੋਂ ਸਕ੍ਰਿਪਟ ਸ਼ੁਰੂ ਕਰ ਸਕਦਾ ਹੈ।

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` Cove ਦੇ ਫੋਲਡਰ ਦੇ ਆਧਾਰ ’ਤੇ ਦਿੱਤਾ ਪਾਥ ਜਾਂ ਪੂਰਾ ਪਾਥ ਹੈ। Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby ਅਤੇ ਸ਼ੈੱਲ ਸਕ੍ਰਿਪਟਾਂ ਚੱਲਦੀਆਂ ਹਨ।
- ਹਰ `arg` ਇੱਕ ਆਰਗੂਮੈਂਟ ਬਣਦਾ ਹੈ (`sys.argv[1:]`, `process.argv.slice(2)`)।
- `input=` ਨਾਲ ਦਿੱਤੀ ਲਿਖਤ ਸਕ੍ਰਿਪਟ ਨੂੰ `cove.context["input"]` ਵਿੱਚ ਮਿਲਦੀ ਹੈ।
- Cove ਖੁੱਲ੍ਹ ਕੇ ਨਵੇਂ ਟਰਮੀਨਲ ਵਿੱਚ ਸਕ੍ਰਿਪਟ ਚਲਾਉਂਦਾ ਹੈ। ਪਹਿਲੀ ਵਾਰ Cove «ਚਲਾਓ», «ਹਮੇਸ਼ਾ ਇਜਾਜ਼ਤ ਦਿਓ» ਜਾਂ «ਰੱਦ ਕਰੋ» ਚੁਣਨ ਲਈ ਕਹਿੰਦਾ ਹੈ। ਕੋਈ ਵੀ ਵੈੱਬ ਪੰਨਾ ਅਜਿਹਾ ਲਿੰਕ ਖੋਲ੍ਹ ਸਕਦਾ ਹੈ, ਇਸ ਲਈ ਸਿਰਫ਼ ਭਰੋਸੇਯੋਗ ਸਕ੍ਰਿਪਟਾਂ ਨੂੰ ਇਜਾਜ਼ਤ ਦਿਓ।

ਟਰਮੀਨਲ ਖੋਲ੍ਹੇ ਬਿਨਾਂ ਸਕ੍ਰਿਪਟ ਚਲਾਉਣ ਅਤੇ ਨਤੀਜਾ ਲੈਣ ਲਈ x-callback-url ਵਾਲਾ ਰੂਪ ਵਰਤੋ।

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

ਸਕ੍ਰਿਪਟ ਦਾ ਐਗਜ਼ਿਟ ਸਟੇਟਸ 0 ਹੋਵੇ ਤਾਂ Cove `result=<what it printed>` ਨਾਲ `x-success` ਖੋਲ੍ਹਦਾ ਹੈ। ਨਹੀਂ ਤਾਂ `errorMessage` ਅਤੇ `errorCode` ਨਾਲ `x-error` ਖੋਲ੍ਹਦਾ ਹੈ।

## ਸਕ੍ਰਿਪਟ ਕਿੱਥੋਂ ਸ਼ੁਰੂ ਹੋਈ

`cove.context` (Python) ਅਤੇ `context` (Node) ਦੱਸਦੇ ਹਨ ਕਿ ਸਕ੍ਰਿਪਟ ਕਿਵੇਂ ਸ਼ੁਰੂ ਹੋਈ। ਖ਼ੁਦ ਚਲਾਉਣ ਜਾਂ Shortcuts ਦੀਆਂ ਕਾਰਵਾਈਆਂ ਤੋਂ ਚਲਾਉਣ ਵੇਲੇ ਇਹ `{}` ਹੁੰਦੇ ਹਨ। Shortcuts ਲਈ `shortcuts.getInput()` ਵਰਤੋ।

| `source` | ਕਿਸ ਨੇ ਸ਼ੁਰੂ ਕੀਤਾ | ਸੰਦਰਭ ਵਿੱਚ ਹੋਰ ਕੀ ਹੈ |
| --- | --- | --- |
| `link` | `cove://run` ਲਿੰਕ | `url`, `input` |
| `x-callback-url` | `cove://x-callback-url/run` ਲਿੰਕ | `url`, `input` |
| `notification` | `run` ਨਾਲ ਭੇਜੀ ਸੂਚਨਾ ’ਤੇ ਟੈਪ | `notification` ਵਿੱਚ `{id, action}` (`open` ਜਾਂ ਬਟਨ ਦੀ ਆਈਡੀ) |
| `widget` | ਵਿਜੇਟ ਦਾ ਬਟਨ ਜਾਂ ਰਿਫ਼੍ਰੈਸ਼ ਸਕ੍ਰਿਪਟ | `widget` (ਉਸ ਦੀ ਆਈਡੀ), `action` (`button` ਜਾਂ `refresh`) |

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

ਸੰਦਰਭ ਐਨਵਾਇਰਨਮੈਂਟ ਵੇਰੀਏਬਲ `COVE_CONTEXT` ਵਿੱਚ JSON ਵਜੋਂ ਹੁੰਦਾ ਹੈ, ਇਸ ਲਈ ਸ਼ੈੱਲ ਸਕ੍ਰਿਪਟਾਂ ਅਤੇ ਹੋਰ ਭਾਸ਼ਾਵਾਂ ਵੀ ਇਸ ਨੂੰ ਪੜ੍ਹ ਸਕਦੀਆਂ ਹਨ।

## ਕਿਹੜੀਆਂ ਦਿੱਕਤਾਂ ਆ ਸਕਦੀਆਂ ਹਨ

- ਜੇ ਕਾਰਵਾਈ ਕੋਈ ਨਤੀਜਾ ਨਹੀਂ ਦਿੰਦੀ, ਤਾਂ ਸਕ੍ਰਿਪਟ ਨੇ ਕੁਝ ਪ੍ਰਿੰਟ ਨਹੀਂ ਕੀਤਾ ਅਤੇ `setOutput` ਵੀ ਕਾਲ ਨਹੀਂ ਕੀਤਾ। ਕੀ ਹੋਇਆ, ਇਹ ਵੇਖਣ ਲਈ Cove ਵਿੱਚ «ਹਾਲੀਆ ਰਨ» ਖੋਲ੍ਹੋ। ਇਹ ਵਿਜੇਟ ਵਜੋਂ ਵੀ ਉਪਲਬਧ ਹੈ।
- `needs-foreground` ਆਵੇ ਤਾਂ ਮੈਥਡ ਨੂੰ Cove ਸਕ੍ਰੀਨ ’ਤੇ ਖੁੱਲ੍ਹਾ ਚਾਹੀਦਾ ਹੈ। ਉੱਪਰਲੀ ਸੂਚੀ ਵੇਖੋ।
- `permission-denied` ਆਵੇ ਤਾਂ ਕੋਈ ਇਜਾਜ਼ਤ ਨਹੀਂ ਦਿੱਤੀ ਗਈ। ਸੈਟਿੰਗਾਂ › ਐਪਾਂ › Cove ਵਿੱਚ ਚਾਲੂ ਕਰੋ।
- ਜੇ ਲਿੰਕ ਨਾਲ ਕੁਝ ਨਹੀਂ ਹੁੰਦਾ, ਤਾਂ `script` ਪਾਥ Cove ਦੇ ਫੋਲਡਰ ਵਿੱਚ ਮੌਜੂਦ ਨਹੀਂ ਜਾਂ ਤੁਸੀਂ ਰੱਦ ਕਰੋ ਦਬਾਇਆ ਹੈ।

## ਅਗਲੇ ਕਦਮ

- Cove ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਦੇ `cove-sdk` ਫੋਲਡਰ ਵਿੱਚ ਚਲਾਉਣ ਲਈ ਤਿਆਰ ਸਕ੍ਰਿਪਟਾਂ ਹਨ। `shortcuts_io.sh` ਸ਼ੈੱਲ ਕਮਾਂਡ ਨਾਲ ਇਨਪੁੱਟ ਤੇ ਆਊਟਪੁੱਟ ਦਿਖਾਉਂਦੀ ਹੈ। `run_from_link.py` ਦਿਖਾਉਂਦੀ ਹੈ ਕਿ `cove://run` ਲਿੰਕ ਅਤੇ Spotlight ਆਈਟਮ ਸਕ੍ਰਿਪਟ ਕਿਵੇਂ ਸ਼ੁਰੂ ਕਰਦੇ ਹਨ ਅਤੇ `cove.context` ਵਿੱਚ ਕੀ ਮਿਲਦਾ ਹੈ।
- [ਸਵੇਰ ਦੀ ਇੱਕ ਸੂਚਨਾ ਵਿੱਚ ਤੁਹਾਡਾ ਦਿਨ](morning-agenda.md) ਇੱਕ ਆਟੋਮੇਸ਼ਨ ਤੋਂ ਹਰ ਸਵੇਰ ਚੱਲਦੀ ਹੈ।
- [ਵੈੱਬ ਪੰਨਾ Markdown ਵਜੋਂ ਸੇਵ ਕਰੋ](save-web-page.md) ਸ਼ਾਰਟਕੱਟ ਰਾਹੀਂ Safari ਦੇ ਸ਼ੇਅਰ ਮੀਨੂ ਤੋਂ ਚੱਲਦੀ ਹੈ।
- ਇਜਾਜ਼ਤਾਂ, ਬੈਕਗ੍ਰਾਊਂਡ ਅਤੇ ਗਲਤੀਆਂ ਬਾਰੇ ਵੇਰਵੇ [ਮੁੱਢਲੀਆਂ ਧਾਰਨਾਵਾਂ](../concepts.md) ਵਿੱਚ ਹਨ।

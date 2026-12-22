# Safari ਅਤੇ ਸ਼ੇਅਰ ਸ਼ੀਟ ਤੋਂ ਸਕ੍ਰਿਪਟਾਂ ਚਲਾਓ

Cove ਦੋ iOS ਐਕਸਟੈਂਸ਼ਨਾਂ ਨਾਲ ਆਉਂਦਾ ਹੈ: ਇੱਕ **Safari ਐਕਸਟੈਂਸ਼ਨ** (ਉਨ੍ਹਾਂ ਯੂਜ਼ਰ ਸਕ੍ਰਿਪਟਾਂ ਲਈ ਜੋ ਵੈੱਬ ਪੰਨਿਆਂ ਨੂੰ ਬਦਲਦੀਆਂ ਹਨ ਅਤੇ Cove ਸਕ੍ਰਿਪਟਾਂ ਲਈ ਜੋ ਮੌਜੂਦਾ ਪੰਨੇ 'ਤੇ ਕੰਮ ਕਰਦੀਆਂ ਹਨ) ਅਤੇ ਇੱਕ **ਸ਼ੇਅਰ ਐਕਸਟੈਂਸ਼ਨ** (ਕਿਸੇ ਵੀ ਐਪ ਤੋਂ ਤੁਹਾਡੀਆਂ ਸਕ੍ਰਿਪਟਾਂ ਨੂੰ ਟੈਕਸਟ, ਲਿੰਕ, ਫੋਟੋਆਂ ਅਤੇ ਫਾਈਲਾਂ ਭੇਜਣ ਲਈ)।

## ਸਕ੍ਰਿਪਟਾਂ ਕਿੱਥੇ ਰਹਿੰਦੀਆਂ ਹਨ

ਆਪਣੀਆਂ ਸਕ੍ਰਿਪਟਾਂ Cove ਦੇ ਫੋਲਡਰ ਦੇ ਉੱਪਰਲੇ ਪੱਧਰ 'ਤੇ ਦੋ ਫੋਲਡਰਾਂ ਵਿੱਚ ਰੱਖੋ (Files ਐਪ ਵਿੱਚ On My iPhone/iPad › Cove):

- `Safari Scripts`: Safari ਲਈ ਸਕ੍ਰਿਪਟਾਂ (`*.user.js` ਪੇਜ ਸਕ੍ਰਿਪਟਾਂ ਅਤੇ `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove ਸਕ੍ਰਿਪਟਾਂ)।
- `Share Scripts`: iOS ਸ਼ੇਅਰ ਸ਼ੀਟ ਵਿੱਚ ਦਿਖਾਈਆਂ ਜਾਣ ਵਾਲੀਆਂ Cove ਸਕ੍ਰਿਪਟਾਂ।

ਜਦੋਂ ਵੀ ਤੁਸੀਂ Cove ਤੋਂ ਬਾਹਰ ਨਿਕਲਦੇ ਹੋ, Cove ਸਕ੍ਰਿਪਟ ਸੂਚੀ ਅਤੇ `*.user.js` ਫਾਈਲਾਂ ਨੂੰ ਆਪਣੀਆਂ ਐਕਸਟੈਂਸ਼ਨਾਂ ਵਿੱਚ ਕਾਪੀ ਕਰਦਾ ਹੈ। ਤੁਸੀਂ `Safari Scripts` ਨੂੰ ਤੁਰੰਤ ਸਿੰਕ ਵੀ ਕਰ ਸਕਦੇ ਹੋ ਅਤੇ ਜਾਂਚ ਸਕਦੇ ਹੋ ਕਿ ਐਕਸਟੈਂਸ਼ਨ ਕੀ ਦੇਖਦੀ ਹੈ:

```python
import cove
print(cove.extension.safari.get_scripts())
```

```js
import { extension } from 'cove';
console.log(await extension.safari.getScripts());
```

```sh
cove call extension.safari.getScripts
```

## Safari ਯੂਜ਼ਰ ਸਕ੍ਰਿਪਟਾਂ (`*.user.js`)

`Safari Scripts` ਵਿੱਚ ਇੱਕ `.user.js` ਫਾਈਲ ਸਿੱਧੇ Safari ਦੇ ਅੰਦਰ ਮਿਆਰੀ ਬ੍ਰਾਊਜ਼ਰ APIs ਨਾਲ ਚੱਲਦੀ ਹੈ।

- **ਮੇਲ ਖਾਂਦੀਆਂ ਸਾਈਟਾਂ 'ਤੇ ਆਪਣੇ ਆਪ**: `@match` ਜਾਂ `@include` (ਅਤੇ ਵਿਕਲਪਿਕ `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`) ਦੇ ਨਾਲ ਇੱਕ `// ==UserScript==` ਹੈਡਰ ਸ਼ਾਮਲ ਕਰੋ।
- **ਮੀਨੂ ਤੋਂ ਲੋੜ ਅਨੁਸਾਰ**: `@match` ਅਤੇ `@include` ਨੂੰ ਛੱਡ ਦਿਓ। ਸਕ੍ਰਿਪਟ ਸਿਰਫ਼ ਉਦੋਂ ਹੀ ਚੱਲਦੀ ਹੈ ਜਦੋਂ ਤੁਸੀਂ ਇਸਨੂੰ Safari ਦੇ ਐਕਸਟੈਂਸ਼ਨ ਮੀਨੂ ਵਿੱਚ ਚੁਣਦੇ ਹੋ, ਅਤੇ ਜੋ ਵੀ ਇਹ `return` ਕਰਦੀ ਹੈ ਉਹ ਮੀਨੂ ਵਿੱਚ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ।
- **Cove ਨੂੰ ਸੌਂਪਣਾ**: ਇੱਕ ਪੇਜ ਸਕ੍ਰਿਪਟ ਸਿੱਧੇ ਡਿਵਾਈਸ APIs ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਕਰ ਸਕਦੀ, ਇਸ ਲਈ Cove ਨੂੰ ਖੋਲ੍ਹਣ ਅਤੇ ਮੌਜੂਦਾ ਪੰਨੇ ਅਤੇ ਤੁਹਾਡੇ ਵਾਧੂ `data` ਨਾਲ `Safari Scripts` ਵਿੱਚ ਇੱਕ Cove ਸਕ੍ਰਿਪਟ ਚਲਾਉਣ ਲਈ cove.run('script.py', data) ਨੂੰ ਕਾਲ ਕਰੋ।

ਇਸਨੂੰ `Safari Scripts/reading_mode.user.js` ਵਜੋਂ ਸੇਵ ਕਰੋ:

```js
// ==UserScript==
// @name        Reading mode
// @description Easier-to-read Wikipedia articles
// @match       *://*.wikipedia.org/wiki/*
// @exclude     *://*.wikipedia.org/wiki/Special:*
// @run-at      document-end
// ==/UserScript==

const style = document.createElement('style');
style.textContent = '#mw-content-text { font-size: 1.08em; line-height: 1.7; max-width: 42em; }';
document.head.append(style);

const button = document.createElement('button');
button.textContent = 'Save in Cove';
button.style.cssText = 'position:fixed;right:12px;bottom:16px;z-index:2147483647;padding:8px 12px;border-radius:10px;border:0;background:#0a84ff;color:#fff;font:14px -apple-system,sans-serif';
button.addEventListener('click', () => cove.run('save_from_safari.py', { from: 'reading mode' }));
document.body.append(button);
```

**Settings › Apps › Safari › Extensions › Cove** ਵਿੱਚ ਜਾ ਕੇ ਇੱਕ ਵਾਰ ਐਕਸਟੈਂਸ਼ਨ ਨੂੰ ਚਾਲੂ ਕਰੋ, ਅਤੇ ਇਸਨੂੰ ਆਪਣੀ ਪਸੰਦ ਦੀਆਂ ਸਾਈਟਾਂ 'ਤੇ ਇਜਾਜ਼ਤ ਦਿਓ।

## ਮੌਜੂਦਾ Safari ਪੰਨੇ 'ਤੇ Cove ਸਕ੍ਰਿਪਟ ਚਲਾਓ

`Safari Scripts` ਵਿੱਚ ਕੋਈ ਵੀ `.py`, `.mjs`, `.js`, `.ts` ਜਾਂ `.sh` ਸਕ੍ਰਿਪਟ Safari ਦੇ ਪੇਜ ਮੀਨੂ › **Cove** ਵਿੱਚ ਦਿਖਾਈ ਦਿੰਦੀ ਹੈ। ਇਸਨੂੰ ਚੁਣਨ ਨਾਲ ਪੰਨੇ ਦਾ URL, ਸਿਰਲੇਖ, ਚੁਣਿਆ ਹੋਇਆ ਟੈਕਸਟ, ਸਾਦਾ ਟੈਕਸਟ ਅਤੇ HTML (ਹਰੇਕ 1 MB ਤੱਕ) Cove ਨੂੰ ਭੇਜਿਆ ਜਾਂਦਾ ਹੈ ਅਤੇ ਸਕ੍ਰਿਪਟ ਚੱਲਦੀ ਹੈ।

`extension.safari.getInput` ਨਾਲ ਪੰਨਾ ਪੜ੍ਹੋ, ਅਤੇ `extension.safari.setResult` ਨਾਲ ਇੱਕ ਸਾਰ (ਅਤੇ Safari ਵਿੱਚ ਵਾਪਸ ਆਉਣ 'ਤੇ ਪੰਨੇ ਵਿੱਚ ਚਲਾਉਣ ਲਈ ਵਿਕਲਪਿਕ JavaScript) ਭੇਜੋ:

```python
from pathlib import Path
import cove

page = cove.extension.safari.get_input()
if page is None:
    print("Pick this script from Safari's page menu › Cove.")
else:
    out = Path(__file__).resolve().parents[1] / "Web Clips" / "latest.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['text']}\n")
    note = f"Saved {len(page['text'].split())} words to Web Clips/latest.md"
    cove.extension.safari.set_result(value=note, js="alert(result);")
```

```js
import { mkdirSync, writeFileSync } from 'node:fs';
import { extension } from 'cove';

const page = await extension.safari.getInput();
if (!page) {
  console.log("Pick this script from Safari's page menu › Cove.");
} else {
  const dir = new URL('../Web Clips/', import.meta.url);
  mkdirSync(dir, { recursive: true });
  writeFileSync(new URL('latest.md', dir), `# ${page.title}\n\n<${page.url}>\n\n${page.text}\n`);
  const note = `Saved ${page.text.split(/\s+/).length} words to Web Clips/latest.md`;
  await extension.safari.setResult({ value: note, js: 'alert(result);' });
}
```

## ਕਿਸੇ ਵੀ ਐਪ ਤੋਂ ਸਾਂਝੀਆਂ ਕੀਤੀਆਂ ਆਈਟਮਾਂ ਨੂੰ ਸੰਭਾਲੋ (`Share Scripts`)

Cove ਦੇ ਫੋਲਡਰ ਦੇ ਉੱਪਰ `Share Scripts` ਵਿੱਚ ਇੱਕ ਸਕ੍ਰਿਪਟ ਰੱਖੋ, ਫਿਰ ਇੱਕ ਵਾਰ Cove ਤੋਂ ਬਾਹਰ ਨਿਕਲੋ ਤਾਂ ਜੋ ਸ਼ੇਅਰ ਐਕਸਟੈਂਸ਼ਨ ਨੂੰ ਇਸ ਬਾਰੇ ਪਤਾ ਲੱਗ ਸਕੇ।

1. Photos, Safari, Notes ਜਾਂ Files ਵਿੱਚ, **Share** › **Cove** (ਪਹਿਲੀ ਵਾਰ **More** ਦੇ ਹੇਠਾਂ) 'ਤੇ ਟੈਪ ਕਰੋ ਅਤੇ ਆਪਣੀ ਸਕ੍ਰਿਪਟ ਚੁਣੋ।
2. ਸ਼ੇਅਰ ਸ਼ੀਟ ਆਈਟਮਾਂ ਨੂੰ ਸੇਵ ਕਰਦੀ ਹੈ ਅਤੇ Cove ਖੋਲ੍ਹਣ ਲਈ ਕਹਿੰਦੀ ਹੈ (iOS ਸ਼ੇਅਰ ਐਕਸਟੈਂਸ਼ਨਾਂ ਆਪਣੇ ਆਪ ਐਪਸ ਨਹੀਂ ਬਦਲ ਸਕਦੀਆਂ)।
3. Cove ਖੋਲ੍ਹੋ: ਜੇਕਰ 5 ਮਿੰਟ ਤੋਂ ਘੱਟ ਸਮਾਂ ਹੋਇਆ ਹੈ, ਤਾਂ ਤੁਹਾਡੀ ਸਕ੍ਰਿਪਟ ਤੁਰੰਤ ਚੱਲਦੀ ਹੈ; 5 ਮਿੰਟ ਤੋਂ 24 ਘੰਟਿਆਂ ਦੇ ਵਿਚਕਾਰ, Cove ਪਹਿਲਾਂ ਪੁੱਛਦਾ ਹੈ।

`extension.share.getInput` ਨਾਲ ਸਾਂਝੀਆਂ ਕੀਤੀਆਂ ਆਈਟਮਾਂ ਨੂੰ ਪੜ੍ਹੋ। ਹਰੇਕ ਆਈਟਮ ਵਿੱਚ `type` (`"text"`, `"url"`, `"image"` ਜਾਂ `"file"`) ਹੁੰਦਾ ਹੈ। ਤਸਵੀਰਾਂ ਅਤੇ ਫਾਈਲਾਂ ਨੂੰ `~/Cove SDK/Shared` ਵਿੱਚ ਕਾਪੀ ਕੀਤਾ ਜਾਂਦਾ ਹੈ:

```python
import cove

items = cove.extension.share.get_input()
if items is None:
    print("Share text, links, photos or files to Cove and pick this script.")
else:
    for item in items:
        if item["type"] == "text":
            print("Text:", item["text"])
        elif item["type"] == "url":
            print("URL:", item["url"])
        else:
            print(item["type"], item["name"], "->", item["path"])
    cove.ui.toast(text=f"Received {len(items)} item(s)", style="success")
```

```js
import { extension, ui } from 'cove';

const items = await extension.share.getInput();
if (!items) {
  console.log('Share text, links, photos or files to Cove and pick this script.');
} else {
  for (const item of items) {
    if (item.type === 'text') console.log('Text:', item.text);
    else if (item.type === 'url') console.log('URL:', item.url);
    else console.log(item.type, item.name, '->', item.path);
  }
  await ui.toast({ text: `Received ${items.length} item(s)`, style: 'success' });
}
```

## ਤਿਆਰ ਉਦਾਹਰਨਾਂ

Cove **Examples › cove-sdk** ਵਿੱਚ ਪੂਰੀਆਂ ਉਦਾਹਰਨਾਂ ਦਿੰਦਾ ਹੈ:

- `Safari Scripts/reading_mode.user.js`: Wikipedia ਲੇਖਾਂ ਨੂੰ ਨਵਾਂ ਰੂਪ ਦਿੰਦਾ ਹੈ ਅਤੇ ਇੱਕ Save ਬਟਨ ਜੋੜਦਾ ਹੈ।
- `Safari Scripts/word_count.user.js`: Safari ਦੇ ਐਕਸਟੈਂਸ਼ਨ ਮੀਨੂ ਤੋਂ ਲੋੜ ਅਨੁਸਾਰ ਸ਼ਬਦਾਂ ਦੀ ਗਿਣਤੀ ਕਰਦਾ ਹੈ।
- `Safari Scripts/page_to_markdown.py`: ਮੌਜੂਦਾ Safari ਪੰਨੇ ਅਤੇ ਚੋਣ ਨੂੰ Markdown ਵਜੋਂ ਸੇਵ ਕਰਦਾ ਹੈ ਅਤੇ Safari ਵਿੱਚ ਵਾਪਸ ਇੱਕ ਟੋਸਟ ਦਿਖਾਉਂਦਾ ਹੈ।
- `Share Scripts/share_inbox.py`: ਸਾਂਝੇ ਕੀਤੇ ਟੈਕਸਟ, ਲਿੰਕ, ਫੋਟੋਆਂ ਅਤੇ ਫਾਈਲਾਂ ਨੂੰ `Share Inbox/Share Inbox.md` ਵਿੱਚ ਜੋੜਦਾ ਹੈ।

ਉਨ੍ਹਾਂ ਦੋ ਫੋਲਡਰਾਂ ਨੂੰ Cove ਦੇ ਫੋਲਡਰ ਦੇ ਉੱਪਰ ਕਾਪੀ ਕਰੋ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਅਜ਼ਮਾਉਣ ਲਈ ਇੱਕ ਵਾਰ Cove ਤੋਂ ਬਾਹਰ ਨਿਕਲੋ। ਪੂਰੇ ਵੇਰਵੇ: [extension.safari](../reference/extension.md#extension.safari.getInput) ਅਤੇ [extension.share](../reference/extension.md#extension.share.getInput)।

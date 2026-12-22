# Safari ಮತ್ತು Share Sheet ನಿಂದ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ರನ್ ಮಾಡಿ

Cove ಎರಡು iOS ಎಕ್ಸ್‌ಟೆನ್ಷನ್‌ಗಳೊಂದಿಗೆ ಬರುತ್ತದೆ: ಒಂದು **Safari extension** (ವೆಬ್ ಪುಟಗಳನ್ನು ಬದಲಾಯಿಸುವ ಯೂಸರ್ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು ಮತ್ತು ಪ್ರಸ್ತುತ ಪುಟದಲ್ಲಿ ಕೆಲಸ ಮಾಡುವ Cove ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳಿಗಾಗಿ) ಮತ್ತು ಒಂದು **Share extension** (ಯಾವುದೇ ಆ್ಯಪ್‌ನಿಂದ ಪಠ್ಯ, ಲಿಂಕ್‌ಗಳು, ಫೋಟೋಗಳು ಮತ್ತು ಫೈಲ್‌ಗಳನ್ನು ನಿಮ್ಮ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳಿಗೆ ಕಳುಹಿಸಲು).

## ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು ಎಲ್ಲಿರುತ್ತವೆ

ನಿಮ್ಮ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು Cove ಫೋಲ್ಡರ್‌ನ ಮೇಲ್ಭಾಗದಲ್ಲಿರುವ ಎರಡು ಫೋಲ್ಡರ್‌ಗಳಲ್ಲಿ ಇರಿಸಿ (ಫೈಲ್ಸ್ ಆ್ಯಪ್‌ನಲ್ಲಿ On My iPhone/iPad › Cove):

- `Safari Scripts`: Safari ಗಾಗಿ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು (`*.user.js` ಪುಟದ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು ಮತ್ತು `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು).
- `Share Scripts`: iOS ಶೇರ್ ಶೀಟ್‌ನಲ್ಲಿ ಲಭ್ಯವಿರುವ Cove ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು.

ನೀವು Cove ನಿಂದ ಹೊರಬಂದಾಗಲೆಲ್ಲಾ, Cove ಸ್ಕ್ರಿಪ್ಟ್ ಪಟ್ಟಿ ಮತ್ತು `*.user.js` ಫೈಲ್‌ಗಳನ್ನು ತನ್ನ ಎಕ್ಸ್‌ಟೆನ್ಷನ್‌ಗಳಿಗೆ ಕಾಪಿ ಮಾಡುತ್ತದೆ. ನೀವು ತಕ್ಷಣ `Safari Scripts` ಅನ್ನು ಸಿಂಕ್ ಮಾಡಬಹುದು ಮತ್ತು ಎಕ್ಸ್‌ಟೆನ್ಷನ್ ಏನನ್ನು ನೋಡುತ್ತದೆ ಎಂಬುದನ್ನು ಪರಿಶೀಲಿಸಬಹುದು:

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

## Safari ಯೂಸರ್ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು (`*.user.js`)

`Safari Scripts` ನಲ್ಲಿರುವ `.user.js` ಫೈಲ್ ಪ್ರಮಾಣಿತ ಬ್ರೌಸರ್ API ಗಳೊಂದಿಗೆ ನೇರವಾಗಿ Safari ಒಳಗೆ ರನ್ ಆಗುತ್ತದೆ.

- **ಹೊಂದಾಣಿಕೆಯಾಗುವ ಸೈಟ್‌ಗಳಲ್ಲಿ ಸ್ವಯಂಚಾಲಿತವಾಗಿ**: `@match` ಅಥವಾ `@include` (ಜೊತೆಗೆ ಐಚ್ಛಿಕ `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`) ಹೊಂದಿರುವ `// ==UserScript==` ಹೆಡರ್ ಸೇರಿಸಿ.
- **ಮೆನುವಿನಿಂದ ಅಗತ್ಯವಿದ್ದಾಗ**: `@match` ಮತ್ತು `@include` ಅನ್ನು ಬಿಟ್ಟುಬಿಡಿ. ನೀವು Safari ಯ ಎಕ್ಸ್‌ಟೆನ್ಷನ್ ಮೆನುವಿನಲ್ಲಿ ಅದನ್ನು ಆರಿಸಿದಾಗ ಮಾತ್ರ ಸ್ಕ್ರಿಪ್ಟ್ ರನ್ ಆಗುತ್ತದೆ, ಮತ್ತು ಅದು ಏನನ್ನು `return` ಮಾಡುತ್ತದೆಯೋ ಅದು ಮೆನುವಿನಲ್ಲಿ ಕಾಣಿಸುತ್ತದೆ.
- **Cove ಗೆ ಹಸ್ತಾಂತರಿಸುವುದು**: ಪುಟದ ಸ್ಕ್ರಿಪ್ಟ್ ನೇರವಾಗಿ ಸಾಧನದ API ಗಳನ್ನು ಬಳಸಲು ಸಾಧ್ಯವಿಲ್ಲ, ಆದ್ದರಿಂದ Cove ಅನ್ನು ತೆರೆಯಲು ಮತ್ತು ಪ್ರಸ್ತುತ ಪುಟ ಹಾಗೂ ನಿಮ್ಮ ಹೆಚ್ಚುವರಿ `data` ದೊಂದಿಗೆ `Safari Scripts` ನಲ್ಲಿರುವ Cove ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು ರನ್ ಮಾಡಲು cove.run('script.py', data) ಅನ್ನು ಕರೆ ಮಾಡಿ.

ಇದನ್ನು `Safari Scripts/reading_mode.user.js` ಆಗಿ ಸೇವ್ ಮಾಡಿ:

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

**Settings › Apps › Safari › Extensions › Cove** ನಲ್ಲಿ ಎಕ್ಸ್‌ಟೆನ್ಷನ್ ಅನ್ನು ಒಮ್ಮೆ ಆನ್ ಮಾಡಿ, ಮತ್ತು ನಿಮಗೆ ಬೇಕಾದ ಸೈಟ್‌ಗಳಲ್ಲಿ ಅದಕ್ಕೆ ಅನುಮತಿ ನೀಡಿ.

## ಪ್ರಸ್ತುತ Safari ಪುಟದಲ್ಲಿ Cove ಸ್ಕ್ರಿಪ್ಟ್ ರನ್ ಮಾಡಿ

`Safari Scripts` ನಲ್ಲಿರುವ ಯಾವುದೇ `.py`, `.mjs`, `.js`, `.ts` ಅಥವಾ `.sh` ಸ್ಕ್ರಿಪ್ಟ್ Safari ಯ ಪೇಜ್ ಮೆನು › **Cove** ನಲ್ಲಿ ಕಾಣಿಸುತ್ತದೆ. ಅದನ್ನು ಆರಿಸಿದಾಗ ಪುಟದ URL, ಶೀರ್ಷಿಕೆ, ಆಯ್ಕೆಮಾಡಿದ ಪಠ್ಯ, ಸರಳ ಪಠ್ಯ ಮತ್ತು HTML (ಪ್ರತಿಯೊಂದೂ 1 MB ವರೆಗೆ) ಅನ್ನು Cove ಗೆ ಕಳುಹಿಸಿ ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು ರನ್ ಮಾಡುತ್ತದೆ.

`extension.safari.getInput` ಮೂಲಕ ಪುಟವನ್ನು ಓದಿ, ಮತ್ತು `extension.safari.setResult` ಮೂಲಕ ಸಾರಾಂಶವನ್ನು (ಜೊತೆಗೆ ನೀವು Safari ಗೆ ಹಿಂತಿರುಗಿದಾಗ ಪುಟದಲ್ಲಿ ರನ್ ಮಾಡಲು ಐಚ್ಛಿಕ JavaScript ಅನ್ನು) ಕಳುಹಿಸಿ:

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

## ಯಾವುದೇ ಆ್ಯಪ್‌ನಿಂದ ಹಂಚಿಕೊಂಡ ಐಟಂಗಳನ್ನು ನಿರ್ವಹಿಸಿ (`Share Scripts`)

Cove ಫೋಲ್ಡರ್‌ನ ಮೇಲ್ಭಾಗದಲ್ಲಿರುವ `Share Scripts` ನಲ್ಲಿ ಒಂದು ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು ಇರಿಸಿ, ನಂತರ ಶೇರ್ ಎಕ್ಸ್‌ಟೆನ್ಷನ್ ಅದನ್ನು ಗುರುತಿಸಲು Cove ನಿಂದ ಒಮ್ಮೆ ಹೊರಬನ್ನಿ.

1. Photos, Safari, Notes ಅಥವಾ Files ನಲ್ಲಿ, **Share** › **Cove** (ಮೊದಲ ಬಾರಿಗೆ **More** ಅಡಿಯಲ್ಲಿ) ಟ್ಯಾಪ್ ಮಾಡಿ ಮತ್ತು ನಿಮ್ಮ ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು ಆರಿಸಿ.
2. ಶೇರ್ ಶೀಟ್ ಐಟಂಗಳನ್ನು ಸೇವ್ ಮಾಡುತ್ತದೆ ಮತ್ತು Cove ಅನ್ನು ತೆರೆಯಲು ಹೇಳುತ್ತದೆ (iOS ಶೇರ್ ಎಕ್ಸ್‌ಟೆನ್ಷನ್‌ಗಳು ತಾವಾಗಿಯೇ ಆ್ಯಪ್‌ಗಳನ್ನು ಬದಲಾಯಿಸಲು ಸಾಧ್ಯವಿಲ್ಲ).
3. Cove ತೆರೆಯಿರಿ: 5 ನಿಮಿಷಕ್ಕಿಂತ ಕಡಿಮೆ ಸಮಯವಾಗಿದ್ದರೆ, ನಿಮ್ಮ ಸ್ಕ್ರಿಪ್ಟ್ ತಕ್ಷಣ ರನ್ ಆಗುತ್ತದೆ; 5 ನಿಮಿಷದಿಂದ 24 ಗಂಟೆಗಳ ನಡುವೆ ಇದ್ದರೆ, Cove ಮೊದಲು ಕೇಳುತ್ತದೆ.

`extension.share.getInput` ಮೂಲಕ ಹಂಚಿಕೊಂಡ ಐಟಂಗಳನ್ನು ಓದಿ. ಪ್ರತಿಯೊಂದು ಐಟಂಗೂ `type` (`"text"`, `"url"`, `"image"` ಅಥವಾ `"file"`) ಇರುತ್ತದೆ. ಚಿತ್ರಗಳು ಮತ್ತು ಫೈಲ್‌ಗಳನ್ನು `~/Cove SDK/Shared` ಗೆ ಕಾಪಿ ಮಾಡಲಾಗುತ್ತದೆ:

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

## ಸಿದ್ಧ ಉದಾಹರಣೆಗಳು

Cove **Examples › cove-sdk** ನಲ್ಲಿ ಪೂರ್ಣ ಉದಾಹರಣೆಗಳನ್ನು ನೀಡುತ್ತದೆ:

- `Safari Scripts/reading_mode.user.js`: Wikipedia ಲೇಖನಗಳ ಶೈಲಿಯನ್ನು ಬದಲಾಯಿಸುತ್ತದೆ ಮತ್ತು Save ಬಟನ್ ಸೇರಿಸುತ್ತದೆ.
- `Safari Scripts/word_count.user.js`: Safari ಯ ಎಕ್ಸ್‌ಟೆನ್ಷನ್ ಮೆನುವಿನಿಂದ ಅಗತ್ಯವಿದ್ದಾಗ ಪದಗಳನ್ನು ಎಣಿಸುತ್ತದೆ.
- `Safari Scripts/page_to_markdown.py`: ಪ್ರಸ್ತುತ Safari ಪುಟ ಮತ್ತು ಆಯ್ಕೆಯನ್ನು Markdown ಆಗಿ ಸೇವ್ ಮಾಡುತ್ತದೆ ಮತ್ತು Safari ನಲ್ಲಿ ಟೋಸ್ಟ್ ತೋರಿಸುತ್ತದೆ.
- `Share Scripts/share_inbox.py`: ಹಂಚಿಕೊಂಡ ಪಠ್ಯ, ಲಿಂಕ್‌ಗಳು, ಫೋಟೋಗಳು ಮತ್ತು ಫೈಲ್‌ಗಳನ್ನು `Share Inbox/Share Inbox.md` ಗೆ ಸೇರಿಸುತ್ತದೆ.

ಅವುಗಳನ್ನು ಪ್ರಯತ್ನಿಸಲು ಆ ಎರಡು ಫೋಲ್ಡರ್‌ಗಳನ್ನು Cove ಫೋಲ್ಡರ್‌ನ ಮೇಲ್ಭಾಗಕ್ಕೆ ಕಾಪಿ ಮಾಡಿ ಮತ್ತು ಒಮ್ಮೆ Cove ನಿಂದ ಹೊರಬನ್ನಿ. ಪೂರ್ಣ ವಿವರಗಳು: [extension.safari](../reference/extension.md#extension.safari.getInput) ಮತ್ತು [extension.share](../reference/extension.md#extension.share.getInput).

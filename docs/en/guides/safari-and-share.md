# Run scripts from Safari and the Share Sheet

Cove ships two iOS extensions: a **Safari extension** (for user scripts that change web pages and Cove scripts that work on the current page) and a **Share extension** (for sending text, links, photos and files from any app to your scripts).

## Where the scripts live

Put your scripts in two folders at the top of Cove's folder (On My iPhone/iPad › Cove in the Files app):

- `Safari Scripts`: scripts for Safari (`*.user.js` page scripts and `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove scripts).
- `Share Scripts`: Cove scripts offered in the iOS share sheet.

Whenever you leave Cove, Cove copies the script list and `*.user.js` files to its extensions. You can also sync `Safari Scripts` at once and check what the extension sees:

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

## Safari user scripts (`*.user.js`)

A `.user.js` file in `Safari Scripts` runs directly inside Safari with standard browser APIs.

- **Automatic on matching sites**: add a `// ==UserScript==` header with `@match` or `@include` (plus optional `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **On demand from the menu**: leave out `@match` and `@include`. The script runs only when you pick it in Safari's extension menu, and whatever it `return`s is shown in the menu.
- **Handing off to Cove**: a page script cannot use device APIs directly, so call cove.run('script.py', data) to open Cove and run a Cove script in `Safari Scripts` with the current page and your extra `data`.

Save this as `Safari Scripts/reading_mode.user.js`:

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

Turn the extension on once in **Settings › Apps › Safari › Extensions › Cove**, and allow it on the sites you want.

## Run a Cove script on the current Safari page

Any `.py`, `.mjs`, `.js`, `.ts` or `.sh` script in `Safari Scripts` appears in Safari's page menu › **Cove**. Picking it sends the page's URL, title, selected text, plain text and HTML (up to 1 MB each) to Cove and runs the script.

Read the page with `extension.safari.getInput`, and send a summary (plus optional JavaScript to run back in the page when you return to Safari) with `extension.safari.setResult`:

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

## Handle shared items from any app (`Share Scripts`)

Put a script in `Share Scripts` at the top of Cove's folder, then leave Cove once so the share extension learns about it.

1. In Photos, Safari, Notes or Files, tap **Share** › **Cove** (under **More** the first time) and pick your script.
2. The share sheet saves the items and says to open Cove (iOS share extensions cannot switch apps on their own).
3. Open Cove: if it has been under 5 minutes, your script runs right away; between 5 minutes and 24 hours, Cove asks first.

Read the shared items with `extension.share.getInput`. Each item has `type` (`"text"`, `"url"`, `"image"` or `"file"`). Images and files are copied into `~/Cove SDK/Shared`:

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

## Ready-made examples

Cove ships complete examples in **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: restyles Wikipedia articles and adds a Save button.
- `Safari Scripts/word_count.user.js`: counts words on demand from Safari's extension menu.
- `Safari Scripts/page_to_markdown.py`: saves the current Safari page and selection as Markdown and shows a toast back in Safari.
- `Share Scripts/share_inbox.py`: appends shared text, links, photos and files into `Share Inbox/Share Inbox.md`.

Copy those two folders to the top of Cove's folder and leave Cove once to try them. Full details: [extension.safari](../reference/extension.md#extension.safari.getInput) and [extension.share](../reference/extension.md#extension.share.getInput).

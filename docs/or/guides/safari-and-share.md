# Safari ଓ Share Sheet ରୁ ସ୍କ୍ରିପ୍ଟ ଚଲାନ୍ତୁ

Cove ଦୁଇଟି iOS ଏକ୍ସଟେନସନ୍ ସହ ଆସେ: ଗୋଟିଏ **Safari extension** (ୱେବ୍ ପେଜ୍ ବଦଳାଉଥିବା user scripts ଏବଂ ବର୍ତ୍ତମାନର ପେଜ୍‌ରେ କାମ କରୁଥିବା Cove ସ୍କ୍ରିପ୍ଟ ପାଇଁ) ଏବଂ ଗୋଟିଏ **Share extension** (ଯେକୌଣସି ଆପ୍‌ରୁ ଟେକ୍ସଟ୍, ଲିଙ୍କ୍, ଫଟୋ ଓ ଫାଇଲ୍ ଆପଣଙ୍କ ସ୍କ୍ରିପ୍ଟକୁ ପଠାଇବା ପାଇଁ)।

## ସ୍କ୍ରିପ୍ଟଗୁଡ଼ିକ କେଉଁଠାରେ ରହେ

Cove ଫୋଲ୍ଡରର ଶୀର୍ଷରେ (Files ଆପ୍‌ରେ On My iPhone/iPad › Cove) ଦୁଇଟି ଫୋଲ୍ଡରରେ ଆପଣଙ୍କ ସ୍କ୍ରିପ୍ଟ ରଖନ୍ତୁ:

- `Safari Scripts`: Safari ପାଇଁ ସ୍କ୍ରିପ୍ଟ (`*.user.js` ପେଜ୍ ସ୍କ୍ରିପ୍ଟ ଏବଂ `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove ସ୍କ୍ରିପ୍ଟ)।
- `Share Scripts`: iOS share sheet ରେ ଉପଲବ୍ଧ ହେଉଥିବା Cove ସ୍କ୍ରିପ୍ଟ।

ଆପଣ ଯେତେବେଳେ ବି Cove ଛାଡ଼ି ଯାଆନ୍ତି, Cove ସ୍କ୍ରିପ୍ଟ ତାଲିକା ଓ `*.user.js` ଫାଇଲ୍‌ଗୁଡ଼ିକୁ ଏହାର ଏକ୍ସଟେନସନ୍‌ଗୁଡ଼ିକୁ କପି କରେ। ଆପଣ ତୁରନ୍ତ `Safari Scripts` ସିଙ୍କ୍ କରି ଏକ୍ସଟେନସନ୍ କଣ ଦେଖୁଛି ତାହା ମଧ୍ୟ ଯାଞ୍ଚ କରିପାରିବେ:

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

`Safari Scripts` ରେ ଥିବା ଏକ `.user.js` ଫାଇଲ୍ ଷ୍ଟାଣ୍ଡାର୍ଡ ବ୍ରାଉଜର୍ API ସହ ସିଧାସଳଖ Safari ଭିତରେ ଚାଲେ।

- **ମେଳ ଖାଉଥିବା ସାଇଟ୍‌ରେ ସ୍ୱୟଂଚାଳିତ**: `@match` କିମ୍ବା `@include` (ଏବଂ ଇଚ୍ଛାଧୀନ `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`) ସହିତ ଏକ `// ==UserScript==` ହେଡର୍ ଯୋଡ଼ନ୍ତୁ।
- **ମେନୁରୁ ଆବଶ୍ୟକତା ଅନୁସାରେ**: `@match` ଏବଂ `@include` ଛାଡ଼ି ଦିଅନ୍ତୁ। ଆପଣ Safari ର ଏକ୍ସଟେନସନ୍ ମେନୁରୁ ବାଛିଲେ ହିଁ ସ୍କ୍ରିପ୍ଟ ଚାଲିବ, ଏବଂ ଏହା ଯାହା `return` କରେ ତାହା ମେନୁରେ ଦେଖାଯିବ।
- **Cove କୁ ହସ୍ତାନ୍ତର**: ପେଜ୍ ସ୍କ୍ରିପ୍ଟ ସିଧାସଳଖ ଡିଭାଇସ୍ API ବ୍ୟବହାର କରିପାରେ ନାହିଁ, ତେଣୁ ବର୍ତ୍ତମାନର ପେଜ୍ ଏବଂ ଆପଣଙ୍କ ଅତିରିକ୍ତ `data` ସହିତ `Safari Scripts` ରେ ଥିବା ଏକ Cove ସ୍କ୍ରିପ୍ଟ ଚଲାଇବାକୁ cove.run('script.py', data) କଲ୍ କରନ୍ତୁ।

ଏହାକୁ `Safari Scripts/reading_mode.user.js` ଭାବେ ସେଭ୍ କରନ୍ତୁ:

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

ଥରେ **Settings › Apps › Safari › Extensions › Cove** ରେ ଏକ୍ସଟେନସନ୍ ଅନ୍ କରନ୍ତୁ, ଏବଂ ଆପଣ ଚାହୁଁଥିବା ସାଇଟ୍‌ଗୁଡ଼ିକରେ ଏହାକୁ ଅନୁମତି ଦିଅନ୍ତୁ।

## ବର୍ତ୍ତମାନର Safari ପେଜ୍‌ରେ ଏକ Cove ସ୍କ୍ରିପ୍ଟ ଚଲାନ୍ତୁ

`Safari Scripts` ରେ ଥିବା ଯେକୌଣସି `.py`, `.mjs`, `.js`, `.ts` କିମ୍ବା `.sh` ସ୍କ୍ରିପ୍ଟ Safari ର ପେଜ୍ ମେନୁ › **Cove** ରେ ଦେଖାଯାଏ। ଏହାକୁ ବାଛିଲେ ପେଜ୍‌ର URL, ଶୀର୍ଷକ, ବଛାଯାଇଥିବା ଟେକ୍ସଟ୍, ସାଦା ଟେକ୍ସଟ୍ ଏବଂ HTML (ପ୍ରତ୍ୟେକ 1 MB ପର୍ଯ୍ୟନ୍ତ) Cove କୁ ପଠାଯାଏ ଏବଂ ସ୍କ୍ରିପ୍ଟ ଚାଲେ।

`extension.safari.getInput` ସହିତ ପେଜ୍ ପଢ଼ନ୍ତୁ, ଏବଂ `extension.safari.setResult` ସହିତ ଏକ ସାରାଂଶ (ଏବଂ ଆପଣ Safari କୁ ଫେରିବା ପରେ ପେଜ୍‌ରେ ଚଲାଇବା ପାଇଁ ଇଚ୍ଛାଧୀନ JavaScript) ପଠାନ୍ତୁ:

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

## ଯେକୌଣସି ଆପ୍‌ରୁ ସେୟାର୍ ହୋଇଥିବା ଆଇଟମ୍ ପରିଚାଳନା କରନ୍ତୁ (`Share Scripts`)

Cove ଫୋଲ୍ଡରର ଶୀର୍ଷରେ ଥିବା `Share Scripts` ରେ ଏକ ସ୍କ୍ରିପ୍ଟ ରଖନ୍ତୁ, ତା’ପରେ ଥରେ Cove ରୁ ବାହାରି ଯାଆନ୍ତୁ ଯେପରି share extension ଏହା ବିଷୟରେ ଜାଣିପାରିବ।

1. Photos, Safari, Notes କିମ୍ବା Files ରେ, **Share** › **Cove** (ପ୍ରଥମ ଥର **More** ତଳେ) ଟ୍ୟାପ୍ କରନ୍ତୁ ଏବଂ ଆପଣଙ୍କ ସ୍କ୍ରିପ୍ଟ ବାଛନ୍ତୁ।
2. share sheet ଆଇଟମ୍‌ଗୁଡ଼ିକୁ ସେଭ୍ କରେ ଏବଂ Cove ଖୋଲିବାକୁ କହେ (iOS share extensions ନିଜେ ଆପ୍ ବଦଳାଇ ପାରନ୍ତି ନାହିଁ)।
3. Cove ଖୋଲନ୍ତୁ: ଯଦି 5 ମିନିଟ୍‌ରୁ କମ୍ ସମୟ ହୋଇଛି, ଆପଣଙ୍କ ସ୍କ୍ରିପ୍ଟ ତୁରନ୍ତ ଚାଲିବ; 5 ମିନିଟ୍ ରୁ 24 ଘଣ୍ଟା ମଧ୍ୟରେ, Cove ପ୍ରଥମେ ପଚାରିବ।

`extension.share.getInput` ସହିତ ସେୟାର୍ ହୋଇଥିବା ଆଇଟମ୍‌ଗୁଡ଼ିକୁ ପଢ଼ନ୍ତୁ। ପ୍ରତ୍ୟେକ ଆଇଟମ୍‌ରେ `type` (`"text"`, `"url"`, `"image"` କିମ୍ବା `"file"`) ଥାଏ। ଫଟୋ ଓ ଫାଇଲ୍‌ଗୁଡ଼ିକ `~/Cove SDK/Shared` ରେ କପି ହୁଏ:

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

## ପ୍ରସ୍ତୁତ ଉଦାହରଣଗୁଡ଼ିକ

Cove **Examples › cove-sdk** ରେ ସମ୍ପୂର୍ଣ୍ଣ ଉଦାହରଣ ପ୍ରଦାନ କରେ:

- `Safari Scripts/reading_mode.user.js`: Wikipedia ଆର୍ଟିକିଲ୍‌ଗୁଡ଼ିକୁ ନୂଆ ଷ୍ଟାଇଲ୍ ଦିଏ ଏବଂ ଏକ Save ବଟନ୍ ଯୋଡ଼େ।
- `Safari Scripts/word_count.user.js`: Safari ର ଏକ୍ସଟେନସନ୍ ମେନୁରୁ ଆବଶ୍ୟକତା ଅନୁସାରେ ଶବ୍ଦ ଗଣନା କରେ।
- `Safari Scripts/page_to_markdown.py`: ବର୍ତ୍ତମାନର Safari ପେଜ୍ ଓ ସିଲେକ୍ସନ୍‌କୁ Markdown ଭାବେ ସେଭ୍ କରେ ଏବଂ Safari ରେ ଏକ ଟୋଷ୍ଟ ଦେଖାଏ।
- `Share Scripts/share_inbox.py`: ସେୟାର୍ ହୋଇଥିବା ଟେକ୍ସଟ୍, ଲିଙ୍କ୍, ଫଟୋ ଓ ଫାଇଲ୍‌ଗୁଡ଼ିକୁ `Share Inbox/Share Inbox.md` ରେ ଯୋଡ଼େ।

ଏହାକୁ ପରୀକ୍ଷା କରିବାକୁ ସେହି ଦୁଇଟି ଫୋଲ୍ଡରକୁ Cove ଫୋଲ୍ଡରର ଶୀର୍ଷକୁ କପି କରନ୍ତୁ ଏବଂ ଥରେ Cove ରୁ ବାହାରି ଯାଆନ୍ତୁ। ସମ୍ପୂର୍ଣ୍ଣ ବିବରଣୀ: [extension.safari](../reference/extension.md#extension.safari.getInput) ଏବଂ [extension.share](../reference/extension.md#extension.share.getInput)।

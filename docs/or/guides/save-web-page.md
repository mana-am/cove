# ଏକ ୱେବ୍ ପେଜ୍‌କୁ Markdown ଭାବେ ସେଭ୍ କରନ୍ତୁ

`web.evaluate` ଅଦୃଶ୍ୟ ଭାବେ ଏକ ପେଜ୍ ଲୋଡ୍ କରେ ଏବଂ ସେଥିରେ ଆପଣଙ୍କ JavaScript ଚଲାଏ; ସେଠାରେ ଥିବା ଏକ ଛୋଟ ସ୍କ୍ରିପ୍ଟ ଆର୍ଟିକିଲକୁ Markdown ରେ ପରିଣତ କରେ, ଏବଂ ଆପଣଙ୍କ Python କିମ୍ବା Node ସ୍କ୍ରିପ୍ଟ ଏହାକୁ ଏକ ଫାଇଲ୍ ଭାବେ ସେଭ୍ କରେ।

## ଆପଣ କ'ଣ ତିଆରି କରିବେ

`save_page.py https://example.com/post` Cove ର ଫୋଲ୍ଡରରେ `Clippings/<page title>.md` ଲେଖେ: ଶୀର୍ଷକ, ଠିକଣା ଏବଂ ଆର୍ଟିକିଲର ହେଡିଂ, ଅନୁଚ୍ଛେଦ, ତାଲିକା, ଲିଙ୍କ୍ ଏବଂ କୋଡ୍।

ସର୍ଟକଟ୍ ବିନା Safari ର ଏକ୍ସଟେନସନ୍ ମେନୁ କିମ୍ବା iOS ର ସେୟାର୍ ସିଟ୍‌ରୁ ସିଧାସଳଖ ସ୍କ୍ରିପ୍ଟ ଚଲାଇବା ପାଇଁ, [Safari ଏବଂ Share Sheet ରୁ ସ୍କ୍ରିପ୍ଟ ଚଲାନ୍ତୁ](safari-and-share.md) ଦେଖନ୍ତୁ। ଯେତେବେଳେ ଆପଣ ଚାହାଁନ୍ତି ଯେ `web.evaluate` ବ୍ୟାକଗ୍ରାଉଣ୍ଡରେ ଏକ ଲିଙ୍କ୍ ଆଣୁ, ସେତେବେଳେ ତଳେ ଦିଆଯାଇଥିବା ସର୍ଟକଟ୍ ଉପାୟ ବ୍ୟବହାର କରନ୍ତୁ।

## ଆପଣଙ୍କୁ କ'ଣ ଦରକାର

- iPhone କିମ୍ବା iPad ରେ Cove, ଏବଂ ନେଟୱାର୍କ।
- କୌଣସି ଅନୁମତି ଆବଶ୍ୟକ ନାହିଁ।

## ପେଜ୍ ସ୍କ୍ରିପ୍ଟ

`web.evaluate` ଲୋଡ୍ ହୋଇଥିବା ପେଜ୍ ଭିତରେ ଏକ async ଫଙ୍କସନ୍‌ର ବଡି ଭାବେ JavaScript ଚଲାଏ, ଏବଂ ଏହା ଯାହା `return` କରେ ତାହା ଫେରସ୍ତ କରେ। ଏହାକୁ `Scripts/page-to-markdown.js` ଭାବେ ସେଭ୍ କରନ୍ତୁ; Python ଏବଂ Node ସ୍କ୍ରିପ୍ଟ ଉଭୟ ଏହାକୁ ବ୍ୟବହାର କରନ୍ତି।

```js
const root = document.querySelector('article') || document.querySelector('main') || document.body;
const skip = new Set(['SCRIPT', 'STYLE', 'NAV', 'FOOTER', 'HEADER', 'ASIDE', 'NOSCRIPT', 'FORM']);
const tick = String.fromCharCode(96);

function inline(node) {
  let out = '';
  for (const child of node.childNodes) {
    if (child.nodeType === Node.TEXT_NODE) { out += child.textContent.replace(/\s+/g, ' '); continue; }
    if (child.nodeType !== Node.ELEMENT_NODE || skip.has(child.tagName)) continue;
    const text = inline(child);
    if (child.tagName === 'A' && child.href) out += '[' + text.trim() + '](' + child.href + ')';
    else if (child.tagName === 'STRONG' || child.tagName === 'B') out += '**' + text + '**';
    else if (child.tagName === 'EM' || child.tagName === 'I') out += '*' + text + '*';
    else if (child.tagName === 'CODE') out += tick + child.textContent + tick;
    else if (child.tagName === 'BR') out += '\n';
    else out += text;
  }
  return out;
}

function block(node, lines) {
  for (const child of node.children) {
    const tag = child.tagName;
    if (skip.has(tag)) continue;
    if (/^H[1-6]$/.test(tag)) lines.push('#'.repeat(Number(tag[1])) + ' ' + inline(child).trim());
    else if (tag === 'P') lines.push(inline(child).trim());
    else if (tag === 'UL' || tag === 'OL') {
      [...child.children].forEach((li, i) => lines.push((tag === 'OL' ? (i + 1) + '. ' : '- ') + inline(li).trim()));
    } else if (tag === 'PRE') lines.push(tick.repeat(3) + '\n' + child.textContent.trimEnd() + '\n' + tick.repeat(3));
    else if (tag === 'IMG' && child.src) lines.push('![' + (child.alt || '') + '](' + child.src + ')');
    else block(child, lines);
  }
  return lines;
}

return { title: document.title, url: location.href, markdown: block(root, []).filter((l) => l.trim()).join('\n\n') };
```

ଏହାକୁ ଜାଣିଶୁଣି ଛୋଟ ରଖାଯାଇଛି। ଯେଉଁ ପେଜ୍‌ଗୁଡ଼ିକ JavaScript ଦ୍ୱାରା ନିଜକୁ ତିଆରି କରନ୍ତି, ସେଗୁଡ଼ିକ ପାଇଁ `wait_for` (Python) କିମ୍ବା `waitFor` (Node) ଆବଶ୍ୟକ ହୋଇପାରେ: ସ୍କ୍ରିପ୍ଟ ଚାଲିବା ପୂର୍ବରୁ ଅପେକ୍ଷା କରିବା ପାଇଁ ଏକ CSS ସିଲେକ୍ଟର।

<a id="in-python"></a>

## Python ରେ ସ୍କ୍ରିପ୍ଟ

ଏହାକୁ `Scripts/save_page.py` ଭାବେ ସେଭ୍ କରନ୍ତୁ।

```python
import re
import sys
from pathlib import Path

import cove

here = Path(__file__).parent
url = sys.argv[1] if len(sys.argv) > 1 else cove.shortcuts.get_input()
if not url:
    url = cove.ui.prompt(title="Save which page?", fields=[{"placeholder": "https://", "keyboard": "url"}])
if not url:
    sys.exit("No page given.")

page = cove.web.evaluate(url=url.strip(), script=(here / "page-to-markdown.js").read_text(), timeout=60)

name = re.sub(r"[^\w\- ]+", "", page["title"]).strip()[:80] or "page"
folder = here.parent / "Clippings"
folder.mkdir(exist_ok=True)
path = folder / f"{name}.md"
path.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['markdown']}\n")

print(path)
cove.shortcuts.set_output(value=str(path))
```

ପେଜ୍‌ଟି କ୍ରମାନୁସାରେ ଏଠାରୁ ଆସେ: ପ୍ରଥମ ଆର୍ଗୁମେଣ୍ଟ, ଏକ ସର୍ଟକଟ୍‌ର ଇନପୁଟ୍, କିମ୍ବା ସ୍କ୍ରିନ୍‌ରେ ଏକ ପ୍ରଶ୍ନ। ଆପଣ Cancel ଟ୍ୟାପ୍ କଲେ `ui.prompt` `None` ଫେରସ୍ତ କରେ।

ଯଦି ଆପଣ Python ର ନିଜସ୍ୱ ଟୁଲ୍‌ଗୁଡ଼ିକୁ ପସନ୍ଦ କରନ୍ତି, ତେବେ `cove.web.get_html(url=...)` ଏହାର JavaScript ଚାଲିବା ପରେ ପେଜ୍‌ର HTML ଫେରସ୍ତ କରେ, ଏବଂ Beautiful Soup (ପୂର୍ବରୁ ଇନଷ୍ଟଲ୍ ହୋଇଥିବା) ଏହାକୁ ଅଲଗା କରିପାରିବ।

<a id="in-node"></a>

## Node ରେ ସ୍କ୍ରିପ୍ଟ

ଏହାକୁ `Scripts/save-page.mjs` ଭାବେ ସେଭ୍ କରନ୍ତୁ।

```js
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { shortcuts, ui, web } from 'cove';

const here = new URL('./', import.meta.url);
let url = process.argv[2] ?? (await shortcuts.getInput());
if (!url) url = await ui.prompt({ title: 'Save which page?', fields: [{ placeholder: 'https://', keyboard: 'url' }] });
if (!url) {
  console.error('No page given.');
  process.exit(1);
}

const script = readFileSync(new URL('page-to-markdown.js', here), 'utf8');
const page = await web.evaluate({ url: url.trim(), script, timeout: 60 });

const name = page.title.replace(/[^\w\- ]+/g, '').trim().slice(0, 80) || 'page';
const folder = new URL('../Clippings/', here);
mkdirSync(folder, { recursive: true });
const path = new URL(encodeURIComponent(name) + '.md', folder);
writeFileSync(path, `# ${page.title}\n\n<${page.url}>\n\n${page.markdown}\n`);

console.log(decodeURIComponent(path.pathname));
await shortcuts.setOutput({ value: decodeURIComponent(path.pathname) });
```

## ଏହାକୁ ଚଲାନ୍ତୁ

Cove ର ଟର୍ମିନାଲରେ, Cove ର ଫୋଲ୍ଡରରୁ:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

କିମ୍ବା ସ୍କ୍ରିପ୍ଟ ଖୋଲନ୍ତୁ ଏବଂ Run ଟ୍ୟାପ୍ କରନ୍ତୁ: ଏହା ଠିକଣା ମାଗିବ।

## Safari ର ସେୟାର୍ ମେନୁରୁ

ଏକ ସର୍ଟକଟ୍ ସେୟାର୍ ମେନୁରେ ରହିପାରେ ଏବଂ ପେଜ୍‌ଟିକୁ ଆପଣଙ୍କ ସ୍କ୍ରିପ୍ଟକୁ ଦେଇପାରେ:

1. Shortcuts ରେ, ଏକ ନୂଆ ସର୍ଟକଟ୍ ତିଆରି କରନ୍ତୁ। ଏହାର ବିବରଣୀରେ, **Show in Share Sheet** ଅନ୍ କରନ୍ତୁ ଏବଂ ଏହାକୁ URL ଗୁଡ଼ିକୁ ଗ୍ରହଣ କରିବାକୁ ଦିଅନ୍ତୁ।
2. Cove ର **Run Shell Command** ଆକ୍ସନ୍ ଯୋଡନ୍ତୁ। କମାଣ୍ଡ: `python3 Scripts/save_page.py`। ଇନପୁଟ୍: Shortcut Input।
3. ଇଚ୍ଛାଧୀନ ଭାବେ ସେଭ୍ ହୋଇଥିବା ଫାଇଲ୍‌ର ପାଥ୍ ଦେଖିବା ପାଇଁ Show Result ଯୋଡନ୍ତୁ।

Safari ରେ, Share ଟ୍ୟାପ୍ କରନ୍ତୁ ଏବଂ ସର୍ଟକଟ୍ ବାଛନ୍ତୁ। Cove ନ ଖୋଲି Cove ର ଫୋଲ୍ଡରରେ କମାଣ୍ଡଟି ଚାଲେ। ସ୍କ୍ରିପ୍ଟଟି `shortcuts.getInput()` ସହିତ ଠିକଣା ପଢ଼େ ଏବଂ `shortcuts.set_output()` ସହିତ ପାଥ୍ ଫେରସ୍ତ କରେ। ଅଧିକ ଜାଣିବା ପାଇଁ [Shortcuts ରୁ ସ୍କ୍ରିପ୍ଟ ଚଲାନ୍ତୁ](shortcuts.md) ଦେଖନ୍ତୁ।

ସେୟାର୍ ମେନୁରୁ ସ୍କ୍ରିପ୍ଟର କୌଣସି ୱିଣ୍ଡୋ ନଥାଏ, ତେଣୁ `ui.prompt` `needs-foreground` ସହିତ ବିଫଳ ହେବ। ଏହା କେବଳ ସେତେବେଳେ ପହଞ୍ଚେ ଯେତେବେଳେ କୌଣସି ଠିକଣା ଆସିନଥାଏ।

## ଅନ୍ୟତ୍ର ଏକ କପି ରଖନ୍ତୁ

ଯେତେବେଳେ ଆପଣ ଏହାକୁ Cove ରେ ଚଲାନ୍ତି, ଆପଣ ଫାଇଲ୍‌ଟିକୁ ମଧ୍ୟ ପ୍ରଦାନ କରିପାରିବେ:

- `cove.data.file_export.save(path=str(path))` ଆପଣଙ୍କୁ Files ଆପ୍‌ରେ ଯେକୌଣସି ସ୍ଥାନରେ ଏକ କପି ସେଭ୍ କରିବାକୁ ଦିଏ।
- `cove.device.share_sheet.share(paths=[str(path)])` ସେୟାର୍ ସିଟ୍ (Notes, Mail, AirDrop) ଖୋଲେ।

ଉଭୟ ପାଇଁ ସ୍କ୍ରିନ୍‌ରେ Cove ଖୋଲା ରହିବା ଆବଶ୍ୟକ ଏବଂ ଆପଣ ସେଗୁଡ଼ିକୁ ବନ୍ଦ କଲେ `None` ଫେରସ୍ତ କରେ।

## କ'ଣ ଭୁଲ୍ ହୋଇପାରେ

- `timeout`: ପେଜ୍‌ଟି ସମୟ ମଧ୍ୟରେ ଲୋଡ୍ ହୋଇପାରିଲା ନାହିଁ। `timeout` ବଢ଼ାନ୍ତୁ (୨୯୦ ସେକେଣ୍ଡ ପର୍ଯ୍ୟନ୍ତ) କିମ୍ବା ନେଟୱାର୍କ ଯାଞ୍ଚ କରନ୍ତୁ।
- `busy`: ଏକାସାଙ୍ଗରେ ଚାରୋଟିରୁ ଅଧିକ `web.*` ପେଜ୍ ଲୋଡ୍ ହେଉଛି। ଅପେକ୍ଷା କରନ୍ତୁ ଏବଂ ପୁଣି ଚେଷ୍ଟା କରନ୍ତୁ।
- `invalid-input`: ଠିକଣାଟି ଏକ http କିମ୍ବା https ଲିଙ୍କ୍ ନୁହେଁ।
- Markdown ଖାଲି ଅଛି କିମ୍ବା ସେଥିରେ ମେନୁ ଅଛି: ପେଜ୍‌ଟି ଏହାର ଟେକ୍ସଟ୍‌କୁ `article` ଏବଂ `main` ବାହାରେ ରଖେ। ପେଜ୍ ସ୍କ୍ରିପ୍ଟର ପ୍ରଥମ ଧାଡ଼ିକୁ ସଠିକ୍ CSS ସିଲେକ୍ଟରରେ ପରିବର୍ତ୍ତନ କରନ୍ତୁ।

## ପରବର୍ତ୍ତୀ ପଦକ୍ଷେପ

- ଏକ ଛୋଟ ଉଦାହରଣ: Cove ର Examples ର `cove-sdk` ଫୋଲ୍ଡରରେ ଥିବା `web_summary.mjs` `web.evaluate` ସହିତ ଏକ ପେଜ୍‌ର ଶୀର୍ଷକ ଏବଂ ଟେକ୍ସଟ୍ ପାଏ ଏବଂ ଡିଭାଇସ୍‌ରେ ଏହାର ସାରାଂଶ କରେ।
- ଏହା ବଦଳରେ ଏକ ପେଜ୍‌ର ଫଟୋ ନିଅନ୍ତୁ: [web.screenshot](../reference/web.md#web.screenshot)।
- ଡିଭାଇସ୍‌ରେ ସେଭ୍ ହୋଇଥିବା ଟେକ୍ସଟ୍‌ର ସାରାଂଶ କରନ୍ତୁ: [କ୍ଲିପ୍‌ବୋର୍ଡର ସାରାଂଶ କରନ୍ତୁ](summarize-clipboard.md)।

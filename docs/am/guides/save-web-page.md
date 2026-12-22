# ድረ-ገጽን እንደ Markdown አስቀምጥ

`web.evaluate` ገጹን ከበስተጀርባ ይጭናል እና የእርስዎን JavaScript በውስጡ ያስኬዳል፤ እዚያ ያለ ትንሽ ስክሪፕት ጽሑፉን ወደ Markdown ይቀይረዋል፣ እና የእርስዎ Python ወይም Node ስክሪፕት እንደ ፋይል ያስቀምጠዋል።

## የሚገነቡት ነገር

`save_page.py https://example.com/post` በ Cove አቃፊ ውስጥ `Clippings/<page title>.md` ይጽፋል፦ ርዕሱን፣ አድራሻውን እና የጽሑፉን ርዕሶች፣ አንቀጾች፣ ዝርዝሮች፣ አገናኞች እና ኮድ።

ያለ አቋራጭ (shortcut) በቀጥታ ከ Safari ቅጥያ ምናሌ ወይም ከ iOS ማጋሪያ ሉህ (share sheet) ስክሪፕት ለማስኬድ፣ [ስክሪፕቶችን ከ Safari እና ከማጋሪያ ሉህ ያስኪዱ](safari-and-share.md) የሚለውን ይመልከቱ። `web.evaluate` አገናኝን ከበስተጀርባ እንዲያመጣ ሲፈልጉ የሚጠቀሙበት የአቋራጭ መንገድ ከዚህ በታች አለ።

## የሚያስፈልግዎ ነገር

- በ iPhone ወይም iPad ላይ Cove፣ እና ኔትወርክ።
- ምንም ፈቃድ አያስፈልግም።

## የገጹ ስክሪፕት

`web.evaluate` በተጫነው ገጽ ውስጥ JavaScriptን እንደ async ተግባር አካል ያስኬዳል፣ እና `return` የሚያደርገውን ይመልሳል። ይህንን እንደ `Scripts/page-to-markdown.js` ያስቀምጡት፤ የ Python እና Node ስክሪፕቶች ሁለቱም ይጠቀሙበታል።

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

ሆን ተብሎ አጭር እንዲሆን ተደርጓል። እራሳቸውን በ JavaScript የሚገነቡ ገጾች `wait_for` (Python) ወይም `waitFor` (Node) ሊያስፈልጋቸው ይችላል፦ ስክሪፕቱ ከመሮጡ በፊት የሚጠበቅ የ CSS መራጭ (selector)።

<a id="in-python"></a>

## ስክሪፕቱ በ Python

እንደ `Scripts/save_page.py` ያስቀምጡት።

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

ገጹ በቅደም ተከተል ከሚከተሉት ይመጣል፦ የመጀመሪያው argument፣ የአቋራጭ ግቤት (input)፣ ወይም በስክሪኑ ላይ ያለ ጥያቄ። Cancel ን ሲነኩ `ui.prompt` `None` ይመልሳል።

የ Python የራሱን መሳሪያዎች ከመረጡ፣ `cove.web.get_html(url=...)` JavaScript ከሮጠ በኋላ የገጹን HTML ይመልሳል፣ እና Beautiful Soup (ቀድሞ የተጫነ) ሊተነትነው ይችላል።

<a id="in-node"></a>

## ስክሪፕቱ በ Node

እንደ `Scripts/save-page.mjs` ያስቀምጡት።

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

## ያስኪዱት

በ Cove ተርሚናል ውስጥ፣ ከ Cove አቃፊ፦

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

ወይም ስክሪፕቱን ይክፈቱ እና Run ን ይንኩ፦ አድራሻውን ይጠይቅዎታል።

## ከ Safari ማጋሪያ ምናሌ

አንድ አቋራጭ (shortcut) በማጋሪያ ምናሌው ውስጥ ተቀምጦ ገጹን ለስክሪፕትዎ ሊሰጥ ይችላል፦

1. በ Shortcuts ውስጥ አዲስ አቋራጭ ይፍጠሩ። በዝርዝሮቹ ውስጥ **Show in Share Sheet** ን ያብሩ እና URLs እንዲቀበል ይፍቀዱለት።
2. የ Cove ን **Run Shell Command** እርምጃ ያክሉ። ትዕዛዝ፦ `python3 Scripts/save_page.py`። ግቤት፦ Shortcut Input።
3. እንደ አማራጭ፣ የተቀመጠውን ፋይል መንገድ ለማየት Show Result ን ያክሉ።

በ Safari ውስጥ Share ን ይንኩ እና አቋራጩን ይምረጡ። ትዕዛዙ Cove ን ሳይከፍት በ Cove አቃፊ ውስጥ ይሮጣል። ስክሪፕቱ አድራሻውን በ `shortcuts.getInput()` ያነባል እና መንገዱን በ `shortcuts.set_output()` ይመልሳል። ተጨማሪ መረጃ በ [ስክሪፕቶችን ከ Shortcuts ያስኪዱ](shortcuts.md) ውስጥ አለ።

ከማጋሪያ ምናሌው ሲነሳ ስክሪፕቱ መስኮት የለውም፣ ስለዚህ `ui.prompt` በ `needs-foreground` ይከሽፋል። እዚያ የሚደረሰው ምንም አድራሻ ካልመጣ ብቻ ነው።

## ቅጂውን ሌላ ቦታ ያስቀምጡ

በ Cove ውስጥ ሲያስኪዱት ፋይሉንም ማቅረብ ይችላሉ፦

- `cove.data.file_export.save(path=str(path))` ቅጂውን በ Files መተግበሪያ ውስጥ የትኛውም ቦታ እንዲያስቀምጡ ያስችልዎታል።
- `cove.device.share_sheet.share(paths=[str(path)])` የማጋሪያ ሉሁን (Notes፣ Mail፣ AirDrop) ይከፍታል።

ሁለቱም Cove በስክሪኑ ላይ እንዲከፈት ይፈልጋሉ እና ሲዘጓቸው `None` ይመልሳሉ።

## ምን ሊበላሽ ይችላል

- `timeout`፦ ገጹ በጊዜው አልተጫነም። `timeout` ን ከፍ ያድርጉ (እስከ 290 ሰከንዶች) ወይም ኔትወርኩን ያረጋግጡ።
- `busy`፦ በአንድ ጊዜ ከአራት በላይ `web.*` ገጾች እየተጫኑ ነው። ይጠብቁ እና እንደገና ይሞክሩ።
- `invalid-input`፦ አድራሻው http ወይም https አገናኝ አይደለም።
- Markdown ባዶ ነው ወይም ምናሌዎች አሉበት፦ ገጹ ጽሑፉን ከ `article` እና `main` ውጭ ያስቀምጣል። የገጹን ስክሪፕት የመጀመሪያ መስመር ወደ ትክክለኛው CSS መራጭ ይቀይሩት።

## ቀጣይ እርምጃዎች

- አጭር ምሳሌ፦ በ Cove Examples `cove-sdk` አቃፊ ውስጥ ያለው `web_summary.mjs` የገጹን ርዕስ እና ጽሑፍ በ `web.evaluate` ያገኛል እና በመሳሪያው ላይ ያጠቃልለዋል።
- በምትኩ የገጹን ፎቶ ያንሱ፦ [web.screenshot](../reference/web.md#web.screenshot)።
- የተቀመጠውን ጽሑፍ በመሳሪያው ላይ ያጠቃልሉ፦ [ቅንጥብ ሰሌዳውን ያጠቃልሉ](summarize-clipboard.md)።

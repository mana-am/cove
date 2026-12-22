# ከ Safari እና ከ Share Sheet ስክሪፕቶችን ያሂዱ

Cove ሁለት የ iOS ቅጥያዎችን (extensions) ይዞ ይመጣል፦ **Safari extension** (ድረ-ገጾችን ለሚቀይሩ የተጠቃሚ ስክሪፕቶች እና አሁን ባለው ገጽ ላይ ለሚሰሩ የ Cove ስክሪፕቶች) እና **Share extension** (ከማንኛውም መተግበሪያ ጽሑፍ፣ አገናኞች፣ ፎቶዎች እና ፋይሎችን ወደ ስክሪፕቶችዎ ለመላክ)።

## ስክሪፕቶቹ የሚቀመጡበት ቦታ

ስክሪፕቶችዎን በ Cove አቃፊ አናት ላይ ባሉ ሁለት አቃፊዎች ውስጥ ያስቀምጡ (በ Files መተግበሪያ ውስጥ በእኔ iPhone/iPad ላይ › Cove)፦

- `Safari Scripts`፦ ለ Safari የሚሆኑ ስክሪፕቶች (`*.user.js` የገጽ ስክሪፕቶች እና `.py`, `.mjs`, `.js`, `.ts`, `.sh` የ Cove ስክሪፕቶች)።
- `Share Scripts`፦ በ iOS share sheet ውስጥ የሚቀርቡ የ Cove ስክሪፕቶች።

ከ Cove በወጡ ቁጥር Cove የስክሪፕት ዝርዝሩን እና `*.user.js` ፋይሎችን ወደ ቅጥያዎቹ ይገለብጣል። እንዲሁም `Safari Scripts` ን በአንድ ጊዜ ማመሳሰል እና ቅጥያው ምን እንደሚያይ ማረጋገጥ ይችላሉ፦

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

## የ Safari የተጠቃሚ ስክሪፕቶች (`*.user.js`)

በ `Safari Scripts` ውስጥ ያለ `.user.js` ፋይል በመደበኛ የአሳሽ APIs አማካኝነት በቀጥታ በ Safari ውስጥ ይሰራል።

- **በሚመሳሰሉ ድረ-ገጾች ላይ በራስ-ሰር**፦ `@match` ወይም `@include` (እንዲሁም አማራጭ የሆኑ `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`) ያለው `// ==UserScript==` ራስጌ ያክሉ።
- **ከምናሌው በፍላጎት**፦ `@match` እና `@include` ን ይተዉ። ስክሪፕቱ የሚሰራው በ Safari የቅጥያ ምናሌ ውስጥ ሲመርጡት ብቻ ነው፣ እና `return` የሚያደርገው ማንኛውም ነገር በምናሌው ውስጥ ይታያል።
- **ለ Cove ማስተላለፍ**፦ የገጽ ስክሪፕት የመሣሪያ APIs ን በቀጥታ መጠቀም ስለማይችል፣ Cove ን ለመክፈት እና አሁን ካለው ገጽ እና ከተጨማሪ `data` ጋር በ `Safari Scripts` ውስጥ ያለ የ Cove ስክሪፕት ለማሄድ cove.run('script.py', data) ን ይጥሩ።

ይህንን እንደ `Safari Scripts/reading_mode.user.js` ያስቀምጡ፦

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

ቅጥያውን አንድ ጊዜ በ **Settings › Apps › Safari › Extensions › Cove** ውስጥ ያብሩት፣ እና በሚፈልጓቸው ድረ-ገጾች ላይ ይፍቀዱለት።

## አሁን ባለው የ Safari ገጽ ላይ የ Cove ስክሪፕት ያሂዱ

በ `Safari Scripts` ውስጥ ያለ ማንኛውም `.py`, `.mjs`, `.js`, `.ts` ወይም `.sh` ስክሪፕት በ Safari የገጽ ምናሌ › **Cove** ውስጥ ይታያል። እሱን መምረጥ የገጹን URL፣ ርዕስ፣ የተመረጠ ጽሑፍ፣ ቀላል ጽሑፍ እና HTML (እያንዳንዳቸው እስከ 1 MB) ወደ Cove ይልካል እና ስክሪፕቱን ያሂዳል።

ገጹን በ `extension.safari.getInput` ያንብቡ፣ እና ማጠቃለያ (እንዲሁም ወደ Safari ሲመለሱ በገጹ ላይ የሚሰራ አማራጭ JavaScript) በ `extension.safari.setResult` ይላኩ፦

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

## ከማንኛውም መተግበሪያ የተጋሩ ነገሮችን ያስተናግዱ (`Share Scripts`)

በ Cove አቃፊ አናት ላይ በሚገኘው `Share Scripts` ውስጥ ስክሪፕት ያስቀምጡ፣ ከዚያ የ share extension ስለ እሱ እንዲያውቅ አንድ ጊዜ ከ Cove ይውጡ።

1. በ Photos፣ Safari፣ Notes ወይም Files ውስጥ **Share** › **Cove** (ለመጀመሪያ ጊዜ ከሆነ በ **More** ስር) ይንኩ እና ስክሪፕትዎን ይምረጡ።
2. የ share sheet እቃዎቹን ያስቀምጣል እና Cove ን እንዲከፍቱ ይነግርዎታል (የ iOS share extensions በራሳቸው መተግበሪያዎችን መቀየር አይችሉም)።
3. Cove ን ይክፈቱ፦ ከ 5 ደቂቃ በታች ከሆነ፣ ስክሪፕትዎ ወዲያውኑ ይሰራል፤ በ 5 ደቂቃ እና በ 24 ሰዓት መካከል ከሆነ፣ Cove መጀመሪያ ይጠይቃል።

የተጋሩትን እቃዎች በ `extension.share.getInput` ያንብቡ። እያንዳንዱ እቃ `type` (`"text"`, `"url"`, `"image"` ወይም `"file"`) አለው። ምስሎች እና ፋይሎች ወደ `~/Cove SDK/Shared` ይገለበጣሉ፦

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

## ዝግጁ ምሳሌዎች

Cove በ **Examples › cove-sdk** ውስጥ ሙሉ ምሳሌዎችን ይዞ ይመጣል፦

- `Safari Scripts/reading_mode.user.js`፦ የ Wikipedia ጽሑፎችን ቅርጽ ያስተካክላል እና የ Save ቁልፍ ያክላል።
- `Safari Scripts/word_count.user.js`፦ ከ Safari የቅጥያ ምናሌ በፍላጎት ቃላትን ይቆጥራል።
- `Safari Scripts/page_to_markdown.py`፦ አሁን ያለውን የ Safari ገጽ እና ምርጫ እንደ Markdown ያስቀምጣል እና በ Safari ውስጥ toast ያሳያል።
- `Share Scripts/share_inbox.py`፦ የተጋሩ ጽሑፎችን፣ አገናኞችን፣ ፎቶዎችን እና ፋይሎችን ወደ `Share Inbox/Share Inbox.md` ያክላል።

እነዚህን ሁለት አቃፊዎች ወደ Cove አቃፊ አናት ይገልብጡ እና እነሱን ለመሞከር አንድ ጊዜ ከ Cove ይውጡ። ሙሉ ዝርዝሮች፦ [extension.safari](../reference/extension.md#extension.safari.getInput) እና [extension.share](../reference/extension.md#extension.share.getInput)።

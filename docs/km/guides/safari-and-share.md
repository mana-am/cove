# ដំណើរការស្គ្រីបពី Safari និង Share Sheet

Cove មានផ្នែកបន្ថែម iOS ចំនួនពីរ៖ **ផ្នែកបន្ថែម Safari** (សម្រាប់ស្គ្រីបអ្នកប្រើប្រាស់ដែលកែប្រែគេហទំព័រ និងស្គ្រីប Cove ដែលដំណើរការលើទំព័របច្ចុប្បន្ន) និង **ផ្នែកបន្ថែម Share** (សម្រាប់ផ្ញើអត្ថបទ តំណ រូបភាព និងឯកសារពីកម្មវិធីណាមួយទៅកាន់ស្គ្រីបរបស់អ្នក)។

## កន្លែងដែលស្គ្រីបស្ថិតនៅ

ដាក់ស្គ្រីបរបស់អ្នកនៅក្នុងថតចំនួនពីរនៅផ្នែកខាងលើនៃថតរបស់ Cove (On My iPhone/iPad › Cove នៅក្នុងកម្មវិធី Files)៖

- `Safari Scripts`៖ ស្គ្រីបសម្រាប់ Safari (ស្គ្រីបទំព័រ `*.user.js` និងស្គ្រីប Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`)។
- `Share Scripts`៖ ស្គ្រីប Cove ដែលបង្ហាញក្នុង iOS share sheet។

រាល់ពេលអ្នកចាកចេញពី Cove កម្មវិធី Cove នឹងចម្លងបញ្ជីស្គ្រីប និងឯកសារ `*.user.js` ទៅកាន់ផ្នែកបន្ថែមរបស់វា។ អ្នកក៏អាចធ្វើសមកាលកម្ម `Safari Scripts` ភ្លាមៗ និងពិនិត្យមើលអ្វីដែលផ្នែកបន្ថែមមើលឃើញផងដែរ៖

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

## ស្គ្រីបអ្នកប្រើប្រាស់ Safari (`*.user.js`)

ឯកសារ `.user.js` នៅក្នុង `Safari Scripts` ដំណើរការដោយផ្ទាល់នៅក្នុង Safari ជាមួយ browser APIs ស្តង់ដារ។

- **ដោយស្វ័យប្រវត្តិលើគេហទំព័រដែលត្រូវគ្នា**៖ បន្ថែមក្បាល `// ==UserScript==` ជាមួយ `@match` ឬ `@include` (រួមទាំង `@exclude`, `@exclude-match`, `@run-at`, `@inject-into` ជាជម្រើស)។
- **តាមតម្រូវការពីម៉ឺនុយ**៖ មិនបាច់ដាក់ `@match` និង `@include` ទេ។ ស្គ្រីបនឹងដំណើរការតែនៅពេលអ្នកជ្រើសរើសវាក្នុងម៉ឺនុយផ្នែកបន្ថែមរបស់ Safari ប៉ុណ្ណោះ ហើយអ្វីដែលវា `return` នឹងត្រូវបង្ហាញក្នុងម៉ឺនុយ។
- **ការបញ្ជូនបន្តទៅ Cove**៖ ស្គ្រីបទំព័រមិនអាចប្រើ device APIs ដោយផ្ទាល់បានទេ ដូច្នេះសូមហៅ cove.run('script.py', data) ដើម្បីបើក Cove និងដំណើរការស្គ្រីប Cove នៅក្នុង `Safari Scripts` ជាមួយទំព័របច្ចុប្បន្ន និង `data` បន្ថែមរបស់អ្នក។

រក្សាទុកវាជា `Safari Scripts/reading_mode.user.js`៖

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

បើកផ្នែកបន្ថែមនេះម្តងនៅក្នុង **Settings › Apps › Safari › Extensions › Cove** ហើយអនុញ្ញាតវានៅលើគេហទំព័រដែលអ្នកចង់បាន។

## ដំណើរការស្គ្រីប Cove លើទំព័រ Safari បច្ចុប្បន្ន

ស្គ្រីប `.py`, `.mjs`, `.js`, `.ts` ឬ `.sh` ណាមួយនៅក្នុង `Safari Scripts` នឹងបង្ហាញក្នុងម៉ឺនុយទំព័ររបស់ Safari › **Cove**។ ការជ្រើសរើសវានឹងផ្ញើ URL ចំណងជើង អត្ថបទដែលបានជ្រើសរើស អត្ថបទធម្មតា និង HTML របស់ទំព័រ (រហូតដល់ 1 MB ក្នុងមួយមុខ) ទៅកាន់ Cove ហើយដំណើរការស្គ្រីប។

អានទំព័រជាមួយ `extension.safari.getInput` និងផ្ញើសេចក្តីសង្ខេប (រួមទាំង JavaScript ជាជម្រើសដើម្បីដំណើរការត្រឡប់ទៅក្នុងទំព័រវិញនៅពេលអ្នកត្រឡប់ទៅ Safari) ជាមួយ `extension.safari.setResult`៖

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

## គ្រប់គ្រងធាតុដែលបានចែករំលែកពីកម្មវិធីណាមួយ (`Share Scripts`)

ដាក់ស្គ្រីបនៅក្នុង `Share Scripts` នៅផ្នែកខាងលើនៃថតរបស់ Cove បន្ទាប់មកចាកចេញពី Cove ម្តង ដើម្បីឱ្យផ្នែកបន្ថែម Share ស្គាល់វា។

1. នៅក្នុង Photos, Safari, Notes ឬ Files សូមចុច **Share** › **Cove** (នៅក្រោម **More** សម្រាប់លើកដំបូង) ហើយជ្រើសរើសស្គ្រីបរបស់អ្នក។
2. Share sheet នឹងរក្សាទុកធាតុទាំងនោះ ហើយប្រាប់ឱ្យបើក Cove (ផ្នែកបន្ថែម iOS share មិនអាចប្តូរកម្មវិធីដោយខ្លួនឯងបានទេ)។
3. បើក Cove៖ ប្រសិនបើមិនទាន់ដល់ 5 នាទីទេ ស្គ្រីបរបស់អ្នកនឹងដំណើរការភ្លាមៗ; ចន្លោះពី 5 នាទី ទៅ 24 ម៉ោង Cove នឹងសួរជាមុនសិន។

អានធាតុដែលបានចែករំលែកជាមួយ `extension.share.getInput`។ ធាតុនីមួយៗមាន `type` (`"text"`, `"url"`, `"image"` ឬ `"file"`)។ រូបភាព និងឯកសារត្រូវបានចម្លងទៅក្នុង `~/Cove SDK/Shared`៖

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

## ឧទាហរណ៍ដែលមានស្រាប់

Cove មានភ្ជាប់មកជាមួយឧទាហរណ៍ពេញលេញនៅក្នុង **Examples › cove-sdk**៖

- `Safari Scripts/reading_mode.user.js`៖ រចនាអត្ថបទ Wikipedia ឡើងវិញ និងបន្ថែមប៊ូតុង Save។
- `Safari Scripts/word_count.user.js`៖ រាប់ចំនួនពាក្យតាមតម្រូវការពីម៉ឺនុយផ្នែកបន្ថែមរបស់ Safari។
- `Safari Scripts/page_to_markdown.py`៖ រក្សាទុកទំព័រ Safari បច្ចុប្បន្ន និងអត្ថបទដែលបានជ្រើសរើសជា Markdown ហើយបង្ហាញ toast ត្រឡប់ទៅក្នុង Safari វិញ។
- `Share Scripts/share_inbox.py`៖ បន្ថែមអត្ថបទ តំណ រូបភាព និងឯកសារដែលបានចែករំលែកទៅក្នុង `Share Inbox/Share Inbox.md`។

ចម្លងថតទាំងពីរនោះទៅផ្នែកខាងលើនៃថតរបស់ Cove ហើយចាកចេញពី Cove ម្តងដើម្បីសាកល្បង។ ព័ត៌មានលម្អិតពេញលេញ៖ [extension.safari](../reference/extension.md#extension.safari.getInput) និង [extension.share](../reference/extension.md#extension.share.getInput)។

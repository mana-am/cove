# Safari اور Share Sheet سے اسکرپٹس چلائیں

Cove دو iOS ایکسٹینشنز کے ساتھ آتا ہے: ایک **Safari ایکسٹینشن** (ان یوزر اسکرپٹس کے لیے جو ویب صفحات بدلتے ہیں اور ان Cove اسکرپٹس کے لیے جو موجودہ صفحے پر کام کرتے ہیں) اور ایک **Share ایکسٹینشن** (کسی بھی ایپ سے متن، لنکس، تصاویر اور فائلیں آپ کے اسکرپٹس کو بھیجنے کے لیے)۔

## اسکرپٹس کہاں رکھے جاتے ہیں

اپنے اسکرپٹس Cove کے فولڈر کے اوپری حصے میں دو فولڈرز میں رکھیں (Files ایپ میں On My iPhone/iPad › Cove):

- `Safari Scripts`: Safari کے لیے اسکرپٹس (`*.user.js` پیج اسکرپٹس اور `.py`، `.mjs`، `.js`، `.ts`، `.sh` Cove اسکرپٹس)۔
- `Share Scripts`: iOS شیئر شیٹ میں پیش کیے جانے والے Cove اسکرپٹس۔

جب بھی آپ Cove سے باہر نکلتے ہیں، Cove اسکرپٹ لسٹ اور `*.user.js` فائلوں کو اپنی ایکسٹینشنز میں کاپی کر دیتا ہے۔ آپ `Safari Scripts` کو فوراً سنک بھی کر سکتے ہیں اور دیکھ سکتے ہیں کہ ایکسٹینشن کو کیا نظر آ رہا ہے:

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

## Safari یوزر اسکرپٹس (`*.user.js`)

`Safari Scripts` میں موجود `.user.js` فائل معیاری براؤزر APIs کے ساتھ براہِ راست Safari کے اندر چلتی ہے۔

- **میل کھانے والی سائٹس پر خودکار**: `@match` یا `@include` کے ساتھ `// ==UserScript==` ہیڈر شامل کریں (ساتھ ہی اختیاری `@exclude`، `@exclude-match`، `@run-at`، `@inject-into`)۔
- **مینو سے طلب پر**: `@match` اور `@include` چھوڑ دیں۔ اسکرپٹ صرف تب چلتا ہے جب آپ اسے Safari کے ایکسٹینشن مینو میں منتخب کرتے ہیں، اور جو کچھ یہ `return` کرتا ہے وہ مینو میں دکھایا جاتا ہے۔
- **Cove کو سونپنا**: پیج اسکرپٹ براہِ راست ڈیوائس APIs استعمال نہیں کر سکتا، اس لیے موجودہ صفحے اور اپنے اضافی `data` کے ساتھ `Safari Scripts` میں موجود Cove اسکرپٹ چلانے اور Cove کھولنے کے لیے cove.run('script.py', data) کال کریں۔

اسے `Safari Scripts/reading_mode.user.js` کے طور پر محفوظ کریں:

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

ایکسٹینشن کو ایک بار **Settings › Apps › Safari › Extensions › Cove** میں آن کریں، اور ان سائٹس پر اس کی اجازت دیں جن پر آپ چاہتے ہیں۔

## موجودہ Safari صفحے پر Cove اسکرپٹ چلائیں

`Safari Scripts` میں موجود کوئی بھی `.py`، `.mjs`، `.js`، `.ts` یا `.sh` اسکرپٹ Safari کے پیج مینو › **Cove** میں ظاہر ہوتا ہے۔ اسے منتخب کرنے سے صفحے کا URL، عنوان، منتخب کردہ متن، سادہ متن اور HTML (ہر ایک 1 MB تک) Cove کو بھیجا جاتا ہے اور اسکرپٹ چلتا ہے۔

`extension.safari.getInput` کے ساتھ صفحہ پڑھیں، اور `extension.safari.setResult` کے ساتھ خلاصہ بھیجیں (نیز Safari پر واپس آنے پر صفحے میں چلانے کے لیے اختیاری JavaScript بھی):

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

## کسی بھی ایپ سے شیئر کردہ آئٹمز سنبھالیں (`Share Scripts`)

Cove کے فولڈر کے اوپری حصے میں `Share Scripts` میں ایک اسکرپٹ رکھیں، پھر ایک بار Cove سے باہر نکلیں تاکہ شیئر ایکسٹینشن کو اس کا علم ہو جائے۔

1. Photos، Safari، Notes یا Files میں **Share** › **Cove** (پہلی بار **More** کے نیچے) پر ٹیپ کریں اور اپنا اسکرپٹ منتخب کریں۔
2. شیئر شیٹ آئٹمز محفوظ کر لیتی ہے اور Cove کھولنے کا کہتی ہے (iOS شیئر ایکسٹینشنز خود سے ایپس تبدیل نہیں کر سکتیں)۔
3. Cove کھولیں: اگر 5 منٹ سے کم وقت گزرا ہو تو آپ کا اسکرپٹ فوراً چلتا ہے؛ 5 منٹ سے 24 گھنٹے کے درمیان، Cove پہلے پوچھتا ہے۔

`extension.share.getInput` کے ساتھ شیئر کردہ آئٹمز پڑھیں۔ ہر آئٹم میں `type` (`"text"`، `"url"`، `"image"` یا `"file"`) ہوتا ہے۔ تصاویر اور فائلیں `~/Cove SDK/Shared` میں کاپی ہو جاتی ہیں:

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

## تیار مثالیں

Cove مکمل مثالیں **Examples › cove-sdk** میں فراہم کرتا ہے:

- `Safari Scripts/reading_mode.user.js`: Wikipedia مضامین کا انداز بدلتا ہے اور ایک Save بٹن شامل کرتا ہے۔
- `Safari Scripts/word_count.user.js`: Safari کے ایکسٹینشن مینو سے طلب پر الفاظ گنتا ہے۔
- `Safari Scripts/page_to_markdown.py`: موجودہ Safari صفحے اور انتخاب کو Markdown کے طور پر محفوظ کرتا ہے اور Safari میں واپس ایک ٹوسٹ دکھاتا ہے۔
- `Share Scripts/share_inbox.py`: شیئر کردہ متن، لنکس، تصاویر اور فائلوں کو `Share Inbox/Share Inbox.md` میں شامل کرتا ہے۔

انہیں آزمانے کے لیے ان دونوں فولڈرز کو Cove کے فولڈر کے اوپری حصے میں کاپی کریں اور ایک بار Cove سے باہر نکلیں۔ مکمل تفصیلات: [extension.safari](../reference/extension.md#extension.safari.getInput) اور [extension.share](../reference/extension.md#extension.share.getInput)۔

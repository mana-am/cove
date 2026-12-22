# ویب پیج کو Markdown کے طور پر محفوظ کریں

`web.evaluate` پس منظر میں ایک صفحہ لوڈ کرتا ہے اور اس میں آپ کی JavaScript چلاتا ہے؛ وہاں ایک چھوٹا اسکرپٹ مضمون کو Markdown میں بدل دیتا ہے، اور آپ کا Python یا Node اسکرپٹ اسے فائل کے طور پر محفوظ کر لیتا ہے۔

## آپ کیا بنائیں گے

`save_page.py https://example.com/post` Cove کے فولڈر میں `Clippings/<page title>.md` لکھتا ہے: عنوان، پتہ اور مضمون کی سرخیاں، پیراگراف، فہرستیں، لنکس اور کوڈ۔

بغیر کسی شارٹ کٹ کے براہِ راست Safari کے ایکسٹینشن مینو یا iOS کی شیئر شیٹ سے اسکرپٹ چلانے کے لیے، [Safari اور شیئر شیٹ سے اسکرپٹس چلائیں](safari-and-share.md) دیکھیں۔ جب آپ چاہتے ہوں کہ `web.evaluate` پس منظر میں کوئی لنک حاصل کرے، تو نیچے شارٹ کٹ کا طریقہ دیا گیا ہے۔

## آپ کو کیا چاہیے

- iPhone یا iPad پر Cove، اور نیٹ ورک۔
- کسی اجازت کی ضرورت نہیں۔

## پیج اسکرپٹ

`web.evaluate` لوڈ کیے گئے صفحے کے اندر JavaScript کو ایک async فنکشن کی باڈی کے طور پر چلاتا ہے، اور جو کچھ وہ `return` کرتا ہے اسے واپس کرتا ہے۔ اسے `Scripts/page-to-markdown.js` کے طور پر محفوظ کریں؛ Python اور Node دونوں اسکرپٹس اسے استعمال کرتے ہیں۔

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

یہ جان بوجھ کر مختصر رکھا گیا ہے۔ جو صفحات خود کو JavaScript سے بناتے ہیں ان کے لیے `wait_for` (Python) یا `waitFor` (Node) کی ضرورت پڑ سکتی ہے: یعنی اسکرپٹ چلنے سے پہلے انتظار کرنے کے لیے ایک CSS سلیکٹر۔

<a id="in-python"></a>

## Python میں اسکرپٹ

اسے `Scripts/save_page.py` کے طور پر محفوظ کریں۔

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

صفحہ اس ترتیب سے آتا ہے: پہلا آرگیومنٹ، شارٹ کٹ کا ان پٹ، یا اسکرین پر پوچھا گیا سوال۔ جب آپ منسوخ کریں پر ٹیپ کرتے ہیں تو `ui.prompt` `None` واپس کرتا ہے۔

اگر آپ Python کے اپنے ٹولز پسند کرتے ہیں، تو `cove.web.get_html(url=...)` اس کی JavaScript چلنے کے بعد صفحے کا HTML واپس کرتا ہے، اور Beautiful Soup (پہلے سے انسٹال شدہ) اسے الگ الگ حصوں میں تقسیم کر سکتا ہے۔

<a id="in-node"></a>

## Node میں اسکرپٹ

اسے `Scripts/save-page.mjs` کے طور پر محفوظ کریں۔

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

## اسے چلائیں

Cove کے ٹرمینل میں، Cove کے فولڈر سے:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

یا اسکرپٹ کھولیں اور Run پر ٹیپ کریں: یہ آپ سے پتہ پوچھے گا۔

## Safari کے شیئر مینو سے

ایک شارٹ کٹ شیئر مینو میں رہ سکتا ہے اور صفحہ آپ کے اسکرپٹ کو دے سکتا ہے:

1. شارٹ کٹس میں، ایک نیا شارٹ کٹ بنائیں۔ اس کی تفصیلات میں، **شیئر شیٹ میں دکھائیں** کو آن کریں اور اسے URLs وصول کرنے دیں۔
2. Cove کی **Run Shell Command** کارروائی شامل کریں۔ کمانڈ: `python3 Scripts/save_page.py`۔ ان پٹ: شارٹ کٹ ان پٹ۔
3. اختیاری طور پر محفوظ کی گئی فائل کا راستہ دیکھنے کے لیے Show Result شامل کریں۔

Safari میں، شیئر پر ٹیپ کریں اور شارٹ کٹ منتخب کریں۔ کمانڈ Cove کو کھولے بغیر Cove کے فولڈر میں چلتی ہے۔ اسکرپٹ `shortcuts.getInput()` کے ذریعے پتہ پڑھتا ہے اور `shortcuts.set_output()` کے ذریعے راستہ واپس کرتا ہے۔ مزید معلومات [شارٹ کٹس سے اسکرپٹس چلائیں](shortcuts.md) میں دیکھیں۔

شیئر مینو سے اسکرپٹ کے پاس کوئی ونڈو نہیں ہوتی، اس لیے `ui.prompt` `needs-foreground` کے ساتھ ناکام ہو جائے گا۔ یہ صرف تب پہنچتا ہے جب کوئی پتہ موصول نہ ہو۔

## کہیں اور ایک کاپی محفوظ رکھیں

جب آپ اسے Cove میں چلاتے ہیں، تو آپ فائل پیش بھی کر سکتے ہیں:

- `cove.data.file_export.save(path=str(path))` آپ کو فائلز ایپ میں کہیں بھی ایک کاپی محفوظ کرنے دیتا ہے۔
- `cove.device.share_sheet.share(paths=[str(path)])` شیئر شیٹ (Notes، Mail، AirDrop) کھولتا ہے۔

دونوں کے لیے اسکرین پر Cove کا کھلا ہونا ضروری ہے اور جب آپ انہیں بند کرتے ہیں تو `None` واپس کرتے ہیں۔

## کیا غلط ہو سکتا ہے

- `timeout`: صفحہ وقت پر لوڈ نہیں ہوا۔ `timeout` بڑھائیں (290 سیکنڈ تک) یا نیٹ ورک چیک کریں۔
- `busy`: ایک ساتھ چار سے زیادہ `web.*` صفحات لوڈ ہو رہے ہیں۔ انتظار کریں اور دوبارہ کوشش کریں۔
- `invalid-input`: پتہ http یا https لنک نہیں ہے۔
- Markdown خالی ہے یا اس میں مینوز ہیں: صفحہ اپنا متن `article` اور `main` سے باہر رکھتا ہے۔ پیج اسکرپٹ کی پہلی سطر کو درست CSS سلیکٹر میں تبدیل کریں۔

## اگلے اقدامات

- ایک مختصر مثال: Cove کے Examples کے `cove-sdk` فولڈر میں `web_summary.mjs` `web.evaluate` کے ذریعے صفحے کا عنوان اور متن حاصل کرتا ہے اور ڈیوائس پر اس کا خلاصہ کرتا ہے۔
- اس کے بجائے صفحے کی تصویر لیں: [web.screenshot](../reference/web.md#web.screenshot)۔
- ڈیوائس پر محفوظ کیے گئے متن کا خلاصہ کریں: [کلپ بورڈ کا خلاصہ کریں](summarize-clipboard.md)۔

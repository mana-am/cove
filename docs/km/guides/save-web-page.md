# រក្សាទុកទំព័របណ្ដាញជា Markdown

`web.evaluate` ផ្ទុកទំព័រមួយដោយលាក់កំបាំង ហើយដំណើរការ JavaScript របស់អ្នកនៅក្នុងនោះ។ ស្គ្រីបខ្លីមួយនៅទីនោះនឹងបម្លែងអត្ថបទទៅជា Markdown ហើយស្គ្រីប Python ឬ Node របស់អ្នកនឹងរក្សាទុកវាជាឯកសារ។

## អ្វីដែលអ្នកបង្កើត

`save_page.py https://example.com/post` សរសេរ `Clippings/<page title>.md` នៅក្នុងថតរបស់ Cove៖ ចំណងជើង អាសយដ្ឋាន និងក្បាលអត្ថបទ កថាខណ្ឌ បញ្ជី តំណភ្ជាប់ និងកូដរបស់អត្ថបទ។

ដើម្បីដំណើរការស្គ្រីបដោយផ្ទាល់ពីម៉ឺនុយផ្នែកបន្ថែមរបស់ Safari ឬផ្ទាំងចែករំលែករបស់ iOS ដោយគ្មានផ្លូវកាត់ សូមមើល [ដំណើរការស្គ្រីបពី Safari និងផ្ទាំងចែករំលែក](safari-and-share.md)។ ខាងក្រោមនេះគឺជាវិធីផ្លូវកាត់ នៅពេលអ្នកចង់ឱ្យ `web.evaluate` ទាញយកតំណភ្ជាប់នៅផ្ទៃខាងក្រោយ។

## អ្វីដែលអ្នកត្រូវការ

- Cove នៅលើ iPhone ឬ iPad និងបណ្ដាញអ៊ីនធឺណិត។
- មិនត្រូវការការអនុញ្ញាតឡើយ។

## ស្គ្រីបទំព័រ

`web.evaluate` ដំណើរការ JavaScript ជាតួនៃអនុគមន៍ async នៅក្នុងទំព័រដែលបានផ្ទុក ហើយត្រឡប់អ្វីដែលវា `return`។ រក្សាទុកកូដនេះជា `Scripts/page-to-markdown.js`; ទាំងស្គ្រីប Python និង Node សុទ្ធតែប្រើវា។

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

វាត្រូវបានធ្វើឱ្យខ្លីដោយចេតនា។ ទំព័រដែលបង្កើតខ្លួនឯងដោយប្រើ JavaScript អាចត្រូវការ `wait_for` (Python) ឬ `waitFor` (Node)៖ ជា CSS selector ដែលត្រូវរង់ចាំមុនពេលស្គ្រីបដំណើរការ។

<a id="in-python"></a>

## ស្គ្រីបជា Python

រក្សាទុកវាជា `Scripts/save_page.py`។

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

ទំព័របានមកពីតាមលំដាប់៖ អាគុយម៉ង់ទីមួយ ធាតុបញ្ចូលនៃផ្លូវកាត់ ឬសំណួរនៅលើអេក្រង់។ `ui.prompt` ត្រឡប់ `None` នៅពេលអ្នកចុច បោះបង់។

ប្រសិនបើអ្នកចូលចិត្តឧបករណ៍ផ្ទាល់របស់ Python វិញ `cove.web.get_html(url=...)` ត្រឡប់ HTML របស់ទំព័របន្ទាប់ពី JavaScript របស់វាបានដំណើរការ ហើយ Beautiful Soup (ដែលបានដំឡើងជាស្រេច) អាចញែកវាបាន។

<a id="in-node"></a>

## ស្គ្រីបជា Node

រក្សាទុកវាជា `Scripts/save-page.mjs`។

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

## ដំណើរការវា

នៅក្នុង terminal របស់ Cove ពីថតរបស់ Cove៖

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

ឬបើកស្គ្រីប ហើយចុច Run៖ វានឹងសួររកអាសយដ្ឋាន។

## ពីម៉ឺនុយចែករំលែករបស់ Safari

ផ្លូវកាត់មួយអាចស្ថិតនៅក្នុងម៉ឺនុយចែករំលែក ហើយបញ្ជូនទំព័រទៅកាន់ស្គ្រីបរបស់អ្នក៖

1. នៅក្នុង Shortcuts សូមបង្កើតផ្លូវកាត់ថ្មីមួយ។ នៅក្នុងព័ត៌មានលម្អិតរបស់វា សូមបើក **បង្ហាញក្នុងផ្ទាំងចែករំលែក** ហើយអនុញ្ញាតឱ្យវាទទួល URLs។
2. បន្ថែមសកម្មភាព **Run Shell Command** របស់ Cove។ ពាក្យបញ្ជា៖ `python3 Scripts/save_page.py`។ ធាតុបញ្ចូល៖ ធាតុបញ្ចូលផ្លូវកាត់។
3. ជាជម្រើស បន្ថែម Show Result ដើម្បីមើលផ្លូវនៃឯកសារដែលបានរក្សាទុក។

នៅក្នុង Safari សូមចុច ចែករំលែក ហើយជ្រើសរើសផ្លូវកាត់នោះ។ ពាក្យបញ្ជាដំណើរការនៅក្នុងថតរបស់ Cove ដោយមិនចាំបាច់បើក Cove ឡើយ។ ស្គ្រីបអានអាសយដ្ឋានជាមួយ `shortcuts.getInput()` ហើយត្រឡប់ផ្លូវជាមួយ `shortcuts.set_output()`។ ស្វែងយល់បន្ថែមនៅក្នុង [ដំណើរការស្គ្រីបពី Shortcuts](shortcuts.md)។

ពីម៉ឺនុយចែករំលែក ស្គ្រីបមិនមានបង្អួចទេ ដូច្នេះ `ui.prompt` នឹងបរាជ័យដោយសារ `needs-foreground`។ វាត្រូវបានទៅដល់តែនៅពេលដែលគ្មានអាសយដ្ឋានត្រូវបានបញ្ជូនចូលប៉ុណ្ណោះ។

## រក្សាទុកច្បាប់ចម្លងនៅកន្លែងផ្សេង

នៅពេលអ្នកដំណើរការវានៅក្នុង Cove អ្នកក៏អាចផ្ដល់ជូនឯកសារនេះផងដែរ៖

- `cove.data.file_export.save(path=str(path))` អនុញ្ញាតឱ្យអ្នករក្សាទុកច្បាប់ចម្លងនៅកន្លែងណាមួយក្នុងកម្មវិធី Files។
- `cove.device.share_sheet.share(paths=[str(path)])` បើកផ្ទាំងចែករំលែក (Notes, Mail, AirDrop)។

ទាំងពីរនេះត្រូវការឱ្យ Cove បើកនៅលើអេក្រង់ ហើយត្រឡប់ `None` នៅពេលអ្នកបិទពួកវា។

## អ្វីដែលអាចខុសប្រក្រតី

- `timeout`៖ ទំព័រមិនបានផ្ទុកទាន់ពេលទេ។ បង្កើន `timeout` (រហូតដល់ 290 វិនាទី) ឬពិនិត្យមើលបណ្ដាញ។
- `busy`៖ ទំព័រ `web.*` ច្រើនជាងបួនកំពុងផ្ទុកក្នុងពេលតែមួយ។ រង់ចាំ ហើយព្យាយាមម្ដងទៀត។
- `invalid-input`៖ អាសយដ្ឋានមិនមែនជាតំណភ្ជាប់ http ឬ https ទេ។
- Markdown ទទេ ឬមានម៉ឺនុយនៅក្នុងនោះ៖ ទំព័ររក្សាទុកអត្ថបទរបស់វានៅខាងក្រៅ `article` និង `main`។ ប្ដូរបន្ទាត់ទីមួយនៃស្គ្រីបទំព័រទៅជា CSS selector ដែលត្រឹមត្រូវ។

## ជំហានបន្ទាប់

- ឧទាហរណ៍ខ្លីជាងនេះ៖ `web_summary.mjs` នៅក្នុងថត `cove-sdk` នៃ Examples របស់ Cove ទាញយកចំណងជើង និងអត្ថបទរបស់ទំព័រជាមួយ `web.evaluate` ហើយសង្ខេបវានៅលើឧបករណ៍។
- ថតរូបភាពនៃទំព័រជំនួសវិញ៖ [web.screenshot](../reference/web.md#web.screenshot)។
- សង្ខេបអត្ថបទដែលបានរក្សាទុកនៅលើឧបករណ៍៖ [សង្ខេបក្ដារតម្បៀតខ្ទាស់](summarize-clipboard.md)។

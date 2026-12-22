# Պահել վեբ էջը որպես Markdown

`web.evaluate`-ը ֆոնում բեռնում է էջը և դրա մեջ գործարկում ձեր JavaScript-ը․ փոքրիկ սկրիպտը հոդվածը վերածում է Markdown-ի, իսկ ձեր Python կամ Node սկրիպտը պահում է այն որպես ֆայլ։

## Ինչ եք ստեղծում

`save_page.py https://example.com/post`-ը Cove-ի պանակում գրում է `Clippings/<page title>.md` ֆայլը՝ վերնագիրը, հասցեն և հոդվածի վերնագրերը, պարբերությունները, ցուցակները, հղումներն ու կոդը։

Սկրիպտը Safari-ի ընդլայնումների ընտրացանկից կամ iOS-ի համօգտագործման թերթիկից առանց արագ հրամանի ուղղակիորեն գործարկելու համար տես [Գործարկել սկրիպտներ Safari-ից և Share Sheet-ից](safari-and-share.md)։ Ստորև ներկայացված է արագ հրամանի եղանակը, երբ ցանկանում եք, որ `web.evaluate`-ը ֆոնում բեռնի հղումը։

## Ինչ է անհրաժեշտ

- Cove iPhone-ում կամ iPad-ում և ցանց։
- Ոչ մի թույլտվություն։

## Էջի սկրիպտը

`web.evaluate`-ը JavaScript-ը գործարկում է որպես ասինխրոն ֆունկցիայի մարմին բեռնված էջի ներսում և վերադարձնում է այն, ինչ նա `return` է անում։ Պահեք սա որպես `Scripts/page-to-markdown.js`․ Python և Node սկրիպտները երկուսն էլ օգտագործում են այն։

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

Այն դիտավորյալ է կարճ։ Էջերը, որոնք կառուցվում են JavaScript-ով, կարող են կարիք ունենալ `wait_for` (Python) կամ `waitFor` (Node)՝ CSS ընտրիչ, որին պետք է սպասել նախքան սկրիպտի գործարկումը։

<a id="in-python"></a>

## Սկրիպտը Python-ում

Պահեք այն որպես `Scripts/save_page.py`։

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

Էջը գալիս է հետևյալ հերթականությամբ՝ առաջին արգումենտից, արագ հրամանի մուտքից կամ էկրանին հայտնվող հարցումից։ `ui.prompt`-ը վերադարձնում է `None`, երբ սեղմում եք Cancel։

Եթե նախընտրում եք Python-ի սեփական գործիքները, `cove.web.get_html(url=...)`-ը վերադարձնում է էջի HTML-ը՝ դրա JavaScript-ի գործարկումից հետո, և Beautiful Soup-ը (նախապես տեղադրված) կարող է վերլուծել այն։

<a id="in-node"></a>

## Սկրիպտը Node-ում

Պահեք այն որպես `Scripts/save-page.mjs`։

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

## Գործարկել այն

Cove-ի տերմինալում՝ Cove-ի պանակից.

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Կամ բացեք սկրիպտը և սեղմեք Run․ այն կհարցնի հասցեն։

## Safari-ի համօգտագործման ընտրացանկից

Արագ հրամանը կարող է տեղակայվել համօգտագործման ընտրացանկում և փոխանցել էջը ձեր սկրիպտին.

1. Shortcuts-ում ստեղծեք նոր արագ հրաման։ Դրա մանրամասներում միացրեք **Show in Share Sheet**-ը և թույլ տվեք ստանալ URL-ներ։
2. Ավելացրեք Cove-ի **Run Shell Command** գործողությունը։ Հրաման՝ `python3 Scripts/save_page.py`։ Մուտք՝ Shortcut Input։
3. Ցանկության դեպքում ավելացրեք Show Result՝ պահված ֆայլի ուղին տեսնելու համար։

Safari-ում սեղմեք Share և ընտրեք արագ հրամանը։ Հրամանը գործարկվում է Cove-ի պանակում՝ առանց Cove-ը բացելու։ Սկրիպտը կարդում է հասցեն `shortcuts.getInput()`-ով և վերադարձնում ուղին `shortcuts.set_output()`-ով։ Ավելին՝ [Գործարկել սկրիպտներ Shortcuts-ից](shortcuts.md) էջում։

Համօգտագործման ընտրացանկից սկրիպտը պատուհան չունի, ուստի `ui.prompt`-ը կձախողվի `needs-foreground` սխալով։ Դրան հասնում է միայն այն դեպքում, երբ ոչ մի հասցե չի ստացվել։

## Պահել պատճենը այլ տեղ

Երբ այն գործարկում եք Cove-ում, կարող եք նաև առաջարկել ֆայլը.

- `cove.data.file_export.save(path=str(path))`-ը թույլ է տալիս պահել պատճենը Files հավելվածի ցանկացած վայրում։
- `cove.device.share_sheet.share(paths=[str(path)])`-ը բացում է համօգտագործման թերթիկը (Notes, Mail, AirDrop)։

Երկուսն էլ պահանջում են, որ Cove-ը բաց լինի էկրանին և վերադարձնում են `None`, երբ փակում եք դրանք։

## Ինչը կարող է սխալ ընթանալ

- `timeout`․ էջը ժամանակին չի բեռնվել։ Բարձրացրեք `timeout`-ը (մինչև 290 վայրկյան) կամ ստուգեք ցանցը։
- `busy`․ միաժամանակ բեռնվում են չորսից ավելի `web.*` էջեր։ Սպասեք և կրկին փորձեք։
- `invalid-input`․ հասցեն http կամ https հղում չէ։
- Markdown-ը դատարկ է կամ պարունակում է ընտրացանկեր․ էջը պահում է իր տեքստը `article`-ից և `main`-ից դուրս։ Փոխեք էջի սկրիպտի առաջին տողը՝ նշելով ճիշտ CSS ընտրիչը։

## Հաջորդ քայլերը

- Ավելի կարճ օրինակ՝ Cove-ի Examples-ի `cove-sdk` պանակում գտնվող `web_summary.mjs`-ը `web.evaluate`-ով ստանում է էջի վերնագիրն ու տեքստը և ամփոփում սարքում։
- Փոխարենը լուսանկարեք էջը՝ [web.screenshot](../reference/web.md#web.screenshot)։
- Ամփոփեք պահված տեքստը սարքում՝ [Ամփոփել սեղմատախտակը](summarize-clipboard.md)։

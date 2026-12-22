# Cadw tudalen we fel Markdown

Mae `web.evaluate` yn llwytho tudalen allan o'r golwg ac yn rhedeg eich JavaScript ynddi; mae sgript fach yno yn troi'r erthygl yn Markdown, ac mae eich sgript Python neu Node yn ei chadw fel ffeil.

## Beth rydych chi'n ei adeiladu

Mae `save_page.py https://example.com/post` yn ysgrifennu `Clippings/<page title>.md` yn ffolder Cove: y teitl, y cyfeiriad a phenawdau, paragraffau, rhestrau, dolenni a chod yr erthygl.

I redeg sgript yn uniongyrchol o ddewislen estyniad Safari neu ddalen rannu iOS heb lwybr byr, gweler [Rhedeg sgriptiau o Safari a'r Ddalen Rannu](safari-and-share.md). Isod mae'r ffordd llwybr byr pan fyddwch am i `web.evaluate` nôl dolen yn y cefndir.

## Beth sydd ei angen arnoch

- Cove ar iPhone neu iPad, a'r rhwydwaith.
- Dim caniatâd.

## Sgript y dudalen

Mae `web.evaluate` yn rhedeg JavaScript fel corff ffwythiant async y tu mewn i'r dudalen a lwythwyd, ac yn dychwelyd yr hyn y mae'n ei `return`. Cadwch hwn fel `Scripts/page-to-markdown.js`; mae'r sgriptiau Python a Node ill dwy yn ei ddefnyddio.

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

Mae'n fyr yn fwriadol. Efallai y bydd angen `wait_for` (Python) neu `waitFor` (Node) ar dudalennau sy'n adeiladu eu hunain gyda JavaScript: dewisydd CSS i aros amdano cyn i'r sgript redeg.

<a id="in-python"></a>

## Y sgript yn Python

Cadwch hi fel `Scripts/save_page.py`.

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

Daw'r dudalen o, yn eu trefn: y ddadl gyntaf, mewnbwn llwybr byr, neu gwestiwn ar y sgrin. Mae `ui.prompt` yn dychwelyd `None` pan fyddwch chi'n tapio Canslo.

Os yw'n well gennych offer Python ei hun, mae `cove.web.get_html(url=...)` yn dychwelyd HTML y dudalen ar ôl i'w JavaScript redeg, a gall Beautiful Soup (wedi'i osod ymlaen llaw) ei dadansoddi.

<a id="in-node"></a>

## Y sgript yn Node

Cadwch hi fel `Scripts/save-page.mjs`.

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

## Rhedeg y sgript

Yn nherfynell Cove, o ffolder Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Neu agorwch y sgript a thapio Rhedeg: mae'n gofyn am y cyfeiriad.

## O ddewislen rannu Safari

Gall llwybr byr eistedd yn y ddewislen rannu a rhoi'r dudalen i'ch sgript:

1. Yn Shortcuts, gwnewch lwybr byr newydd. Yn ei fanylion, trowch **Show in Share Sheet** ymlaen a gadewch iddo dderbyn URLs.
2. Ychwanegwch weithred **Run Shell Command** gan Cove. Gorchymyn: `python3 Scripts/save_page.py`. Mewnbwn: Shortcut Input.
3. Yn ddewisol, ychwanegwch Show Result i weld llwybr y ffeil a gadwyd.

Yn Safari, tapiwch Rhannu a dewiswch y llwybr byr. Mae'r gorchymyn yn rhedeg yn ffolder Cove heb agor Cove. Mae'r sgript yn darllen y cyfeiriad gyda `shortcuts.getInput()` ac yn dychwelyd y llwybr gyda `shortcuts.set_output()`. Mwy yn [Rhedeg sgriptiau o Shortcuts](shortcuts.md).

O'r ddewislen rannu nid oes gan y sgript ffenestr, felly byddai `ui.prompt` yn methu gyda `needs-foreground`. Dim ond pan na ddaeth dim cyfeiriad i mewn y mae'n cael ei gyrraedd.

## Cadw copi yn rhywle arall

Pan fyddwch chi'n ei rhedeg yn Cove, gallwch hefyd gynnig y ffeil:

- Mae `cove.data.file_export.save(path=str(path))` yn gadael i chi gadw copi unrhyw le yn yr ap Files.
- Mae `cove.device.share_sheet.share(paths=[str(path)])` yn agor y ddalen rannu (Notes, Mail, AirDrop).

Mae angen i Cove fod ar agor ar y sgrin ar gyfer y ddau ac maent yn dychwelyd `None` pan fyddwch chi'n eu cau.

## Beth all fynd o'i le

- `timeout`: ni lwythodd y dudalen mewn pryd. Codwch `timeout` (hyd at 290 eiliad) neu gwiriwch y rhwydwaith.
- `busy`: mae mwy na phedair tudalen `web.*` yn llwytho ar unwaith. Arhoswch a rhowch gynnig arall arni.
- `invalid-input`: nid yw'r cyfeiriad yn ddolen http nac https.
- Mae'r Markdown yn wag neu mae dewislenni ynddo: mae'r dudalen yn cadw ei thestun y tu allan i `article` a `main`. Newidiwch linell gyntaf sgript y dudalen i'r dewisydd CSS cywir.

## Camau nesaf

- Enghraifft fyrrach: mae `web_summary.mjs` yn ffolder `cove-sdk` Enghreifftiau Cove yn cael teitl a thestun tudalen gyda `web.evaluate` ac yn ei chrynhoi ar y ddyfais.
- Tynnu llun o dudalen yn lle hynny: [web.screenshot](../reference/web.md#web.screenshot).
- Crynhoi'r testun a gadwyd ar y ddyfais: [Crynhoi'r clipfwrdd](summarize-clipboard.md).

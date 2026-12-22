# Tīmekļa lapas saglabāšana kā Markdown

`web.evaluate` fonā ielādē lapu un izpilda tajā jūsu JavaScript kodu; neliels skripts pārvērš rakstu Markdown formātā, un jūsu Python vai Node skripts saglabā to kā failu.

## Ko jūs izveidosiet

`save_page.py https://example.com/post` saglabā `Clippings/<page title>.md` Cove mapē: virsrakstu, adresi un raksta virsrakstus, rindkopas, sarakstus, saites un kodu.

Lai palaistu skriptu tieši no Safari paplašinājumu izvēlnes vai iOS koplietošanas lapas bez saīsnes, skatiet [Skriptu palaišana no Safari un koplietošanas lapas](safari-and-share.md). Zemāk ir aprakstīts saīsnes variants, kad vēlaties, lai `web.evaluate` ielādētu saiti fonā.

## Kas jums būs nepieciešams

- Cove jūsu iPhone vai iPad ierīcē un interneta savienojums.
- Nav nepieciešamas nekādas atļaujas.

## Lapas skripts

`web.evaluate` izpilda JavaScript kā asinhronas funkcijas pamattekstu ielādētajā lapā un atgriež to, ko tā atgriež ar `return`. Saglabājiet šo kā `Scripts/page-to-markdown.js`; to izmantos gan Python, gan Node skripts.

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

Tas apzināti ir īss. Lapām, kas pašas veidojas ar JavaScript, var būt nepieciešams `wait_for` (Python) vai `waitFor` (Node): CSS selektors, kuru gaidīt pirms skripta palaišanas.

<a id="in-python"></a>

## Skripts Python valodā

Saglabājiet to kā `Scripts/save_page.py`.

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

Lapa tiek iegūta šādā secībā: no pirmā argumenta, no saīsnes ievades vai no jautājuma ekrānā. `ui.prompt` atgriež `None`, kad pieskaraties Atcelt.

Ja dodat priekšroku paša Python rīkiem, `cove.web.get_html(url=...)` atgriež lapas HTML pēc JavaScript izpildes, un Beautiful Soup (iepriekš instalēts) var to analizēt.

<a id="in-node"></a>

## Skripts Node vidē

Saglabājiet to kā `Scripts/save-page.mjs`.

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

## Palaišana

Cove terminālī, atrodoties Cove mapē:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Vai atveriet skriptu un pieskarieties Palaist: tas pieprasīs adresi.

## No Safari koplietošanas izvēlnes

Saīsne var atrasties koplietošanas izvēlnē un nodot lapu jūsu skriptam:

1. Lietotnē Saīsnes izveidojiet jaunu saīsni. Tās detaļās ieslēdziet **Rādīt koplietošanas lapā** un ļaujiet tai saņemt URL adreses.
2. Pievienojiet Cove darbību **Run Shell Command**. Komanda: `python3 Scripts/save_page.py`. Ievade: Saīsnes ievade.
3. Pēc izvēles pievienojiet Rādīt rezultātu, lai redzētu saglabātā faila ceļu.

Safari pārlūkā pieskarieties Koplietot un izvēlieties saīsni. Komanda tiek izpildīta Cove mapē, neatverot Cove. Skripts nolasa adresi ar `shortcuts.getInput()` un atgriež ceļu ar `shortcuts.set_output()`. Vairāk lasiet [Skriptu palaišana no Saīsnēm](shortcuts.md).

No koplietošanas izvēlnes skriptam nav loga, tāpēc `ui.prompt` neizdosies ar kļūdu `needs-foreground`. Tas tiek sasniegts tikai tad, ja netika saņemta neviena adrese.

## Kopijas saglabāšana citur

Kad palaižat to lietotnē Cove, varat arī piedāvāt failu:

- `cove.data.file_export.save(path=str(path))` ļauj saglabāt kopiju jebkur lietotnē Faili.
- `cove.device.share_sheet.share(paths=[str(path)])` atver koplietošanas lapu (Piezīmes, Pasts, AirDrop).

Abām darbībām Cove ir jābūt atvērtam ekrānā, un tās atgriež `None`, kad tās aizverat.

## Kas var noiet greizi

- `timeout`: lapa neielādējās laikus. Palieliniet `timeout` (līdz 290 sekundēm) vai pārbaudiet tīklu.
- `busy`: vienlaikus tiek ielādētas vairāk nekā četras `web.*` lapas. Uzgaidiet un mēģiniet vēlreiz.
- `invalid-input`: adrese nav http vai https saite.
- Markdown ir tukšs vai tajā ir izvēlnes: lapa glabā savu tekstu ārpus `article` un `main`. Nomainiet lapas skripta pirmo rindiņu uz pareizo CSS selektoru.

## Nākamie soļi

- Īsāks piemērs: `web_summary.mjs` mapē `cove-sdk` sadaļā Cove piemēri iegūst lapas virsrakstu un tekstu ar `web.evaluate` un apkopo to ierīcē.
- Tā vietā uzņemiet lapas attēlu: [web.screenshot](../reference/web.md#web.screenshot).
- Apkopojiet saglabāto tekstu ierīcē: [Starpliktuves satura apkopošana](summarize-clipboard.md).

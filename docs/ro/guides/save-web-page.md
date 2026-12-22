# Salvează o pagină web ca Markdown

`web.evaluate` încarcă o pagină în fundal și rulează codul tău JavaScript în ea; un mic script de acolo transformă articolul în Markdown, iar scriptul tău Python sau Node îl salvează ca fișier.

## Ce construiești

`save_page.py https://example.com/post` scrie `Clippings/<page title>.md` în dosarul Cove: titlul, adresa și titlurile, paragrafele, listele, linkurile și codul din articol.

Pentru a rula un script direct din meniul de extensii Safari sau din foaia de partajare iOS fără o scurtătură, consultă [Rulează scripturi din Safari și din foaia de partajare](safari-and-share.md). Mai jos este metoda cu scurtătură, atunci când vrei ca `web.evaluate` să preia un link în fundal.

## De ce ai nevoie

- Cove pe iPhone sau iPad și conexiune la rețea.
- Nicio permisiune.

## Scriptul pentru pagină

`web.evaluate` rulează JavaScript ca corp al unei funcții asincrone în pagina încărcată și returnează ceea ce returnează cu `return`. Salvează acest cod ca `Scripts/page-to-markdown.js`; îl folosesc atât scriptul Python, cât și cel Node.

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

Este scurt intenționat. Paginile care se construiesc cu JavaScript pot avea nevoie de `wait_for` (Python) sau `waitFor` (Node): un selector CSS pe care să îl aștepte înainte de rularea scriptului.

<a id="in-python"></a>

## Scriptul în Python

Salvează-l ca `Scripts/save_page.py`.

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

Pagina provine, în ordine, din: primul argument, datele de intrare ale unei scurtături sau o întrebare pe ecran. `ui.prompt` returnează `None` când apeși Anulează.

Dacă preferi instrumentele proprii ale Python, `cove.web.get_html(url=...)` returnează codul HTML al paginii după rularea JavaScript, iar Beautiful Soup (preinstalat) îl poate analiza.

<a id="in-node"></a>

## Scriptul în Node

Salvează-l ca `Scripts/save-page.mjs`.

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

## Rulează-l

În terminalul Cove, din dosarul Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Sau deschide scriptul și apasă Rulează: îți va cere adresa.

## Din meniul de partajare Safari

O scurtătură poate sta în meniul de partajare și poate trimite pagina către scriptul tău:

1. În Scurtături, creează o scurtătură nouă. În detaliile ei, activează **Afișare în foaia de partajare** și permite-i să primească URL-uri.
2. Adaugă acțiunea **Run Shell Command** din Cove. Comandă: `python3 Scripts/save_page.py`. Intrare: Intrare scurtătură.
3. Opțional, adaugă Afișare rezultat, pentru a vedea calea fișierului salvat.

În Safari, apasă Partajează și alege scurtătura. Comanda rulează în dosarul Cove fără a deschide aplicația Cove. Scriptul citește adresa cu `shortcuts.getInput()` și returnează calea cu `shortcuts.set_output()`. Mai multe în [Rulează scripturi din Scurtături](shortcuts.md).

Din meniul de partajare scriptul nu are fereastră, așa că `ui.prompt` ar eșua cu `needs-foreground`. Se ajunge acolo doar dacă nu a fost trimisă nicio adresă.

## Păstrează o copie în altă parte

Când îl rulezi în Cove, poți oferi și fișierul:

- `cove.data.file_export.save(path=str(path))` îți permite să salvezi o copie oriunde în aplicația Fișiere.
- `cove.device.share_sheet.share(paths=[str(path)])` deschide foaia de partajare (Notițe, Mail, AirDrop).

Ambele necesită ca Cove să fie deschis pe ecran și returnează `None` când le închizi.

## Ce poate merge prost

- `timeout`: pagina nu s-a încărcat la timp. Mărește `timeout` (până la 290 de secunde) sau verifică rețeaua.
- `busy`: se încarcă mai mult de patru pagini `web.*` simultan. Așteaptă și încearcă din nou.
- `invalid-input`: adresa nu este un link http sau https.
- Markdown-ul este gol sau conține meniuri: pagina își păstrează textul în afara `article` și `main`. Schimbă prima linie a scriptului pentru pagină cu selectorul CSS potrivit.

## Pașii următori

- Un exemplu mai scurt: `web_summary.mjs` din dosarul `cove-sdk` al Exemplelor Cove preia titlul și textul unei pagini cu `web.evaluate` și le rezumă pe dispozitiv.
- Fă o captură a paginii în schimb: [web.screenshot](../reference/web.md#web.screenshot).
- Rezumă textul salvat pe dispozitiv: [Rezumă clipboardul](summarize-clipboard.md).

# Lagre en nettside som Markdown

`web.evaluate` laster inn en side i bakgrunnen og kjører JavaScript-koden din i den; et lite skript der gjør artikkelen om til Markdown, og Python- eller Node-skriptet ditt lagrer den som en fil.

## Dette bygger du

`save_page.py https://example.com/post` skriver `Clippings/<page title>.md` i Cove-mappen: tittelen, adressen og artikkelens overskrifter, avsnitt, lister, lenker og kode.

Hvis du vil kjøre et skript direkte fra Safari-utvidelsesmenyen eller iOS-delingsmenyen uten en snarvei, kan du se [Kjør skript fra Safari og Del-menyen](safari-and-share.md). Nedenfor ser du snarveimetoden når du vil at `web.evaluate` skal hente en lenke i bakgrunnen.

## Dette trenger du

- Cove på iPhone eller iPad, og nettverkstilgang.
- Ingen tillatelser.

## Sideskriptet

`web.evaluate` kjører JavaScript som kroppen til en async-funksjon inne på den innlastede siden, og returnerer det den `return`-erer. Lagre dette som `Scripts/page-to-markdown.js`; både Python- og Node-skriptet bruker det.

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

Det er kort med vilje. Sider som bygges med JavaScript, kan trenge `wait_for` (Python) eller `waitFor` (Node): en CSS-selektor å vente på før skriptet kjører.

<a id="in-python"></a>

## Skriptet i Python

Lagre det som `Scripts/save_page.py`.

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

Siden hentes i denne rekkefølgen: det første argumentet, inndata fra en snarvei eller et spørsmål på skjermen. `ui.prompt` returnerer `None` når du trykker på Avbryt.

Hvis du foretrekker Pythons egne verktøy, returnerer `cove.web.get_html(url=...)` sidens HTML etter at JavaScript har kjørt, og Beautiful Soup (forhåndsinstallert) kan dele den opp.

<a id="in-node"></a>

## Skriptet i Node

Lagre det som `Scripts/save-page.mjs`.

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

## Kjør det

I Coves terminal, fra Cove-mappen:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Eller åpne skriptet og trykk på Kjør: da spør det etter adressen.

## Fra Safari-delingsmenyen

En snarvei kan ligge i delingsmenyen og sende siden til skriptet ditt:

1. I Snarveier lager du en ny snarvei. I detaljene slår du på **Vis i Del-menyen** og lar den ta imot URL-er.
2. Legg til Coves handling **Run Shell Command**. Kommando: `python3 Scripts/save_page.py`. Inndata: Snarveiinndata.
3. Legg eventuelt til Vis resultat for å se banen til den lagrede filen.

I Safari trykker du på Del og velger snarveien. Kommandoen kjører i Cove-mappen uten å åpne Cove. Skriptet leser adressen med `shortcuts.getInput()` og returnerer banen med `shortcuts.set_output()`. Les mer i [Kjør skript fra Snarveier](shortcuts.md).

Fra delingsmenyen har ikke skriptet noe vindu, så `ui.prompt` vil mislykkes med `needs-foreground`. Den nås bare når ingen adresse ble sendt inn.

## Ta vare på en kopi et annet sted

Når du kjører det i Cove, kan du også tilby filen:

- `cove.data.file_export.save(path=str(path))` lar deg lagre en kopi hvor som helst i Filer-appen.
- `cove.device.share_sheet.share(paths=[str(path)])` åpner delingsmenyen (Notater, Mail, AirDrop).

Begge krever at Cove er åpen på skjermen, og returnerer `None` når du lukker dem.

## Hva kan gå galt

- `timeout`: siden ble ikke lastet inn i tide. Øk `timeout` (opptil 290 sekunder) eller sjekk nettverket.
- `busy`: mer enn fire `web.*`-sider lastes inn samtidig. Vent og prøv igjen.
- `invalid-input`: adressen er ikke en http- eller https-lenke.
- Markdown-en er tom eller inneholder menyer: siden har teksten sin utenfor `article` og `main`. Endre den første linjen i sideskriptet til riktig CSS-selektor.

## Neste steg

- Et kortere eksempel: `web_summary.mjs` i `cove-sdk`-mappen i Coves Eksempler henter en sides tittel og tekst med `web.evaluate` og oppsummerer den på enheten.
- Ta et bilde av en side i stedet: [web.screenshot](../reference/web.md#web.screenshot).
- Oppsummer den lagrede teksten på enheten: [Oppsummer utklippstavlen](summarize-clipboard.md).

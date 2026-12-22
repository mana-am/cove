# Uloženie webovej stránky ako Markdown

`web.evaluate` načíta stránku na pozadí a spustí v nej váš JavaScript; malý skript tam prevedie článok do Markdownu a váš skript v Pythone alebo Node ho uloží ako súbor.

## Čo vytvoríte

`save_page.py https://example.com/post` zapíše `Clippings/<page title>.md` do priečinka Cove: názov, adresu a nadpisy, odseky, zoznamy, odkazy a kód článku.

Ak chcete spustiť skript priamo z ponuky rozšírení v Safari alebo z hárka zdieľania v iOS bez skratky, pozrite si [Spúšťanie skriptov zo Safari a hárka zdieľania](safari-and-share.md). Nižšie je postup so skratkou, keď chcete, aby `web.evaluate` načítal odkaz na pozadí.

## Čo budete potrebovať

- Cove na iPhone alebo iPade a pripojenie k sieti.
- Žiadne povolenia.

## Skript pre stránku

`web.evaluate` spustí JavaScript ako telo asynchrónnej funkcie v rámci načítanej stránky a vráti to, čo vráti `return`. Uložte ho ako `Scripts/page-to-markdown.js`; používajú ho oba skripty, v Pythone aj v Node.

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

Je zámerne krátky. Stránky, ktoré sa vytvárajú pomocou JavaScriptu, môžu vyžadovať `wait_for` (Python) alebo `waitFor` (Node): CSS selektor, na ktorý sa má počkať pred spustením skriptu.

<a id="in-python"></a>

## Skript v Pythone

Uložte ho ako `Scripts/save_page.py`.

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

Stránka sa získa v tomto poradí: z prvého argumentu, zo vstupu skratky alebo z otázky na obrazovke. `ui.prompt` vráti `None`, keď klepnete na Zrušiť.

Ak dávate prednosť vlastným nástrojom Pythonu, `cove.web.get_html(url=...)` vráti HTML stránky po spustení jej JavaScriptu a Beautiful Soup (predinštalovaný) ho dokáže rozobrať.

<a id="in-node"></a>

## Skript v Node

Uložte ho ako `Scripts/save-page.mjs`.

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

## Spustenie

V termináli Cove z priečinka Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Alebo otvorte skript a klepnite na Spustiť: opýta sa na adresu.

## Z ponuky zdieľania v Safari

Skratka môže byť v ponuke zdieľania a odovzdať stránku vášmu skriptu:

1. V aplikácii Skratky vytvorte novú skratku. V jej podrobnostiach zapnite **Zobraziť v hárku zdieľania** a povoľte príjem URL adries.
2. Pridajte akciu Cove **Run Shell Command**. Príkaz: `python3 Scripts/save_page.py`. Vstup: Vstup skratky.
3. Voliteľne pridajte Zobraziť výsledok, aby ste videli cestu k uloženému súboru.

V Safari klepnite na Zdieľať a vyberte skratku. Príkaz sa spustí v priečinku Cove bez otvorenia aplikácie Cove. Skript načíta adresu pomocou `shortcuts.getInput()` a vráti cestu pomocou `shortcuts.set_output()`. Viac informácií nájdete v časti [Spúšťanie skriptov zo Skratiek](shortcuts.md).

Z ponuky zdieľania nemá skript žiadne okno, takže `ui.prompt` by zlyhal s chybou `needs-foreground`. Použije sa len vtedy, keď nepríde žiadna adresa.

## Uloženie kópie inde

Keď skript spustíte v Cove, môžete súbor ponúknuť aj ďalej:

- `cove.data.file_export.save(path=str(path))` vám umožní uložiť kópiu kamkoľvek v aplikácii Súbory.
- `cove.device.share_sheet.share(paths=[str(path)])` otvorí hárok zdieľania (Poznámky, Mail, AirDrop).

Obe funkcie vyžadujú, aby bolo Cove otvorené na obrazovke, a po ich zatvorení vrátia `None`.

## Čo sa môže pokaziť

- `timeout`: stránka sa nenačítala včas. Zvýšte `timeout` (až na 290 sekúnd) alebo skontrolujte sieť.
- `busy`: naraz sa načítavajú viac ako štyri stránky `web.*`. Počkajte a skúste to znova.
- `invalid-input`: adresa nie je odkaz http alebo https.
- Markdown je prázdny alebo obsahuje ponuky: stránka má text mimo značiek `article` a `main`. Zmeňte prvý riadok skriptu pre stránku na správny CSS selektor.

## Ďalšie kroky

- Kratší príklad: `web_summary.mjs` v priečinku `cove-sdk` v Príkladoch Cove získa názov a text stránky pomocou `web.evaluate` a zhrnie ich v zariadení.
- Namiesto toho urobte snímku stránky: [web.screenshot](../reference/web.md#web.screenshot).
- Zhrňte uložený text v zariadení: [Zhrnutie schránky](summarize-clipboard.md).

# Stoor ’n webblad as Markdown

`web.evaluate` laai ’n blad buite sig en voer jou JavaScript daarin uit; ’n klein skrip daar omskep die artikel na Markdown, en jou Python- of Node-skrip stoor dit as ’n lêer.

## Wat jy bou

`save_page.py https://example.com/post` skryf `Clippings/<page title>.md` in Cove se gids: die titel, die adres en die artikel se opskrifte, paragrawe, lyste, skakels en kode.

Om ’n skrip direk vanaf Safari se uitbreidingskieslys of iOS se deelblad sonder ’n kortpad uit te voer, sien [Voer skripte uit vanaf Safari en die Deelblad](safari-and-share.md). Hieronder is die kortpad-manier wanneer jy wil hê `web.evaluate` moet ’n skakel in die agtergrond gaan haal.

## Wat jy nodig het

- Cove op iPhone of iPad, en die netwerk.
- Geen toestemmings nie.

## Die bladskrip

`web.evaluate` voer JavaScript uit as die liggaam van ’n async-funksie binne die gelaaide blad, en gee terug wat dit met `return` terugstuur. Stoor dit as `Scripts/page-to-markdown.js`; beide die Python- en Node-skrip gebruik dit.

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

Dit is doelbewus kort. Blaaie wat hulself met JavaScript bou, het dalk `wait_for` (Python) of `waitFor` (Node) nodig: ’n CSS-keurder om voor te wag voordat die skrip loop.

<a id="in-python"></a>

## Die skrip in Python

Stoor dit as `Scripts/save_page.py`.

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

Die blad kom, in volgorde, van: die eerste argument, die invoer van ’n kortpad, of ’n vraag op die skerm. `ui.prompt` gee `None` terug wanneer jy Kanselleer tik.

As jy Python se eie gereedskap verkies, gee `cove.web.get_html(url=...)` die blad se HTML terug nadat sy JavaScript geloop het, en Beautiful Soup (vooraf geïnstalleer) kan dit uitmekaar haal.

<a id="in-node"></a>

## Die skrip in Node

Stoor dit as `Scripts/save-page.mjs`.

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

## Voer dit uit

In Cove se terminaal, vanaf Cove se gids:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Of maak die skrip oop en tik Voer uit: dit vra vir die adres.

## Vanaf Safari se deelkieslys

’n Kortpad kan in die deelkieslys sit en die blad aan jou skrip oorhandig:

1. Maak ’n nuwe kortpad in Kortpaaie. Skakel **Wys in Deelblad** in sy besonderhede aan en laat dit URL’s ontvang.
2. Voeg Cove se **Run Shell Command**-aksie by. Opdrag: `python3 Scripts/save_page.py`. Invoer: Kortpad-invoer.
3. Voeg opsioneel Wys Resultaat by om die gestoorde lêer se pad te sien.

Tik Deel in Safari en kies die kortpad. Die opdrag loop in Cove se gids sonder om Cove oop te maak. Die skrip lees die adres met `shortcuts.getInput()` en gee die pad terug met `shortcuts.set_output()`. Meer in [Voer skripte uit vanaf Kortpaaie](shortcuts.md).

Vanaf die deelkieslys het die skrip geen venster nie, dus sal `ui.prompt` misluk met `needs-foreground`. Dit word slegs bereik wanneer geen adres ingekom het nie.

## Hou ’n kopie elders

Wanneer jy dit in Cove uitvoer, kan jy ook die lêer aanbied:

- `cove.data.file_export.save(path=str(path))` laat jou ’n kopie enige plek in die Lêers-app stoor.
- `cove.device.share_sheet.share(paths=[str(path)])` maak die deelblad oop (Notas, Pos, AirDrop).

Albei vereis dat Cove oop op die skerm is en gee `None` terug wanneer jy dit toemaak.

## Wat kan verkeerd loop

- `timeout`: die blad het nie betyds gelaai nie. Verhoog `timeout` (tot 290 sekondes) of gaan die netwerk na.
- `busy`: meer as vier `web.*`-blaaie laai gelyktydig. Wag en probeer weer.
- `invalid-input`: die adres is nie ’n http- of https-skakel nie.
- Die Markdown is leeg of het kieslyste daarin: die blad hou sy teks buite `article` en `main`. Verander die eerste reël van die bladskrip na die regte CSS-keurder.

## Volgende stappe

- ’n Korter voorbeeld: `web_summary.mjs` in die `cove-sdk`-gids van Cove se Voorbeelde kry ’n blad se titel en teks met `web.evaluate` en som dit op die toestel op.
- Neem eerder ’n foto van ’n blad: [web.screenshot](../reference/web.md#web.screenshot).
- Som die gestoorde teks op die toestel op: [Som die knipbord op](summarize-clipboard.md).

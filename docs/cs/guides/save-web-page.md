# Uložení webové stránky jako Markdown

`web.evaluate` načte stránku na pozadí a spustí v ní váš JavaScript; krátký skript v něm převede článek do Markdownu a váš skript v Pythonu nebo Node ho uloží jako soubor.

## Co vytvoříte

`save_page.py https://example.com/post` zapíše do složky Cove soubor `Clippings/<page title>.md`: název, adresu a nadpisy, odstavce, seznamy, odkazy a kód článku.

Pokud chcete spouštět skript přímo z nabídky rozšíření Safari nebo z listu sdílení iOS bez zkratky, podívejte se na [Spouštění skriptů ze Safari a listu sdílení](safari-and-share.md). Níže je postup se zkratkou pro případ, kdy chcete, aby `web.evaluate` načetlo odkaz na pozadí.

## Co potřebujete

- Cove na iPhonu nebo iPadu a připojení k síti.
- Žádná oprávnění.

## Skript stránky

`web.evaluate` spustí JavaScript jako tělo asynchronní funkce uvnitř načtené stránky a vrátí to, co vrátí pomocí `return`. Uložte ho jako `Scripts/page-to-markdown.js`; použijí ho oba skripty, v Pythonu i v Node.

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

Skript je záměrně krátký. Stránky, které se sestavují pomocí JavaScriptu, mohou vyžadovat `wait_for` (Python) nebo `waitFor` (Node): CSS selektor, na který se má před spuštěním skriptu počkat.

<a id="in-python"></a>

## Skript v Pythonu

Uložte ho jako `Scripts/save_page.py`.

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

Stránka se načte v tomto pořadí: z prvního argumentu, ze vstupu zkratky nebo z dotazu na obrazovce. `ui.prompt` vrátí `None`, když klepnete na Zrušit.

Pokud dáváte přednost vlastním nástrojům Pythonu, `cove.web.get_html(url=...)` vrátí HTML stránky po spuštění jejího JavaScriptu a předinstalovaná knihovna Beautiful Soup ho dokáže rozebrat.

<a id="in-node"></a>

## Skript v Node

Uložte ho jako `Scripts/save-page.mjs`.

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

## Spuštění

V terminálu Cove ze složky Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Nebo skript otevřete a klepněte na Spustit: zeptá se na adresu.

## Z nabídky sdílení v Safari

Zkratka může být v nabídce sdílení a předat stránku vašemu skriptu:

1. V aplikaci Zkratky vytvořte novou zkratku. V jejích podrobnostech zapněte **Zobrazit na listu sdílení** a nastavte příjem URL.
2. Přidejte akci Cove **Run Shell Command**. Příkaz: `python3 Scripts/save_page.py`. Vstup: Vstup zkratky.
3. Volitelně přidejte akci Zobrazit výsledek, abyste viděli cestu k uloženému souboru.

V Safari klepněte na Sdílet a vyberte zkratku. Příkaz se spustí ve složce Cove bez otevírání Cove. Skript přečte adresu pomocí `shortcuts.getInput()` a vrátí cestu pomocí `shortcuts.set_output()`. Více najdete v [Spouštění skriptů ze Zkratek](shortcuts.md).

Z nabídky sdílení nemá skript žádné okno, takže `ui.prompt` by selhalo s chybou `needs-foreground`. K němu dojde jen tehdy, když nepřijde žádná adresa.

## Uložení kopie jinam

Když skript spustíte v Cove, můžete soubor také nabídnout k uložení nebo sdílení:

- `cove.data.file_export.save(path=str(path))` umožní uložit kopii kamkoli v aplikaci Soubory.
- `cove.device.share_sheet.share(paths=[str(path)])` otevře list sdílení (Poznámky, Mail, AirDrop).

Obě funkce vyžadují, aby bylo Cove otevřené na obrazovce, a po zavření vrátí `None`.

## Co se může pokazit

- `timeout`: stránka se nestihla načíst včas. Zvyšte `timeout` (až na 290 sekund) nebo zkontrolujte síť.
- `busy`: načítají se více než čtyři stránky `web.*` najednou. Počkejte a zkuste to znovu.
- `invalid-input`: adresa není odkaz http nebo https.
- Markdown je prázdný nebo obsahuje nabídky: stránka má svůj text mimo `article` a `main`. Změňte první řádek skriptu stránky na správný CSS selektor.

## Další kroky

- Kratší příklad: `web_summary.mjs` ve složce `cove-sdk` v Příkladech Cove získá název a text stránky pomocí `web.evaluate` a shrne ho přímo na zařízení.
- Pořízení snímku stránky místo textu: [web.screenshot](../reference/web.md#web.screenshot).
- Shrnutí uloženého textu na zařízení: [Shrnutí schránky](summarize-clipboard.md).

# Een webpagina opslaan als Markdown

`web.evaluate` laadt een pagina op de achtergrond en voert je JavaScript erop uit; een klein script zet daar het artikel om in Markdown en je Python- of Node-script slaat het op als een bestand.

## Wat je bouwt

`save_page.py https://example.com/post` schrijft `Clippings/<page title>.md` in de map van Cove: de titel, het adres en de koppen, alinea's, lijsten, links en code van het artikel.

Om een script rechtstreeks vanuit het extensiemenu van Safari of het deelmenu van iOS uit te voeren zonder opdracht, zie [Scripts uitvoeren vanuit Safari en het deelmenu](safari-and-share.md). Hieronder staat de manier met Opdrachten als je wilt dat `web.evaluate` een link op de achtergrond ophaalt.

## Wat je nodig hebt

- Cove op iPhone of iPad, en een internetverbinding.
- Geen machtigingen.

## Het paginascript

`web.evaluate` voert JavaScript uit als de body van een async-functie in de geladen pagina en geeft terug wat er met `return` wordt teruggegeven. Sla dit op als `Scripts/page-to-markdown.js`; zowel het Python- als het Node-script gebruikt dit.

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

Het is bewust kort gehouden. Pagina's die zichzelf met JavaScript opbouwen, hebben mogelijk `wait_for` (Python) of `waitFor` (Node) nodig: een CSS-selector waarop wordt gewacht voordat het script wordt uitgevoerd.

<a id="in-python"></a>

## Het script in Python

Sla het op als `Scripts/save_page.py`.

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

De pagina komt, in deze volgorde, uit: het eerste argument, de invoer van een opdracht of een vraag op het scherm. `ui.prompt` geeft `None` terug wanneer je op Annuleer tikt.

Als je liever de eigen tools van Python gebruikt, geeft `cove.web.get_html(url=...)` de HTML van de pagina terug nadat de JavaScript is uitgevoerd, en kan Beautiful Soup (vooraf geïnstalleerd) deze ontleden.

<a id="in-node"></a>

## Het script in Node

Sla het op als `Scripts/save-page.mjs`.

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

## Uitvoeren

In de terminal van Cove, vanuit de map van Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Of open het script en tik op Uitvoeren: het vraagt om het adres.

## Vanuit het deelmenu van Safari

Een opdracht kan in het deelmenu staan en de pagina aan je script doorgeven:

1. Maak in Opdrachten een nieuwe opdracht aan. Schakel in de details **Toon in deelmenu** in en laat de opdracht URL's ontvangen.
2. Voeg de taak **Voer shellcommando uit** van Cove toe. Commando: `python3 Scripts/save_page.py`. Invoer: Opdrachtinvoer.
3. Voeg optioneel Toon resultaat toe om het pad van het opgeslagen bestand te zien.

Tik in Safari op Deel en kies de opdracht. Het commando wordt uitgevoerd in de map van Cove zonder Cove te openen. Het script leest het adres met `shortcuts.getInput()` en geeft het pad terug met `shortcuts.set_output()`. Meer informatie vind je in [Scripts uitvoeren vanuit Opdrachten](shortcuts.md).

Vanuit het deelmenu heeft het script geen venster, dus `ui.prompt` zou mislukken met `needs-foreground`. Dit wordt alleen bereikt als er geen adres is binnengekomen.

## Een kopie elders bewaren

Wanneer je het in Cove uitvoert, kun je het bestand ook aanbieden:

- Met `cove.data.file_export.save(path=str(path))` kun je een kopie opslaan waar je maar wilt in de app Bestanden.
- `cove.device.share_sheet.share(paths=[str(path)])` opent het deelmenu (Notities, Mail, AirDrop).

Beide vereisen dat Cove geopend is op het scherm en geven `None` terug wanneer je ze sluit.

## Wat er mis kan gaan

- `timeout`: de pagina is niet op tijd geladen. Verhoog `timeout` (tot 290 seconden) of controleer het netwerk.
- `busy`: er worden meer dan vier `web.*`-pagina's tegelijk geladen. Wacht even en probeer het opnieuw.
- `invalid-input`: het adres is geen http- of https-link.
- De Markdown is leeg of bevat menu's: de pagina bewaart de tekst buiten `article` en `main`. Wijzig de eerste regel van het paginascript naar de juiste CSS-selector.

## Volgende stappen

- Een korter voorbeeld: `web_summary.mjs` in de map `cove-sdk` van de voorbeelden van Cove haalt de titel en tekst van een pagina op met `web.evaluate` en vat deze op het apparaat samen.
- Maak in plaats daarvan een afbeelding van een pagina: [web.screenshot](../reference/web.md#web.screenshot).
- Vat de opgeslagen tekst op het apparaat samen: [Het klembord samenvatten](summarize-clipboard.md).

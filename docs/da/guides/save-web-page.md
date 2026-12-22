# Gem en webside som Markdown

`web.evaluate` indlæser en side i baggrunden og kører din JavaScript i den; et lille script der omdanner artiklen til Markdown, og dit Python- eller Node-script gemmer den som en fil.

## Det bygger du

`save_page.py https://example.com/post` skriver `Clippings/<page title>.md` i Coves mappe: titlen, adressen og artiklens overskrifter, afsnit, lister, links og kode.

Hvis du vil køre et script direkte fra Safaris udvidelsesmenu eller iOS' delingsark uden en genvej, kan du se [Kør scripts fra Safari og delingsarket](safari-and-share.md). Nedenfor er genvejsmetoden, når du vil have `web.evaluate` til at hente et link i baggrunden.

## Det skal du bruge

- Cove på iPhone eller iPad samt netværksforbindelse.
- Ingen tilladelser.

## Sidescriptet

`web.evaluate` kører JavaScript som kroppen i en asynkron funktion inde på den indlæste side og returnerer det, den `return`erer. Gem dette som `Scripts/page-to-markdown.js`; både Python- og Node-scriptet bruger det.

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

Det er kort med vilje. Sider, der bygger sig selv med JavaScript, kan have brug for `wait_for` (Python) eller `waitFor` (Node): en CSS-selector, der skal ventes på, før scriptet kører.

<a id="in-python"></a>

## Scriptet i Python

Gem det som `Scripts/save_page.py`.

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

Siden kommer i rækkefølge fra: det første argument, inputtet fra en genvej eller et spørgsmål på skærmen. `ui.prompt` returnerer `None`, når du trykker på Annuller.

Hvis du foretrækker Pythons egne værktøjer, returnerer `cove.web.get_html(url=...)` sidens HTML, efter at dens JavaScript er kørt, og Beautiful Soup (forudinstalleret) kan skille den ad.

<a id="in-node"></a>

## Scriptet i Node

Gem det som `Scripts/save-page.mjs`.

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

## Kør det

I Coves terminal, fra Coves mappe:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Eller åbn scriptet, og tryk på Kør: så spørger det om adressen.

## Fra Safaris delingsmenu

En genvej kan ligge i delingsmenuen og sende siden videre til dit script:

1. Opret en ny genvej i Genveje. Slå **Vis i delingsark** til i dens oplysninger, og lad den modtage URL-adresser.
2. Tilføj Coves handling **Run Shell Command**. Kommando: `python3 Scripts/save_page.py`. Input: Genvejsinput.
3. Tilføj eventuelt Vis resultat for at se stien til den gemte fil.

Tryk på Del i Safari, og vælg genvejen. Kommandoen kører i Coves mappe uden at åbne Cove. Scriptet læser adressen med `shortcuts.getInput()` og returnerer stien med `shortcuts.set_output()`. Læs mere i [Kør scripts fra Genveje](shortcuts.md).

Fra delingsmenuen har scriptet intet vindue, så `ui.prompt` vil fejle med `needs-foreground`. Den nås kun, når der ikke er kommet nogen adresse ind.

## Gem en kopi et andet sted

Når du kører det i Cove, kan du også tilbyde filen:

- `cove.data.file_export.save(path=str(path))` lader dig gemme en kopi hvor som helst i appen Arkiver.
- `cove.device.share_sheet.share(paths=[str(path)])` åbner delingsarket (Noter, Mail, AirDrop).

Begge kræver, at Cove er åben på skærmen, og returnerer `None`, når du lukker dem.

## Hvad kan gå galt

- `timeout`: siden blev ikke indlæst i tide. Øg `timeout` (op til 290 sekunder), eller tjek netværket.
- `busy`: mere end fire `web.*`-sider indlæses på én gang. Vent, og prøv igen.
- `invalid-input`: adressen er ikke et http- eller https-link.
- Markdown-filen er tom eller indeholder menuer: siden har sin tekst uden for `article` og `main`. Ret den første linje i sidescriptet til den rigtige CSS-selector.

## Næste trin

- Et kortere eksempel: `web_summary.mjs` i mappen `cove-sdk` under Coves eksempler henter en sides titel og tekst med `web.evaluate` og opsummerer den på enheden.
- Tag et billede af en side i stedet: [web.screenshot](../reference/web.md#web.screenshot).
- Opsummer den gemte tekst på enheden: [Opsummer udklipsholderen](summarize-clipboard.md).

# Desa una pàgina web en Markdown

`web.evaluate` carrega una pàgina en segon pla i hi executa el teu JavaScript; un petit script allà converteix l'article en Markdown, i el teu script de Python o Node el desa en un fitxer.

## Què construiràs

`save_page.py https://example.com/post` escriu `Clippings/<page title>.md` a la carpeta de Cove: el títol, l'adreça i els encapçalaments, paràgrafs, llistes, enllaços i codi de l'article.

Per executar un script directament des del menú d'extensions de Safari o del full de compartició d'iOS sense cap drecera, consulta [Executa scripts des de Safari i el full de compartició](safari-and-share.md). A continuació tens el mètode amb drecera per quan vulguis que `web.evaluate` obtingui un enllaç en segon pla.

## Què necessites

- Cove a l'iPhone o l'iPad, i connexió a la xarxa.
- Cap permís.

## L'script de la pàgina

`web.evaluate` executa JavaScript com el cos d'una funció asíncrona dins de la pàgina carregada i retorna el que fa `return`. Desa això com a `Scripts/page-to-markdown.js`; tant l'script de Python com el de Node el fan servir.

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

És curt expressament. Les pàgines que es construeixen amb JavaScript poden necessitar `wait_for` (Python) o `waitFor` (Node): un selector CSS per esperar abans que s'executi l'script.

<a id="in-python"></a>

## L'script en Python

Desa'l com a `Scripts/save_page.py`.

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

La pàgina prové, per ordre: del primer argument, de l'entrada d'una drecera o d'una pregunta a la pantalla. `ui.prompt` retorna `None` quan toques Cancel·la.

Si prefereixes les eines pròpies de Python, `cove.web.get_html(url=...)` retorna l'HTML de la pàgina un cop executat el seu JavaScript, i Beautiful Soup (preinstal·lat) el pot analitzar.

<a id="in-node"></a>

## L'script en Node

Desa'l com a `Scripts/save-page.mjs`.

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

## Executa'l

Al terminal de Cove, des de la carpeta de Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

O obre l'script i toca Executa: et demanarà l'adreça.

## Des del menú de compartició de Safari

Una drecera pot estar al menú de compartició i passar la pàgina al teu script:

1. A Dreceres, crea una drecera nova. Als seus detalls, activa **Mostra al full de compartició** i permet que rebi URL.
2. Afegeix l'acció **Run Shell Command** de Cove. Ordre: `python3 Scripts/save_page.py`. Entrada: Entrada de la drecera.
3. Opcionalment, afegeix Mostra el resultat per veure el camí del fitxer desat.

A Safari, toca Comparteix i tria la drecera. L'ordre s'executa a la carpeta de Cove sense obrir Cove. L'script llegeix l'adreça amb `shortcuts.getInput()` i retorna el camí amb `shortcuts.set_output()`. Més informació a [Executa scripts des de Dreceres](shortcuts.md).

Des del menú de compartició l'script no té finestra, de manera que `ui.prompt` fallaria amb `needs-foreground`. Només s'hi arriba quan no s'ha rebut cap adreça.

## Desa una còpia en un altre lloc

Quan l'executis a Cove, també pots oferir el fitxer:

- `cove.data.file_export.save(path=str(path))` et permet desar una còpia a qualsevol lloc de l'app Arxius.
- `cove.device.share_sheet.share(paths=[str(path)])` obre el full de compartició (Notes, Mail, AirDrop).

Tots dos necessiten Cove obert a la pantalla i retornen `None` quan els tanques.

## Què pot fallar

- `timeout`: la pàgina no s'ha carregat a temps. Augmenta `timeout` (fins a 290 segons) o comprova la xarxa.
- `busy`: s'estan carregant més de quatre pàgines `web.*` alhora. Espera i torna-ho a provar.
- `invalid-input`: l'adreça no és un enllaç http ni https.
- El Markdown és buit o conté menús: la pàgina manté el text fora d'`article` i `main`. Canvia la primera línia de l'script de la pàgina pel selector CSS adequat.

## Passos següents

- Un exemple més curt: `web_summary.mjs` a la carpeta `cove-sdk` dels exemples de Cove obté el títol i el text d'una pàgina amb `web.evaluate` i el resumeix al dispositiu.
- Fes una captura d'una pàgina en lloc d'això: [web.screenshot](../reference/web.md#web.screenshot).
- Resumeix el text desat al dispositiu: [Resumeix el porta-retalls](summarize-clipboard.md).

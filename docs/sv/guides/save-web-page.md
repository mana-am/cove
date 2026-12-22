# Spara en webbsida som Markdown

`web.evaluate` läser in en sida i bakgrunden och kör din JavaScript-kod i den. Ett litet skript där gör om artikeln till Markdown, och ditt Python- eller Node-skript sparar den som en fil.

## Vad du bygger

`save_page.py https://example.com/post` skriver `Clippings/<page title>.md` i Coves mapp: titeln, adressen och artikelns rubriker, stycken, listor, länkar och kod.

För att köra ett skript direkt från Safaris tilläggsmeny eller iOS delningsblad utan en genväg, se [Kör skript från Safari och delningsbladet](safari-and-share.md). Nedan visas genvägsmetoden när du vill att `web.evaluate` ska hämta en länk i bakgrunden.

## Vad du behöver

- Cove på iPhone eller iPad samt nätverksanslutning.
- Inga behörigheter.

## Sidskriptet

`web.evaluate` kör JavaScript som kroppen i en async-funktion inuti den inlästa sidan och returnerar det som skickas med `return`. Spara detta som `Scripts/page-to-markdown.js`; både Python- och Node-skriptet använder det.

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

Det är medvetet kort. Sidor som bygger upp sig själva med JavaScript kan behöva `wait_for` (Python) eller `waitFor` (Node): en CSS-selektor att vänta på innan skriptet körs.

<a id="in-python"></a>

## Skriptet i Python

Spara det som `Scripts/save_page.py`.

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

Sidan hämtas i följande ordning: det första argumentet, indata från en genväg eller en fråga på skärmen. `ui.prompt` returnerar `None` när du trycker på Avbryt.

Om du föredrar Pythons egna verktyg returnerar `cove.web.get_html(url=...)` sidans HTML efter att dess JavaScript har körts, och Beautiful Soup (förinstallerat) kan tolka den.

<a id="in-node"></a>

## Skriptet i Node

Spara det som `Scripts/save-page.mjs`.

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

## Kör det

I Coves terminal, från Coves mapp:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Eller öppna skriptet och tryck på Kör: då frågar det efter adressen.

## Från Safaris delningsmeny

En genväg kan ligga i delningsmenyn och skicka sidan vidare till ditt skript:

1. Skapa en ny genväg i Genvägar. Slå på **Visa i delningsbladet** i dess detaljer och låt den ta emot URL:er.
2. Lägg till Coves åtgärd **Kör skalkommando**. Kommando: `python3 Scripts/save_page.py`. Indata: Genvägsindata.
3. Lägg eventuellt till Visa resultat för att se sökvägen till den sparade filen.

Tryck på Dela i Safari och välj genvägen. Kommandot körs i Coves mapp utan att öppna Cove. Skriptet läser adressen med `shortcuts.getInput()` och returnerar sökvägen med `shortcuts.set_output()`. Mer i [Kör skript från Genvägar](shortcuts.md).

Från delningsmenyn har skriptet inget fönster, så `ui.prompt` skulle misslyckas med `needs-foreground`. Det nås bara när ingen adress kom in.

## Spara en kopia på annan plats

När du kör det i Cove kan du också erbjuda filen:

- `cove.data.file_export.save(path=str(path))` låter dig spara en kopia var som helst i appen Filer.
- `cove.device.share_sheet.share(paths=[str(path)])` öppnar delningsbladet (Anteckningar, Mail, AirDrop).

Båda kräver att Cove är öppet på skärmen och returnerar `None` när du stänger dem.

## Vad som kan gå fel

- `timeout`: sidan laddades inte i tid. Höj `timeout` (upp till 290 sekunder) eller kontrollera nätverket.
- `busy`: fler än fyra `web.*`-sidor laddas samtidigt. Vänta och försök igen.
- `invalid-input`: adressen är inte en http- eller https-länk.
- Markdown-filen är tom eller innehåller menyer: sidan har sin text utanför `article` och `main`. Ändra den första raden i sidskriptet till rätt CSS-selektor.

## Nästa steg

- Ett kortare exempel: `web_summary.mjs` i mappen `cove-sdk` under Coves exempel hämtar en sidas titel och text med `web.evaluate` och sammanfattar den på enheten.
- Ta en bild av en sida i stället: [web.screenshot](../reference/web.md#web.screenshot).
- Sammanfatta den sparade texten på enheten: [Sammanfatta urklipp](summarize-clipboard.md).

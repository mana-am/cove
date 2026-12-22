# Shranite spletno stran kot Markdown

`web.evaluate` v ozadju naloži stran in v njej zažene vaš JavaScript; kratka skripta tam pretvori članek v Markdown, vaša skripta v Pythonu ali Node pa ga shrani kot datoteko.

## Kaj boste zgradili

`save_page.py https://example.com/post` v mapo Cove zapiše `Clippings/<page title>.md`: naslov, spletni naslov ter naslove, odstavke, sezname, povezave in kodo članka.

Če želite skripta zagnati neposredno iz menija razširitev v Safariju ali menija za skupno rabo v sistemu iOS brez bližnjice, si oglejte [Zaženite skripte iz Safarija in menija za skupno rabo](safari-and-share.md). Spodaj je opisana pot z bližnjico, kadar želite, da `web.evaluate` povezavo pridobi v ozadju.

## Kaj potrebujete

- Cove v iPhonu ali iPadu in omrežno povezavo.
- Brez dovoljenj.

## Skripta na strani

`web.evaluate` zažene JavaScript kot telo asinhrone funkcije znotraj naložene strani in vrne to, kar ta funkcija vrne z `return`. Shranite to kot `Scripts/page-to-markdown.js`; uporabljali jo bosta tako skripta v Pythonu kot skripta v Node.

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

Skripta je namenoma kratka. Strani, ki se zgradijo z JavaScriptom, lahko potrebujejo `wait_for` (Python) ali `waitFor` (Node): izbirnik CSS, na katerega je treba počakati pred zagonom skripte.

<a id="in-python"></a>

## Skripta v Pythonu

Shranite jo kot `Scripts/save_page.py`.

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

Stran se pridobi po tem vrstnem redu: prvi argument, vhod bližnjice ali vprašanje na zaslonu. `ui.prompt` vrne `None`, če tapnete Prekliči.

Če imate raje lastna orodja v Pythonu, `cove.web.get_html(url=...)` vrne HTML strani po tem, ko se je izvedel njen JavaScript, razčlenite pa ga lahko s knjižnico Beautiful Soup (prednameščena).

<a id="in-node"></a>

## Skripta v Node

Shranite jo kot `Scripts/save-page.mjs`.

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

## Zagon

V terminalu aplikacije Cove, iz mape Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Lahko pa odprete skripto in tapnete Zaženi: vprašala vas bo za naslov.

## Iz menija za skupno rabo v Safariju

Bližnjica je lahko v meniju za skupno rabo in stran posreduje vaši skripti:

1. V aplikaciji Bližnjice ustvarite novo bližnjico. V njenih podrobnostih vklopite **Pokaži v meniju za skupno rabo** in ji dovolite sprejemanje naslovov URL.
2. Dodajte dejanje aplikacije Cove **Run Shell Command**. Ukaz: `python3 Scripts/save_page.py`. Vhod: Vhod bližnjice.
3. Po želji dodajte Pokaži rezultat, da vidite pot shranjene datoteke.

V Safariju tapnite Deli in izberite bližnjico. Ukaz se zažene v mapi Cove, ne da bi odprl Cove. Skripta prebere naslov z `shortcuts.getInput()` in vrne pot z `shortcuts.set_output()`. Več o tem v [Zaženite skripte iz aplikacije Bližnjice](shortcuts.md).

Iz menija za skupno rabo skripta nima okna, zato bi `ui.prompt` spodletel z napako `needs-foreground`. Do tega pride le, če ni bil posredovan noben naslov.

## Shranite kopijo drugam

Ko jo zaženete v aplikaciji Cove, lahko datoteko tudi ponudite za shranjevanje:

- `cove.data.file_export.save(path=str(path))` vam omogoča, da kopijo shranite kamor koli v aplikaciji Datoteke.
- `cove.device.share_sheet.share(paths=[str(path)])` odpre meni za skupno rabo (Zapiski, Pošta, AirDrop).

Oboje zahteva, da je Cove odprt na zaslonu, in vrne `None`, ko ju zaprete.

## Kaj gre lahko narobe

- `timeout`: stran se ni naložila pravočasno. Povečajte `timeout` (do 290 sekund) ali preverite omrežje.
- `busy`: hkrati se nalaga več kot štiri strani `web.*`. Počakajte in poskusite znova.
- `invalid-input`: naslov ni povezava http ali https.
- Markdown je prazen ali vsebuje menije: stran hrani besedilo zunaj elementov `article` in `main`. Spremenite prvo vrstico skripte na strani na ustrezen izbirnik CSS.

## Naslednji koraki

- Krajši primer: `web_summary.mjs` v mapi `cove-sdk` med primeri aplikacije Cove z `web.evaluate` pridobi naslov in besedilo strani ter ju povzame v napravi.
- Namesto tega naredite sliko strani: [web.screenshot](../reference/web.md#web.screenshot).
- Povzemite shranjeno besedilo v napravi: [Povzemite odložišče](summarize-clipboard.md).

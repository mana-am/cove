# Sačuvajte web stranicu kao Markdown

`web.evaluate` učitava stranicu u pozadini i pokreće vaš JavaScript unutar nje; mala skripta tamo pretvara članak u Markdown, a vaša Python ili Node skripta ga sprema kao datoteku.

## Šta pravite

`save_page.py https://example.com/post` upisuje `Clippings/<page title>.md` u Coveov folder: naslov, adresu te naslove, paragrafe, liste, linkove i kod iz članka.

Da biste pokrenuli skriptu direktno iz Safarijevog menija ekstenzija ili iOS-ovog menija za dijeljenje bez prečice, pogledajte [Pokretanje skripti iz Safarija i menija za dijeljenje](safari-and-share.md). Ispod je način putem prečice kada želite da `web.evaluate` preuzme link u pozadini.

## Šta vam je potrebno

- Cove na iPhoneu ili iPadu, i mreža.
- Nisu potrebne dozvole.

## Skripta za stranicu

`web.evaluate` pokreće JavaScript kao tijelo async funkcije unutar učitane stranice i vraća ono što ona vrati putem `return`. Sačuvajte ovo kao `Scripts/page-to-markdown.js`; koriste je i Python i Node skripta.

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

Namjerno je kratka. Stranice koje se same grade pomoću JavaScripta mogu zahtijevati `wait_for` (Python) ili `waitFor` (Node): CSS selektor na koji treba sačekati prije nego što se skripta pokrene.

<a id="in-python"></a>

## Skripta u Pythonu

Sačuvajte je kao `Scripts/save_page.py`.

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

Stranica dolazi, redom, iz: prvog argumenta, unosa prečice ili pitanja na ekranu. `ui.prompt` vraća `None` kada dodirnete Cancel.

Ako više volite Pythonove vlastite alate, `cove.web.get_html(url=...)` vraća HTML stranice nakon što se njen JavaScript izvrši, a Beautiful Soup (unaprijed instaliran) ga može raščlaniti.

<a id="in-node"></a>

## Skripta u Nodeu

Sačuvajte je kao `Scripts/save-page.mjs`.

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

## Pokretanje

U Coveovom terminalu, iz Coveovog foldera:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Ili otvorite skriptu i dodirnite Run: pitat će vas za adresu.

## Iz Safarijevog menija za dijeljenje

Prečica može stajati u meniju za dijeljenje i predati stranicu vašoj skripti:

1. U aplikaciji Prečice napravite novu prečicu. U njenim detaljima uključite **Prikaži na listu za dijeljenje** i dozvolite joj da prima URL-ove.
2. Dodajte Coveovu radnju **Run Shell Command**. Naredba: `python3 Scripts/save_page.py`. Unos: Shortcut Input.
3. Opcionalno dodajte Show Result da biste vidjeli putanju sačuvane datoteke.

U Safariju dodirnite Dijeli i odaberite prečicu. Naredba se pokreće u Coveovom folderu bez otvaranja Covea. Skripta čita adresu pomoću `shortcuts.getInput()` i vraća putanju pomoću `shortcuts.set_output()`. Više u [Pokretanje skripti iz Prečica](shortcuts.md).

Iz menija za dijeljenje skripta nema prozor, pa bi `ui.prompt` pao s greškom `needs-foreground`. Do toga dolazi samo kada nije proslijeđena nijedna adresa.

## Sačuvajte kopiju na drugom mjestu

Kada je pokrenete u Coveu, možete i ponuditi datoteku:

- `cove.data.file_export.save(path=str(path))` omogućava da sačuvate kopiju bilo gdje u aplikaciji Datoteke.
- `cove.device.share_sheet.share(paths=[str(path)])` otvara meni za dijeljenje (Notes, Mail, AirDrop).

Oboje zahtijeva da Cove bude otvoren na ekranu i vraća `None` kada ih zatvorite.

## Šta može poći po zlu

- `timeout`: stranica se nije učitala na vrijeme. Povećajte `timeout` (do 290 sekundi) ili provjerite mrežu.
- `busy`: učitava se više od četiri `web.*` stranice istovremeno. Sačekajte i pokušajte ponovo.
- `invalid-input`: adresa nije http ili https link.
- Markdown je prazan ili sadrži menije: stranica drži svoj tekst izvan `article` i `main`. Promijenite prvu liniju skripte za stranicu na odgovarajući CSS selektor.

## Sljedeći koraci

- Kraći primjer: `web_summary.mjs` u folderu `cove-sdk` unutar Coveovih Primjera preuzima naslov i tekst stranice pomoću `web.evaluate` i sažima ga na uređaju.
- Umjesto toga napravite sliku stranice: [web.screenshot](../reference/web.md#web.screenshot).
- Sažmite sačuvani tekst na uređaju: [Sažmite međuspremnik](summarize-clipboard.md).

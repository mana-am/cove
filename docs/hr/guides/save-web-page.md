# Spremanje web stranice kao Markdown

`web.evaluate` učitava stranicu izvan vidokruga i na njoj pokreće vaš JavaScript; mala skripta ondje pretvara članak u Markdown, a vaša Python ili Node skripta sprema ga kao datoteku.

## Što ćete izraditi

`save_page.py https://example.com/post` zapisuje `Clippings/<page title>.md` u mapu aplikacije Cove: naslov, adresu te naslove, odlomke, popise, poveznice i kôd iz članka.

Za pokretanje skripte izravno iz izbornika proširenja u Safariju ili iOS izbornika za dijeljenje bez prečaca, pogledajte [Pokretanje skripti iz Safarija i izbornika za dijeljenje](safari-and-share.md). U nastavku je način s prečacem kada želite da `web.evaluate` dohvati poveznicu u pozadini.

## Što vam je potrebno

- Cove na iPhoneu ili iPadu te mrežna veza.
- Nisu potrebna nikakva dopuštenja.

## Skripta za stranicu

`web.evaluate` pokreće JavaScript kao tijelo asinhrone funkcije unutar učitane stranice i vraća ono što ona vrati putem `return`. Spremite ovo kao `Scripts/page-to-markdown.js`; koriste je i Python i Node skripta.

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

Namjerno je kratka. Stranice koje se same grade pomoću JavaScripta mogu zahtijevati `wait_for` (Python) ili `waitFor` (Node): CSS selektor na koji treba pričekati prije pokretanja skripte.

<a id="in-python"></a>

## Skripta u Pythonu

Spremite je kao `Scripts/save_page.py`.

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

Stranica dolazi, redom: iz prvog argumenta, ulaza prečaca ili pitanja na zaslonu. `ui.prompt` vraća `None` kada dodirnete Odustani.

Ako više volite alate samog Pythona, `cove.web.get_html(url=...)` vraća HTML stranice nakon što se njezin JavaScript izvrši, a Beautiful Soup (predinstaliran) može ga raščlaniti.

<a id="in-node"></a>

## Skripta u Nodeu

Spremite je kao `Scripts/save-page.mjs`.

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

U terminalu aplikacije Cove, iz mape aplikacije Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Ili otvorite skriptu i dodirnite Pokreni: zatražit će adresu.

## Iz izbornika za dijeljenje u Safariju

Prečac se može nalaziti u izborniku za dijeljenje i proslijediti stranicu vašoj skripti:

1. U aplikaciji Prečaci izradite novi prečac. U njegovim detaljima uključite **Prikaži u dijeljenju** i dopustite mu primanje URL-ova.
2. Dodajte radnju **Run Shell Command** aplikacije Cove. Naredba: `python3 Scripts/save_page.py`. Ulaz: Ulaz prečaca.
3. Po želji dodajte Prikaži rezultat kako biste vidjeli putanju spremljene datoteke.

U Safariju dodirnite Dijeli i odaberite prečac. Naredba se pokreće u mapi aplikacije Cove bez otvaranja aplikacije Cove. Skripta čita adresu pomoću `shortcuts.getInput()` i vraća putanju pomoću `shortcuts.set_output()`. Više u [Pokretanje skripti iz Prečaca](shortcuts.md).

Iz izbornika za dijeljenje skripta nema prozor, pa bi `ui.prompt` završio pogreškom `needs-foreground`. Do toga dolazi samo ako nije pristigla nijedna adresa.

## Spremanje kopije drugdje

Kada je pokrenete u aplikaciji Cove, možete ponuditi i datoteku:

- `cove.data.file_export.save(path=str(path))` omogućuje spremanje kopije bilo gdje u aplikaciji Datoteke.
- `cove.device.share_sheet.share(paths=[str(path)])` otvara izbornik za dijeljenje (Bilješke, Mail, AirDrop).

Obje metode zahtijevaju da je Cove otvoren na zaslonu i vraćaju `None` kada ih zatvorite.

## Što može poći po zlu

- `timeout`: stranica se nije učitala na vrijeme. Povećajte `timeout` (do 290 sekundi) ili provjerite mrežu.
- `busy`: istodobno se učitava više od četiri `web.*` stranice. Pričekajte i pokušajte ponovno.
- `invalid-input`: adresa nije http ili https poveznica.
- Markdown je prazan ili sadrži izbornike: stranica drži svoj tekst izvan elemenata `article` i `main`. Promijenite prvi redak skripte za stranicu u odgovarajući CSS selektor.

## Sljedeći koraci

- Kraći primjer: `web_summary.mjs` u mapi `cove-sdk` među primjerima aplikacije Cove dohvaća naslov i tekst stranice pomoću `web.evaluate` i sažima ga na uređaju.
- Umjesto toga snimite sliku stranice: [web.screenshot](../reference/web.md#web.screenshot).
- Sažmite spremljeni tekst na uređaju: [Sažimanje međuspremnika](summarize-clipboard.md).

# Veebilehe salvestamine Markdownina

`web.evaluate` laadib veebilehe taustal ja käivitab selles sinu JavaScripti; väike skript seal sees teisendab artikli Markdowniks ning sinu Pythoni või Node'i skript salvestab selle failina.

## Mida sa ehitad

`save_page.py https://example.com/post` kirjutab Cove'i kausta faili `Clippings/<page title>.md`: pealkirja, aadressi ning artikli pealkirjad, lõigud, loendid, lingid ja koodi.

Skripti käivitamiseks otse Safari laienduste menüüst või iOS-i jagamislehelt ilma otseteeta vaata [Skriptide käivitamine Safarist ja jagamislehelt](safari-and-share.md). Allpool on otsetee meetod puhuks, kui soovid, et `web.evaluate` laeks lingi taustal alla.

## Mida sa vajad

- Cove iPhone'is või iPadis ja võrguühendus.
- Lubasid pole vaja.

## Lehe skript

`web.evaluate` käivitab JavaScripti laaditud lehe sees asünkroonse funktsiooni kehana ja tagastab selle, mille see `return`-ib. Salvesta see nimega `Scripts/page-to-markdown.js`; nii Pythoni kui ka Node'i skript kasutavad seda.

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

See on meelega lühike. Lehed, mis ehitavad end JavaScriptiga, võivad vajada parameetrit `wait_for` (Python) või `waitFor` (Node): CSS-selektorit, mida enne skripti käivitamist oodata.

<a id="in-python"></a>

## Skript Pythonis

Salvesta see nimega `Scripts/save_page.py`.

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

Leht võetakse järjekorras: esimene argument, otsetee sisend või ekraanil olev küsimus. `ui.prompt` tagastab `None`, kui puudutad nuppu Tühista.

Kui eelistad Pythoni enda tööriistu, tagastab `cove.web.get_html(url=...)` lehe HTML-i pärast JavaScripti käivitumist ning eelinstallitud Beautiful Soup suudab selle osadeks võtta.

<a id="in-node"></a>

## Skript Node'is

Salvesta see nimega `Scripts/save-page.mjs`.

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

## Käivitamine

Cove'i terminalis, Cove'i kaustast:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Või ava skript ja puuduta nuppu Run: see küsib aadressi.

## Safari jagamismenüüst

Otsetee võib asuda jagamismenüüs ja anda lehe sinu skriptile edasi:

1. Loo rakenduses Otseteed uus otsetee. Lülita selle üksikasjades sisse **Kuva jagamislehel** ja luba sel URL-e vastu võtta.
2. Lisa Cove'i toiming **Run Shell Command**. Käsk: `python3 Scripts/save_page.py`. Sisend: otsetee sisend.
3. Soovi korral lisa Show Result, et näha salvestatud faili teed.

Puuduta Safaris nuppu Jaga ja vali otsetee. Käsk käivitub Cove'i kaustas ilma Cove'i avamata. Skript loeb aadressi funktsiooniga `shortcuts.getInput()` ja tagastab tee funktsiooniga `shortcuts.set_output()`. Lähemalt vaata [Skriptide käivitamine otseteede kaudu](shortcuts.md).

Jagamismenüüst käivitades pole skriptil akent, seega ebaõnnestuks `ui.prompt` veaga `needs-foreground`. Selleni jõutakse ainult siis, kui aadressi ei saabunud.

## Koopia hoidmine mujal

Kui käivitad skripti Cove'is, saad faili ka välja pakkuda:

- `cove.data.file_export.save(path=str(path))` võimaldab salvestada koopia ükskõik kuhu rakenduses Failid.
- `cove.device.share_sheet.share(paths=[str(path)])` avab jagamislehe (Märkmed, Mail, AirDrop).

Mõlemad nõuavad, et Cove oleks ekraanil avatud, ja tagastavad nende sulgemisel `None`.

## Mis võib valesti minna

- `timeout`: leht ei laadinud õigeks ajaks. Suurenda parameetrit `timeout` (kuni 290 sekundit) või kontrolli võrguühendust.
- `busy`: korraga laadib üle nelja `web.*` lehe. Oota ja proovi uuesti.
- `invalid-input`: aadress ei ole http- ega https-link.
- Markdown on tühi või sisaldab menüüsid: leht hoiab oma teksti väljaspool elemente `article` ja `main`. Muuda lehe skripti esimene rida sobivaks CSS-selektoriks.

## Järgmised sammud

- Lühem näide: `web_summary.mjs` Cove'i näidete kaustas `cove-sdk` hangib lehe pealkirja ja teksti funktsiooniga `web.evaluate` ning teeb sellest seadmes kokkuvõtte.
- Tee lehest hoopis pilt: [web.screenshot](../reference/web.md#web.screenshot).
- Tee salvestatud tekstist seadmes kokkuvõte: [Lõikelaua kokkuvõtte tegemine](summarize-clipboard.md).

# Tallenna verkkosivu Markdownina

`web.evaluate` lataa sivun taustalla ja suorittaa siinä JavaScriptisi; pieni skripti muuntaa artikkelin Markdowniksi, ja Python- tai Node-skriptisi tallentaa sen tiedostoksi.

## Mitä rakennat

`save_page.py https://example.com/post` kirjoittaa tiedoston `Clippings/<page title>.md` Cove-kansioon: otsikon, osoitteen sekä artikkelin otsikot, kappaleet, listat, linkit ja koodin.

Jos haluat suorittaa skriptin suoraan Safarin laajennusvalikosta tai iOS:n jakovalikosta ilman pikakomentoa, katso [Suorita skriptejä Safarista ja jakovalikosta](safari-and-share.md). Alla on pikakomentotapa, kun haluat `web.evaluate`-funktion hakevan linkin taustalla.

## Mitä tarvitset

- Cove iPhonessa tai iPadissa sekä verkkoyhteys.
- Ei käyttöoikeuksia.

## Sivuskripti

`web.evaluate` suorittaa JavaScriptin asynkronisen funktion runkona ladatulla sivulla ja palauttaa sen, minkä se `return`-lauseella palauttaa. Tallenna tämä nimellä `Scripts/page-to-markdown.js`; sekä Python- että Node-skripti käyttävät sitä.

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

Se on tarkoituksella lyhyt. Sivut, jotka rakentavat itsensä JavaScriptillä, saattavat tarvita `wait_for`-parametrin (Python) tai `waitFor`-parametrin (Node): CSS-valitsimen, jota odotetaan ennen skriptin suorittamista.

<a id="in-python"></a>

## Skripti Pythonilla

Tallenna se nimellä `Scripts/save_page.py`.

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

Sivu saadaan järjestyksessä: ensimmäisestä argumentista, pikakomennon syötteestä tai näytöllä olevasta kysymyksestä. `ui.prompt` palauttaa `None`, kun napautat Kumoa.

Jos käytät mieluummin Pythonin omia työkaluja, `cove.web.get_html(url=...)` palauttaa sivun HTML:n sen jälkeen, kun sen JavaScript on suoritettu, ja esiasennettu Beautiful Soup osaa purkaa sen.

<a id="in-node"></a>

## Skripti Nodella

Tallenna se nimellä `Scripts/save-page.mjs`.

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

## Suorita se

Coven päätteessä, Cove-kansiosta:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Tai avaa skripti ja napauta Suorita: se kysyy osoitetta.

## Safarin jakovalikosta

Pikakomento voi olla jakovalikossa ja välittää sivun skriptillesi:

1. Luo Pikakomennot-apissa uusi pikakomento. Ota sen tiedoissa käyttöön **Näytä jakovalikossa** ja salli sen vastaanottaa verkko-osoitteita.
2. Lisää Coven **Suorita komentotulkkikomento** -toiminto. Komento: `python3 Scripts/save_page.py`. Syöte: Pikakomennon syöte.
3. Lisää halutessasi Näytä tulos, jotta näet tallennetun tiedoston polun.

Napauta Safarissa Jaa ja valitse pikakomento. Komento suoritetaan Cove-kansiossa avaamatta Covea. Skripti lukee osoitteen funktiolla `shortcuts.getInput()` ja palauttaa polun funktiolla `shortcuts.set_output()`. Lisätietoja kohdassa [Suorita skriptejä Pikakomennoista](shortcuts.md).

Jakovalikosta käynnistettäessä skriptillä ei ole ikkunaa, joten `ui.prompt` epäonnistuisi virheellä `needs-foreground`. Siihen päädytään vain, jos osoitetta ei tullut.

## Säilytä kopio muualla

Kun suoritat sen Covessa, voit myös tarjota tiedoston:

- `cove.data.file_export.save(path=str(path))` antaa sinun tallentaa kopion minne tahansa Tiedostot-appiin.
- `cove.device.share_sheet.share(paths=[str(path)])` avaa jakovalikon (Muistiinpanot, Mail, AirDrop).

Molemmat vaativat, että Cove on auki näytöllä, ja palauttavat `None`, kun suljet ne.

## Mikä voi mennä pieleen

- `timeout`: sivu ei latautunut ajoissa. Nosta `timeout`-arvoa (enintään 290 sekuntia) tai tarkista verkko.
- `busy`: yli neljä `web.*`-sivua latautuu samanaikaisesti. Odota ja yritä uudelleen.
- `invalid-input`: osoite ei ole http- tai https-linkki.
- Markdown on tyhjä tai sisältää valikoita: sivu pitää tekstinsä `article`- ja `main`-elementtien ulkopuolella. Vaihda sivuskriptin ensimmäiselle riville oikea CSS-valitsin.

## Seuraavat vaiheet

- Lyhyempi esimerkki: `web_summary.mjs` Coven Esimerkkien `cove-sdk`-kansiossa hakee sivun otsikon ja tekstin funktiolla `web.evaluate` ja tekee siitä tiivistelmän laitteessa.
- Ota sen sijaan kuva sivusta: [web.screenshot](../reference/web.md#web.screenshot).
- Tee tiivistelmä tallennetusta tekstistä laitteessa: [Tee tiivistelmä leikepöydästä](summarize-clipboard.md).

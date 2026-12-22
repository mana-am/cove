# Tinklalapio išsaugojimas kaip Markdown

`web.evaluate` fone įkelia puslapį ir jame paleidžia jūsų JavaScript kodą; nedidelis ten esantis scenarijus paverčia straipsnį į Markdown, o jūsų Python arba Node scenarijus išsaugo jį kaip failą.

## Ką sukursite

`save_page.py https://example.com/post` įrašo `Clippings/<page title>.md` į Cove aplanką: pavadinimą, adresą ir straipsnio antraštes, pastraipas, sąrašus, nuorodas bei kodą.

Norėdami paleisti scenarijų tiesiogiai iš Safari plėtinių meniu arba iOS bendrinimo lapo be sparčiosios komandos, žr. [Scenarijų paleidimas iš Safari ir bendrinimo lapo](safari-and-share.md). Žemiau pateiktas būdas su sparčiąja komanda, kai norite, kad `web.evaluate` atsiųstų nuorodą fone.

## Ko jums reikės

- Cove programos iPhone arba iPad įrenginyje ir interneto ryšio.
- Jokių papildomų leidimų.

## Puslapio scenarijus

`web.evaluate` paleidžia JavaScript kaip asinchroninės funkcijos turinį įkeltame puslapyje ir grąžina tai, ką ji `return`ina. Išsaugokite tai kaip `Scripts/page-to-markdown.js`; šį failą naudos tiek Python, tiek Node scenarijai.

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

Jis tyčia trumpas. Puslapiams, kurie susikuria naudojant JavaScript, gali prireikti `wait_for` (Python) arba `waitFor` (Node): CSS selektoriaus, kurio reikia palaukti prieš paleidžiant scenarijų.

<a id="in-python"></a>

## Scenarijus Python kalba

Išsaugokite jį kaip `Scripts/save_page.py`.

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

Puslapis gaunamas tokia tvarka: iš pirmojo argumento, iš sparčiosios komandos įvesties arba iš klausimo ekrane. Bakstelėjus Atšaukti, `ui.prompt` grąžina `None`.

Jei labiau mėgstate pačios Python įrankius, `cove.web.get_html(url=...)` grąžina puslapio HTML po to, kai suveikė jo JavaScript, o Beautiful Soup (jau įdiegta) gali jį išnagrinėti.

<a id="in-node"></a>

## Scenarijus Node aplinkoje

Išsaugokite jį kaip `Scripts/save-page.mjs`.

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

## Paleiskite

Cove terminale, iš Cove aplanko:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Arba atidarykite scenarijų ir bakstelėkite Vykdyti: programa paprašys įvesti adresą.

## Iš Safari bendrinimo meniu

Sparčioji komanda gali būti bendrinimo meniu ir perduoti puslapį jūsų scenarijui:

1. Programoje Sparčiosios komandos sukurkite naują sparčiąją komandą. Jos išsamioje informacijoje įjunkite **Rodyti bendrinimo lape** ir leiskite jai gauti URL.
2. Pridėkite Cove veiksmą **Run Shell Command**. Komanda: `python3 Scripts/save_page.py`. Įvestis: sparčiosios komandos įvestis.
3. Pasirinktinai pridėkite Rodyti rezultatą, kad matytumėte išsaugoto failo kelią.

Programoje Safari bakstelėkite Bendrinti ir pasirinkite sparčiąją komandą. Komanda paleidžiama Cove aplanke neatidarant pačios Cove. Scenarijus nuskaito adresą per `shortcuts.getInput()` ir grąžina kelią per `shortcuts.set_output()`. Daugiau informacijos rasite [Scenarijų paleidimas iš Sparčiųjų komandų](shortcuts.md).

Paleistas iš bendrinimo meniu, scenarijus neturi lango, todėl `ui.prompt` nepavyktų ir grąžintų `needs-foreground`. Tai pasiekiama tik tada, kai nebuvo gautas joks adresas.

## Išsaugokite kopiją kitur

Kai paleidžiate scenarijų Cove programoje, taip pat galite pasiūlyti išsaugoti failą:

- `cove.data.file_export.save(path=str(path))` leidžia išsaugoti kopiją bet kur programoje Failai.
- `cove.device.share_sheet.share(paths=[str(path)])` atidaro bendrinimo lapą (Užrašai, Paštas, AirDrop).

Abiem atvejais Cove turi būti atidaryta ekrane, o uždarius langą grąžinama `None`.

## Kas gali nepavykti

- `timeout`: puslapis neįsikėlė laiku. Padidinkite `timeout` (iki 290 sekundžių) arba patikrinkite tinklo ryšį.
- `busy`: vienu metu įkeliami daugiau nei keturi `web.*` puslapiai. Palaukite ir bandykite dar kartą.
- `invalid-input`: adresas nėra http arba https nuoroda.
- Markdown yra tuščias arba jame yra meniu: puslapis laiko savo tekstą už `article` ir `main` ribų. Pakeiskite pirmąją puslapio scenarijaus eilutę į tinkamą CSS selektorių.

## Kiti žingsniai

- Trumpesnis pavyzdys: `web_summary.mjs` failas `cove-sdk` aplanke tarp Cove pavyzdžių gauna puslapio pavadinimą bei tekstą su `web.evaluate` ir apibendrina jį įrenginyje.
- Vietoj to padarykite puslapio nuotrauką: [web.screenshot](../reference/web.md#web.screenshot).
- Apibendrinkite išsaugotą tekstą įrenginyje: [Iškarpinės turinio apibendrinimas](summarize-clipboard.md).

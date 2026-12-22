# Gorde web-orri bat Markdown gisa

`web.evaluate`-k orri bat kargatzen du bistatik kanpo eta zure JavaScript-a exekutatzen du bertan; script txiki batek artikulua Markdown bihurtzen du, eta zure Python edo Node script-ak fitxategi gisa gordetzen du.

## Zer eraikiko duzun

`save_page.py https://example.com/post`-ek `Clippings/<page title>.md` idazten du Cove-ren karpetan: izenburua, helbidea eta artikuluaren goiburuak, paragrafoak, zerrendak, estekak eta kodea.

Script bat zuzenean Safari-ren hedapen-menutik edo iOS-eko partekatze-orritik lasterbiderik gabe exekutatzeko, ikusi [Exekutatu script-ak Safari-tik eta partekatze-orritik](safari-and-share.md). Behean duzu lasterbidearen bidea `web.evaluate`-k esteka bat atzeko planoan eskuratzea nahi duzunean.

## Zer behar duzun

- Cove iPhone edo iPad-en, eta sarea.
- Baimenik ez.

## Orriaren script-a

`web.evaluate`-k JavaScript-a funtzio asinkrono baten gorputz gisa exekutatzen du kargatutako orriaren barruan, eta `return` bidez itzultzen duena itzultzen du. Gorde hau `Scripts/page-to-markdown.js` gisa; Python eta Node script-ek biak erabiltzen dute.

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

Laburra da nahita. JavaScript-ekin eraikitzen diren orriek `wait_for` (Python) edo `waitFor` (Node) behar izan dezakete: script-a exekutatu aurretik itxaron beharreko CSS hautatzaile bat.

<a id="in-python"></a>

## Script-a Python-en

Gorde `Scripts/save_page.py` gisa.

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

Orria ordena honetan dator: lehenengo argumentua, lasterbide baten sarrera edo pantailako galdera bat. `ui.prompt`-ek `None` itzultzen du Utzi sakatzen duzunean.

Python-en berezko tresnak nahiago badituzu, `cove.web.get_html(url=...)`-ek orriaren HTML-a itzultzen du bere JavaScript-a exekutatu ondoren, eta Beautiful Soup-ek (aurrez instalatuta) zatitu dezake.

<a id="in-node"></a>

## Script-a Node-n

Gorde `Scripts/save-page.mjs` gisa.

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

## Exekutatu

Cove-ren terminalean, Cove-ren karpetatik:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Edo ireki script-a eta sakatu Exekutatu: helbidea eskatuko dizu.

## Safari-ren partekatze-menutik

Lasterbide bat partekatze-menuan egon daiteke eta orria zure script-ari pasa diezaioke:

1. Lasterbideak app-ean, sortu lasterbide berri bat. Bere xehetasunetan, aktibatu **Erakutsi partekatze-orrian** eta utzi URL-ak jasotzen.
2. Gehitu Cove-ren **Run Shell Command** ekintza. Komandoa: `python3 Scripts/save_page.py`. Sarrera: Lasterbidearen sarrera.
3. Aukeran, gehitu Erakutsi emaitza, gordetako fitxategiaren bidea ikusteko.

Safari-n, sakatu Partekatu eta aukeratu lasterbidea. Komandoa Cove-ren karpetan exekutatzen da Cove ireki gabe. Script-ak helbidea `shortcuts.getInput()` bidez irakurtzen du eta bidea `shortcuts.set_output()` bidez itzultzen du. Gehiago jakiteko: [Exekutatu script-ak Lasterbideak-etik](shortcuts.md).

Partekatze-menutik script-ak ez du leihorik, beraz `ui.prompt`-ek huts egingo luke `needs-foreground` errorearekin. Helbiderik iritsi ez denean bakarrik iristen da bertara.

## Gorde kopia bat beste nonbait

Cove-n exekutatzen duzunean, fitxategia ere eskain dezakezu:

- `cove.data.file_export.save(path=str(path))`-ek kopia bat Fitxategiak app-eko edozein lekutan gordetzeko aukera ematen dizu.
- `cove.device.share_sheet.share(paths=[str(path)])`-ek partekatze-orria irekitzen du (Oharrak, Mail, AirDrop).

Biek Cove pantailan irekita egotea behar dute eta `None` itzultzen dute ixten dituzunean.

## Zer atera daiteke gaizki

- `timeout`: orria ez da garaiz kargatu. Handitu `timeout` (290 segundora arte) edo egiaztatu sarea.
- `busy`: lau `web.*` orri baino gehiago ari dira aldi berean kargatzen. Itxaron eta saiatu berriro.
- `invalid-input`: helbidea ez da http edo https esteka bat.
- Markdown-a hutsik dago edo menuak ditu: orriak bere testua `article` eta `main`-etik kanpo gordetzen du. Aldatu orriaren script-eko lehen lerroa CSS hautatzaile egokira.

## Hurrengo urratsak

- Adibide laburrago bat: Cove-ren Adibideetako `cove-sdk` karpetako `web_summary.mjs`-k orri baten izenburua eta testua eskuratzen ditu `web.evaluate` erabiliz eta gailuan laburbiltzen du.
- Atera orri baten argazkia horren ordez: [web.screenshot](../reference/web.md#web.screenshot).
- Laburbildu gordetako testua gailuan: [Laburbildu arbela](summarize-clipboard.md).

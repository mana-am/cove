# Ruaj një faqe uebi si Markdown

`web.evaluate` ngarkon një faqe në sfond dhe ekzekuton JavaScript-in tënd brenda saj; një skript i vogël aty e kthen artikullin në Markdown, dhe skripti yt Python ose Node e ruan atë si skedar.

## Çfarë ndërton

`save_page.py https://example.com/post` shkruan `Clippings/<page title>.md` në dosjen e Cove: titullin, adresën dhe titujt, paragrafët, listat, lidhjet dhe kodin e artikullit.

Për të ekzekutuar një skript drejtpërdrejt nga menyja e shtesave të Safari ose fleta e ndarjes së iOS pa një shkurtore, shiko [Ekzekuto skripte nga Safari dhe Fleta e Ndarjes](safari-and-share.md). Më poshtë është mënyra me shkurtore kur dëshiron që `web.evaluate` të marrë një lidhje në sfond.

## Çfarë të duhet

- Cove në iPhone ose iPad, dhe rrjeti.
- Pa leje të veçanta.

## Skripti i faqes

`web.evaluate` ekzekuton JavaScript si trup i një funksioni async brenda faqes së ngarkuar dhe kthen atë që ai `return`. Ruaje këtë si `Scripts/page-to-markdown.js`; si skripti Python ashtu edhe ai Node e përdorin atë.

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

Është i shkurtër me qëllim. Faqet që ndërtohen vetë me JavaScript mund të kenë nevojë për `wait_for` (Python) ose `waitFor` (Node): një përzgjedhës CSS për të pritur para se të ekzekutohet skripti.

<a id="in-python"></a>

## Skripti në Python

Ruaje si `Scripts/save_page.py`.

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

Faqja vjen, me radhë, nga: argumenti i parë, hyrja e një shkurtoreje ose një pyetje në ekran. `ui.prompt` kthen `None` kur prek Anulo.

Nëse preferon mjetet e veta të Python, `cove.web.get_html(url=...)` kthen HTML-në e faqes pasi të ketë ekzekutuar JavaScript-i i saj, dhe Beautiful Soup (i parainstaluar) mund ta zbërthejë atë.

<a id="in-node"></a>

## Skripti në Node

Ruaje si `Scripts/save-page.mjs`.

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

## Ekzekutoje

Në terminalin e Cove, nga dosja e Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Ose hap skriptin dhe prek Run: do të të kërkojë adresën.

## Nga menyja e ndarjes e Safari

Një shkurtore mund të qëndrojë në menynë e ndarjes dhe t'ia kalojë faqen skriptit tënd:

1. Te Shkurtoret, krijo një shkurtore të re. Te detajet e saj, aktivizo **Shfaq në fletën e ndarjes** dhe lejoje të marrë URL.
2. Shto veprimin **Run Shell Command** të Cove. Komanda: `python3 Scripts/save_page.py`. Hyrja: Hyrja e shkurtores.
3. Sipas dëshirës shto Shfaq rezultatin, për të parë shtegun e skedarit të ruajtur.

Në Safari, prek Ndaj dhe zgjidh shkurtoren. Komanda ekzekutohet në dosjen e Cove pa hapur Cove. Skripti lexon adresën me `shortcuts.getInput()` dhe kthen shtegun me `shortcuts.set_output()`. Më shumë te [Ekzekuto skripte nga Shkurtoret](shortcuts.md).

Nga menyja e ndarjes skripti nuk ka dritare, kështu që `ui.prompt` do të dështonte me `needs-foreground`. Ai arrihet vetëm kur nuk ka hyrë asnjë adresë.

## Mbaj një kopje diku tjetër

Kur e ekzekuton në Cove, mund ta ofrosh edhe skedarin:

- `cove.data.file_export.save(path=str(path))` të lejon të ruash një kopje kudo në aplikacionin Skedarët.
- `cove.device.share_sheet.share(paths=[str(path)])` hap fletën e ndarjes (Shënimet, Mail, AirDrop).

Të dyja kërkojnë që Cove të jetë i hapur në ekran dhe kthejnë `None` kur i mbyll.

## Çfarë mund të shkojë keq

- `timeout`: faqja nuk u ngarkua në kohë. Rrit `timeout` (deri në 290 sekonda) ose kontrollo rrjetin.
- `busy`: më shumë se katër faqe `web.*` po ngarkohen njëherësh. Prit dhe provo përsëri.
- `invalid-input`: adresa nuk është një lidhje http ose https.
- Markdown-i është bosh ose ka meny brenda: faqja e mban tekstin e saj jashtë `article` dhe `main`. Ndrysho rreshtin e parë të skriptit të faqes me përzgjedhësin e duhur CSS.

## Hapat e ardhshëm

- Një shembull më i shkurtër: `web_summary.mjs` në dosjen `cove-sdk` të Shembujve të Cove merr titullin dhe tekstin e një faqeje me `web.evaluate` dhe e përmbledh në pajisje.
- Bëj një fotografi të një faqeje në vend të kësaj: [web.screenshot](../reference/web.md#web.screenshot).
- Përmblidh tekstin e ruajtur në pajisje: [Përmblidh kujtesën e përkohshme](summarize-clipboard.md).

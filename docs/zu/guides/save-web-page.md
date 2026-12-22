# Londoloza ikhasi lewebhu njenge-Markdown

`web.evaluate` ilayisha ikhasi ngaphandle kokulibona bese isebenzisa i-JavaScript yakho kulo; iskripthi esincane lapho siguqula isihloko sibe yi-Markdown, bese iskripthi sakho se-Python noma se-Node sisilondoloza njengefayela.

## Okwakhayo

`save_page.py https://example.com/post` ibhala i-`Clippings/<page title>.md` kufolda ye-Cove: isihloko, ikheli kanye nezihloko zendaba, izigaba, uhlu, izixhumanisi nekhodi.

Ukuze usebenzise iskripthi ngqo kusuka kumenyu yezandiso ye-Safari noma kwishidi lokwabelana le-iOS ngaphandle kwesinqamuleli, bheka [Sebenzisa izikripthi kusuka ku-Safari naku-Share Sheet](safari-and-share.md). Ngezansi kukhona indlela yesinqamuleli uma ufuna i-`web.evaluate` ilande isixhumanisi ngemuva.

## Okudingayo

- I-Cove ku-iPhone noma ku-iPad, kanye nenethiwekhi.
- Azikho izimvume ezidingekayo.

## Iskripthi sekhasi

`web.evaluate` isebenzisa i-JavaScript njengomzimba womsebenzi we-async ngaphakathi kwekhasi elilayishiwe, futhi ibuyisela lokho eku-`return`ayo. Londoloza lokhu njenge-`Scripts/page-to-markdown.js`; izikripthi ze-Python ne-Node zombili ziyasisebenzisa.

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

Kufushane ngamabomu. Amakhasi azakhela wona nge-JavaScript angadinga i-`wait_for` (Python) noma i-`waitFor` (Node): isikhethi se-CSS okufanele silindwe ngaphambi kokuba iskripthi sisebenze.

<a id="in-python"></a>

## Iskripthi ku-Python

Silondoloze njenge-`Scripts/save_page.py`.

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

Ikhasi livela, ngokulandelana: ku-argument yokuqala, okokufaka kwesinqamuleli, noma umbuzo osesikrinini. `ui.prompt` ibuyisela i-`None` uma uthepha u-Khansela.

Uma ukhetha amathuluzi e-Python uqobo, `cove.web.get_html(url=...)` ibuyisela i-HTML yekhasi ngemuva kokuba i-JavaScript yalo isebenzile, futhi i-Beautiful Soup (efakwe ngaphambilini) ingayihlukanisa.

<a id="in-node"></a>

## Iskripthi ku-Node

Silondoloze njenge-`Scripts/save-page.mjs`.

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

## Sisebenzise

Kutheminali ye-Cove, kusuka kufolda ye-Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Noma vula iskripthi bese uthepha u-Run: sizokubuza ikheli.

## Kusuka kumenyu yokwabelana ye-Safari

Isinqamuleli singahlala kumenyu yokwabelana bese sinikeza ikhasi kuskripthi sakho:

1. Ku-Shortcuts, yenza isinqamuleli esisha. Kumininingwane yaso, vula i-**Show in Share Sheet** bese usivumela ukuthi samukele ama-URL.
2. Engeza isenzo se-Cove esithi **Run Shell Command**. Umyalo: `python3 Scripts/save_page.py`. Okokufaka: Shortcut Input.
3. Ngokuzithandela engeza u-Show Result, ukuze ubone indlela yefayela elilondoloziwe.

Ku-Safari, thepha u-Share bese ukhetha isinqamuleli. Umyalo usebenza kufolda ye-Cove ngaphandle kokuvula i-Cove. Iskripthi sifunda ikheli nge-`shortcuts.getInput()` bese sibuyisela indlela nge-`shortcuts.set_output()`. Okuningi ku-[Sebenzisa izikripthi kusuka ku-Shortcuts](shortcuts.md).

Kusuka kumenyu yokwabelana iskripthi asinawindi, ngakho-ke i-`ui.prompt` izohluleka nge-`needs-foreground`. Kufinyelelwa kuyo kuphela uma kungekho kheli elifikile.

## Gcina ikhophi kwenye indawo

Uma uyisebenzisa ku-Cove, unganikeza futhi ifayela:

- `cove.data.file_export.save(path=str(path))` ikuvumela ukuthi ulondoloze ikhophi noma kuphi kuhlelo lokusebenza lwe-Files.
- `cove.device.share_sheet.share(paths=[str(path)])` ivula ishidi lokwabelana (Notes, Mail, AirDrop).

Zombili zidinga i-Cove ivuleke esikrinini futhi zibuyisela i-`None` uma uzivala.

## Okungahamba kabi

- `timeout`: ikhasi alilayishwanga ngesikhathi. Nyusa i-`timeout` (kufika kumasekhondi angu-290) noma uhlole inethiwekhi.
- `busy`: amakhasi angaphezu kwamane e-`web.*` alayisha ngesikhathi esisodwa. Linda bese uzama futhi.
- `invalid-input`: ikheli akusona isixhumanisi se-http noma se-https.
- I-Markdown ayinalutho noma inamamenyu kuyo: ikhasi ligcina umbhalo walo ngaphandle kwe-`article` ne-`main`. Shintsha umugqa wokuqala weskripthi sekhasi uye kusikhethi se-CSS esifanele.

## Izinyathelo ezilandelayo

- Isibonelo esifushane: `web_summary.mjs` kufolda ye-`cove-sdk` ye-Examples ye-Cove ithola isihloko sekhasi nombhalo nge-`web.evaluate` bese iyisishwankathela kudivayisi.
- Thatha isithombe sekhasi esikhundleni salokho: [web.screenshot](../reference/web.md#web.screenshot).
- Shwankathela umbhalo olondoloziwe kudivayisi: [Shwankathela i-clipboard](summarize-clipboard.md).

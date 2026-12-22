# Vista vefsíðu sem Markdown

`web.evaluate` hleður síðu í bakgrunni og keyrir JavaScript-kóðann þinn í henni; lítil skrifta þar breytir greininni í Markdown og Python- eða Node-skriftan þín vistar hana sem skrá.

## Það sem þú býrð til

`save_page.py https://example.com/post` skrifar `Clippings/<page title>.md` í möppu Cove: titilinn, veffangið og fyrirsagnir, málsgreinar, lista, tengla og kóða greinarinnar.

Til að keyra skriftu beint úr viðbótavalmynd Safari eða deilingarblaði iOS án flýtileiðar skaltu skoða [Keyra skriftur úr Safari og deilingarblaðinu](safari-and-share.md). Hér fyrir neðan er flýtileiðin þegar þú vilt að `web.evaluate` sæki tengil í bakgrunni.

## Það sem þú þarft

- Cove á iPhone eða iPad og nettengingu.
- Engar heimildir.

## Síðuskriftan

`web.evaluate` keyrir JavaScript sem meginmál ósamstillts falls (async function) inni á hlöðnu síðunni og skilar því sem það `return`ar. Vistaðu þetta sem `Scripts/page-to-markdown.js`; bæði Python- og Node-skriftan nota hana.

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

Hún er stutt viljandi. Síður sem byggja sig upp með JavaScript gætu þurft `wait_for` (Python) eða `waitFor` (Node): CSS-veljara sem beðið er eftir áður en skriftan keyrir.

<a id="in-python"></a>

## Skriftan í Python

Vistaðu hana sem `Scripts/save_page.py`.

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

Síðan kemur, í þessari röð, frá: fyrstu breytunni (argument), inntaki flýtileiðar eða spurningu á skjánum. `ui.prompt` skilar `None` þegar þú ýtir á Hætta við.

Ef þú kýst frekar eigin tól Python skilar `cove.web.get_html(url=...)` HTML-kóða síðunnar eftir að JavaScript hennar hefur keyrt, og Beautiful Soup (foruppsett) getur tekið hann í sundur.

<a id="in-node"></a>

## Skriftan í Node

Vistaðu hana sem `Scripts/save-page.mjs`.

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

## Keyra hana

Í útstöð Cove, úr möppu Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Eða opnaðu skriftuna og ýttu á Keyra: hún biður um veffangið.

## Úr deilingarvalmynd Safari

Flýtileið getur setið í deilingarvalmyndinni og sent síðuna til skriftunnar þinnar:

1. Í Flýtileiðum skaltu búa til nýja flýtileið. Í upplýsingum hennar skaltu kveikja á **Sýna á deilingarblaði** og leyfa henni að taka við vefslóðum.
2. Bættu við aðgerðinni **Run Shell Command** frá Cove. Skipun: `python3 Scripts/save_page.py`. Inntak: Shortcut Input.
3. Þú getur einnig bætt við Show Result til að sjá slóð vistuðu skráarinnar.

Í Safari skaltu ýta á Deila og velja flýtileiðina. Skipunin keyrir í möppu Cove án þess að opna Cove. Skriftan les veffangið með `shortcuts.getInput()` og skilar slóðinni með `shortcuts.set_output()`. Meira í [Keyra skriftur úr Flýtileiðum](shortcuts.md).

Úr deilingarvalmyndinni hefur skriftan engan glugga, svo `ui.prompt` myndi mistakast með `needs-foreground`. Þangað er aðeins farið þegar ekkert veffang barst.

## Geyma afrit annars staðar

Þegar þú keyrir hana í Cove geturðu einnig boðið upp á skrána:

- `cove.data.file_export.save(path=str(path))` gerir þér kleift að vista afrit hvar sem er í Skrár-appinu.
- `cove.device.share_sheet.share(paths=[str(path)])` opnar deilingarblaðið (Minnispunktar, Póstur, AirDrop).

Bæði þurfa að Cove sé opið á skjánum og skila `None` þegar þú lokar þeim.

## Hvað getur farið úrskeiðis

- `timeout`: síðan hlóðst ekki í tæka tíð. Hækkaðu `timeout` (allt að 290 sekúndur) eða athugaðu nettenginguna.
- `busy`: fleiri en fjórar `web.*` síður eru að hlaðast samtímis. Bíddu og reyndu aftur.
- `invalid-input`: veffangið er ekki http- eða https-tengill.
- Markdown-textinn er tómur eða inniheldur valmyndir: síðan geymir textann sinn utan `article` og `main`. Breyttu fyrstu línu síðuskriftunnar í réttan CSS-veljara.

## Næstu skref

- Styttra dæmi: `web_summary.mjs` í möppunni `cove-sdk` í dæmum Cove sækir titil og texta síðu með `web.evaluate` og tekur saman á tækinu.
- Taka mynd af síðu í staðinn: [web.screenshot](../reference/web.md#web.screenshot).
- Taka saman vistaða textann á tækinu: [Taka saman klemmuspjaldið](summarize-clipboard.md).

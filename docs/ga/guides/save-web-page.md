# Sábháil leathanach gréasáin mar Markdown

Lódálann `web.evaluate` leathanach as radharc agus ritheann sé do chuid JavaScript ann; tiontaíonn script bheag ansin an t-alt go Markdown, agus sábhálann do script Python nó Node mar chomhad é.

## An méid a thógann tú

Scríobhann `save_page.py https://example.com/post` `Clippings/<page title>.md` i bhfillteán Cove: an teideal, an seoladh agus ceannteidil, ailt, liostaí, naisc agus cód an ailt.

Chun script a rith go díreach ó roghchlár eisínteachta Safari nó ó bhileog comhroinnte iOS gan aicearra, féach [Rith scripteanna ó Safari agus ón mBileog Comhroinnte](safari-and-share.md). Seo thíos an bealach leis an aicearra nuair is mian leat go bhfaighidh `web.evaluate` nasc sa chúlra.

## An méid a theastaíonn uait

- Cove ar iPhone nó iPad, agus an líonra.
- Gan aon cheadanna.

## Script an leathanaigh

Ritheann `web.evaluate` JavaScript mar chorp feidhme aisioncronaí laistigh den leathanach lódáilte, agus filleann sé an méid a fhilleann sé le `return`. Sábháil seo mar `Scripts/page-to-markdown.js`; úsáideann an script Python agus an script Node araon í.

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

Tá sé gearr d'aon ghnó. D'fhéadfadh go mbeadh `wait_for` (Python) nó `waitFor` (Node) ag teastáil ó leathanaigh a thógann iad féin le JavaScript: roghnóir CSS le fanacht leis sula ritheann an script.

<a id="in-python"></a>

## An script i Python

Sábháil í mar `Scripts/save_page.py`.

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

Tagann an leathanach ó, san ord seo: an chéad argóint, ionchur aicearra, nó ceist ar an scáileán. Filleann `ui.prompt` `None` nuair a thapálann tú Cealaigh.

Más fearr leat uirlisí Python féin, filleann `cove.web.get_html(url=...)` HTML an leathanaigh tar éis dá chuid JavaScript rith, agus is féidir le Beautiful Soup (réamhshuiteáilte) é a bhriseadh síos.

<a id="in-node"></a>

## An script i Node

Sábháil í mar `Scripts/save-page.mjs`.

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

## Rith í

I dteirminéal Cove, ó fhillteán Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Nó oscail an script agus tapáil Rith: iarrann sí an seoladh.

## Ó roghchlár comhroinnte Safari

Is féidir le haicearra suí sa roghchlár comhroinnte agus an leathanach a sheoladh chuig do script:

1. In Aicearraí, déan aicearra nua. Ina shonraí, cuir **Taispeáin sa Bhileog Comhroinnte** ar siúl agus lig dó URLanna a fháil.
2. Cuir gníomh **Run Shell Command** Cove leis. Ordú: `python3 Scripts/save_page.py`. Ionchur: Ionchur Aicearra.
3. Más mian leat, cuir Taispeáin Toradh leis chun cosán an chomhaid shábháilte a fheiceáil.

I Safari, tapáil Comhroinn agus roghnaigh an t-aicearra. Ritheann an t-ordú i bhfillteán Cove gan Cove a oscailt. Léann an script an seoladh le `shortcuts.getInput()` agus filleann sí an cosán le `shortcuts.set_output()`. Tuilleadh in [Rith scripteanna ó Aicearraí](shortcuts.md).

Ón roghchlár comhroinnte níl aon fhuinneog ag an script, mar sin theipfeadh ar `ui.prompt` le `needs-foreground`. Ní shroichtear é ach nuair nach dtagann aon seoladh isteach.

## Coinnigh cóip in áit eile

Nuair a ritheann tú i Cove í, is féidir leat an comhad a thairiscint freisin:

- Ligeann `cove.data.file_export.save(path=str(path))` duit cóip a shábháil áit ar bith san aip Comhaid.
- Osclaíonn `cove.device.share_sheet.share(paths=[str(path)])` an bhileog comhroinnte (Nótaí, Ríomhphost, AirDrop).

Teastaíonn Cove oscailte ar an scáileán don dá cheann agus filleann siad `None` nuair a dhúnann tú iad.

## Cad is féidir a dhul amú

- `timeout`: níor lódáil an leathanach in am. Ardaigh `timeout` (suas le 290 soicind) nó seiceáil an líonra.
- `busy`: tá níos mó ná ceithre leathanach `web.*` ag lódáil ag an am céanna. Fan agus bain triail eile as.
- `invalid-input`: ní nasc http ná https é an seoladh.
- Tá an Markdown folamh nó tá roghchláir ann: coinníonn an leathanach a théacs lasmuigh de `article` agus `main`. Athraigh an chéad líne de script an leathanaigh go dtí an roghnóir CSS ceart.

## Na chéad chéimeanna eile

- Sampla níos giorra: faigheann `web_summary.mjs` i bhfillteán `cove-sdk` de Shamplaí Cove teideal agus téacs leathanaigh le `web.evaluate` agus déanann sé achoimre air ar an ngléas.
- Tóg pictiúr de leathanach ina ionad sin: [web.screenshot](../reference/web.md#web.screenshot).
- Déan achoimre ar an téacs sábháilte ar an ngléas: [Déan achoimre ar an ngearrthaisce](summarize-clipboard.md).

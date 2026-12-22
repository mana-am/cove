# Rith scripteanna ó Safari agus an Bhileog Chomhroinnte

Tagann dhá eisínteacht iOS le Cove: **eisínteacht Safari** (le haghaidh scripteanna úsáideora a athraíonn leathanaigh ghréasáin agus scripteanna Cove a oibríonn ar an leathanach reatha) agus **eisínteacht Chomhroinnte** (chun téacs, naisc, grianghraif agus comhaid a sheoladh ó aip ar bith chuig do chuid scripteanna).

## Cá bhfuil na scripteanna lonnaithe

Cuir do chuid scripteanna in dhá fhillteán ag barr fhillteán Cove (Ar Mo iPhone/iPad › Cove san aip Comhaid):

- `Safari Scripts`: scripteanna do Safari (scripteanna leathanaigh `*.user.js` agus scripteanna Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: scripteanna Cove a chuirtear ar fáil i mbileog chomhroinnte iOS.

Aon uair a fhágann tú Cove, cóipeálann Cove liosta na scripteanna agus na comhaid `*.user.js` chuig a chuid eisínteachtaí. Is féidir leat `Safari Scripts` a shioncronú láithreach freisin agus seiceáil cad a fheiceann an eisínteacht:

```python
import cove
print(cove.extension.safari.get_scripts())
```

```js
import { extension } from 'cove';
console.log(await extension.safari.getScripts());
```

```sh
cove call extension.safari.getScripts
```

## Scripteanna úsáideora Safari (`*.user.js`)

Ritheann comhad `.user.js` i `Safari Scripts` go díreach laistigh de Safari le gnáth-APIanna brabhsálaí.

- **Go huathoibríoch ar shuímh chomhoiriúnacha**: cuir ceanntásc `// ==UserScript==` leis le `@match` nó `@include` (chomh maith le `@exclude`, `@exclude-match`, `@run-at`, `@inject-into` más mian leat).
- **Ar éileamh ón roghchlár**: fág `@match` agus `@include` ar lár. Ní ritheann an script ach nuair a roghnaíonn tú í i roghchlár eisínteachta Safari, agus taispeántar cibé rud a dhéanann sí `return` air sa roghchlár.
- **Aistriú chuig Cove**: ní féidir le script leathanaigh APIanna gléis a úsáid go díreach, mar sin glaoigh ar cove.run('script.py', data) chun Cove a oscailt agus script Cove i `Safari Scripts` a rith leis an leathanach reatha agus do `data` breise.

Sábháil é seo mar `Safari Scripts/reading_mode.user.js`:

```js
// ==UserScript==
// @name        Reading mode
// @description Easier-to-read Wikipedia articles
// @match       *://*.wikipedia.org/wiki/*
// @exclude     *://*.wikipedia.org/wiki/Special:*
// @run-at      document-end
// ==/UserScript==

const style = document.createElement('style');
style.textContent = '#mw-content-text { font-size: 1.08em; line-height: 1.7; max-width: 42em; }';
document.head.append(style);

const button = document.createElement('button');
button.textContent = 'Save in Cove';
button.style.cssText = 'position:fixed;right:12px;bottom:16px;z-index:2147483647;padding:8px 12px;border-radius:10px;border:0;background:#0a84ff;color:#fff;font:14px -apple-system,sans-serif';
button.addEventListener('click', () => cove.run('save_from_safari.py', { from: 'reading mode' }));
document.body.append(button);
```

Cuir an eisínteacht ar siúl uair amháin i **Socruithe › Aipeanna › Safari › Eisínteachtaí › Cove**, agus ceadaigh í ar na suímh a theastaíonn uait.

## Rith script Cove ar leathanach reatha Safari

Taispeántar aon script `.py`, `.mjs`, `.js`, `.ts` nó `.sh` i `Safari Scripts` i roghchlár leathanaigh Safari › **Cove**. Nuair a roghnaíonn tú í, seoltar URL, teideal, téacs roghnaithe, gnáth-théacs agus HTML an leathanaigh (suas le 1 MB an ceann) chuig Cove agus ritear an script.

Léigh an leathanach le `extension.safari.getInput`, agus seol achoimre (chomh maith le JavaScript roghnach le rith ar ais sa leathanach nuair a fhilleann tú ar Safari) le `extension.safari.setResult`:

```python
from pathlib import Path
import cove

page = cove.extension.safari.get_input()
if page is None:
    print("Pick this script from Safari's page menu › Cove.")
else:
    out = Path(__file__).resolve().parents[1] / "Web Clips" / "latest.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['text']}\n")
    note = f"Saved {len(page['text'].split())} words to Web Clips/latest.md"
    cove.extension.safari.set_result(value=note, js="alert(result);")
```

```js
import { mkdirSync, writeFileSync } from 'node:fs';
import { extension } from 'cove';

const page = await extension.safari.getInput();
if (!page) {
  console.log("Pick this script from Safari's page menu › Cove.");
} else {
  const dir = new URL('../Web Clips/', import.meta.url);
  mkdirSync(dir, { recursive: true });
  writeFileSync(new URL('latest.md', dir), `# ${page.title}\n\n<${page.url}>\n\n${page.text}\n`);
  const note = `Saved ${page.text.split(/\s+/).length} words to Web Clips/latest.md`;
  await extension.safari.setResult({ value: note, js: 'alert(result);' });
}
```

## Láimhseáil míreanna comhroinnte ó aon aip (`Share Scripts`)

Cuir script i `Share Scripts` ag barr fhillteán Cove, ansin fág Cove uair amháin ionas go mbeidh a fhios ag an eisínteacht chomhroinnte fúithi.

1. In Grianghraif, Safari, Nótaí nó Comhaid, tapáil **Comhroinn** › **Cove** (faoi **Tuilleadh** an chéad uair) agus roghnaigh do script.
2. Sábhálann an bhileog chomhroinnte na míreanna agus deir sí leat Cove a oscailt (ní féidir le heisínteachtaí comhroinnte iOS aipeanna a athrú astu féin).
3. Oscail Cove: má tá sé faoi bhun 5 nóiméad, ritheann do script láithreach; idir 5 nóiméad agus 24 uair an chloig, fiafraíonn Cove díot ar dtús.

Léigh na míreanna comhroinnte le `extension.share.getInput`. Tá `type` (`"text"`, `"url"`, `"image"` nó `"file"`) ag gach mír. Cóipeáiltear íomhánna agus comhaid isteach i `~/Cove SDK/Shared`:

```python
import cove

items = cove.extension.share.get_input()
if items is None:
    print("Share text, links, photos or files to Cove and pick this script.")
else:
    for item in items:
        if item["type"] == "text":
            print("Text:", item["text"])
        elif item["type"] == "url":
            print("URL:", item["url"])
        else:
            print(item["type"], item["name"], "->", item["path"])
    cove.ui.toast(text=f"Received {len(items)} item(s)", style="success")
```

```js
import { extension, ui } from 'cove';

const items = await extension.share.getInput();
if (!items) {
  console.log('Share text, links, photos or files to Cove and pick this script.');
} else {
  for (const item of items) {
    if (item.type === 'text') console.log('Text:', item.text);
    else if (item.type === 'url') console.log('URL:', item.url);
    else console.log(item.type, item.name, '->', item.path);
  }
  await ui.toast({ text: `Received ${items.length} item(s)`, style: 'success' });
}
```

## Samplaí réamhdhéanta

Tagann samplaí iomlána le Cove in **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: athstíleálann sé ailt Wikipedia agus cuireann sé cnaipe Sábhála leis.
- `Safari Scripts/word_count.user.js`: comhaireann sé focail ar éileamh ó roghchlár eisínteachta Safari.
- `Safari Scripts/page_to_markdown.py`: sábhálann sé leathanach reatha Safari agus an roghnúchán mar Markdown agus taispeánann sé fógra ar ais in Safari.
- `Share Scripts/share_inbox.py`: cuireann sé téacs, naisc, grianghraif agus comhaid chomhroinnte le `Share Inbox/Share Inbox.md`.

Cóipeáil an dá fhillteán sin go barr fhillteán Cove agus fág Cove uair amháin chun iad a thriail. Sonraí iomlána: [extension.safari](../reference/extension.md#extension.safari.getInput) agus [extension.share](../reference/extension.md#extension.share.getInput).

# Keyra skriftur úr Safari og deiliblaðinu

Cove kemur með tveimur iOS-viðbótum: **Safari-viðbót** (fyrir notendaskriftur sem breyta vefsíðum og Cove-skriftur sem vinna með núverandi síðu) og **Deilingarviðbót** (til að senda texta, tengla, myndir og skrár úr hvaða appi sem er í skriftur þínar).

## Hvar skrifturnar eru geymdar

Settu skrifturnar þínar í tvær möppur efst í möppu Cove (Á iPhone/iPad › Cove í Skrár-appinu):

- `Safari Scripts`: skriftur fyrir Safari (`*.user.js` síðuskriftur og `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove-skriftur).
- `Share Scripts`: Cove-skriftur sem birtast í deiliblaði iOS.

Alltaf þegar þú ferð út úr Cove afritar Cove skriftulistann og `*.user.js` skrárnar í viðbæturnar sínar. Þú getur líka samstillt `Safari Scripts` strax og athugað hvað viðbótin sér:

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

## Notendaskriftur fyrir Safari (`*.user.js`)

Skrá með endingunni `.user.js` í `Safari Scripts` keyrir beint inni í Safari með stöðluðum vafra-API.

- **Sjálfvirkt á vefsvæðum sem passa**: bættu við `// ==UserScript==` haus með `@match` eða `@include` (ásamt valfrjálsum `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Eftir þörfum úr valmyndinni**: slepptu `@match` og `@include`. Skriftan keyrir þá aðeins þegar þú velur hana í viðbótavalmynd Safari og það sem hún skilar (`return`) birtist í valmyndinni.
- **Senda áfram í Cove**: síðuskrifta getur ekki notað tækja-API beint, svo kallaðu á cove.run('script.py', data) til að opna Cove og keyra Cove-skriftu í `Safari Scripts` með núverandi síðu og þínum auka `data`.

Vistaðu þetta sem `Safari Scripts/reading_mode.user.js`:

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

Kveiktu einu sinni á viðbótinni í **Stillingar › Öpp › Safari › Viðbætur › Cove** og leyfðu hana á þeim vefsvæðum sem þú vilt.

## Keyra Cove-skriftu á núverandi Safari-síðu

Allar `.py`, `.mjs`, `.js`, `.ts` eða `.sh` skriftur í `Safari Scripts` birtast í síðuvalmynd Safari › **Cove**. Þegar þú velur hana sendir hún vefslóð, titil, valinn texta, hreinan texta og HTML síðunnar (allt að 1 MB hvert) til Cove og keyrir skriftuna.

Lestu síðuna með `extension.safari.getInput` og sendu samantekt (ásamt valfrjálsum JavaScript-kóða til að keyra aftur á síðunni þegar þú snýrð aftur í Safari) með `extension.safari.setResult`:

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

## Vinna með deild atriði úr hvaða appi sem er (`Share Scripts`)

Settu skriftu í `Share Scripts` efst í möppu Cove og farðu svo einu sinni út úr Cove svo deilingarviðbótin læri um hana.

1. Í Myndum, Safari, Glósum eða Skrám skaltu ýta á **Deila** › **Cove** (undir **Meira** í fyrsta skipti) og velja skriftuna þína.
2. Deiliblaðið vistar atriðin og biður þig um að opna Cove (deilingarviðbætur í iOS geta ekki skipt um app sjálfar).
3. Opnaðu Cove: ef innan við 5 mínútur eru liðnar keyrir skriftan þín strax; á milli 5 mínútna og 24 klukkustunda spyr Cove fyrst.

Lestu deildu atriðin með `extension.share.getInput`. Hvert atriði hefur `type` (`"text"`, `"url"`, `"image"` eða `"file"`). Myndir og skrár eru afritaðar í `~/Cove SDK/Shared`:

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

## Tilbúin dæmi

Cove kemur með fullbúnum dæmum í **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: breytir útliti Wikipedia-greina og bætir við vistunarhnappi.
- `Safari Scripts/word_count.user.js`: telur orð eftir þörfum úr viðbótavalmynd Safari.
- `Safari Scripts/page_to_markdown.py`: vistar núverandi Safari-síðu og valinn texta sem Markdown og birtir tilkynningu aftur í Safari.
- `Share Scripts/share_inbox.py`: bætir deildum texta, tenglum, myndum og skrám við `Share Inbox/Share Inbox.md`.

Afritaðu þessar tvær möppur efst í möppu Cove og farðu einu sinni út úr Cove til að prófa þær. Nánari upplýsingar: [extension.safari](../reference/extension.md#extension.safari.getInput) og [extension.share](../reference/extension.md#extension.share.getInput).

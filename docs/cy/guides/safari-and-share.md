# Rhedeg sgriptiau o Safari a'r Dalen Rhannu

Mae Cove yn cynnwys dau estyniad iOS: **estyniad Safari** (ar gyfer sgriptiau defnyddiwr sy'n newid tudalennau we a sgriptiau Cove sy'n gweithio ar y dudalen bresennol) ac **estyniad Rhannu** (ar gyfer anfon testun, dolenni, lluniau a ffeiliau o unrhyw ap at eich sgriptiau).

## Ble mae'r sgriptiau yn byw

Rhowch eich sgriptiau mewn dwy ffolder ar frig ffolder Cove (Ar Fy iPhone/iPad › Cove yn yr ap Files):

- `Safari Scripts`: sgriptiau ar gyfer Safari (sgriptiau tudalen `*.user.js` a sgriptiau Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: sgriptiau Cove a gynigir yn nalen rhannu iOS.

Pryd bynnag y byddwch yn gadael Cove, mae Cove yn copïo'r rhestr sgriptiau a ffeiliau `*.user.js` i'w estyniadau. Gallwch hefyd gydweddu `Safari Scripts` ar unwaith a gwirio beth mae'r estyniad yn ei weld:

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

## Sgriptiau defnyddiwr Safari (`*.user.js`)

Mae ffeil `.user.js` yn `Safari Scripts` yn rhedeg yn uniongyrchol y tu mewn i Safari gydag APIs porwr safonol.

- **Yn awtomatig ar wefannau sy'n cyfateb**: ychwanegwch bennawd `// ==UserScript==` gyda `@match` neu `@include` (ynghyd â `@exclude`, `@exclude-match`, `@run-at`, `@inject-into` dewisol).
- **Ar alw o'r ddewislen**: gadewch `@match` a `@include` allan. Mae'r sgript yn rhedeg dim ond pan fyddwch yn ei dewis yn newislen estyniadau Safari, ac mae beth bynnag y mae'n ei `return` yn cael ei ddangos yn y ddewislen.
- **Trosglwyddo i Cove**: ni all sgript tudalen ddefnyddio APIs dyfais yn uniongyrchol, felly galwch cove.run('script.py', data) i agor Cove a rhedeg sgript Cove yn `Safari Scripts` gyda'r dudalen bresennol a'ch `data` ychwanegol.

Cadwch hwn fel `Safari Scripts/reading_mode.user.js`:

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

Trowch yr estyniad ymlaen unwaith yn **Settings › Apps › Safari › Extensions › Cove**, a chaniatewch ef ar y gwefannau rydych chi eu heisiau.

## Rhedeg sgript Cove ar y dudalen Safari bresennol

Mae unrhyw sgript `.py`, `.mjs`, `.js`, `.ts` neu `.sh` yn `Safari Scripts` yn ymddangos yn newislen tudalen Safari › **Cove**. Mae ei dewis yn anfon URL y dudalen, ei theitl, y testun a ddewiswyd, testun plaen a HTML (hyd at 1 MB yr un) i Cove ac yn rhedeg y sgript.

Darllenwch y dudalen gyda `extension.safari.getInput`, ac anfonwch grynodeb (ynghyd â JavaScript dewisol i'w redeg yn ôl yn y dudalen pan fyddwch yn dychwelyd i Safari) gyda `extension.safari.setResult`:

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

## Trin eitemau a rennir o unrhyw ap (`Share Scripts`)

Rhowch sgript yn `Share Scripts` ar frig ffolder Cove, yna gadewch Cove unwaith fel bod yr estyniad rhannu yn dysgu amdani.

1. Yn Photos, Safari, Notes neu Files, tapiwch **Share** › **Cove** (o dan **More** y tro cyntaf) a dewiswch eich sgript.
2. Mae'r ddalen rhannu yn cadw'r eitemau ac yn dweud wrthych am agor Cove (ni all estyniadau rhannu iOS newid apiau ar eu pen eu hunain).
3. Agorwch Cove: os bu'n llai na 5 munud, mae eich sgript yn rhedeg ar unwaith; rhwng 5 munud a 24 awr, mae Cove yn gofyn yn gyntaf.

Darllenwch yr eitemau a rennir gyda `extension.share.getInput`. Mae gan bob eitem `type` (`"text"`, `"url"`, `"image"` neu `"file"`). Mae lluniau a ffeiliau yn cael eu copïo i `~/Cove SDK/Shared`:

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

## Enghreifftiau parod

Mae Cove yn cynnwys enghreifftiau cyflawn yn **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: yn ail-steilio erthyglau Wikipedia ac yn ychwanegu botwm Cadw.
- `Safari Scripts/word_count.user.js`: yn cyfrif geiriau ar alw o ddewislen estyniadau Safari.
- `Safari Scripts/page_to_markdown.py`: yn cadw'r dudalen Safari bresennol a'r dewis fel Markdown ac yn dangos hysbysiad byr yn ôl yn Safari.
- `Share Scripts/share_inbox.py`: yn atodi testun, dolenni, lluniau a ffeiliau a rennir i `Share Inbox/Share Inbox.md`.

Copïwch y ddwy ffolder hynny i frig ffolder Cove a gadewch Cove unwaith i roi cynnig arnynt. Manylion llawn: [extension.safari](../reference/extension.md#extension.safari.getInput) ac [extension.share](../reference/extension.md#extension.share.getInput).

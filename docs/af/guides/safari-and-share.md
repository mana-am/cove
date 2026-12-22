# Voer skrifte uit vanaf Safari en die Deel-blad

Cove sluit twee iOS-uitbreidings in: 'n **Safari-uitbreiding** (vir gebruikerskrifte wat webblaaie verander en Cove-skrifte wat op die huidige bladsy werk) en 'n **Deel-uitbreiding** (om teks, skakels, foto's en lêers vanaf enige app na jou skrifte te stuur).

## Waar die skrifte woon

Plaas jou skrifte in twee vouers bo-aan Cove se vouer (Op My iPhone/iPad › Cove in die Lêers-app):

- `Safari Scripts`: skrifte vir Safari (`*.user.js`-bladsyskrifte en `.py`-, `.mjs`-, `.js`-, `.ts`-, `.sh`-Cove-skrifte).
- `Share Scripts`: Cove-skrifte wat in die iOS-deelblad aangebied word.

Elke keer as jy Cove verlaat, kopieer Cove die skriftelys en `*.user.js`-lêers na sy uitbreidings. Jy kan ook `Safari Scripts` dadelik sinchroniseer en kyk wat die uitbreiding sien:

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

## Safari-gebruikerskrifte (`*.user.js`)

'n `.user.js`-lêer in `Safari Scripts` loop direk binne Safari met standaard blaaier-API's.

- **Outomaties op ooreenstemmende werwe**: voeg 'n `// ==UserScript==`-opskrif by met `@match` of `@include` (plus opsionele `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Op aanvraag vanaf die kieslys**: laat `@match` en `@include` uit. Die skrif loop slegs wanneer jy dit in Safari se uitbreidingskieslys kies, en wat dit ook al `return`, word in die kieslys gewys.
- **Oorhandig aan Cove**: 'n bladsyskrif kan nie toestel-API's direk gebruik nie, so roep cove.run('script.py', data) aan om Cove oop te maak en 'n Cove-skrif in `Safari Scripts` met die huidige bladsy en jou ekstra `data` uit te voer.

Stoor dit as `Safari Scripts/reading_mode.user.js`:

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

Skakel die uitbreiding een keer aan in **Instellings › Apps › Safari › Uitbreidings › Cove**, en laat dit toe op die werwe wat jy wil hê.

## Voer 'n Cove-skrif op die huidige Safari-bladsy uit

Enige `.py`-, `.mjs`-, `.js`-, `.ts`- of `.sh`-skrif in `Safari Scripts` verskyn in Safari se bladsykieslys › **Cove**. As jy dit kies, word die bladsy se URL, titel, geselekteerde teks, gewone teks en HTML (tot 1 MB elk) na Cove gestuur en die skrif word uitgevoer.

Lees die bladsy met `extension.safari.getInput`, en stuur 'n opsomming (plus opsionele JavaScript om terug in die bladsy uit te voer wanneer jy na Safari terugkeer) met `extension.safari.setResult`:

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

## Hanteer gedeelde items vanaf enige app (`Share Scripts`)

Plaas 'n skrif in `Share Scripts` bo-aan Cove se vouer, en verlaat dan Cove een keer sodat die deel-uitbreiding daarvan weet.

1. Tik in Foto's, Safari, Notas of Lêers op **Deel** › **Cove** (die eerste keer onder **Meer**) en kies jou skrif.
2. Die deelblad stoor die items en sê om Cove oop te maak (iOS-deeluitbreidings kan nie self van app wissel nie).
3. Maak Cove oop: as dit minder as 5 minute was, loop jou skrif dadelik; tussen 5 minute en 24 uur vra Cove eers.

Lees die gedeelde items met `extension.share.getInput`. Elke item het `type` (`"text"`, `"url"`, `"image"` of `"file"`). Prente en lêers word na `~/Cove SDK/Shared` gekopieer:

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

## Klaargemaakte voorbeelde

Cove sluit volledige voorbeelde in by **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: herstyl Wikipedia-artikels en voeg 'n Stoor-knoppie by.
- `Safari Scripts/word_count.user.js`: tel woorde op aanvraag vanaf Safari se uitbreidingskieslys.
- `Safari Scripts/page_to_markdown.py`: stoor die huidige Safari-bladsy en seleksie as Markdown en wys 'n kennisgewing terug in Safari.
- `Share Scripts/share_inbox.py`: voeg gedeelde teks, skakels, foto's en lêers by `Share Inbox/Share Inbox.md` aan.

Kopieer daardie twee vouers na die bokant van Cove se vouer en verlaat Cove een keer om dit te probeer. Volledige besonderhede: [extension.safari](../reference/extension.md#extension.safari.getInput) en [extension.share](../reference/extension.md#extension.share.getInput).

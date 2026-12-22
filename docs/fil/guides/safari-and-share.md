# Magpatakbo ng mga script mula sa Safari at Share Sheet

May dalawang iOS extension ang Cove: isang **Safari extension** (para sa mga user script na nagbabago ng mga web page at mga Cove script na gumagana sa kasalukuyang page) at isang **Share extension** (para sa pagpapadala ng text, mga link, larawan at file mula sa anumang app papunta sa iyong mga script).

## Kung saan nakalagay ang mga script

Ilagay ang iyong mga script sa dalawang folder sa itaas ng folder ng Cove (Sa Aking iPhone/iPad › Cove sa Files app):

- `Safari Scripts`: mga script para sa Safari (`*.user.js` na mga page script at `.py`, `.mjs`, `.js`, `.ts`, `.sh` na mga Cove script).
- `Share Scripts`: mga Cove script na inaalok sa iOS share sheet.

Tuwing aalis ka sa Cove, kinokopya ng Cove ang listahan ng script at mga `*.user.js` file sa mga extension nito. Maaari mo ring i-sync ang `Safari Scripts` kaagad at tingnan kung ano ang nakikita ng extension:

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

## Mga Safari user script (`*.user.js`)

Direktang tumatakbo sa loob ng Safari ang isang `.user.js` file sa `Safari Scripts` gamit ang mga karaniwang browser API.

- **Awtomatiko sa mga tumutugmang site**: magdagdag ng `// ==UserScript==` header na may `@match` o `@include` (kasama ang opsyonal na `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **On demand mula sa menu**: alisin ang `@match` at `@include`. Tumatakbo lang ang script kapag pinili mo ito sa extension menu ng Safari, at ipinapakita sa menu ang anumang `return` nito.
- **Pagpapasa sa Cove**: hindi direktang magagamit ng isang page script ang mga device API, kaya tawagin ang cove.run('script.py', data) para buksan ang Cove at patakbuhin ang isang Cove script sa `Safari Scripts` kasama ang kasalukuyang page at ang iyong dagdag na `data`.

I-save ito bilang `Safari Scripts/reading_mode.user.js`:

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

I-on ang extension nang isang beses sa **Settings › Apps › Safari › Extensions › Cove**, at payagan ito sa mga site na gusto mo.

## Magpatakbo ng Cove script sa kasalukuyang Safari page

Lumalabas sa page menu ng Safari › **Cove** ang anumang `.py`, `.mjs`, `.js`, `.ts` o `.sh` script sa `Safari Scripts`. Kapag pinili ito, ipinapadala nito ang URL, pamagat, napiling text, plain text at HTML ng page (hanggang 1 MB bawat isa) sa Cove at pinapatakbo ang script.

Basahin ang page gamit ang `extension.safari.getInput`, at magpadala ng buod (kasama ang opsyonal na JavaScript na tatakbo pabalik sa page pagbalik mo sa Safari) gamit ang `extension.safari.setResult`:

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

## Humawak ng mga ibinahaging item mula sa anumang app (`Share Scripts`)

Maglagay ng script sa `Share Scripts` sa itaas ng folder ng Cove, pagkatapos ay umalis sa Cove nang isang beses para malaman ito ng share extension.

1. Sa Photos, Safari, Notes o Files, i-tap ang **Share** › **Cove** (sa ilalim ng **More** sa unang pagkakataon) at piliin ang iyong script.
2. Ise-save ng share sheet ang mga item at sasabihing buksan ang Cove (hindi kayang magpalit ng app nang mag-isa ang mga iOS share extension).
3. Buksan ang Cove: kung wala pang 5 minuto ang nakalipas, tatakbo kaagad ang iyong script; sa pagitan ng 5 minuto at 24 na oras, magtatanong muna ang Cove.

Basahin ang mga ibinahaging item gamit ang `extension.share.getInput`. Ang bawat item ay may `type` (`"text"`, `"url"`, `"image"` o `"file"`). Kinokopya ang mga larawan at file sa `~/Cove SDK/Shared`:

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

## Mga handa nang halimbawa

May kasamang mga kumpletong halimbawa ang Cove sa **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: binabago ang istilo ng mga artikulo sa Wikipedia at nagdaragdag ng Save button.
- `Safari Scripts/word_count.user.js`: nagbibilang ng mga salita on demand mula sa extension menu ng Safari.
- `Safari Scripts/page_to_markdown.py`: sine-save ang kasalukuyang Safari page at napiling text bilang Markdown at nagpapakita ng toast pabalik sa Safari.
- `Share Scripts/share_inbox.py`: idinaragdag ang ibinahaging text, mga link, larawan at file sa `Share Inbox/Share Inbox.md`.

Kopyahin ang dalawang folder na iyon sa itaas ng folder ng Cove at umalis sa Cove nang isang beses para subukan ang mga ito. Buong detalye: [extension.safari](../reference/extension.md#extension.safari.getInput) at [extension.share](../reference/extension.md#extension.share.getInput).

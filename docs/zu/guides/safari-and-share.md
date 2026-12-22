# Sebenzisa imibhalo kusuka ku-Safari naku-Share Sheet

I-Cove iza nezandiso ezimbili ze-iOS: **isandiso se-Safari** (semibhalo yabasebenzisi eshintsha amakhasi ewebhu nemibhalo ye-Cove esebenza ekhasini lamanje) kanye **nesandiso sokwabelana (Share extension)** (sokuthumela umbhalo, izixhumanisi, izithombe namafayela kusuka kunoma iyiphi i-app kuya emibhalweni yakho).

## Lapho imibhalo igcinwa khona

Beka imibhalo yakho kumafolda amabili phezulu kufolda ye-Cove (On My iPhone/iPad › Cove kuhlelo lokusebenza lwe-Files):

- `Safari Scripts`: imibhalo ye-Safari (imibhalo yamakhasi ye-`*.user.js` nemibhalo ye-Cove ye-`.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: imibhalo ye-Cove evela ku-share sheet ye-iOS.

Noma nini lapho uphuma ku-Cove, i-Cove ikopisha uhlu lwemibhalo namafayela e-`*.user.js` ezandisweni zayo. Ungakwazi futhi ukuvumelanisa i-`Safari Scripts` ngaso leso sikhathi futhi uhlole lokho isandiso esikubonayo:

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

## Imibhalo yabasebenzisi ye-Safari (`*.user.js`)

Ifayela le-`.user.js` eliku-`Safari Scripts` lisebenza ngqo ngaphakathi kwe-Safari ngama-API ajwayelekile esiphequluli.

- **Okuzenzakalelayo kumasayithi afanayo**: engeza isihloko se-`// ==UserScript==` nge-`@match` noma `@include` (kanye nokungakhethwa kwe-`@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Ngokufunwa kusuka kumenyu**: shiya i-`@match` ne-`@include`. Umbhalo usebenza kuphela uma uwukhetha kumenyu yesandiso se-Safari, futhi noma yini ebuyiswa yi-`return` iboniswa kumenyu.
- **Ukudlulisela ku-Cove**: umbhalo wekhasi awukwazi ukusebenzisa ama-API edivayisi ngqo, ngakho shayela i-cove.run('script.py', data) ukuze uvule i-Cove futhi usebenzise umbhalo we-Cove ku-`Safari Scripts` ngekhasi lamanje ne-`data` yakho eyengeziwe.

Gcina lokhu njenge-`Safari Scripts/reading_mode.user.js`:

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

Vula isandiso kanye ku-**Settings › Apps › Safari › Extensions › Cove**, bese usivumela kumasayithi owafunayo.

## Sebenzisa umbhalo we-Cove ekhasini lamanje le-Safari

Noma yimuphi umbhalo we-`.py`, `.mjs`, `.js`, `.ts` noma `.sh` ku-`Safari Scripts` uvela kumenyu yekhasi ye-Safari › **Cove**. Ukuwukhetha kuthumela i-URL yekhasi, isihloko, umbhalo okhethiwe, umbhalo ongenalutho kanye ne-HTML (kufika ku-1 MB ngayinye) ku-Cove bese kusebenzisa umbhalo.

Funda ikhasi nge-`extension.safari.getInput`, bese uthumela isifinyezo (kanye ne-JavaScript ongayikhetha ukuze isebenze emuva ekhasini uma ubuyela ku-Safari) nge-`extension.safari.setResult`:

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

## Phatha izinto ezabiwe kusuka kunoma iyiphi i-app (`Share Scripts`)

Beka umbhalo ku-`Share Scripts` phezulu kufolda ye-Cove, bese uphuma ku-Cove kanye ukuze isandiso sokwabelana sifunde ngawo.

1. Ku-Photos, Safari, Notes noma Files, thepha u-**Share** › **Cove** (ngaphansi kuka-**More** okokuqala) bese ukhetha umbhalo wakho.
2. I-share sheet igcina izinto bese ithi vula i-Cove (izandiso zokwabelana ze-iOS azikwazi ukushintsha ama-app ngokwazo).
3. Vula i-Cove: uma sekudlule ngaphansi kwemizuzu engu-5, umbhalo wakho usebenza ngaso leso sikhathi; phakathi kwemizuzu engu-5 namahora angu-24, i-Cove ibuza kuqala.

Funda izinto ezabiwe nge-`extension.share.getInput`. Into ngayinye ine-`type` (`"text"`, `"url"`, `"image"` noma `"file"`). Izithombe namafayela kukopishwa ku-`~/Cove SDK/Shared`:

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

## Izibonelo ezilungele ukusetshenziswa

I-Cove iza nezibonelo eziphelele ku-**Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: ilungisa kabusha izindatshana ze-Wikipedia futhi ingeza inkinobho yokugcina.
- `Safari Scripts/word_count.user.js`: ibala amagama ngokufunwa kusuka kumenyu yesandiso se-Safari.
- `Safari Scripts/page_to_markdown.py`: igcina ikhasi lamanje le-Safari nokukhethiwe njenge-Markdown futhi ibonisa isaziso emuva ku-Safari.
- `Share Scripts/share_inbox.py`: ingeza umbhalo owabiwe, izixhumanisi, izithombe namafayela ku-`Share Inbox/Share Inbox.md`.

Kopisha lawo mafolda amabili phezulu kufolda ye-Cove bese uphuma ku-Cove kanye ukuze uwazame. Imininingwane ephelele: [extension.safari](../reference/extension.md#extension.safari.getInput) kanye ne-[extension.share](../reference/extension.md#extension.share.getInput).

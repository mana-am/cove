# Exekutatu scriptak Safari-tik eta Partekatu orritik

Cove-k iOS-eko bi luzapen ditu: **Safari luzapena** (web-orriak aldatzen dituzten erabiltzaile-scriptetarako eta uneko orrian lan egiten duten Cove scriptetarako) eta **Partekatu luzapena** (edozein aplikaziotatik testua, estekak, argazkiak eta fitxategiak zure scriptetara bidaltzeko).

## Non gordetzen diren scriptak

Jarri zure scriptak Cove-ren karpetaren goialdean dauden bi karpetetan (Fitxategiak aplikazioko Nire iPhone-an/iPad-ean › Cove):

- `Safari Scripts`: Safari-rako scriptak (`*.user.js` orri-scriptak eta `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove scriptak).
- `Share Scripts`: iOS-eko partekatze-orrian eskaintzen diren Cove scriptak.

Cove-tik irteten zaren bakoitzean, Cove-k script-zerrenda eta `*.user.js` fitxategiak bere luzapenetara kopiatzen ditu. `Safari Scripts` berehala sinkroniza dezakezu eta luzapenak zer ikusten duen egiaztatu:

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

## Safari-ko erabiltzaile-scriptak (`*.user.js`)

`Safari Scripts` karpetako `.user.js` fitxategi bat zuzenean exekutatzen da Safari barruan, nabigatzailearen API estandarrekin.

- **Automatikoa bat datozen guneetan**: gehitu `// ==UserScript==` goiburua `@match` edo `@include` erabiliz (eta aukeran `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Eskariaren arabera menutik**: utzi kanpoan `@match` eta `@include`. Scripta Safari-ren luzapen-menutik hautatzen duzunean bakarrik exekutatzen da, eta `return` bidez itzultzen duena menuan erakusten da.
- **Cove-ra pasatzea**: orri-script batek ezin ditu gailuaren APIak zuzenean erabili; beraz, deitu cove.run('script.py', data) Cove irekitzeko eta `Safari Scripts` karpetako Cove script bat exekutatzeko uneko orriarekin eta zure `data` gehigarriarekin.

Gorde hau `Safari Scripts/reading_mode.user.js` gisa:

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

Aktibatu luzapena behin **Ezarpenak › Aplikazioak › Safari › Luzapenak › Cove** atalean, eta baimendu nahi dituzun guneetan.

## Exekutatu Cove script bat uneko Safari orrian

`Safari Scripts` karpetako edozein `.py`, `.mjs`, `.js`, `.ts` edo `.sh` script Safari-ren orri-menuan › **Cove** agertzen da. Hautatzean, orriaren URLa, izenburua, hautatutako testua, testu laua eta HTMLa (bakoitza gehienez 1 MB) bidaltzen zaizkio Cove-ri, eta scripta exekutatzen da.

Irakurri orria `extension.safari.getInput` erabiliz, eta bidali laburpen bat (eta aukeran Safari-ra itzultzean orrian exekutatzeko JavaScript-a) `extension.safari.setResult` erabiliz:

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

## Kudeatu edozein aplikaziotatik partekatutako elementuak (`Share Scripts`)

Jarri script bat Cove-ren karpetaren goialdeko `Share Scripts` karpetan, eta irten Cove-tik behin partekatze-luzapenak haren berri izan dezan.

1. Argazkiak, Safari, Oharrak edo Fitxategiak aplikazioan, sakatu **Partekatu** › **Cove** (**Gehiago** atalean lehenengo aldian) eta hautatu zure scripta.
2. Partekatze-orriak elementuak gordetzen ditu eta Cove irekitzeko esaten du (iOS-eko partekatze-luzapenek ezin dute aplikazioz aldatu berez).
3. Ireki Cove: 5 minutu baino gutxiago igaro badira, zure scripta berehala exekutatuko da; 5 minutu eta 24 ordu artean, Cove-k galdetuko du lehenik.

Irakurri partekatutako elementuak `extension.share.getInput` erabiliz. Elementu bakoitzak `type` du (`"text"`, `"url"`, `"image"` edo `"file"`). Irudiak eta fitxategiak `~/Cove SDK/Shared` karpetan kopiatzen dira:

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

## Adibide prestak

Cove-k adibide osoak dakartza **Examples › cove-sdk** karpetan:

- `Safari Scripts/reading_mode.user.js`: Wikipedia artikuluen estiloa berritzen du eta Gorde botoia gehitzen du.
- `Safari Scripts/word_count.user.js`: hitzak zenbatzen ditu eskariaren arabera Safari-ren luzapen-menutik.
- `Safari Scripts/page_to_markdown.py`: uneko Safari orria eta hautapena Markdown gisa gordetzen ditu eta ohar bat erakusten du Safari-n.
- `Share Scripts/share_inbox.py`: partekatutako testua, estekak, argazkiak eta fitxategiak `Share Inbox/Share Inbox.md` fitxategian gehitzen ditu.

Kopiatu bi karpeta horiek Cove-ren karpetaren goialdera eta irten Cove-tik behin probatzeko. Xehetasun guztiak: [extension.safari](../reference/extension.md#extension.safari.getInput) eta [extension.share](../reference/extension.md#extension.share.getInput).

# Skriptu palaišana no Safari un koplietošanas lapas

Cove piedāvā divus iOS paplašinājumus: **Safari paplašinājumu** (lietotāja skriptiem, kas maina tīmekļa lapas, un Cove skriptiem, kas darbojas ar pašreizējo lapu) un **koplietošanas paplašinājumu** (teksta, saišu, fotoattēlu un failu nosūtīšanai no jebkuras lietotnes uz jūsu skriptiem).

## Kur atrodas skripti

Ievietojiet skriptus divās mapēs Cove mapes augšdaļā (Manā iPhone/iPad › Cove lietotnē Faili):

- `Safari Scripts`: skripti pārlūkam Safari (`*.user.js` lapu skripti un `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove skripti).
- `Share Scripts`: Cove skripti, kas pieejami iOS koplietošanas lapā.

Ikreiz, kad izejat no Cove, Cove nokopē skriptu sarakstu un `*.user.js` failus uz saviem paplašinājumiem. Varat arī sinhronizēt `Safari Scripts` uzreiz un pārbaudīt, ko paplašinājums redz:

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

## Safari lietotāja skripti (`*.user.js`)

`.user.js` fails mapē `Safari Scripts` darbojas tieši pārlūkā Safari ar standarta pārlūka API.

- **Automātiski atbilstošās vietnēs**: pievienojiet `// ==UserScript==` galveni ar `@match` vai `@include` (kā arī neobligāto `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Pēc pieprasījuma no izvēlnes**: izlaidiet `@match` un `@include`. Skripts darbojas tikai tad, kad to izvēlaties Safari paplašinājumu izvēlnē, un viss, ko tas atgriež ar `return`, tiek parādīts izvēlnē.
- **Nodošana uz Cove**: lapas skripts nevar tieši izmantot ierīces API, tāpēc izsauciet cove.run('script.py', data), lai atvērtu Cove un palaistu Cove skriptu mapē `Safari Scripts` ar pašreizējo lapu un jūsu papildu `data`.

Saglabājiet šo kā `Safari Scripts/reading_mode.user.js`:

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

Ieslēdziet paplašinājumu vienreiz sadaļā **Iestatījumi › Lietotnes › Safari › Paplašinājumi › Cove** un atļaujiet to vēlamajās vietnēs.

## Cove skripta palaišana pašreizējā Safari lapā

Jebkurš `.py`, `.mjs`, `.js`, `.ts` vai `.sh` skripts mapē `Safari Scripts` parādās Safari lapas izvēlnē › **Cove**. To izvēloties, lapas URL, virsraksts, atlasītais teksts, vienkāršais teksts un HTML (līdz 1 MB katrs) tiek nosūtīti uz Cove un skripts tiek palaists.

Nolasiet lapu ar `extension.safari.getInput` un nosūtiet kopsavilkumu (kā arī neobligātu JavaScript, ko palaist atpakaļ lapā, atgriežoties pārlūkā Safari) ar `extension.safari.setResult`:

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

## Koplietoto vienumu apstrāde no jebkuras lietotnes (`Share Scripts`)

Ievietojiet skriptu mapē `Share Scripts` Cove mapes augšdaļā un vienreiz izejiet no Cove, lai koplietošanas paplašinājums par to uzzinātu.

1. Lietotnē Fotoattēli, Safari, Piezīmes vai Faili pieskarieties **Kopīgot** › **Cove** (pirmo reizi zem **Vēl**) un izvēlieties savu skriptu.
2. Koplietošanas lapa saglabā vienumus un piedāvā atvērt Cove (iOS koplietošanas paplašinājumi paši nevar pārslēgt lietotnes).
3. Atveriet Cove: ja pagājušas mazāk nekā 5 minūtes, skripts tiek palaists uzreiz; ja pagājušas no 5 minūtēm līdz 24 stundām, Cove vispirms jautā.

Nolasiet koplietotos vienumus ar `extension.share.getInput`. Katram vienumam ir `type` (`"text"`, `"url"`, `"image"` vai `"file"`). Attēli un faili tiek nokopēti mapē `~/Cove SDK/Shared`:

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

## Gatavi piemēri

Cove ietver pilnus piemērus mapē **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: pārveido Wikipedia rakstu stilu un pievieno pogu Save.
- `Safari Scripts/word_count.user.js`: saskaita vārdus pēc pieprasījuma no Safari paplašinājumu izvēlnes.
- `Safari Scripts/page_to_markdown.py`: saglabā pašreizējo Safari lapu un atlasi kā Markdown un parāda paziņojumu atpakaļ pārlūkā Safari.
- `Share Scripts/share_inbox.py`: pievieno koplietoto tekstu, saites, fotoattēlus un failus failā `Share Inbox/Share Inbox.md`.

Nokopējiet šīs divas mapes uz Cove mapes augšdaļu un vienreiz izejiet no Cove, lai tās izmēģinātu. Pilna informācija: [extension.safari](../reference/extension.md#extension.safari.getInput) un [extension.share](../reference/extension.md#extension.share.getInput).

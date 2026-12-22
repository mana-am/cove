# Zaženite skripte iz Safarija in lista za deljenje

Cove vključuje dve razširitvi za iOS: **razširitev za Safari** (za uporabniške skripte, ki spreminjajo spletne strani, in skripte Cove, ki delujejo na trenutni strani) ter **razširitev za deljenje** (za pošiljanje besedila, povezav, fotografij in datotek iz katere koli aplikacije v vaše skripte).

## Kje so shranjeni skripti

Skripte shranite v dve mapi na vrhu mape aplikacije Cove (V mojem iPhonu/iPadu › Cove v aplikaciji Datoteke):

- `Safari Scripts`: skripti za Safari (skripti strani `*.user.js` ter skripti Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: skripti Cove, ki so na voljo na listu za deljenje v sistemu iOS.

Vsakič ko zapustite Cove, aplikacija kopira seznam skriptov in datoteke `*.user.js` v svoje razširitve. Mapo `Safari Scripts` lahko tudi takoj sinhronizirate in preverite, kaj razširitev vidi:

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

## Uporabniški skripti za Safari (`*.user.js`)

Datoteka `.user.js` v mapi `Safari Scripts` se izvaja neposredno v Safariju s standardnimi API-ji brskalnika.

- **Samodejno na ujemajočih se mestih**: dodajte glavo `// ==UserScript==` z `@match` ali `@include` (ter po želji `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Na zahtevo iz menija**: izpustite `@match` in `@include`. Skript se zažene samo, ko ga izberete v meniju razširitev v Safariju, in vse, kar vrne (`return`), se prikaže v meniju.
- **Predaja aplikaciji Cove**: skript strani ne more neposredno uporabljati API-jev naprave, zato pokličite cove.run('script.py', data), da odprete Cove in zaženete skript Cove v mapi `Safari Scripts` s trenutno stranjo in vašimi dodatnimi podatki `data`.

Shranite to kot `Safari Scripts/reading_mode.user.js`:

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

Razširitev enkrat vklopite v **Nastavitve › Aplikacije › Safari › Razširitve › Cove** in jo dovolite na želenih spletnih mestih.

## Zaženite skript Cove na trenutni strani v Safariju

Vsak skript `.py`, `.mjs`, `.js`, `.ts` ali `.sh` v mapi `Safari Scripts` se prikaže v meniju strani v Safariju › **Cove**. Ko ga izberete, pošlje URL strani, naslov, izbrano besedilo, golo besedilo in HTML (do 1 MB za vsakega) v Cove ter zažene skript.

Stran preberite z `extension.safari.getInput` in pošljite povzetek (ter po želji JavaScript, ki se zažene nazaj na strani, ko se vrnete v Safari) z `extension.safari.setResult`:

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

## Obdelava deljenih elementov iz katere koli aplikacije (`Share Scripts`)

Postavite skript v mapo `Share Scripts` na vrhu mape aplikacije Cove, nato pa enkrat zapustite Cove, da ga razširitev za deljenje zazna.

1. V aplikaciji Fotografije, Safari, Zapiski ali Datoteke tapnite **Deli** › **Cove** (prvič pod **Več**) in izberite svoj skript.
2. List za deljenje shrani elemente in prikaže obvestilo, da odprete Cove (razširitve za deljenje v sistemu iOS ne morejo same preklapljati med aplikacijami).
3. Odprite Cove: če je minilo manj kot 5 minut, se skript zažene takoj; med 5 minutami in 24 urami vas Cove najprej vpraša.

Deljene elemente preberite z `extension.share.getInput`. Vsak element ima `type` (`"text"`, `"url"`, `"image"` ali `"file"`). Slike in datoteke se kopirajo v `~/Cove SDK/Shared`:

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

## Pripravljeni primeri

Cove vključuje popolne primere v **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: preoblikuje članke na Wikipediji in doda gumb za shranjevanje.
- `Safari Scripts/word_count.user.js`: na zahtevo prešteje besede iz menija razširitev v Safariju.
- `Safari Scripts/page_to_markdown.py`: shrani trenutno stran v Safariju in izbor kot Markdown ter prikaže obvestilo v Safariju.
- `Share Scripts/share_inbox.py`: doda deljeno besedilo, povezave, fotografije in datoteke v `Share Inbox/Share Inbox.md`.

Kopirajte ti dve mapi na vrh mape aplikacije Cove in enkrat zapustite Cove, da jih preizkusite. Vse podrobnosti: [extension.safari](../reference/extension.md#extension.safari.getInput) in [extension.share](../reference/extension.md#extension.share.getInput).

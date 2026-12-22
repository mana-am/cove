# Käivita skripte Safarist ja jagamislehelt

Cove sisaldab kahte iOS-i laiendust: **Safari laiendust** (kasutajaskriptidele, mis muudavad veebilehti, ja Cove'i skriptidele, mis töötavad avatud lehel) ning **jagamislaiendust** (teksti, linkide, fotode ja failide saatmiseks mis tahes rakendusest sinu skriptidesse).

## Kus skriptid asuvad

Pane oma skriptid kahte kausta Cove'i kausta ülemisel tasemel (rakenduses Failid: Minu iPhone'is/iPadis › Cove):

- `Safari Scripts`: skriptid Safari jaoks (`*.user.js` leheskriptid ning `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove'i skriptid).
- `Share Scripts`: Cove'i skriptid, mida pakutakse iOS-i jagamislehel.

Iga kord, kui Cove'ist lahkud, kopeerib Cove skriptide loendi ja `*.user.js` failid oma laiendustesse. Saad `Safari Scripts` kausta ka kohe sünkroonida ja kontrollida, mida laiendus näeb:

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

## Safari kasutajaskriptid (`*.user.js`)

Kaustas `Safari Scripts` asuv `.user.js` fail töötab otse Safaris standardsete brauseri API-dega.

- **Automaatselt sobivatel saitidel**: lisa `// ==UserScript==` päis koos `@match` või `@include` reegliga (ning soovi korral `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Nõudmisel menüüst**: jäta `@match` ja `@include` välja. Skript käivitub ainult siis, kui valid selle Safari laienduste menüüst, ja kõik, mille see `return`-iga tagastab, kuvatakse menüüs.
- **Edastamine Cove'ile**: leheskript ei saa seadme API-sid otse kasutada, seega kutsu välja cove.run('script.py', data), et avada Cove ja käivitada kaustas `Safari Scripts` olev Cove'i skript koos praeguse lehe ja sinu lisaandmetega `data`.

Salvesta see failina `Safari Scripts/reading_mode.user.js`:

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

Lülita laiendus üks kord sisse jaotises **Seaded › Rakendused › Safari › Laiendused › Cove** ja luba see soovitud saitidel.

## Käivita Cove'i skript praegusel Safari lehel

Iga `.py`, `.mjs`, `.js`, `.ts` või `.sh` skript kaustas `Safari Scripts` ilmub Safari lehemenüüs jaotisesse **Cove**. Selle valimine saadab lehe URL-i, pealkirja, valitud teksti, lihtteksti ja HTML-i (igaüks kuni 1 MB) Cove'ile ning käivitab skripti.

Loe lehte käsuga `extension.safari.getInput` ja saada kokkuvõte (ning soovi korral JavaScript, mis käivitatakse lehel Safarisse naastes) käsuga `extension.safari.setResult`:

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

## Töötle jagatud üksusi mis tahes rakendusest (`Share Scripts`)

Pane skript Cove'i kausta ülemisel tasemel asuvasse kausta `Share Scripts`, seejärel lahku korraks Cove'ist, et jagamislaiendus selle ära tunneks.

1. Rakenduses Fotod, Safari, Märkmed või Failid puuduta valikut **Jaga** › **Cove** (esimesel korral jaotise **Veel** all) ja vali oma skript.
2. Jagamisleht salvestab üksused ja palub avada Cove'i (iOS-i jagamislaiendused ei saa ise rakendusi vahetada).
3. Ava Cove: kui möödunud on alla 5 minuti, käivitub skript kohe; 5 minuti ja 24 tunni vahel küsib Cove esmalt kinnitust.

Loe jagatud üksusi käsuga `extension.share.getInput`. Igal üksusel on `type` (`"text"`, `"url"`, `"image"` või `"file"`). Pildid ja failid kopeeritakse kausta `~/Cove SDK/Shared`:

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

## Valmis näited

Cove'iga on kaasas valmis näited jaotises **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: muudab Wikipedia artiklite kujundust ja lisab salvestamisnupu.
- `Safari Scripts/word_count.user.js`: loeb sõnu nõudmisel Safari laienduste menüüst.
- `Safari Scripts/page_to_markdown.py`: salvestab praeguse Safari lehe ja valiku Markdownina ning kuvab Safaris teavituse.
- `Share Scripts/share_inbox.py`: lisab jagatud teksti, lingid, fotod ja failid faili `Share Inbox/Share Inbox.md`.

Kopeeri need kaks kausta Cove'i kausta ülemisele tasemele ja lahku korraks Cove'ist, et neid proovida. Täpsem teave: [extension.safari](../reference/extension.md#extension.safari.getInput) ja [extension.share](../reference/extension.md#extension.share.getInput).

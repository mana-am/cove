# Spúšťanie skriptov zo Safari a hárka zdieľania

Cove obsahuje dve rozšírenia pre iOS: **rozšírenie pre Safari** (pre používateľské skripty, ktoré upravujú webové stránky, a skripty Cove pracujúce s aktuálnou stránkou) a **rozšírenie pre zdieľanie** (na odosielanie textu, odkazov, fotiek a súborov z ľubovoľnej apky do vašich skriptov).

## Kde sú skripty uložené

Umiestnite svoje skripty do dvoch priečinkov na najvyššej úrovni priečinka Cove (V mojom iPhone/iPade › Cove v apke Súbory):

- `Safari Scripts`: skripty pre Safari (skripty stránok `*.user.js` a skripty Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: skripty Cove dostupné v hárku zdieľania v iOS.

Vždy keď opustíte Cove, Cove skopíruje zoznam skriptov a súbory `*.user.js` do svojich rozšírení. Priečinok `Safari Scripts` môžete tiež synchronizovať okamžite a skontrolovať, čo rozšírenie vidí:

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

## Používateľské skripty pre Safari (`*.user.js`)

Súbor `.user.js` v priečinku `Safari Scripts` beží priamo v Safari so štandardnými API prehliadača.

- **Automaticky na zhodných stránkach**: pridajte hlavičku `// ==UserScript==` s `@match` alebo `@include` (plus voliteľné `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Na požiadanie z menu**: vynechajte `@match` a `@include`. Skript sa spustí len vtedy, keď ho vyberiete v menu rozšírení v Safari, a všetko, čo vráti cez `return`, sa zobrazí v menu.
- **Odovzdanie do Cove**: skript stránky nemôže priamo používať API zariadenia, preto zavolajte cove.run('script.py', data), čím otvoríte Cove a spustíte skript Cove v priečinku `Safari Scripts` s aktuálnou stránkou a vašimi dodatočnými `data`.

Uložte toto ako `Safari Scripts/reading_mode.user.js`:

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

Raz zapnite rozšírenie v **Nastavenia › Apky › Safari › Rozšírenia › Cove** a povoľte ho na požadovaných stránkach.

## Spustenie skriptu Cove na aktuálnej stránke Safari

Akýkoľvek skript `.py`, `.mjs`, `.js`, `.ts` alebo `.sh` v priečinku `Safari Scripts` sa zobrazí v menu stránky Safari › **Cove**. Jeho výberom odošlete URL adresu stránky, názov, vybraný text, čistý text a HTML (každé do 1 MB) do Cove a spustíte skript.

Načítajte stránku pomocou `extension.safari.getInput` a odošlite súhrn (plus voliteľný JavaScript, ktorý sa spustí späť na stránke po návrate do Safari) pomocou `extension.safari.setResult`:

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

## Spracovanie zdieľaných položiek z ľubovoľnej apky (`Share Scripts`)

Umiestnite skript do priečinka `Share Scripts` na najvyššej úrovni priečinka Cove a potom raz opustite Cove, aby sa o ňom rozšírenie pre zdieľanie dozvedelo.

1. V apkách Fotky, Safari, Poznámky alebo Súbory klepnite na **Zdieľať** › **Cove** (prvýkrát pod položkou **Viac**) a vyberte svoj skript.
2. Hárok zdieľania uloží položky a vyzve vás na otvorenie Cove (rozšírenia pre zdieľanie v iOS nedokážu samy prepínať apky).
3. Otvorte Cove: ak uplynulo menej ako 5 minút, skript sa spustí okamžite; medzi 5 minútami a 24 hodinami sa Cove najprv opýta.

Načítajte zdieľané položky pomocou `extension.share.getInput`. Každá položka má `type` (`"text"`, `"url"`, `"image"` alebo `"file"`). Obrázky a súbory sa skopírujú do `~/Cove SDK/Shared`:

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

## Hotové príklady

Cove obsahuje kompletné príklady v priečinku **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: upraví štýl článkov na Wikipédii a pridá tlačidlo Uložiť.
- `Safari Scripts/word_count.user.js`: spočíta slová na požiadanie z menu rozšírení v Safari.
- `Safari Scripts/page_to_markdown.py`: uloží aktuálnu stránku Safari a výber ako Markdown a zobrazí oznámenie späť v Safari.
- `Share Scripts/share_inbox.py`: pridá zdieľaný text, odkazy, fotky a súbory do `Share Inbox/Share Inbox.md`.

Skopírujte tieto dva priečinky na najvyššiu úroveň priečinka Cove, raz opustite Cove a môžete ich vyskúšať. Úplné podrobnosti: [extension.safari](../reference/extension.md#extension.safari.getInput) a [extension.share](../reference/extension.md#extension.share.getInput).

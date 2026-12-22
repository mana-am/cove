# Szkriptek futtatása a Safariból és a Megosztásból

A Cove két iOS-bővítményt tartalmaz: egy **Safari-bővítményt** (a weboldalakat módosító felhasználói szkriptekhez és az aktuális oldalon dolgozó Cove-szkriptekhez) és egy **Megosztás bővítményt** (amellyel bármelyik appból küldhetsz szöveget, linkeket, fotókat és fájlokat a szkriptjeidnek).

## Hol találhatók a szkriptek?

Helyezd a szkriptjeidet a Cove mappájának legfelső szintjén található két mappába (a Fájlok appban: Az iPhone-omon / Az iPademen › Cove):

- `Safari Scripts`: szkriptek a Safarihoz (`*.user.js` oldalszkriptek és `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove-szkriptek).
- `Share Scripts`: az iOS megosztási lapján megjelenő Cove-szkriptek.

Amikor elhagyod a Cove-ot, az app átmásolja a szkriptlistát és a `*.user.js` fájlokat a bővítményekbe. A `Safari Scripts` mappát azonnal is szinkronizálhatod, és ellenőrizheted, mit lát a bővítmény:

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

## Safari felhasználói szkriptek (`*.user.js`)

A `Safari Scripts` mappában lévő `.user.js` fájlok közvetlenül a Safariban futnak, a szabványos böngésző-API-k használatával.

- **Automatikusan a megfelelő oldalakon**: adj hozzá egy `// ==UserScript==` fejlécet `@match` vagy `@include` szabállyal (valamint opcionálisan `@exclude`, `@exclude-match`, `@run-at`, `@inject-into` megadásával).
- **Igény szerint a menüből**: hagyd el a `@match` és `@include` sorokat. A szkript csak akkor fut le, amikor kiválasztod a Safari bővítmények menüjéből, és amit visszaad (`return`), az megjelenik a menüben.
- **Átadás a Cove-nak**: egy oldalszkript nem fér hozzá közvetlenül az eszköz API-jaihoz, ezért hívd meg a cove.run('script.py', data) függvényt, amely megnyitja a Cove-ot, és lefuttat egy Cove-szkriptet a `Safari Scripts` mappából az aktuális oldallal és a saját extra `data` adataiddal.

Mentsd el ezt `Safari Scripts/reading_mode.user.js` néven:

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

Kapcsold be egyszer a bővítményt a **Beállítások › Appok › Safari › Bővítmények › Cove** menüpontban, és engedélyezd a kívánt webhelyeken.

## Cove-szkript futtatása az aktuális Safari-oldalon

A `Safari Scripts` mappában lévő minden `.py`, `.mjs`, `.js`, `.ts` vagy `.sh` szkript megjelenik a Safari oldalmenüjében a **Cove** alatt. Ha kiválasztod, az oldal URL-je, címe, kijelölt szövege, sima szövege és HTML-kódja (egyenként legfeljebb 1 MB) átkerül a Cove-ba, és elindul a szkript.

Olvasd be az oldalt az `extension.safari.getInput` segítségével, és küldj vissza egy összegzést (valamint opcionálisan JavaScriptet, amely az oldalban fut le, amikor visszatérsz a Safariba) az `extension.safari.setResult` használatával:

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

## Megosztott elemek kezelése bármelyik appból (`Share Scripts`)

Helyezz egy szkriptet a `Share Scripts` mappába a Cove mappájának tetején, majd lépj ki egyszer a Cove-ból, hogy a megosztási bővítmény értesüljön róla.

1. A Fotók, Safari, Jegyzetek vagy Fájlok appban koppints a **Megosztás** › **Cove** elemre (első alkalommal a **Továbbiak** alatt), majd válaszd ki a szkriptedet.
2. A megosztási lap elmenti az elemeket, és jelzi, hogy nyisd meg a Cove-ot (az iOS megosztási bővítményei önállóan nem tudnak appot váltani).
3. Nyisd meg a Cove-ot: ha 5 percen belül vagy, a szkripted azonnal lefut; 5 perc és 24 óra között a Cove előbb rákérdez.

Olvasd be a megosztott elemeket az `extension.share.getInput` segítségével. Minden elemnek van `type` mezője (`"text"`, `"url"`, `"image"` vagy `"file"`). A képek és fájlok a `~/Cove SDK/Shared` mappába másolódnak:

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

## Kész példák

A Cove teljes példákat is tartalmaz az **Examples › cove-sdk** mappában:

- `Safari Scripts/reading_mode.user.js`: átformázza a Wikipédia-cikkeket, és hozzáad egy Mentés gombot.
- `Safari Scripts/word_count.user.js`: igény szerint megszámolja a szavakat a Safari bővítmények menüjéből.
- `Safari Scripts/page_to_markdown.py`: Markdownként menti az aktuális Safari-oldalt és kijelölést, majd egy rövid értesítést jelenít meg a Safariban.
- `Share Scripts/share_inbox.py`: hozzáfűzi a megosztott szöveget, linkeket, fotókat és fájlokat a `Share Inbox/Share Inbox.md` fájlhoz.

Másold ezt a két mappát a Cove mappájának legfelső szintjére, és lépj ki egyszer a Cove-ból, hogy kipróbáld őket. További részletek: [extension.safari](../reference/extension.md#extension.safari.getInput) és [extension.share](../reference/extension.md#extension.share.getInput).

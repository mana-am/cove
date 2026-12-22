# Rulează scripturi din Safari și foaia de partajare

Cove include două extensii iOS: o **extensie Safari** (pentru scripturi de utilizator care modifică paginile web și scripturi Cove care lucrează cu pagina curentă) și o **extensie de partajare** (pentru a trimite text, linkuri, poze și fișiere din orice aplicație către scripturile tale).

## Unde se află scripturile

Pune scripturile în două dosare din rădăcina dosarului Cove (Pe iPhone/iPad › Cove în aplicația Fișiere):

- `Safari Scripts`: scripturi pentru Safari (scripturi de pagină `*.user.js` și scripturi Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: scripturi Cove disponibile în foaia de partajare iOS.

Ori de câte ori ieși din Cove, aplicația copiază lista de scripturi și fișierele `*.user.js` în extensiile sale. De asemenea, poți sincroniza `Safari Scripts` imediat și poți verifica ce vede extensia:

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

## Scripturi de utilizator Safari (`*.user.js`)

Un fișier `.user.js` din `Safari Scripts` rulează direct în Safari cu API-urile standard ale browserului.

- **Automat pe site-urile potrivite**: adaugă un antet `// ==UserScript==` cu `@match` sau `@include` (plus opțional `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **La cerere din meniu**: omite `@match` și `@include`. Scriptul rulează doar când îl alegi din meniul extensiei Safari, iar valoarea pe care o returnează prin `return` este afișată în meniu.
- **Predare către Cove**: un script de pagină nu poate folosi direct API-urile dispozitivului, așa că apelează cove.run('script.py', data) pentru a deschide Cove și a rula un script Cove din `Safari Scripts` cu pagina curentă și datele tale suplimentare `data`.

Salvează acest cod ca `Safari Scripts/reading_mode.user.js`:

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

Activează extensia o singură dată în **Configurări › Aplicații › Safari › Extensii › Cove** și permite-i accesul pe site-urile dorite.

## Rulează un script Cove pe pagina Safari curentă

Orice script `.py`, `.mjs`, `.js`, `.ts` sau `.sh` din `Safari Scripts` apare în meniul paginii din Safari › **Cove**. Selectarea lui trimite URL-ul, titlul, textul selectat, textul simplu și HTML-ul paginii (până la 1 MB fiecare) către Cove și rulează scriptul.

Citește pagina cu `extension.safari.getInput` și trimite un rezumat (plus, opțional, cod JavaScript de rulat înapoi în pagină când te întorci în Safari) cu `extension.safari.setResult`:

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

## Gestionează elementele partajate din orice aplicație (`Share Scripts`)

Pune un script în `Share Scripts` în rădăcina dosarului Cove, apoi ieși din Cove o dată pentru ca extensia de partajare să îl detecteze.

1. În Poze, Safari, Notițe sau Fișiere, atinge **Partajați** › **Cove** (prima dată sub **Mai multe**) și alege scriptul tău.
2. Foaia de partajare salvează elementele și îți spune să deschizi Cove (extensiile de partajare iOS nu pot schimba aplicația singure).
3. Deschide Cove: dacă au trecut mai puțin de 5 minute, scriptul rulează imediat; între 5 minute și 24 de ore, Cove te întreabă mai întâi.

Citește elementele partajate cu `extension.share.getInput`. Fiecare element are `type` (`"text"`, `"url"`, `"image"` sau `"file"`). Imaginile și fișierele sunt copiate în `~/Cove SDK/Shared`:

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

## Exemple gata de utilizare

Cove include exemple complete în **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: restilizează articolele Wikipedia și adaugă un buton de salvare.
- `Safari Scripts/word_count.user.js`: numără cuvintele la cerere din meniul extensiei Safari.
- `Safari Scripts/page_to_markdown.py`: salvează pagina Safari curentă și selecția ca Markdown și afișează o notificare înapoi în Safari.
- `Share Scripts/share_inbox.py`: adaugă textul, linkurile, pozele și fișierele partajate în `Share Inbox/Share Inbox.md`.

Copiază aceste două dosare în rădăcina dosarului Cove și ieși din Cove o dată pentru a le încerca. Detalii complete: [extension.safari](../reference/extension.md#extension.safari.getInput) și [extension.share](../reference/extension.md#extension.share.getInput).

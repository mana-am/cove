# Pokretanje skripti iz Safarija i lista dijeljenja

Cove dolazi s dva iOS proširenja: **Safari proširenjem** (za korisničke skripte koje mijenjaju web stranice i Cove skripte koje rade na trenutačnoj stranici) te **proširenjem za dijeljenje** (za slanje teksta, veza, fotografija i datoteka iz bilo koje aplikacije vašim skriptama).

## Gdje se nalaze skripte

Spremite svoje skripte u dvije mape na vrhu Cove mape (Na mom iPhoneu/iPadu › Cove u aplikaciji Datoteke):

- `Safari Scripts`: skripte za Safari (`*.user.js` skripte stranica te `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove skripte).
- `Share Scripts`: Cove skripte dostupne u iOS listu dijeljenja.

Kad god izađete iz Covea, Cove kopira popis skripti i `*.user.js` datoteke u svoja proširenja. Također možete odmah sinkronizirati `Safari Scripts` i provjeriti što proširenje vidi:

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

## Safari korisničke skripte (`*.user.js`)

Datoteka `.user.js` u mapi `Safari Scripts` izvršava se izravno unutar Safarija pomoću standardnih API-ja preglednika.

- **Automatski na odgovarajućim stranicama**: dodajte zaglavlje `// ==UserScript==` s `@match` ili `@include` (uz neobavezne `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Na zahtjev iz izbornika**: izostavite `@match` i `@include`. Skripta se pokreće samo kad je odaberete u izborniku proširenja u Safariju, a sve što vrati (`return`) prikazuje se u izborniku.
- **Predaja Coveu**: skripta stranice ne može izravno koristiti API-je uređaja, stoga pozovite cove.run('script.py', data) kako biste otvorili Cove i pokrenuli Cove skriptu u `Safari Scripts` s trenutačnom stranicom i vašim dodatnim podacima `data`.

Spremite ovo kao `Safari Scripts/reading_mode.user.js`:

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

Uključite proširenje jednom u **Postavke › Aplikacije › Safari › Proširenja › Cove** i dopustite ga na željenim stranicama.

## Pokretanje Cove skripte na trenutačnoj Safari stranici

Svaka `.py`, `.mjs`, `.js`, `.ts` ili `.sh` skripta u `Safari Scripts` prikazuje se u izborniku stranice u Safariju › **Cove**. Odabirom skripte u Cove se šalju URL stranice, naslov, odabrani tekst, obični tekst i HTML (do 1 MB svaki) te se skripta pokreće.

Pročitajte stranicu pomoću `extension.safari.getInput` i pošaljite sažetak (uz neobavezni JavaScript koji će se izvršiti na stranici kad se vratite u Safari) pomoću `extension.safari.setResult`:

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

## Obrada dijeljenih stavki iz bilo koje aplikacije (`Share Scripts`)

Stavite skriptu u `Share Scripts` na vrhu Cove mape, zatim jednom izađite iz Covea kako bi je proširenje za dijeljenje prepoznalo.

1. U aplikacijama Fotografije, Safari, Bilješke ili Datoteke dodirnite **Dijeli** › **Cove** (prvi put pod **Više**) i odaberite svoju skriptu.
2. List dijeljenja sprema stavke i traži da otvorite Cove (iOS proširenja za dijeljenje ne mogu samostalno mijenjati aplikacije).
3. Otvorite Cove: ako je prošlo manje od 5 minuta, skripta se pokreće odmah; između 5 minuta i 24 sata Cove najprije pita.

Pročitajte dijeljene stavke pomoću `extension.share.getInput`. Svaka stavka ima `type` (`"text"`, `"url"`, `"image"` ili `"file"`). Slike i datoteke kopiraju se u `~/Cove SDK/Shared`:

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

## Gotovi primjeri

Cove sadrži potpune primjere u **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: mijenja stil članaka na Wikipediji i dodaje gumb za spremanje.
- `Safari Scripts/word_count.user.js`: broji riječi na zahtjev iz izbornika proširenja u Safariju.
- `Safari Scripts/page_to_markdown.py`: sprema trenutačnu Safari stranicu i odabir kao Markdown te prikazuje obavijest natrag u Safariju.
- `Share Scripts/share_inbox.py`: dodaje dijeljeni tekst, veze, fotografije i datoteke u `Share Inbox/Share Inbox.md`.

Kopirajte te dvije mape na vrh Cove mape i jednom izađite iz Covea kako biste ih isprobali. Sve pojedinosti: [extension.safari](../reference/extension.md#extension.safari.getInput) i [extension.share](../reference/extension.md#extension.share.getInput).

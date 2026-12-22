# Pokrenite skripte iz Safarija i lista za dijeljenje

Cove dolazi s dva iOS proširenja: **Safari proširenjem** (za korisničke skripte koje mijenjaju web stranice i Cove skripte koje rade na trenutnoj stranici) i **proširenjem za dijeljenje** (za slanje teksta, linkova, fotografija i fajlova iz bilo koje aplikacije u vaše skripte).

## Gdje se nalaze skripte

Stavite svoje skripte u dva foldera na vrhu Coveovog foldera (Na mom iPhoneu/iPadu › Cove u aplikaciji Datoteke):

- `Safari Scripts`: skripte za Safari (`*.user.js` skripte za stranice i `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove skripte).
- `Share Scripts`: Cove skripte dostupne u iOS listu za dijeljenje.

Svaki put kada napustite Cove, Cove kopira listu skripti i `*.user.js` fajlove u svoja proširenja. Također možete odmah sinhronizirati `Safari Scripts` i provjeriti šta proširenje vidi:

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

## Korisničke skripte za Safari (`*.user.js`)

Fajl `.user.js` u folderu `Safari Scripts` pokreće se direktno unutar Safarija pomoću standardnih API-ja preglednika.

- **Automatski na odgovarajućim stranicama**: dodajte zaglavlje `// ==UserScript==` s `@match` ili `@include` (plus opcionalno `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Na zahtjev iz menija**: izostavite `@match` i `@include`. Skripta se pokreće samo kada je odaberete u meniju proširenja u Safariju, a sve što ona `return` vrati prikazuje se u meniju.
- **Prebacivanje u Cove**: skripta stranice ne može direktno koristiti API-je uređaja, pa pozovite cove.run('script.py', data) da otvorite Cove i pokrenete Cove skriptu u `Safari Scripts` s trenutnom stranicom i vašim dodatnim `data`.

Sačuvajte ovo kao `Safari Scripts/reading_mode.user.js`:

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

Uključite proširenje jednom u **Postavke › Aplikacije › Safari › Proširenja › Cove** i dozvolite ga na stranicama na kojima želite.

## Pokrenite Cove skriptu na trenutnoj Safari stranici

Svaka `.py`, `.mjs`, `.js`, `.ts` ili `.sh` skripta u `Safari Scripts` pojavljuje se u meniju stranice u Safariju › **Cove**. Odabirom skripte šalju se URL stranice, naslov, odabrani tekst, obični tekst i HTML (do 1 MB svaki) u Cove i skripta se pokreće.

Pročitajte stranicu pomoću `extension.safari.getInput` i pošaljite sažetak (plus opcionalni JavaScript koji će se pokrenuti nazad na stranici kada se vratite u Safari) pomoću `extension.safari.setResult`:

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

## Obradite podijeljene stavke iz bilo koje aplikacije (`Share Scripts`)

Stavite skriptu u `Share Scripts` na vrhu Coveovog foldera, a zatim jednom napustite Cove kako bi proširenje za dijeljenje saznalo za nju.

1. U aplikacijama Fotografije, Safari, Bilješke ili Datoteke dodirnite **Podijeli** › **Cove** (prvi put pod **Više**) i odaberite svoju skriptu.
2. List za dijeljenje čuva stavke i traži da otvorite Cove (iOS proširenja za dijeljenje ne mogu sama mijenjati aplikacije).
3. Otvorite Cove: ako je prošlo manje od 5 minuta, vaša skripta se odmah pokreće; između 5 minuta i 24 sata, Cove prvo pita.

Pročitajte podijeljene stavke pomoću `extension.share.getInput`. Svaka stavka ima `type` (`"text"`, `"url"`, `"image"` ili `"file"`). Slike i fajlovi se kopiraju u `~/Cove SDK/Shared`:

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

Cove uključuje kompletne primjere u **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: mijenja stil Wikipedia članaka i dodaje dugme Sačuvaj.
- `Safari Scripts/word_count.user.js`: broji riječi na zahtjev iz menija proširenja u Safariju.
- `Safari Scripts/page_to_markdown.py`: čuva trenutnu Safari stranicu i odabir kao Markdown i prikazuje obavijest nazad u Safariju.
- `Share Scripts/share_inbox.py`: dodaje podijeljeni tekst, linkove, fotografije i fajlove u `Share Inbox/Share Inbox.md`.

Kopirajte ta dva foldera na vrh Coveovog foldera i jednom napustite Cove da biste ih isprobali. Svi detalji: [extension.safari](../reference/extension.md#extension.safari.getInput) i [extension.share](../reference/extension.md#extension.share.getInput).

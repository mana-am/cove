# Paleiskite scenarijus iš Safari ir bendrinimo lapo

Cove turi du iOS plėtinius: **Safari plėtinį** (naudotojo scenarijams, keičiantiems tinklalapius, ir Cove scenarijams, dirbantiems su dabartiniu puslapiu) bei **bendrinimo plėtinį** (tekstui, nuorodoms, nuotraukoms ir failams siųsti iš bet kurios programėlės į jūsų scenarijus).

## Kur laikomi scenarijai

Įdėkite scenarijus į du aplankus Cove aplanko viršuje (programėlėje „Failai“: Mano iPhone/iPad › Cove):

- `Safari Scripts`: scenarijai, skirti Safari (`*.user.js` puslapių scenarijai ir `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove scenarijai).
- `Share Scripts`: Cove scenarijai, rodomi iOS bendrinimo lape.

Kaskart išėjus iš Cove, Cove nukopijuoja scenarijų sąrašą ir `*.user.js` failus į savo plėtinius. Taip pat galite iš karto sinchronizuoti `Safari Scripts` ir patikrinti, ką mato plėtinys:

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

## Safari naudotojo scenarijai (`*.user.js`)

Failas `.user.js` aplanke `Safari Scripts` veikia tiesiogiai naršyklėje Safari su standartinėmis naršyklės API.

- **Automatiškai atitinkančiose svetainėse**: pridėkite `// ==UserScript==` antraštę su `@match` arba `@include` (bei pasirinktinai `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Pagal poreikį iš meniu**: praleiskite `@match` ir `@include`. Scenarijus bus paleistas tik tada, kai jį pasirinksite Safari plėtinio meniu, o tai, ką jis grąžins (`return`), bus parodyta meniu.
- **Perdavimas į Cove**: puslapio scenarijus negali tiesiogiai naudoti įrenginio API, todėl iškvieskite cove.run('script.py', data), kad atidarytumėte Cove ir paleistumėte Cove scenarijų aplanke `Safari Scripts` su dabartiniu puslapiu bei papildomais `data`.

Išsaugokite tai kaip `Safari Scripts/reading_mode.user.js`:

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

Vieną kartą įjunkite plėtinį skiltyje **Nustatymai › Programos › Safari › Plėtiniai › Cove** ir leiskite jam veikti norimose svetainėse.

## Paleiskite Cove scenarijų dabartiniame Safari puslapyje

Bet kuris `.py`, `.mjs`, `.js`, `.ts` arba `.sh` scenarijus aplanke `Safari Scripts` pasirodo Safari puslapio meniu › **Cove**. Jį pasirinkus, puslapio URL, pavadinimas, pažymėtas tekstas, paprastasis tekstas ir HTML (iki 1 MB kiekvienas) nusiunčiami į Cove ir paleidžiamas scenarijus.

Nuskaitykite puslapį naudodami `extension.safari.getInput`, o santrauką (ir pasirinktinai JavaScript, kuris bus paleistas puslapyje grįžus į Safari) išsiųskite su `extension.safari.setResult`:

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

## Apdorokite bendrintus elementus iš bet kurios programėlės (`Share Scripts`)

Įdėkite scenarijų į `Share Scripts` Cove aplanko viršuje, tada vieną kartą išeikite iš Cove, kad bendrinimo plėtinys apie jį sužinotų.

1. Programėlėse „Nuotraukos“, Safari, „Užrašai“ arba „Failai“ bakstelėkite **Bendrinti** › **Cove** (pirmą kartą – po **Daugiau**) ir pasirinkite savo scenarijų.
2. Bendrinimo lapas išsaugo elementus ir paprašo atidaryti Cove (iOS bendrinimo plėtiniai patys negali perjungti programėlių).
3. Atidarykite Cove: jei praėjo mažiau nei 5 minutės, scenarijus bus paleistas iškart; jei nuo 5 minučių iki 24 valandų – Cove pirmiausia paklaus.

Nuskaitykite bendrintus elementus naudodami `extension.share.getInput`. Kiekvienas elementas turi `type` (`"text"`, `"url"`, `"image"` arba `"file"`). Vaizdai ir failai nukopijuojami į `~/Cove SDK/Shared`:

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

## Paruošti pavyzdžiai

Cove pateikia pilnus pavyzdžius aplanke **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: pakeičia Wikipedia straipsnių stilių ir prideda mygtuką „Save“.
- `Safari Scripts/word_count.user.js`: suskaičiuoja žodžius pagal poreikį iš Safari plėtinio meniu.
- `Safari Scripts/page_to_markdown.py`: išsaugo dabartinį Safari puslapį ir pažymėtą tekstą Markdown formatu bei parodo pranešimą grįžus į Safari.
- `Share Scripts/share_inbox.py`: prideda bendrintą tekstą, nuorodas, nuotraukas ir failus į `Share Inbox/Share Inbox.md`.

Nukopijuokite šiuos du aplankus į Cove aplanko viršų ir vieną kartą išeikite iš Cove, kad juos išbandytumėte. Išsami informacija: [extension.safari](../reference/extension.md#extension.safari.getInput) ir [extension.share](../reference/extension.md#extension.share.getInput).

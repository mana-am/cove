# Executa scripts des de Safari i el menú Compartir

Cove inclou dues extensions d'iOS: una **extensió de Safari** (per a scripts d'usuari que modifiquen pàgines web i scripts de Cove que treballen sobre la pàgina actual) i una **extensió de Compartir** (per enviar text, enllaços, fotos i fitxers des de qualsevol app als teus scripts).

## On es guarden els scripts

Posa els teus scripts en dues carpetes a l'arrel de la carpeta de Cove (A l'iPhone/iPad › Cove a l'app Arxius):

- `Safari Scripts`: scripts per a Safari (scripts de pàgina `*.user.js` i scripts de Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: scripts de Cove disponibles al menú Compartir d'iOS.

Cada vegada que surts de Cove, Cove copia la llista d'scripts i els fitxers `*.user.js` a les seves extensions. També pots sincronitzar `Safari Scripts` immediatament i comprovar què veu l'extensió:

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

## Scripts d'usuari de Safari (`*.user.js`)

Un fitxer `.user.js` dins de `Safari Scripts` s'executa directament a Safari amb les API estàndard del navegador.

- **Automàtic en llocs coincidents**: afegeix una capçalera `// ==UserScript==` amb `@match` o `@include` (més els opcionals `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Sota demanda des del menú**: omet `@match` i `@include`. L'script només s'executa quan el selecciones al menú d'extensions de Safari, i allò que fa `return` es mostra al menú.
- **Passar el control a Cove**: un script de pàgina no pot utilitzar les API del dispositiu directament, així que crida cove.run('script.py', data) per obrir Cove i executar un script de Cove a `Safari Scripts` amb la pàgina actual i les teves `data` addicionals.

Desa això com a `Safari Scripts/reading_mode.user.js`:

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

Activa l'extensió una vegada a **Configuració › Apps › Safari › Extensions › Cove**, i permet-la als llocs que vulguis.

## Executa un script de Cove a la pàgina actual de Safari

Qualsevol script `.py`, `.mjs`, `.js`, `.ts` o `.sh` dins de `Safari Scripts` apareix al menú de la pàgina de Safari › **Cove**. En seleccionar-lo, s'envia l'URL, el títol, el text seleccionat, el text pla i l'HTML de la pàgina (fins a 1 MB cadascun) a Cove i s'executa l'script.

Llegeix la pàgina amb `extension.safari.getInput`, i envia un resum (més JavaScript opcional per executar-lo de tornada a la pàgina quan tornis a Safari) amb `extension.safari.setResult`:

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

## Gestiona elements compartits des de qualsevol app (`Share Scripts`)

Posa un script dins de `Share Scripts` a l'arrel de la carpeta de Cove i surt de Cove una vegada perquè l'extensió de Compartir el reconegui.

1. A Fotos, Safari, Notes o Arxius, toca **Compartir** › **Cove** (dins de **Més** la primera vegada) i tria el teu script.
2. El menú Compartir desa els elements i indica que obris Cove (les extensions de Compartir d'iOS no poden canviar d'app per si soles).
3. Obre Cove: si han passat menys de 5 minuts, l'script s'executa immediatament; entre 5 minuts i 24 hores, Cove t'ho pregunta abans.

Llegeix els elements compartits amb `extension.share.getInput`. Cada element té `type` (`"text"`, `"url"`, `"image"` o `"file"`). Les imatges i els fitxers es copien dins de `~/Cove SDK/Shared`:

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

## Exemples llestos per fer servir

Cove inclou exemples complets a **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: redissenya articles de la Viquipèdia i hi afegeix un botó Desa.
- `Safari Scripts/word_count.user.js`: compta paraules sota demanda des del menú d'extensions de Safari.
- `Safari Scripts/page_to_markdown.py`: desa la pàgina actual de Safari i la selecció com a Markdown i mostra un avís a Safari.
- `Share Scripts/share_inbox.py`: afegeix text, enllaços, fotos i fitxers compartits a `Share Inbox/Share Inbox.md`.

Copia aquestes dues carpetes a l'arrel de la carpeta de Cove i surt de Cove una vegada per provar-les. Tots els detalls: [extension.safari](../reference/extension.md#extension.safari.getInput) i [extension.share](../reference/extension.md#extension.share.getInput).

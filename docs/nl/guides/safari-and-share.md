# Scripts uitvoeren vanuit Safari en het deelmenu

Cove bevat twee iOS-extensies: een **Safari-extensie** (voor gebruikersscripts die webpagina's aanpassen en Cove-scripts die op de huidige pagina werken) en een **Deel-extensie** (om tekst, links, foto's en bestanden vanuit elke app naar je scripts te sturen).

## Waar de scripts staan

Zet je scripts in twee mappen boven in de map van Cove (Op mijn iPhone/iPad › Cove in de Bestanden-app):

- `Safari Scripts`: scripts voor Safari (`*.user.js`-paginascripts en `.py`-, `.mjs`-, `.js`-, `.ts`-, `.sh`-scripts van Cove).
- `Share Scripts`: Cove-scripts die in het iOS-deelmenu worden aangeboden.

Telkens wanneer je Cove verlaat, kopieert Cove de scriptlijst en `*.user.js`-bestanden naar de extensies. Je kunt `Safari Scripts` ook meteen synchroniseren en controleren wat de extensie ziet:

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

## Safari-gebruikersscripts (`*.user.js`)

Een `.user.js`-bestand in `Safari Scripts` draait rechtstreeks in Safari met standaard browser-API's.

- **Automatisch op overeenkomende sites**: voeg een `// ==UserScript==`-header toe met `@match` of `@include` (plus optioneel `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Op aanvraag vanuit het menu**: laat `@match` en `@include` weg. Het script draait alleen wanneer je het kiest in het extensiemenu van Safari, en wat het `return`t wordt in het menu getoond.
- **Overdragen aan Cove**: een paginascript kan niet rechtstreeks apparaat-API's gebruiken, dus roep cove.run('script.py', data) aan om Cove te openen en een Cove-script in `Safari Scripts` uit te voeren met de huidige pagina en je extra `data`.

Sla dit op als `Safari Scripts/reading_mode.user.js`:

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

Schakel de extensie eenmalig in via **Instellingen › Apps › Safari › Extensies › Cove** en sta deze toe op de gewenste sites.

## Een Cove-script uitvoeren op de huidige Safari-pagina

Elk `.py`-, `.mjs`-, `.js`-, `.ts`- of `.sh`-script in `Safari Scripts` verschijnt in het paginamenu van Safari › **Cove**. Als je het kiest, worden de URL, titel, geselecteerde tekst, platte tekst en HTML van de pagina (elk tot 1 MB) naar Cove gestuurd en wordt het script uitgevoerd.

Lees de pagina met `extension.safari.getInput` en stuur een samenvatting (plus optionele JavaScript om terug in de pagina uit te voeren wanneer je terugkeert naar Safari) met `extension.safari.setResult`:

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

## Gedeelde items uit elke app verwerken (`Share Scripts`)

Zet een script in `Share Scripts` boven in de map van Cove en verlaat Cove eenmalig zodat de deel-extensie het script kent.

1. Tik in Foto's, Safari, Notities of Bestanden op **Deel** › **Cove** (de eerste keer onder **Meer**) en kies je script.
2. Het deelmenu slaat de items op en geeft aan dat je Cove moet openen (iOS-deel-extensies kunnen niet zelf van app wisselen).
3. Open Cove: als er minder dan 5 minuten zijn verstreken, draait je script meteen; tussen 5 minuten en 24 uur vraagt Cove het eerst.

Lees de gedeelde items met `extension.share.getInput`. Elk item heeft `type` (`"text"`, `"url"`, `"image"` of `"file"`). Afbeeldingen en bestanden worden gekopieerd naar `~/Cove SDK/Shared`:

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

## Kant-en-klare voorbeelden

Cove bevat volledige voorbeelden in **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: geeft Wikipedia-artikelen een nieuwe opmaak en voegt een bewaarknop toe.
- `Safari Scripts/word_count.user.js`: telt woorden op aanvraag vanuit het extensiemenu van Safari.
- `Safari Scripts/page_to_markdown.py`: slaat de huidige Safari-pagina en selectie op als Markdown en toont een melding in Safari.
- `Share Scripts/share_inbox.py`: voegt gedeelde tekst, links, foto's en bestanden toe aan `Share Inbox/Share Inbox.md`.

Kopieer die twee mappen naar de bovenkant van de map van Cove en verlaat Cove eenmalig om ze uit te proberen. Volledige details: [extension.safari](../reference/extension.md#extension.safari.getInput) en [extension.share](../reference/extension.md#extension.share.getInput).

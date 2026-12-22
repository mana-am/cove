# Kør scripts fra Safari og Del-arket

Cove leveres med to iOS-udvidelser: en **Safari-udvidelse** (til brugerscripts, der ændrer websider, og Cove-scripts, der arbejder på den aktuelle side) og en **Del-udvidelse** (til at sende tekst, links, billeder og filer fra enhver app til dine scripts).

## Her ligger dine scripts

Læg dine scripts i to mapper øverst i Coves mappe (På min iPhone/iPad › Cove i appen Arkiver):

- `Safari Scripts`: scripts til Safari (`*.user.js`-sidescripts og `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove-scripts).
- `Share Scripts`: Cove-scripts, der vises i iOS-delingsarket.

Hver gang du forlader Cove, kopierer Cove scriptlisten og `*.user.js`-filerne til sine udvidelser. Du kan også synkronisere `Safari Scripts` med det samme og tjekke, hvad udvidelsen ser:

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

## Safari-brugerscripts (`*.user.js`)

En `.user.js`-fil i `Safari Scripts` kører direkte inde i Safari med standard browser-API'er.

- **Automatisk på matchende websites**: tilføj en `// ==UserScript==`-header med `@match` eller `@include` (samt valgfri `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Efter behov fra menuen**: udelad `@match` og `@include`. Scriptet kører kun, når du vælger det i Safaris udvidelsesmenu, og det, som det `return`erer, vises i menuen.
- **Overdragelse til Cove**: et sidescript kan ikke bruge enheds-API'er direkte, så kald cove.run('script.py', data) for at åbne Cove og køre et Cove-script i `Safari Scripts` med den aktuelle side og dine ekstra `data`.

Gem dette som `Safari Scripts/reading_mode.user.js`:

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

Slå udvidelsen til én gang under **Indstillinger › Apps › Safari › Udvidelser › Cove**, og tillad den på de websites, du ønsker.

## Kør et Cove-script på den aktuelle Safari-side

Ethvert `.py`-, `.mjs`-, `.js`-, `.ts`- eller `.sh`-script i `Safari Scripts` vises i Safaris sidemenu › **Cove**. Når du vælger det, sendes sidens URL, titel, markerede tekst, almindelige tekst og HTML (op til 1 MB hver) til Cove, og scriptet køres.

Læs siden med `extension.safari.getInput`, og send et resumé (samt valgfri JavaScript, der køres tilbage på siden, når du vender tilbage til Safari) med `extension.safari.setResult`:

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

## Håndter delte emner fra enhver app (`Share Scripts`)

Læg et script i `Share Scripts` øverst i Coves mappe, og forlad derefter Cove én gang, så delingsudvidelsen registrerer det.

1. I Fotos, Safari, Noter eller Arkiver skal du trykke på **Del** › **Cove** (under **Mere** første gang) og vælge dit script.
2. Del-arket gemmer emnerne og beder dig om at åbne Cove (iOS-delingsudvidelser kan ikke skifte app af sig selv).
3. Åbn Cove: hvis der er gået under 5 minutter, kører dit script med det samme; mellem 5 minutter og 24 timer spørger Cove først.

Læs de delte emner med `extension.share.getInput`. Hvert emne har `type` (`"text"`, `"url"`, `"image"` eller `"file"`). Billeder og filer kopieres til `~/Cove SDK/Shared`:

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

## Færdige eksempler

Cove indeholder komplette eksempler i **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: ændrer stilen på Wikipedia-artikler og tilføjer en Gem-knap.
- `Safari Scripts/word_count.user.js`: tæller ord efter behov fra Safaris udvidelsesmenu.
- `Safari Scripts/page_to_markdown.py`: gemmer den aktuelle Safari-side og markering som Markdown og viser en toast tilbage i Safari.
- `Share Scripts/share_inbox.py`: tilføjer delt tekst, links, billeder og filer til `Share Inbox/Share Inbox.md`.

Kopiér de to mapper til toppen af Coves mappe, og forlad Cove én gang for at prøve dem. Alle detaljer: [extension.safari](../reference/extension.md#extension.safari.getInput) og [extension.share](../reference/extension.md#extension.share.getInput).

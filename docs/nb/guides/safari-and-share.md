# Kjør skript fra Safari og delingsarket

Cove leveres med to iOS-tillegg: et **Safari-tillegg** (for brukerskript som endrer nettsider, og Cove-skript som jobber på den gjeldende siden) og et **delingstillegg** (for å sende tekst, lenker, bilder og filer fra hvilken som helst app til skriptene dine).

## Hvor skriptene ligger

Legg skriptene dine i to mapper øverst i Cove-mappen (På min iPhone/iPad › Cove i Filer-appen):

- `Safari Scripts`: skript for Safari (`*.user.js`-sideskript og `.py`-, `.mjs`-, `.js`-, `.ts`- og `.sh`-skript for Cove).
- `Share Scripts`: Cove-skript som vises i iOS-delingsarket.

Hver gang du forlater Cove, kopierer Cove skriptlisten og `*.user.js`-filene til tilleggene sine. Du kan også synkronisere `Safari Scripts` med én gang og sjekke hva tillegget ser:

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

## Brukerskript for Safari (`*.user.js`)

En `.user.js`-fil i `Safari Scripts` kjører direkte inne i Safari med standard nettleser-API-er.

- **Automatisk på matchende nettsteder**: legg til en `// ==UserScript==`-header med `@match` eller `@include` (samt valgfritt `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **På forespørsel fra menyen**: utelat `@match` og `@include`. Skriptet kjører bare når du velger det i Safaris tilleggsmeny, og det som returneres med `return`, vises i menyen.
- **Overlevering til Cove**: et sideskript kan ikke bruke enhets-API-er direkte, så kall cove.run('script.py', data) for å åpne Cove og kjøre et Cove-skript i `Safari Scripts` med den gjeldende siden og dine ekstra `data`.

Lagre dette som `Safari Scripts/reading_mode.user.js`:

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

Slå på tillegget én gang i **Innstillinger › Apper › Safari › Tillegg › Cove**, og gi det tilgang på nettstedene du ønsker.

## Kjør et Cove-skript på den gjeldende Safari-siden

Alle `.py`-, `.mjs`-, `.js`-, `.ts`- eller `.sh`-skript i `Safari Scripts` dukker opp i Safaris sidemeny › **Cove**. Når du velger et skript, sendes sidens URL, tittel, merkede tekst, rene tekst og HTML (opptil 1 MB hver) til Cove, og skriptet kjøres.

Les siden med `extension.safari.getInput`, og send tilbake et sammendrag (pluss valgfri JavaScript som kjøres på siden når du går tilbake til Safari) med `extension.safari.setResult`:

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

## Håndter delte elementer fra hvilken som helst app (`Share Scripts`)

Legg et skript i `Share Scripts` øverst i Cove-mappen, og forlat Cove én gang slik at delingstillegget oppdager det.

1. I Bilder, Safari, Notater eller Filer trykker du på **Del** › **Cove** (under **Mer** første gang) og velger skriptet ditt.
2. Delingsarket lagrer elementene og ber deg åpne Cove (iOS-delingstillegg kan ikke bytte app på egen hånd).
3. Åpne Cove: hvis det har gått mindre enn 5 minutter, kjører skriptet med én gang; mellom 5 minutter og 24 timer spør Cove først.

Les de delte elementene med `extension.share.getInput`. Hvert element har `type` (`"text"`, `"url"`, `"image"` eller `"file"`). Bilder og filer kopieres inn i `~/Cove SDK/Shared`:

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

## Ferdige eksempler

Cove leveres med komplette eksempler i **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: endrer utseendet på Wikipedia-artikler og legger til en Save-knapp.
- `Safari Scripts/word_count.user.js`: teller ord på forespørsel fra Safaris tilleggsmeny.
- `Safari Scripts/page_to_markdown.py`: lagrer den gjeldende Safari-siden og det merkede området som Markdown og viser en toast tilbake i Safari.
- `Share Scripts/share_inbox.py`: legger til delt tekst, lenker, bilder og filer i `Share Inbox/Share Inbox.md`.

Kopier de to mappene til toppen av Cove-mappen og forlat Cove én gang for å prøve dem. Fullstendige detaljer: [extension.safari](../reference/extension.md#extension.safari.getInput) og [extension.share](../reference/extension.md#extension.share.getInput).

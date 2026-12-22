# Kör skript från Safari och delningsbladet

Cove innehåller två iOS-tillägg: ett **Safari-tillägg** (för användarskript som ändrar webbsidor och Cove-skript som arbetar med den aktuella sidan) och ett **Delningstillägg** (för att skicka text, länkar, bilder och filer från valfri app till dina skript).

## Var skripten finns

Lägg dina skript i två mappar högst upp i Coves mapp (På min iPhone/iPad › Cove i appen Filer):

- `Safari Scripts`: skript för Safari (`*.user.js`-sidskript och `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove-skript).
- `Share Scripts`: Cove-skript som visas i delningsbladet i iOS.

Varje gång du lämnar Cove kopierar Cove skriptlistan och `*.user.js`-filerna till sina tillägg. Du kan också synkronisera `Safari Scripts` direkt och kontrollera vad tillägget ser:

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

## Användarskript i Safari (`*.user.js`)

En `.user.js`-fil i `Safari Scripts` körs direkt i Safari med vanliga webbläsar-API:er.

- **Automatiskt på matchande webbplatser**: lägg till en `// ==UserScript==`-header med `@match` eller `@include` (samt valfria `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Vid behov från menyn**: utelämna `@match` och `@include`. Skriptet körs bara när du väljer det i Safaris tilläggsmeny, och det som `return`eras visas i menyn.
- **Lämna över till Cove**: ett sidskript kan inte använda enhets-API:er direkt, så anropa cove.run('script.py', data) för att öppna Cove och köra ett Cove-skript i `Safari Scripts` med den aktuella sidan och dina extra `data`.

Spara detta som `Safari Scripts/reading_mode.user.js`:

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

Slå på tillägget en gång i **Inställningar › Appar › Safari › Tillägg › Cove**, och tillåt det på de webbplatser du vill.

## Kör ett Cove-skript på den aktuella Safari-sidan

Alla `.py`-, `.mjs`-, `.js`-, `.ts`- eller `.sh`-skript i `Safari Scripts` visas i Safaris sidmeny › **Cove**. När du väljer ett skickas sidans URL, titel, markerad text, oformaterad text och HTML (upp till 1 MB vardera) till Cove och skriptet körs.

Läs sidan med `extension.safari.getInput` och skicka en sammanfattning (samt valfri JavaScript som körs på sidan när du återvänder till Safari) med `extension.safari.setResult`:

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

## Hantera delade objekt från valfri app (`Share Scripts`)

Lägg ett skript i `Share Scripts` högst upp i Coves mapp och lämna sedan Cove en gång så att delningstillägget känner till det.

1. I Bilder, Safari, Anteckningar eller Filer trycker du på **Dela** › **Cove** (under **Mer** första gången) och väljer ditt skript.
2. Delningsbladet sparar objekten och ber dig öppna Cove (iOS-delningstillägg kan inte byta app på egen hand).
3. Öppna Cove: om det har gått mindre än 5 minuter körs ditt skript direkt; mellan 5 minuter och 24 timmar frågar Cove först.

Läs de delade objekten med `extension.share.getInput`. Varje objekt har `type` (`"text"`, `"url"`, `"image"` eller `"file"`). Bilder och filer kopieras till `~/Cove SDK/Shared`:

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

## Färdiga exempel

Cove innehåller kompletta exempel i **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: ändrar utseendet på Wikipedia-artiklar och lägger till en Spara-knapp.
- `Safari Scripts/word_count.user.js`: räknar ord vid behov från Safaris tilläggsmeny.
- `Safari Scripts/page_to_markdown.py`: sparar den aktuella Safari-sidan och markeringen som Markdown och visar en notis i Safari.
- `Share Scripts/share_inbox.py`: lägger till delad text, länkar, bilder och filer i `Share Inbox/Share Inbox.md`.

Kopiera de två mapparna till toppen av Coves mapp och lämna Cove en gång för att prova dem. Fullständig information: [extension.safari](../reference/extension.md#extension.safari.getInput) och [extension.share](../reference/extension.md#extension.share.getInput).

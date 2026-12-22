# Skripte aus Safari und dem Teilen-Menü ausführen

Cove bringt zwei iOS-Erweiterungen mit: eine **Safari-Erweiterung** (für Benutzerskripte, die Webseiten verändern, und Cove-Skripte, die mit der aktuellen Seite arbeiten) sowie eine **Teilen-Erweiterung** (um Texte, Links, Fotos und Dateien aus jeder App an deine Skripte zu senden).

## Speicherort der Skripte

Lege deine Skripte in zwei Ordner auf der obersten Ebene des Cove-Ordners (Auf meinem iPhone/iPad › Cove in der Dateien-App):

- `Safari Scripts`: Skripte für Safari (`*.user.js`-Seitenskripte sowie `.py`-, `.mjs`-, `.js`-, `.ts`- und `.sh`-Cove-Skripte).
- `Share Scripts`: Cove-Skripte, die im iOS-Teilen-Menü angeboten werden.

Immer wenn du Cove verlässt, kopiert Cove die Skriptliste und die `*.user.js`-Dateien in seine Erweiterungen. Du kannst `Safari Scripts` auch sofort synchronisieren und prüfen, was die Erweiterung sieht:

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

## Safari-Benutzerskripte (`*.user.js`)

Eine `.user.js`-Datei in `Safari Scripts` läuft direkt in Safari mit den standardmäßigen Browser-APIs.

- **Automatisch auf passenden Websites**: Füge einen `// ==UserScript==`-Header mit `@match` oder `@include` hinzu (sowie optional `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Bei Bedarf über das Menü**: Lass `@match` und `@include` weg. Das Skript wird dann nur ausgeführt, wenn du es im Erweiterungsmenü von Safari auswählst, und alles, was es über `return` zurückgibt, wird im Menü angezeigt.
- **Übergabe an Cove**: Ein Seitenskript kann nicht direkt auf Geräte-APIs zugreifen. Rufe daher cove.run('script.py', data) auf, um Cove zu öffnen und ein Cove-Skript in `Safari Scripts` mit der aktuellen Seite und deinen zusätzlichen `data` auszuführen.

Speichere dies als `Safari Scripts/reading_mode.user.js`:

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

Aktiviere die Erweiterung einmalig unter **Einstellungen › Apps › Safari › Erweiterungen › Cove** und erlaube sie für die gewünschten Websites.

## Ein Cove-Skript auf der aktuellen Safari-Seite ausführen

Jedes `.py`-, `.mjs`-, `.js`-, `.ts`- oder `.sh`-Skript in `Safari Scripts` erscheint im Seitenmenü von Safari unter **Cove**. Wenn du es auswählst, werden URL, Titel, ausgewählter Text, Klartext und HTML der Seite (jeweils bis zu 1 MB) an Cove gesendet und das Skript wird ausgeführt.

Lies die Seite mit `extension.safari.getInput` aus und sende eine Zusammenfassung (plus optionales JavaScript, das bei deiner Rückkehr zu Safari auf der Seite ausgeführt wird) mit `extension.safari.setResult` zurück:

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

## Geteilte Objekte aus jeder App verarbeiten (`Share Scripts`)

Lege ein Skript in `Share Scripts` auf der obersten Ebene des Cove-Ordners ab und verlasse Cove einmal, damit die Teilen-Erweiterung es erkennt.

1. Tippe in Fotos, Safari, Notizen oder Dateien auf **Teilen** › **Cove** (beim ersten Mal unter **Mehr**) und wähle dein Skript aus.
2. Das Teilen-Menü speichert die Objekte und weist dich an, Cove zu öffnen (iOS-Teilen-Erweiterungen können nicht selbstständig zu einer anderen App wechseln).
3. Öffne Cove: Sind weniger als 5 Minuten vergangen, startet dein Skript sofort; zwischen 5 Minuten und 24 Stunden fragt Cove zuerst nach.

Lies die geteilten Objekte mit `extension.share.getInput` aus. Jedes Objekt hat einen `type` (`"text"`, `"url"`, `"image"` oder `"file"`). Bilder und Dateien werden in `~/Cove SDK/Shared` kopiert:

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

## Fertige Beispiele

Cove enthält vollständige Beispiele unter **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: Passt das Design von Wikipedia-Artikeln an und fügt einen Speichern-Button hinzu.
- `Safari Scripts/word_count.user.js`: Zählt Wörter bei Bedarf über das Erweiterungsmenü von Safari.
- `Safari Scripts/page_to_markdown.py`: Speichert die aktuelle Safari-Seite und die Textauswahl als Markdown und zeigt in Safari eine Benachrichtigung an.
- `Share Scripts/share_inbox.py`: Fügt geteilte Texte, Links, Fotos und Dateien an `Share Inbox/Share Inbox.md` an.

Kopiere diese beiden Ordner auf die oberste Ebene des Cove-Ordners und verlasse Cove einmal, um sie auszuprobieren. Alle Details findest du unter [extension.safari](../reference/extension.md#extension.safari.getInput) und [extension.share](../reference/extension.md#extension.share.getInput).

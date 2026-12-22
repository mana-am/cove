# Webseite als Markdown speichern

`web.evaluate` lädt eine Seite unsichtbar und führt dein JavaScript darin aus; ein kleines Skript wandelt den Artikel dort in Markdown um, und dein Python- oder Node-Skript speichert ihn als Datei.

## Was du baust

`save_page.py https://example.com/post` schreibt `Clippings/<page title>.md` in den Ordner von Cove: den Titel, die Adresse sowie die Überschriften, Absätze, Listen, Links und den Code des Artikels.

Um ein Skript direkt über das Erweiterungsmenü von Safari oder das Teilen-Menü von iOS ohne Kurzbefehl auszuführen, sieh dir [Skripte aus Safari und dem Teilen-Menü ausführen](safari-and-share.md) an. Unten findest du den Weg über Kurzbefehle, wenn `web.evaluate` einen Link im Hintergrund abrufen soll.

## Was du brauchst

- Cove auf dem iPhone oder iPad und eine Netzwerkverbindung.
- Keine Berechtigungen.

## Das Seitenskript

`web.evaluate` führt JavaScript als Body einer async-Funktion innerhalb der geladenen Seite aus und gibt zurück, was per `return` zurückgegeben wird. Speichere dies als `Scripts/page-to-markdown.js`; sowohl das Python- als auch das Node-Skript verwenden es.

```js
const root = document.querySelector('article') || document.querySelector('main') || document.body;
const skip = new Set(['SCRIPT', 'STYLE', 'NAV', 'FOOTER', 'HEADER', 'ASIDE', 'NOSCRIPT', 'FORM']);
const tick = String.fromCharCode(96);

function inline(node) {
  let out = '';
  for (const child of node.childNodes) {
    if (child.nodeType === Node.TEXT_NODE) { out += child.textContent.replace(/\s+/g, ' '); continue; }
    if (child.nodeType !== Node.ELEMENT_NODE || skip.has(child.tagName)) continue;
    const text = inline(child);
    if (child.tagName === 'A' && child.href) out += '[' + text.trim() + '](' + child.href + ')';
    else if (child.tagName === 'STRONG' || child.tagName === 'B') out += '**' + text + '**';
    else if (child.tagName === 'EM' || child.tagName === 'I') out += '*' + text + '*';
    else if (child.tagName === 'CODE') out += tick + child.textContent + tick;
    else if (child.tagName === 'BR') out += '\n';
    else out += text;
  }
  return out;
}

function block(node, lines) {
  for (const child of node.children) {
    const tag = child.tagName;
    if (skip.has(tag)) continue;
    if (/^H[1-6]$/.test(tag)) lines.push('#'.repeat(Number(tag[1])) + ' ' + inline(child).trim());
    else if (tag === 'P') lines.push(inline(child).trim());
    else if (tag === 'UL' || tag === 'OL') {
      [...child.children].forEach((li, i) => lines.push((tag === 'OL' ? (i + 1) + '. ' : '- ') + inline(li).trim()));
    } else if (tag === 'PRE') lines.push(tick.repeat(3) + '\n' + child.textContent.trimEnd() + '\n' + tick.repeat(3));
    else if (tag === 'IMG' && child.src) lines.push('![' + (child.alt || '') + '](' + child.src + ')');
    else block(child, lines);
  }
  return lines;
}

return { title: document.title, url: location.href, markdown: block(root, []).filter((l) => l.trim()).join('\n\n') };
```

Es ist bewusst kurz gehalten. Seiten, die sich selbst mit JavaScript aufbauen, benötigen möglicherweise `wait_for` (Python) oder `waitFor` (Node): einen CSS-Selektor, auf den gewartet wird, bevor das Skript ausgeführt wird.

<a id="in-python"></a>

## Das Skript in Python

Speichere es als `Scripts/save_page.py`.

```python
import re
import sys
from pathlib import Path

import cove

here = Path(__file__).parent
url = sys.argv[1] if len(sys.argv) > 1 else cove.shortcuts.get_input()
if not url:
    url = cove.ui.prompt(title="Save which page?", fields=[{"placeholder": "https://", "keyboard": "url"}])
if not url:
    sys.exit("No page given.")

page = cove.web.evaluate(url=url.strip(), script=(here / "page-to-markdown.js").read_text(), timeout=60)

name = re.sub(r"[^\w\- ]+", "", page["title"]).strip()[:80] or "page"
folder = here.parent / "Clippings"
folder.mkdir(exist_ok=True)
path = folder / f"{name}.md"
path.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['markdown']}\n")

print(path)
cove.shortcuts.set_output(value=str(path))
```

Die Seite stammt in dieser Reihenfolge aus: dem ersten Argument, der Eingabe eines Kurzbefehls oder einer Abfrage auf dem Bildschirm. `ui.prompt` gibt `None` zurück, wenn du auf „Abbrechen“ tippst.

Wenn du Pythons eigene Werkzeuge bevorzugst, gibt `cove.web.get_html(url=...)` das HTML der Seite zurück, nachdem ihr JavaScript ausgeführt wurde, und Beautiful Soup (vorinstalliert) kann es zerlegen.

<a id="in-node"></a>

## Das Skript in Node

Speichere es als `Scripts/save-page.mjs`.

```js
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { shortcuts, ui, web } from 'cove';

const here = new URL('./', import.meta.url);
let url = process.argv[2] ?? (await shortcuts.getInput());
if (!url) url = await ui.prompt({ title: 'Save which page?', fields: [{ placeholder: 'https://', keyboard: 'url' }] });
if (!url) {
  console.error('No page given.');
  process.exit(1);
}

const script = readFileSync(new URL('page-to-markdown.js', here), 'utf8');
const page = await web.evaluate({ url: url.trim(), script, timeout: 60 });

const name = page.title.replace(/[^\w\- ]+/g, '').trim().slice(0, 80) || 'page';
const folder = new URL('../Clippings/', here);
mkdirSync(folder, { recursive: true });
const path = new URL(encodeURIComponent(name) + '.md', folder);
writeFileSync(path, `# ${page.title}\n\n<${page.url}>\n\n${page.markdown}\n`);

console.log(decodeURIComponent(path.pathname));
await shortcuts.setOutput({ value: decodeURIComponent(path.pathname) });
```

## Ausführen

Im Terminal von Cove, aus dem Ordner von Cove heraus:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Oder öffne das Skript und tippe auf „Ausführen“: Es fragt nach der Adresse.

## Über das Teilen-Menü von Safari

Ein Kurzbefehl kann im Teilen-Menü sitzen und die Seite an dein Skript übergeben:

1. Erstelle in Kurzbefehle einen neuen Kurzbefehl. Aktiviere in den Details **Im Teilen-Menü anzeigen** und erlaube ihm, URLs zu empfangen.
2. Füge die Aktion **Shell-Befehl ausführen** von Cove hinzu. Befehl: `python3 Scripts/save_page.py`. Eingabe: Kurzbefehleingabe.
3. Füge optional „Ergebnis anzeigen“ hinzu, um den Pfad der gespeicherten Datei zu sehen.

Tippe in Safari auf „Teilen“ und wähle den Kurzbefehl. Der Befehl wird im Ordner von Cove ausgeführt, ohne Cove zu öffnen. Das Skript liest die Adresse mit `shortcuts.getInput()` und gibt den Pfad mit `shortcuts.set_output()` zurück. Mehr dazu unter [Skripte über Kurzbefehle ausführen](shortcuts.md).

Über das Teilen-Menü hat das Skript kein Fenster, sodass `ui.prompt` mit `needs-foreground` fehlschlagen würde. Es wird nur erreicht, wenn keine Adresse übergeben wurde.

## Eine Kopie an einem anderen Ort behalten

Wenn du es in Cove ausführst, kannst du die Datei auch anbieten:

- `cove.data.file_export.save(path=str(path))` lässt dich eine Kopie an einem beliebigen Ort in der Dateien-App speichern.
- `cove.device.share_sheet.share(paths=[str(path)])` öffnet das Teilen-Menü (Notizen, Mail, AirDrop).

Beide erfordern, dass Cove auf dem Bildschirm geöffnet ist, und geben `None` zurück, wenn du sie schließt.

## Was schiefgehen kann

- `timeout`: Die Seite wurde nicht rechtzeitig geladen. Erhöhe `timeout` (bis zu 290 Sekunden) oder überprüfe das Netzwerk.
- `busy`: Es laden mehr als vier `web.*`-Seiten gleichzeitig. Warte und versuche es erneut.
- `invalid-input`: Die Adresse ist kein http- oder https-Link.
- Das Markdown ist leer oder enthält Menüs: Die Seite hält ihren Text außerhalb von `article` und `main`. Ändere die erste Zeile des Seitenskripts auf den richtigen CSS-Selektor.

## Nächste Schritte

- Ein kürzeres Beispiel: `web_summary.mjs` im Ordner `cove-sdk` der Beispiele von Cove holt den Titel und Text einer Seite mit `web.evaluate` und fasst ihn auf dem Gerät zusammen.
- Stattdessen ein Bild einer Seite aufnehmen: [web.screenshot](../reference/web.md#web.screenshot).
- Den gespeicherten Text auf dem Gerät zusammenfassen: [Zwischenablage zusammenfassen](summarize-clipboard.md).

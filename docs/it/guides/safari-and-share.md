# Esegui script da Safari e dal foglio di condivisione

Cove include due estensioni iOS: un'**estensione di Safari** (per gli user script che modificano le pagine web e gli script di Cove che lavorano sulla pagina corrente) e un'**estensione di condivisione** (per inviare testo, link, foto e file da qualsiasi app ai tuoi script).

## Dove si trovano gli script

Metti i tuoi script in due cartelle nella directory principale di Cove (Su iPhone/iPad › Cove nell'app File):

- `Safari Scripts`: script per Safari (script di pagina `*.user.js` e script di Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: script di Cove disponibili nel foglio di condivisione di iOS.

Ogni volta che esci da Cove, l'app copia l'elenco degli script e i file `*.user.js` nelle sue estensioni. Puoi anche sincronizzare subito `Safari Scripts` e verificare cosa vede l'estensione:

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

## User script di Safari (`*.user.js`)

Un file `.user.js` in `Safari Scripts` viene eseguito direttamente in Safari con le API standard del browser.

- **Automatici sui siti corrispondenti**: aggiungi un'intestazione `// ==UserScript==` con `@match` o `@include` (più eventuali `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Su richiesta dal menu**: ometti `@match` e `@include`. Lo script viene eseguito solo quando lo selezioni dal menu dell'estensione di Safari e tutto ciò che restituisce con `return` viene mostrato nel menu.
- **Passaggio a Cove**: uno script di pagina non può usare direttamente le API del dispositivo, quindi chiama cove.run('script.py', data) per aprire Cove ed eseguire uno script di Cove in `Safari Scripts` con la pagina corrente e i tuoi `data` aggiuntivi.

Salva questo codice come `Safari Scripts/reading_mode.user.js`:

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

Attiva l'estensione una volta in **Impostazioni › App › Safari › Estensioni › Cove** e consentila sui siti che preferisci.

## Esegui uno script di Cove sulla pagina corrente di Safari

Qualsiasi script `.py`, `.mjs`, `.js`, `.ts` o `.sh` in `Safari Scripts` compare nel menu della pagina di Safari › **Cove**. Selezionandolo, invii a Cove l'URL, il titolo, il testo selezionato, il testo semplice e l'HTML della pagina (fino a 1 MB ciascuno) ed esegui lo script.

Leggi la pagina con `extension.safari.getInput` e invia un riepilogo (più eventuale JavaScript da eseguire nella pagina al tuo ritorno in Safari) con `extension.safari.setResult`:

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

## Gestisci elementi condivisi da qualsiasi app (`Share Scripts`)

Metti uno script in `Share Scripts` nella directory principale di Cove, poi esci da Cove una volta in modo che l'estensione di condivisione lo rilevi.

1. In Foto, Safari, Note o File, tocca **Condividi** › **Cove** (sotto **Altro** la prima volta) e scegli il tuo script.
2. Il foglio di condivisione salva gli elementi e ti chiede di aprire Cove (le estensioni di condivisione iOS non possono cambiare app autonomamente).
3. Apri Cove: se sono passati meno di 5 minuti, lo script parte subito; tra 5 minuti e 24 ore, Cove chiede prima conferma.

Leggi gli elementi condivisi con `extension.share.getInput`. Ogni elemento ha `type` (`"text"`, `"url"`, `"image"` o `"file"`). Le immagini e i file vengono copiati in `~/Cove SDK/Shared`:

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

## Esempi pronti all'uso

Cove include esempi completi in **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: cambia lo stile degli articoli di Wikipedia e aggiunge un pulsante Salva.
- `Safari Scripts/word_count.user.js`: conta le parole su richiesta dal menu dell'estensione di Safari.
- `Safari Scripts/page_to_markdown.py`: salva la pagina corrente di Safari e la selezione in Markdown e mostra un avviso in Safari.
- `Share Scripts/share_inbox.py`: aggiunge testo, link, foto e file condivisi in `Share Inbox/Share Inbox.md`.

Copia queste due cartelle nella directory principale di Cove ed esci da Cove una volta per provarle. Dettagli completi: [extension.safari](../reference/extension.md#extension.safari.getInput) e [extension.share](../reference/extension.md#extension.share.getInput).

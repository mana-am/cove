# Salva una pagina web in Markdown

`web.evaluate` carica una pagina web in background ed esegue il tuo codice JavaScript al suo interno; un piccolo script trasforma l'articolo in Markdown e il tuo script Python o Node lo salva come file.

## Cosa realizzerai

`save_page.py https://example.com/post` scrive `Clippings/<page title>.md` nella cartella di Cove: il titolo, l'indirizzo e i titoli, paragrafi, elenchi, link e codice dell'articolo.

Per eseguire uno script direttamente dal menu dell'estensione di Safari o dal menu di condivisione di iOS senza un comando rapido, consulta [Eseguire script da Safari e dal menu di condivisione](safari-and-share.md). Di seguito trovi il metodo con il comando rapido quando vuoi che `web.evaluate` recuperi un link in background.

## Cosa ti serve

- Cove su iPhone o iPad e una connessione di rete.
- Nessun permesso.

## Lo script della pagina

`web.evaluate` esegue JavaScript come corpo di una funzione asincrona all'interno della pagina caricata e restituisce ciò che viene passato a `return`. Salva questo codice come `Scripts/page-to-markdown.js`; lo usano sia lo script Python sia quello Node.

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

È breve di proposito. Le pagine che si costruiscono con JavaScript potrebbero aver bisogno di `wait_for` (Python) o `waitFor` (Node): un selettore CSS da attendere prima che lo script venga eseguito.

<a id="in-python"></a>

## Lo script in Python

Salvalo come `Scripts/save_page.py`.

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

La pagina proviene, in ordine, da: il primo argomento, l'input di un comando rapido o una richiesta sullo schermo. `ui.prompt` restituisce `None` quando tocchi Annulla.

Se preferisci gli strumenti propri di Python, `cove.web.get_html(url=...)` restituisce l'HTML della pagina dopo l'esecuzione del relativo JavaScript e Beautiful Soup (preinstallato) può analizzarlo.

<a id="in-node"></a>

## Lo script in Node

Salvalo come `Scripts/save-page.mjs`.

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

## Eseguilo

Nel terminale di Cove, dalla cartella di Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Oppure apri lo script e tocca Esegui: ti chiederà l'indirizzo.

## Dal menu di condivisione di Safari

Un comando rapido può stare nel menu di condivisione e passare la pagina al tuo script:

1. In Comandi Rapidi, crea un nuovo comando rapido. Nei dettagli, attiva **Mostra nel menu di condivisione** e consenti la ricezione di URL.
2. Aggiungi l'azione **Run Shell Command** di Cove. Comando: `python3 Scripts/save_page.py`. Input: Input comando rapido.
3. Facoltativamente, aggiungi Mostra risultato per vedere il percorso del file salvato.

In Safari, tocca Condividi e scegli il comando rapido. Il comando viene eseguito nella cartella di Cove senza aprire Cove. Lo script legge l'indirizzo con `shortcuts.getInput()` e restituisce il percorso con `shortcuts.set_output()`. Scopri di più in [Eseguire script da Comandi Rapidi](shortcuts.md).

Dal menu di condivisione lo script non ha una finestra, quindi `ui.prompt` fallirebbe con `needs-foreground`. Viene raggiunto solo quando non è arrivato alcun indirizzo.

## Salva una copia altrove

Quando lo esegui in Cove, puoi anche condividere o esportare il file:

- `cove.data.file_export.save(path=str(path))` ti permette di salvare una copia ovunque nell'app File.
- `cove.device.share_sheet.share(paths=[str(path)])` apre il menu di condivisione (Note, Mail, AirDrop).

Entrambi richiedono che Cove sia aperto sullo schermo e restituiscono `None` quando li chiudi.

## Cosa può andare storto

- `timeout`: la pagina non si è caricata in tempo. Aumenta `timeout` (fino a 290 secondi) o controlla la rete.
- `busy`: più di quattro pagine `web.*` si stanno caricando contemporaneamente. Attendi e riprova.
- `invalid-input`: l'indirizzo non è un link http o https.
- Il Markdown è vuoto o contiene menu: la pagina mantiene il testo fuori da `article` e `main`. Cambia la prima riga dello script della pagina con il selettore CSS giusto.

## Prossimi passi

- Un esempio più breve: `web_summary.mjs` nella cartella `cove-sdk` degli Esempi di Cove ottiene il titolo e il testo di una pagina con `web.evaluate` e li riassume sul dispositivo.
- Scatta invece un'immagine della pagina: [web.screenshot](../reference/web.md#web.screenshot).
- Riassumi il testo salvato sul dispositivo: [Riassumere gli appunti](summarize-clipboard.md).

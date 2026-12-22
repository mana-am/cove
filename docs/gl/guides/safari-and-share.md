# Executar scripts desde Safari e a folla de compartir

Cove inclúe dúas extensións para iOS: unha **extensión de Safari** (para scripts de usuario que modifican páxinas web e scripts de Cove que traballan na páxina actual) e unha **extensión de Compartir** (para enviar texto, ligazóns, fotos e ficheiros desde calquera app aos teus scripts).

## Onde se gardan os scripts

Garda os teus scripts en dous cartafoles na raíz do cartafol de Cove (No meu iPhone/iPad › Cove na app Arquivos):

- `Safari Scripts`: scripts para Safari (scripts de páxina `*.user.js` e scripts de Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: scripts de Cove dispoñibles na folla de compartir de iOS.

Cada vez que saes de Cove, a app copia a lista de scripts e os ficheiros `*.user.js` ás súas extensións. Tamén podes sincronizar `Safari Scripts` ao instante e comprobar o que ve a extensión:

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

## Scripts de usuario de Safari (`*.user.js`)

Un ficheiro `.user.js` en `Safari Scripts` execútase directamente dentro de Safari coas API estándar do navegador.

- **Automático en sitios coincidentes**: engade unha cabeceira `// ==UserScript==` con `@match` ou `@include` (ademais de `@exclude`, `@exclude-match`, `@run-at`, `@inject-into` opcionais).
- **Baixo demanda desde o menú**: omite `@match` e `@include`. O script execútase só cando o escolles no menú da extensión de Safari e o que devolva con `return` móstrase no menú.
- **Pasar o control a Cove**: un script de páxina non pode usar as API do dispositivo directamente, así que chama a cove.run('script.py', data) para abrir Cove e executar un script de Cove en `Safari Scripts` coa páxina actual e os teus `data` adicionais.

Garda isto como `Safari Scripts/reading_mode.user.js`:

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

Activa a extensión unha vez en **Axustes › Apps › Safari › Extensións › Cove** e permítea nos sitios que queiras.

## Executar un script de Cove na páxina actual de Safari

Calquera script `.py`, `.mjs`, `.js`, `.ts` ou `.sh` en `Safari Scripts` aparece no menú da páxina de Safari › **Cove**. Ao escollelo, envía o URL, o título, o texto seleccionado, o texto plano e o HTML da páxina (até 1 MB cada un) a Cove e executa o script.

Le a páxina con `extension.safari.getInput` e envía un resumo (ademais de JavaScript opcional para executar de volta na páxina cando volvas a Safari) con `extension.safari.setResult`:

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

## Xestionar elementos compartidos desde calquera app (`Share Scripts`)

Pon un script en `Share Scripts` na raíz do cartafol de Cove e logo sae de Cove unha vez para que a extensión de compartir o recoñeza.

1. En Fotos, Safari, Notas ou Arquivos, toca **Compartir** › **Cove** (en **Máis** a primeira vez) e escolle o teu script.
2. A folla de compartir garda os elementos e indica que abras Cove (as extensións de compartir de iOS non poden cambiar de app por si soas).
3. Abre Cove: se pasaron menos de 5 minutos, o script execútase de inmediato; entre 5 minutos e 24 horas, Cove pregunta antes.

Le os elementos compartidos con `extension.share.getInput`. Cada elemento ten `type` (`"text"`, `"url"`, `"image"` ou `"file"`). As imaxes e os ficheiros cópianse en `~/Cove SDK/Shared`:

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

## Exemplos listos para usar

Cove inclúe exemplos completos en **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: redeseña os artigos da Wikipedia e engade un botón Gardar.
- `Safari Scripts/word_count.user.js`: conta palabras baixo demanda desde o menú da extensión de Safari.
- `Safari Scripts/page_to_markdown.py`: garda a páxina actual de Safari e a selección como Markdown e mostra unha notificación de volta en Safari.
- `Share Scripts/share_inbox.py`: engade texto, ligazóns, fotos e ficheiros compartidos ao final de `Share Inbox/Share Inbox.md`.

Copia eses dous cartafoles á raíz do cartafol de Cove e sae de Cove unha vez para probalos. Todos os detalles: [extension.safari](../reference/extension.md#extension.safari.getInput) e [extension.share](../reference/extension.md#extension.share.getInput).

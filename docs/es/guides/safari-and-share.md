# Ejecuta scripts desde Safari y la hoja de compartir

Cove incluye dos extensiones de iOS: una **extensión de Safari** (para scripts de usuario que modifican páginas web y scripts de Cove que trabajan sobre la página actual) y una **extensión para compartir** (para enviar texto, enlaces, fotos y archivos desde cualquier app a tus scripts).

## Dónde se guardan los scripts

Guarda tus scripts en dos carpetas en el nivel superior de la carpeta de Cove (En mi iPhone/iPad › Cove en la app Archivos):

- `Safari Scripts`: scripts para Safari (scripts de página `*.user.js` y scripts de Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: scripts de Cove disponibles en la hoja de compartir de iOS.

Cada vez que sales de Cove, la app copia la lista de scripts y los archivos `*.user.js` a sus extensiones. También puedes sincronizar `Safari Scripts` al instante y comprobar qué ve la extensión:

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

Un archivo `.user.js` en `Safari Scripts` se ejecuta directamente dentro de Safari con las API estándar del navegador.

- **Automático en sitios coincidentes**: añade una cabecera `// ==UserScript==` con `@match` o `@include` (además de `@exclude`, `@exclude-match`, `@run-at` o `@inject-into` opcionales).
- **Bajo demanda desde el menú**: omite `@match` e `@include`. El script solo se ejecuta cuando lo eliges en el menú de la extensión en Safari, y lo que devuelva con `return` se muestra en el menú.
- **Pasar el control a Cove**: un script de página no puede usar las API del dispositivo directamente, así que llama a cove.run('script.py', data) para abrir Cove y ejecutar un script de Cove en `Safari Scripts` con la página actual y tus datos adicionales `data`.

Guarda esto como `Safari Scripts/reading_mode.user.js`:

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

Activa la extensión una vez en **Ajustes › Apps › Safari › Extensiones › Cove** y concédele permiso en los sitios que quieras.

## Ejecuta un script de Cove en la página actual de Safari

Cualquier script `.py`, `.mjs`, `.js`, `.ts` o `.sh` en `Safari Scripts` aparece en el menú de página de Safari › **Cove**. Al elegirlo, se envían a Cove la URL, el título, el texto seleccionado, el texto plano y el HTML de la página (hasta 1 MB cada uno) y se ejecuta el script.

Lee la página con `extension.safari.getInput` y envía un resumen (además de JavaScript opcional para ejecutar de vuelta en la página al regresar a Safari) con `extension.safari.setResult`:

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

## Procesa elementos compartidos desde cualquier app (`Share Scripts`)

Pon un script en `Share Scripts`, en el nivel superior de la carpeta de Cove, y sal de Cove una vez para que la extensión para compartir lo detecte.

1. En Fotos, Safari, Notas o Archivos, toca **Compartir** › **Cove** (en **Más** la primera vez) y elige tu script.
2. La hoja de compartir guarda los elementos y te indica que abras Cove (las extensiones para compartir de iOS no pueden cambiar de app por sí solas).
3. Abre Cove: si han pasado menos de 5 minutos, tu script se ejecuta de inmediato; entre 5 minutos y 24 horas, Cove pregunta primero.

Lee los elementos compartidos con `extension.share.getInput`. Cada elemento tiene `type` (`"text"`, `"url"`, `"image"` o `"file"`). Las imágenes y los archivos se copian en `~/Cove SDK/Shared`:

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

## Ejemplos listos para usar

Cove incluye ejemplos completos en **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: rediseña artículos de Wikipedia y añade un botón para guardar.
- `Safari Scripts/word_count.user.js`: cuenta palabras bajo demanda desde el menú de la extensión en Safari.
- `Safari Scripts/page_to_markdown.py`: guarda la página actual de Safari y la selección como Markdown y muestra un aviso en Safari.
- `Share Scripts/share_inbox.py`: añade texto, enlaces, fotos y archivos compartidos a `Share Inbox/Share Inbox.md`.

Copia esas dos carpetas al nivel superior de la carpeta de Cove y sal de Cove una vez para probarlos. Todos los detalles: [extension.safari](../reference/extension.md#extension.safari.getInput) y [extension.share](../reference/extension.md#extension.share.getInput).

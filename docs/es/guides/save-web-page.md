# Guardar una página web como Markdown

`web.evaluate` carga una página en segundo plano y ejecuta tu JavaScript en ella; un pequeño script convierte el artículo a Markdown y tu script de Python o Node lo guarda como un archivo.

## Qué vas a crear

`save_page.py https://example.com/post` escribe `Clippings/<page title>.md` en la carpeta de Cove: el título, la dirección y los encabezados, párrafos, listas, enlaces y código del artículo.

Para ejecutar un script directamente desde el menú de extensiones de Safari o la hoja de compartir de iOS sin usar un atajo, consulta [Ejecutar scripts desde Safari y la hoja de compartir](safari-and-share.md). A continuación tienes la opción con atajos para cuando quieras que `web.evaluate` obtenga un enlace en segundo plano.

## Qué necesitas

- Cove en iPhone o iPad, y conexión a internet.
- Sin permisos.

## El script de la página

`web.evaluate` ejecuta JavaScript como el cuerpo de una función asíncrona dentro de la página cargada y devuelve lo que esta retorna con `return`. Guárdalo como `Scripts/page-to-markdown.js`; tanto el script de Python como el de Node lo utilizan.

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

Es corto a propósito. Las páginas que se construyen con JavaScript pueden necesitar `wait_for` (Python) o `waitFor` (Node): un selector CSS al que esperar antes de que se ejecute el script.

<a id="in-python"></a>

## El script en Python

Guárdalo como `Scripts/save_page.py`.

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

La página se obtiene, en orden, de: el primer argumento, la entrada de un atajo o una pregunta en pantalla. `ui.prompt` devuelve `None` si tocas Cancelar.

Si prefieres las herramientas propias de Python, `cove.web.get_html(url=...)` devuelve el HTML de la página después de ejecutarse su JavaScript, y Beautiful Soup (preinstalado) puede analizarlo.

<a id="in-node"></a>

## El script en Node

Guárdalo como `Scripts/save-page.mjs`.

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

## Ejecútalo

En la terminal de Cove, desde la carpeta de Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

O abre el script y toca Ejecutar: te pedirá la dirección.

## Desde el menú compartir de Safari

Un atajo puede aparecer en el menú compartir y pasar la página a tu script:

1. En Atajos, crea un atajo nuevo. En sus detalles, activa **Mostrar en la hoja de compartir** y permite que reciba URL.
2. Añade la acción **Run Shell Command** de Cove. Comando: `python3 Scripts/save_page.py`. Entrada: Entrada del atajo.
3. Opcionalmente, añade Mostrar resultado para ver la ruta del archivo guardado.

En Safari, toca Compartir y elige el atajo. El comando se ejecuta en la carpeta de Cove sin abrir Cove. El script lee la dirección con `shortcuts.getInput()` y devuelve la ruta con `shortcuts.set_output()`. Más información en [Ejecutar scripts desde Atajos](shortcuts.md).

Desde el menú compartir, el script no tiene ventana, por lo que `ui.prompt` fallaría con `needs-foreground`. Solo se llega a él cuando no se recibe ninguna dirección.

## Guarda una copia en otro lugar

Cuando lo ejecutes en Cove, también puedes ofrecer el archivo:

- `cove.data.file_export.save(path=str(path))` te permite guardar una copia en cualquier lugar de la app Archivos.
- `cove.device.share_sheet.share(paths=[str(path)])` abre la hoja de compartir (Notas, Mail, AirDrop).

Ambos necesitan que Cove esté abierto en pantalla y devuelven `None` cuando los cierras.

## Qué puede salir mal

- `timeout`: la página no cargó a tiempo. Aumenta `timeout` (hasta 290 segundos) o comprueba la conexión.
- `busy`: se están cargando más de cuatro páginas `web.*` a la vez. Espera e inténtalo de nuevo.
- `invalid-input`: la dirección no es un enlace http o https.
- El Markdown está vacío o incluye menús: la página guarda su texto fuera de `article` y `main`. Cambia la primera línea del script de la página por el selector CSS adecuado.

## Siguientes pasos

- Un ejemplo más corto: `web_summary.mjs` en la carpeta `cove-sdk` de los ejemplos de Cove obtiene el título y el texto de una página con `web.evaluate` y lo resume en el dispositivo.
- Haz una captura de una página en su lugar: [web.screenshot](../reference/web.md#web.screenshot).
- Resume el texto guardado en el dispositivo: [Resumir el portapapeles](summarize-clipboard.md).

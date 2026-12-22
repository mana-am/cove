# Garda unha páxina web como Markdown

`web.evaluate` carga unha páxina en segundo plano e executa o teu JavaScript nela; un pequeno script alí converte o artigo a Markdown e o teu script de Python ou Node gárdao como un ficheiro.

## O que vas crear

`save_page.py https://example.com/post` escribe `Clippings/<page title>.md` no cartafol de Cove: o título, o enderezo e os encabezados, parágrafos, listas, ligazóns e código do artigo.

Para executar un script directamente desde o menú de extensións de Safari ou a folla de compartir de iOS sen un atallo, consulta [Executar scripts desde Safari e a folla de compartir](safari-and-share.md). Abaixo tes o método con atallo para cando queiras que `web.evaluate` obteña unha ligazón en segundo plano.

## O que necesitas

- Cove no iPhone ou iPad, e conexión á rede.
- Sen permisos.

## O script da páxina

`web.evaluate` executa JavaScript como o corpo dunha función asíncrona dentro da páxina cargada e devolve o que esta fai `return`. Garda isto como `Scripts/page-to-markdown.js`; tanto o script de Python como o de Node úsano.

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

É curto a propósito. As páxinas que se constrúen con JavaScript poden necesitar `wait_for` (Python) ou `waitFor` (Node): un selector CSS polo que agardar antes de que se execute o script.

<a id="in-python"></a>

## O script en Python

Gárdao como `Scripts/save_page.py`.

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

A páxina obtense, por orde, de: o primeiro argumento, a entrada dun atallo ou unha pregunta na pantalla. `ui.prompt` devolve `None` cando tocas Cancelar.

Se prefires as ferramentas propias de Python, `cove.web.get_html(url=...)` devolve o HTML da páxina despois de executarse o seu JavaScript, e Beautiful Soup (preinstalado) pode analizalo.

<a id="in-node"></a>

## O script en Node

Gárdao como `Scripts/save-page.mjs`.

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

## Execútao

No terminal de Cove, desde o cartafol de Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Ou abre o script e toca Executar: pedirache o enderezo.

## Desde o menú de compartir de Safari

Un atallo pode estar no menú de compartir e pasarlle a páxina ao teu script:

1. En Atallos, crea un novo atallo. Nos seus detalles, activa **Mostrar na folla de compartir** e permítelle recibir URL.
2. Engade a acción **Executar comando de shell** de Cove. Comando: `python3 Scripts/save_page.py`. Entrada: Entrada do atallo.
3. Opcionalmente, engade Mostrar resultado para ver a ruta do ficheiro gardado.

En Safari, toca Compartir e escolle o atallo. O comando execútase no cartafol de Cove sen abrir Cove. O script le o enderezo con `shortcuts.getInput()` e devolve a ruta con `shortcuts.set_output()`. Tes máis información en [Executar scripts desde Atallos](shortcuts.md).

Desde o menú de compartir o script non ten xanela, polo que `ui.prompt` fallaría con `needs-foreground`. Só se chega a el cando non entrou ningún enderezo.

## Garda unha copia noutro lugar

Cando o executes en Cove, tamén podes ofrecer o ficheiro:

- `cove.data.file_export.save(path=str(path))` permíteche gardar unha copia en calquera lugar da app Arquivos.
- `cove.device.share_sheet.share(paths=[str(path)])` abre a folla de compartir (Notas, Mail, AirDrop).

Ambos precisan que Cove estea aberto na pantalla e devolven `None` cando os pechas.

## Que pode saír mal

- `timeout`: a páxina non cargou a tempo. Aumenta `timeout` (ata 290 segundos) ou comproba a rede.
- `busy`: hai máis de catro páxinas `web.*` cargando á vez. Agarda e téntao de novo.
- `invalid-input`: o enderezo non é unha ligazón http ou https.
- O Markdown está baleiro ou ten menús: a páxina garda o seu texto fóra de `article` e `main`. Cambia a primeira liña do script da páxina polo selector CSS axeitado.

## Seguintes pasos

- Un exemplo máis curto: `web_summary.mjs` no cartafol `cove-sdk` dos Exemplos de Cove obtén o título e o texto dunha páxina con `web.evaluate` e resúmeo no dispositivo.
- Fai unha captura dunha páxina no seu lugar: [web.screenshot](../reference/web.md#web.screenshot).
- Resume o texto gardado no dispositivo: [Resumir o portapapeis](summarize-clipboard.md).

# Guardar uma página web como Markdown

`web.evaluate` carrega uma página em segundo plano e executa o seu JavaScript nessa página; um pequeno script converte o artigo para Markdown e o seu script Python ou Node guarda-o como um ficheiro.

## O que vai criar

`save_page.py https://example.com/post` cria `Clippings/<page title>.md` na pasta do Cove: o título, o endereço e os títulos, parágrafos, listas, ligações e código do artigo.

Para executar um script diretamente a partir do menu de extensões do Safari ou da folha de partilha do iOS sem um atalho, consulte [Executar scripts a partir do Safari e da folha de partilha](safari-and-share.md). Abaixo está a forma com atalho quando pretende que `web.evaluate` obtenha uma ligação em segundo plano.

## O que precisa

- O Cove no iPhone ou iPad, e ligação à rede.
- Sem permissões.

## O script da página

`web.evaluate` executa JavaScript como o corpo de uma função assíncrona dentro da página carregada e devolve o que esta retornar com `return`. Guarde isto como `Scripts/page-to-markdown.js`; tanto o script Python como o Node utilizam-no.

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

É curto de propósito. Páginas que se constroem com JavaScript podem precisar de `wait_for` (Python) ou `waitFor` (Node): um seletor CSS a aguardar antes de o script ser executado.

<a id="in-python"></a>

## O script em Python

Guarde-o como `Scripts/save_page.py`.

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

A página vem, por ordem, de: o primeiro argumento, a entrada de um atalho ou uma pergunta no ecrã. `ui.prompt` devolve `None` quando toca em Cancelar.

Se preferir as ferramentas próprias do Python, `cove.web.get_html(url=...)` devolve o HTML da página depois de o JavaScript ser executado, e o Beautiful Soup (pré-instalado) pode analisá-lo.

<a id="in-node"></a>

## O script em Node

Guarde-o como `Scripts/save-page.mjs`.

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

## Executar

No terminal do Cove, a partir da pasta do Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Ou abra o script e toque em Executar: pede-lhe o endereço.

## A partir do menu de partilha do Safari

Um atalho pode ficar no menu de partilha e passar a página ao seu script:

1. Em Atalhos, crie um novo atalho. Nos detalhes, ative **Mostrar na folha de partilha** e permita que receba URLs.
2. Adicione a ação **Executar comando de shell** do Cove. Comando: `python3 Scripts/save_page.py`. Entrada: Entrada do atalho.
3. Opcionalmente, adicione Mostrar resultado para ver o caminho do ficheiro guardado.

No Safari, toque em Partilhar e escolha o atalho. O comando é executado na pasta do Cove sem abrir o Cove. O script lê o endereço com `shortcuts.getInput()` e devolve o caminho com `shortcuts.set_output()`. Mais informações em [Executar scripts a partir de Atalhos](shortcuts.md).

A partir do menu de partilha, o script não tem janela, pelo que `ui.prompt` falharia com `needs-foreground`. Só é alcançado quando não foi recebido nenhum endereço.

## Guardar uma cópia noutro local

Quando o executa no Cove, também pode disponibilizar o ficheiro:

- `cove.data.file_export.save(path=str(path))` permite guardar uma cópia em qualquer local na app Ficheiros.
- `cove.device.share_sheet.share(paths=[str(path)])` abre a folha de partilha (Notas, Mail, AirDrop).

Ambos precisam do Cove aberto no ecrã e devolvem `None` quando os fecha.

## O que pode correr mal

- `timeout`: a página não carregou a tempo. Aumente `timeout` (até 290 segundos) ou verifique a ligação à rede.
- `busy`: mais de quatro páginas `web.*` estão a carregar ao mesmo tempo. Aguarde e tente novamente.
- `invalid-input`: o endereço não é uma ligação http ou https.
- O Markdown está vazio ou contém menus: a página mantém o texto fora de `article` e `main`. Altere a primeira linha do script da página para o seletor CSS correto.

## Próximos passos

- Um exemplo mais curto: `web_summary.mjs` na pasta `cove-sdk` dos Exemplos do Cove obtém o título e o texto de uma página com `web.evaluate` e resume-os no dispositivo.
- Em alternativa, tire uma fotografia de uma página: [web.screenshot](../reference/web.md#web.screenshot).
- Resuma o texto guardado no dispositivo: [Resumir a área de transferência](summarize-clipboard.md).

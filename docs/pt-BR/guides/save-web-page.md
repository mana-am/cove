# Salvar uma página web como Markdown

`web.evaluate` carrega uma página fora da vista e executa seu JavaScript nela; um pequeno script transforma o artigo em Markdown, e seu script Python ou Node o salva como um arquivo.

## O que você vai criar

`save_page.py https://example.com/post` grava `Clippings/<page title>.md` na pasta do Cove: o título, o endereço e os títulos, parágrafos, listas, links e códigos do artigo.

Para executar um script diretamente pelo menu de extensões do Safari ou pela Folha de Compartilhamento do iOS sem um atalho, consulte [Executar scripts pelo Safari e pela Folha de Compartilhamento](safari-and-share.md). Abaixo está o método com atalho para quando você quiser que `web.evaluate` busque um link em segundo plano.

## O que você precisa

- Cove no iPhone ou iPad e conexão com a rede.
- Nenhuma permissão.

## O script da página

`web.evaluate` executa JavaScript como o corpo de uma função assíncrona dentro da página carregada e retorna o que ela retornar com `return`. Salve isto como `Scripts/page-to-markdown.js`; tanto o script Python quanto o Node usam esse arquivo.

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

Ele é curto de propósito. Páginas que se constroem com JavaScript podem precisar de `wait_for` (Python) ou `waitFor` (Node): um seletor CSS para aguardar antes que o script seja executado.

<a id="in-python"></a>

## O script em Python

Salve-o como `Scripts/save_page.py`.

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

A página vem, nesta ordem: do primeiro argumento, da entrada de um atalho ou de uma pergunta na tela. `ui.prompt` retorna `None` quando você toca em Cancelar.

Se preferir as próprias ferramentas do Python, `cove.web.get_html(url=...)` retorna o HTML da página após a execução do JavaScript, e o Beautiful Soup (pré-instalado) pode analisá-lo.

<a id="in-node"></a>

## O script em Node

Salve-o como `Scripts/save-page.mjs`.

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

## Execute o script

No terminal do Cove, a partir da pasta do Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Ou abra o script e toque em Executar: ele pedirá o endereço.

## Pelo menu de compartilhamento do Safari

Um atalho pode ficar no menu de compartilhamento e passar a página para o seu script:

1. No Atalhos, crie um novo atalho. Nos detalhes dele, ative **Mostrar na Folha de Compartilhamento** e permita que ele receba URLs.
2. Adicione a ação **Run Shell Command** do Cove. Comando: `python3 Scripts/save_page.py`. Entrada: Entrada do Atalho.
3. Opcionalmente, adicione Mostrar Resultado para ver o caminho do arquivo salvo.

No Safari, toque em Compartilhar e escolha o atalho. O comando é executado na pasta do Cove sem abrir o Cove. O script lê o endereço com `shortcuts.getInput()` e retorna o caminho com `shortcuts.set_output()`. Saiba mais em [Executar scripts pelo Atalhos](shortcuts.md).

Pelo menu de compartilhamento o script não tem janela, portanto `ui.prompt` falharia com `needs-foreground`. Ele só é alcançado quando nenhum endereço é enviado.

## Manter uma cópia em outro lugar

Quando você executa no Cove, também pode disponibilizar o arquivo:

- `cove.data.file_export.save(path=str(path))` permite salvar uma cópia em qualquer lugar no app Arquivos.
- `cove.device.share_sheet.share(paths=[str(path)])` abre a Folha de Compartilhamento (Notas, Mail, AirDrop).

Ambos exigem que o Cove esteja aberto na tela e retornam `None` quando você os fecha.

## O que pode dar errado

- `timeout`: a página não carregou a tempo. Aumente `timeout` (até 290 segundos) ou verifique a rede.
- `busy`: mais de quatro páginas `web.*` estão carregando ao mesmo tempo. Aguarde e tente novamente.
- `invalid-input`: o endereço não é um link http ou https.
- O Markdown está vazio ou contém menus: a página mantém seu texto fora de `article` e `main`. Altere a primeira linha do script da página para o seletor CSS correto.

## Próximos passos

- Um exemplo mais curto: `web_summary.mjs` na pasta `cove-sdk` dos Exemplos do Cove obtém o título e o texto de uma página com `web.evaluate` e os resume no dispositivo.
- Tirar uma foto de uma página em vez disso: [web.screenshot](../reference/web.md#web.screenshot).
- Resumir o texto salvo no dispositivo: [Resumir a área de transferência](summarize-clipboard.md).

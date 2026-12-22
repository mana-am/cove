# Executar scripts no Safari e no Compartilhar

O Cove inclui duas extensões do iOS: uma **extensão do Safari** (para scripts de usuário que modificam páginas da web e scripts do Cove que trabalham na página atual) e uma **extensão de Compartilhamento** (para enviar textos, links, fotos e arquivos de qualquer app para os seus scripts).

## Onde ficam os scripts

Coloque seus scripts em duas pastas na raiz da pasta do Cove (No Meu iPhone/iPad › Cove no app Arquivos):

- `Safari Scripts`: scripts para o Safari (scripts de página `*.user.js` e scripts do Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: scripts do Cove oferecidos na planilha de compartilhamento do iOS.

Sempre que você sai do Cove, o app copia a lista de scripts e os arquivos `*.user.js` para suas extensões. Você também pode sincronizar `Safari Scripts` imediatamente e verificar o que a extensão enxerga:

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

## Scripts de usuário do Safari (`*.user.js`)

Um arquivo `.user.js` em `Safari Scripts` roda diretamente dentro do Safari com as APIs padrão do navegador.

- **Automático em sites correspondentes**: adicione um cabeçalho `// ==UserScript==` com `@match` ou `@include` (além de `@exclude`, `@exclude-match`, `@run-at`, `@inject-into` opcionais).
- **Sob demanda pelo menu**: omita `@match` e `@include`. O script só roda quando você o escolhe no menu da extensão do Safari, e o que ele retornar com `return` é exibido no menu.
- **Passando para o Cove**: um script de página não pode usar APIs do dispositivo diretamente, então chame cove.run('script.py', data) para abrir o Cove e executar um script do Cove em `Safari Scripts` com a página atual e seus `data` extras.

Salve isto como `Safari Scripts/reading_mode.user.js`:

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

Ative a extensão uma vez em **Ajustes › Apps › Safari › Extensões › Cove** e permita o acesso nos sites desejados.

## Executar um script do Cove na página atual do Safari

Qualquer script `.py`, `.mjs`, `.js`, `.ts` ou `.sh` em `Safari Scripts` aparece no menu da página do Safari › **Cove**. Ao escolhê-lo, o URL, o título, o texto selecionado, o texto simples e o HTML da página (até 1 MB cada) são enviados para o Cove e o script é executado.

Leia a página com `extension.safari.getInput` e envie um resumo (além de JavaScript opcional para rodar de volta na página ao retornar ao Safari) com `extension.safari.setResult`:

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

## Processar itens compartilhados de qualquer app (`Share Scripts`)

Coloque um script em `Share Scripts` na raiz da pasta do Cove e saia do Cove uma vez para que a extensão de compartilhamento o reconheça.

1. No Fotos, Safari, Notas ou Arquivos, toque em **Compartilhar** › **Cove** (em **Mais** na primeira vez) e escolha seu script.
2. A planilha de compartilhamento salva os itens e pede para abrir o Cove (extensões de compartilhamento do iOS não podem trocar de app sozinhas).
3. Abra o Cove: se fizer menos de 5 minutos, seu script roda na hora; entre 5 minutos e 24 horas, o Cove pergunta antes.

Leia os itens compartilhados com `extension.share.getInput`. Cada item tem `type` (`"text"`, `"url"`, `"image"` ou `"file"`). Imagens e arquivos são copiados para `~/Cove SDK/Shared`:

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

## Exemplos prontos

O Cove inclui exemplos completos em **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: reestiliza artigos da Wikipédia e adiciona um botão Salvar.
- `Safari Scripts/word_count.user.js`: conta palavras sob demanda pelo menu da extensão do Safari.
- `Safari Scripts/page_to_markdown.py`: salva a página atual do Safari e a seleção como Markdown e exibe um aviso de volta no Safari.
- `Share Scripts/share_inbox.py`: adiciona textos, links, fotos e arquivos compartilhados em `Share Inbox/Share Inbox.md`.

Copie essas duas pastas para a raiz da pasta do Cove e saia do Cove uma vez para testá-las. Detalhes completos: [extension.safari](../reference/extension.md#extension.safari.getInput) e [extension.share](../reference/extension.md#extension.share.getInput).

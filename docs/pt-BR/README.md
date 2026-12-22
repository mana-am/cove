# Cove SDK

Faça seu iPhone ou iPad realizar tarefas com poucas linhas de código: um lembrete toda manhã, um widget com um botão, o texto de uma foto. O Cove SDK já vem integrado ao Cove. Não precisa instalar nada, funciona offline e é o mesmo em Python, Node e no terminal.

## O que você pode criar

Cada item abaixo é uma receita curta com o script completo, pronto para copiar.

- **[Um widget com um botão](guides/water-widget.md)**: conte copos de água direto da Tela de Início, sem abrir o Cove.
- **[Seu dia em uma notificação](guides/morning-agenda.md)**: os eventos de hoje do seu calendário, toda manhã.
- **[Texto de uma foto](guides/photo-ocr.md)**: escolha uma foto e copie o texto que está nela.
- **[Resuma o que você copiou](guides/summarize-clipboard.md)**: a IA da Apple no próprio aparelho, grátis e privada.
- **[Salve uma página da web](guides/save-web-page.md)**: guarde qualquer artigo em Markdown limpo.
- **[Safari e a Folha de Compartilhamento](guides/safari-and-share.md)**: execute scripts de usuário no Safari e envie páginas, textos ou fotos para o Cove.
- **[Execute pelos Atalhos ou pela Siri](guides/shortcuts.md)**: passe uma entrada e receba um resultado de volta.
- **[Onde estou e a previsão do tempo](guides/location-weather.md)**: seu endereço, a previsão e cafés por perto.
- **[Exemplos prontos](examples.md)**: já estão no seu aparelho. Abra um e toque em Executar.

## Seu primeiro script

Isso leva menos de um minuto. Abra o Cove, crie um novo arquivo chamado `hello.py` (ou `hello.mjs` para Node) e cole isto:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

Toque em ▶ (Executar) no canto superior direito do editor. Na primeira vez, o iOS pergunta se o Cove pode enviar notificações: toque em Permitir. Uma notificação aparece e seu aparelho diz olá.

Uma chamada do SDK é basicamente isso: um nome, como `notify`, e alguns valores, como o título. [Primeiros passos](getting-started.md) vai um pouco além, com uma pergunta e uma resposta.

## O que ele pode fazer

- Notificações, widgets da Tela de Início, Atividades ao Vivo e busca do Spotlight.
- Seus calendários, lembretes e contatos, sua localização, mapas, alarmes e timers, previsão do tempo e Saúde.
- Fotos e câmera, leitura de texto e códigos QR, fala e escuta, reprodução e gravação de som.
- Área de transferência, as Chaves para senhas e chaves, seletor de arquivos e iCloud Drive.
- Alertas, listas, seletores de data, pré-visualizações de arquivos e páginas da web na tela.
- Atalhos e Siri, links que executam seus scripts e a IA e tradução da Apple no aparelho.

Tudo roda no seu aparelho. O Cove não tem servidor intermediário: seu calendário, suas fotos e sua localização nunca saem do seu iPhone ou iPad, a menos que o seu próprio script os envie para algum lugar.

## Palavras que você vai ver

- **Método**: uma ação que o SDK pode fazer, como `pim.calendar.getEvents` (ler eventos do calendário). A parte antes do último ponto é o grupo: `pim` para dados pessoais, `media` para fotos e som, e assim por diante.
- **Parâmetro**: um valor que você passa para um método, como o `title` de uma notificação.
- **Permissão**: o iOS pergunta uma vez antes de o Cove poder usar seu calendário, fotos, localização e outros dados privados. Você pode mudar sua resposta depois em Ajustes › Apps › Cove.
- **JSON**: um jeito simples de escrever dados como texto, como `{"title": "Hi"}`. O terminal usa isso para parâmetros e resultados.
- **Promise e await**: no Node, uma chamada devolve uma Promise, que significa "a resposta chega já já". Escreva `await` na frente da chamada para esperar por ela.

## Para onde ir agora

- [Primeiros passos](getting-started.md): seus primeiros scripts em Python, Node e no terminal, passo a passo.
- [Exemplos](examples.md): os scripts prontos, o que cada um faz e como abri-los.
- [Quando algo dá errado](troubleshooting.md): cada erro explicado em palavras simples e o que fazer.
- [Use com assistentes de IA](ai-assistants.md): deixe o ChatGPT, Claude, Codex ou Cursor escreverem scripts do Cove para você.
- [Conceitos](concepts.md): como funcionam chamadas, permissões, segundo plano e arquivos.
- [Vindo do Scriptable](from-scriptable.md): cada API do Scriptable e o que usar no Cove no lugar.
- [Vindo do Pythonista](from-pythonista.md): os módulos do Pythonista no Cove, o que funciona e o que não funciona.
- [Pacote Python da Apple (apple_fm_sdk)](apple-foundation-models.md): o pacote oficial da Apple para seu modelo no aparelho, integrado ao Cove: conversas, streaming e ferramentas, com o mesmo código usado no Mac.
- [Referência](reference/index.md): cada método, com uso em Python, Node e terminal e um exemplo.

Para abrir esta documentação pelo Cove, execute **Cove SDK: Open Documentation** no menu Ajuda ou na Paleta de Comandos (a lista pesquisável de todos os comandos do Cove; ⇧⌘P no teclado). Ela abre neste site no seu idioma. Uma cópia em inglês vem integrada ao Cove para quando você estiver offline.

# Cove SDK

Faça com que o seu iPhone ou iPad execute tarefas com poucas linhas de código: um lembrete todas as manhãs, um widget com um botão, o texto numa fotografia. O Cove SDK está integrado no Cove. Não há nada para instalar, funciona offline e é igual em Python, Node e no terminal.

## O que pode criar

Cada um destes é uma receita curta com o script completo, pronto a copiar.

- **[Um widget com um botão](guides/water-widget.md)**: conte copos de água a partir do Ecrã principal, sem abrir o Cove.
- **[O seu dia numa notificação](guides/morning-agenda.md)**: os eventos de hoje do seu calendário, todas as manhãs.
- **[Texto de uma fotografia](guides/photo-ocr.md)**: escolha uma fotografia e copie o texto que nela está.
- **[Resumir o que copiou](guides/summarize-clipboard.md)**: a IA no dispositivo da Apple, gratuita e privada.
- **[Guardar uma página web](guides/save-web-page.md)**: guarde qualquer artigo como Markdown limpo.
- **[Safari e a Folha de partilha](guides/safari-and-share.md)**: execute scripts de utilizador no Safari e envie páginas, texto ou fotografias para o Cove.
- **[Executar a partir dos Atalhos ou da Siri](guides/shortcuts.md)**: passe dados de entrada e obtenha um resultado de volta.
- **[Onde estou e a meteorologia](guides/location-weather.md)**: a sua morada, a previsão e cafés por perto.
- **[Exemplos prontos a usar](examples.md)**: já estão no seu dispositivo. Abra um e prima Executar.

## O seu primeiro script

Isto demora menos de um minuto. Abra o Cove, crie um novo ficheiro chamado `hello.py` (ou `hello.mjs` para Node) e cole isto:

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

Prima ▶ (Executar) no canto superior direito do editor. Na primeira vez, o iOS pergunta se o Cove pode enviar notificações: toque em Permitir. Aparece uma notificação e o seu dispositivo diz olá.

É tudo o que uma chamada do SDK é: um nome, como `notify`, e alguns valores, como o título. [Primeiros passos](getting-started.md) vai um passo mais além, com uma pergunta e uma resposta.

## O que pode fazer

- Notificações, widgets do Ecrã principal, Atividades em direto e pesquisa do Spotlight.
- Os seus calendários, lembretes e contactos, a sua localização, mapas, alarmes e temporizadores, a meteorologia e a app Saúde.
- Fotografias e câmara, leitura de texto e códigos QR, falar e ouvir, reproduzir e gravar som.
- A área de transferência, o Porta-chaves para palavras-passe e chaves, o seletor de ficheiros e o iCloud Drive.
- Alertas, listas, seletores de data, pré-visualizações de ficheiros e páginas web, no ecrã.
- Atalhos e Siri, ligações que executam os seus scripts e a IA e tradução no dispositivo da Apple.

Tudo corre no seu dispositivo. O Cove não tem nenhum servidor pelo meio: o seu calendário, fotografias e localização nunca saem do seu iPhone ou iPad, a menos que o seu próprio script os envie para algum lado.

## Termos que vai encontrar

- **Método**: uma ação que o SDK pode fazer, como `pim.calendar.getEvents` (ler eventos do calendário). A parte antes do último ponto é o seu grupo: `pim` para dados pessoais, `media` para fotografias e som, e assim por diante.
- **Parâmetro**: um valor que passa a um método, como o `title` de uma notificação.
- **Permissão**: o iOS pergunta-lhe uma vez antes de o Cove poder usar o seu calendário, fotografias, localização e outros dados privados. Pode alterar a sua resposta mais tarde em Definições › Apps › Cove.
- **JSON**: uma forma simples de escrever dados como texto, como `{"title": "Hi"}`. O terminal usa-o para parâmetros e resultados.
- **Promise e await**: em Node, uma chamada devolve uma Promise, o que significa «a resposta chega um pouco mais tarde». Escreva `await` antes da chamada para esperar por ela.

## Para onde ir a seguir

- [Primeiros passos](getting-started.md): os seus primeiros scripts em Python, Node e no terminal, passo a passo.
- [Exemplos](examples.md): os scripts prontos a usar, o que cada um faz e como abri-lo.
- [Quando algo corre mal](troubleshooting.md): cada erro explicado em linguagem simples e o que fazer.
- [Usar com assistentes de IA](ai-assistants.md): deixe o ChatGPT, Claude, Codex ou Cursor escrever scripts do Cove por si.
- [Conceitos](concepts.md): como funcionam as chamadas, as permissões, o segundo plano e os ficheiros.
- [Vindo do Scriptable](from-scriptable.md): cada API do Scriptable e o que usar no Cove em vez disso.
- [Vindo do Pythonista](from-pythonista.md): os módulos do Pythonista no Cove, o que funciona e o que não funciona.
- [Pacote Python da Apple (apple_fm_sdk)](apple-foundation-models.md): o pacote oficial da Apple para o seu modelo no dispositivo, integrado no Cove: conversas, streaming e ferramentas, com o mesmo código que num Mac.
- [Referência](reference/index.md): cada método, com utilização em Python, Node e terminal e um exemplo.

Para abrir esta documentação a partir do Cove, execute **Cove SDK: Open Documentation** no menu Ajuda ou na Paleta de comandos (a lista pesquisável de todos os comandos do Cove; ⇧⌘P num teclado). Abre-a neste website no seu idioma. Uma cópia em inglês está integrada no Cove para quando estiver offline.

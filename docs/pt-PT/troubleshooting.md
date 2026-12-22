# Quando algo corre mal

Encontre abaixo a mensagem que viu. Cada secção explica o que significa em palavras simples e o que pode fazer.

## Resumo dos erros

Quando uma chamada não funciona, o seu script para com um erro que tem um código curto. Python e Node mostram um `CoveError`, e o terminal imprime `cove: <code>: <message>`.

| Código | O que significa | O que fazer |
| --- | --- | --- |
| `permission-denied` | Você (ou quem está a usar o script) recusou uma permissão. | Ative-a em Definições › Aplicações › Cove. [Mais](#permission-denied) |
| `needs-foreground` | O método mostra algo no ecrã, mas o Cove não está aberto. | Abra o Cove e execute-o lá. [Mais](#needs-foreground) |
| `capability-unavailable` | Este dispositivo ou versão do iOS não consegue fazê-lo. | Verifique com `cove methods`. [Mais](#capability-unavailable) |
| `timeout` | Demorou demasiado tempo, por isso o Cove parou-o. | Tente novamente ou dê-lhe mais tempo. [Mais](#timeout) |
| `invalid-input` | Falta um valor, está mal escrito ou é do tipo errado. | Compare com a página do método na referência. [Mais](#invalid-input) |
| `busy` | Outra coisa está a usá-lo neste momento. | Aguarde um momento e tente novamente. |
| `cancelled` | O programa parou a chamada: Ctrl+C, ou terminou primeiro. | Em Node, use `await` em cada chamada. |
| `unknown-method` | Esta versão do Cove não tem esse método. | Verifique a ortografia ou atualize o Cove. |
| `native-error` | O iOS comunicou um problema. | Leia a mensagem: diz o que o iOS indicou. |
| `needs-app` | O script é executado fora do Cove. | Execute-o no Cove. [Mais](#needs-app) |

Tocar em Cancelar numa caixa de diálogo ou num seletor não é um erro. A chamada devolve `None` em Python e `null` em Node, por isso verifique esse valor.

<a id="permission-denied"></a>

## `permission-denied`: recusou a permissão

O iOS pergunta uma vez antes de o Cove poder usar dados privados: os seus calendários, lembretes, contactos, fotografias, localização, câmara, microfone e assim por diante. Se tocou em Não permitir, todas as chamadas seguintes falham com `permission-denied`, e o iOS não volta a perguntar.

Para resolver, abra a aplicação Definições, vá a **Aplicações › Cove** e ative a permissão. Depois, execute o script novamente.

> Uma permissão só é pedida enquanto o Cove está aberto no ecrã. Execute um novo script uma vez no Cove e responda às perguntas antes de o iniciar a partir de um widget ou de um atalho.

<a id="terminal-approval"></a>

## O terminal pergunta "Allow terminal programs to use …?"

Qualquer programa Linux pode correr no terminal do Cove, incluindo programas que instalou. Assim, na primeira vez que um programa de terminal lê um tipo de dados privados com `cove call`, como o seu calendário, o Cove pergunta-lhe uma vez. A sua resposta é guardada para esse tipo de dados.

- Os scripts Python e Node no Cove (`python3`, `node`, o botão Executar) não perguntam. Apenas outros programas de terminal o fazem.
- Veja as suas respostas: `cove call app.terminalAccess.list`.
- Mude de ideias: `cove call app.terminalAccess.reset` esquece todas as respostas, para que lhe seja perguntado novamente da próxima vez. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` esquece apenas uma.

Se respondeu não, a chamada falha com `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: o Cove não está no ecrã

Alguns métodos mostram algo: alertas, listas, seletores, a câmara, a folha de partilha. Outros precisam do Cove no ecrã por outros motivos, como a sua localização atual ou ler a área de transferência. Só funcionam enquanto o Cove está aberto.

Os scripts iniciados a partir de um botão de widget, do script de atualização de um widget ou de uma ação de Atalhos que não abre o Cove correm sem janela. Aí, estes métodos falham com `needs-foreground`.

- Execute o script no Cove, com ▶ ou no terminal.
- Em Atalhos, use **Run Command in Cove**: abre o Cove primeiro.
- Ou verifique primeiro e faça algo mais discreto, como uma notificação. `app.capabilities.get` indica-lhe o que funciona neste momento. Consulte [Primeiro plano e segundo plano](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: este dispositivo não consegue fazê-lo

O método existe, mas este dispositivo ou esta versão do iOS não consegue fazê-lo. Motivos comuns:

- Falta hardware ao dispositivo: um iPad não consegue ler etiquetas NFC nem reproduzir padrões táteis, e o simulador não tem câmara.
- O iOS é demasiado antigo: a IA no dispositivo (`ai.local`), a tradução (`ai.translate`) e os alarmes (`pim.alarm`) precisam do iOS 26 ou posterior.
- Uma definição está desativada: a IA no dispositivo precisa de ter a Apple Intelligence ativada nas Definições.
- Não há internet: a meteorologia e os mapas precisam dela.

Escreva `cove methods` no terminal para ver todos os métodos e se funcionam neste dispositivo neste momento. Num script, `app.capabilities.get` dá a mesma lista, com o motivo. Os [exemplos](examples.md) ignoram uma funcionalidade em falta com uma mensagem curta, para que possa copiar a forma como o fazem.

<a id="timeout"></a>

## `timeout`: demorou demasiado tempo

Cada método tem um limite de tempo, para que um script nunca fique à espera para sempre. Os alertas e seletores esperam até dez minutos por si; a maioria das outras chamadas 30 segundos. A página de cada método na referência indica o respetivo limite.

- Tente novamente: uma rede lenta ou um dispositivo ocupado são frequentemente o motivo.
- As páginas web (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` e as descargas do iCloud aceitam um parâmetro `timeout`: dê-lhes mais segundos.

<a id="invalid-input"></a>

## `invalid-input`: um valor está errado

Falta um parâmetro, está mal escrito ou é do tipo errado (texto onde devia estar um número). Verifique isto primeiro:

- Nomes: o Python usa sublinhados (`start_date`), o Node usa camelCase num objeto (`{ startDate }`) e o terminal usa os mesmos nomes que o Node, em JSON.
- As datas são texto como `2026-12-15` ou `2026-12-15T09:30`.
- No terminal, coloque o JSON entre plicas: `cove call ui.toast '{"text":"Hi"}'`.

A mensagem de erro indica o nome do parâmetro. A página de cada método na [referência](reference/index.md) lista os respetivos parâmetros.

## As notificações não aparecem

- As notificações podem estar desativadas para o Cove. Verifique em Definições › Aplicações › Cove › Notificações, ou execute `cove call extension.notification.getStatus`.
- Um Modo de concentração, como Não incomodar ou Sono, pode ocultá-las.
- Uma notificação com `delay` ou `date` chega mais tarde. `extension.notification.getPending` lista as que ainda estão à espera.
- Enviar novamente com o mesmo `id` substitui a anterior em vez de adicionar outra.

<a id="files"></a>

## Onde estão os meus ficheiros?

Os ficheiros que o SDK cria para si, como fotografias que escolheu, digitalizações, gravações e capturas de ecrã de páginas web, vão para uma pasta chamada `Cove SDK` na pasta pessoal do terminal: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` e assim por diante. Os métodos devolvem o caminho completo de cada ficheiro, e esse caminho funciona em Python, Node e no terminal.

A aplicação Ficheiros não mostra esta pasta. Para guardar um ficheiro, mova-o para a pasta do Cove ou para um projeto, ou deixe a pessoa guardá-lo com `data.fileExport.save`. Apague os ficheiros de que já não precisa.

Quando passa um caminho de ficheiro a um método, um caminho completo é mais seguro. Os caminhos relativos são explicados em [Ficheiros e caminhos](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, ou "No module named cove"

O módulo `cove` só funciona dentro do Cove no iPhone e no iPad.

- Num computador, não pode funcionar: não há dispositivo com que comunicar. Escreva o script no computador e depois execute-o no Cove.
- Não faça `pip install cove` nem `npm install cove`. Esses são pacotes de outras pessoas com o mesmo nome. O módulo próprio do Cove já lá está.
- No terminal do Cove, o `node-linux` do Linux não o tem (`python3-linux` tem). Use o `python3` ou `node` do Cove, ou `cove call` a partir de qualquer outro programa Linux.

## Ainda está bloqueado?

- Execute `cove methods` e `cove call app.capabilities.get` e veja o que dizem sobre o método.
- Experimente o [exemplo](examples.md) correspondente. Se funcionar, compare-o com o seu script.
- Pergunte-nos: [Suporte](https://coveide.app/support/).

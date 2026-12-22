# Quando algo dá errado

Encontre abaixo a mensagem que apareceu para você. Cada seção explica o que ela significa em termos simples e o que fazer para resolver.

## Visão geral dos erros

Quando uma chamada não funciona, o script para com um erro que traz um código curto. Python e Node mostram um `CoveError`, e o terminal imprime `cove: <code>: <message>`.

| Código | O que significa | O que fazer |
| --- | --- | --- |
| `permission-denied` | Você (ou quem está usando o script) negou uma permissão. | Ative-a em Ajustes › Apps › Cove. [Mais](#permission-denied) |
| `needs-foreground` | O método mostra algo na tela, mas o Cove não está aberto. | Abra o Cove e execute por lá. [Mais](#needs-foreground) |
| `capability-unavailable` | Este aparelho ou versão do iOS não suporta o recurso. | Verifique com `cove methods`. [Mais](#capability-unavailable) |
| `timeout` | Demorou demais, então o Cove interrompeu a chamada. | Tente novamente ou dê mais tempo. [Mais](#timeout) |
| `invalid-input` | Um valor informado está faltando, escrito errado ou é do tipo incorreto. | Compare com a página do método na referência. [Mais](#invalid-input) |
| `busy` | Outra coisa está usando o recurso no momento. | Aguarde um instante e tente de novo. |
| `cancelled` | O programa interrompeu a chamada: Ctrl+C, ou terminou antes. | No Node, use `await` em todas as chamadas. |
| `unknown-method` | Esta versão do Cove não tem esse método. | Verifique a ortografia ou atualize o Cove. |
| `native-error` | O iOS informou um problema. | Leia a mensagem: ela mostra o que o iOS retornou. |
| `needs-app` | O script está rodando fora do Cove. | Execute no Cove. [Mais](#needs-app) |

Tocar em Cancelar em um diálogo ou seletor não é um erro. A chamada retorna `None` em Python e `null` em Node, então verifique esse retorno.

<a id="permission-denied"></a>

## `permission-denied`: você negou a permissão

O iOS pergunta uma vez antes de o Cove acessar dados privados: seus calendários, lembretes, contatos, fotos, localização, câmera, microfone e assim por diante. Se você tocou em Não Permitir, todas as chamadas seguintes falham com `permission-denied`, e o iOS não pergunta de novo.

Para corrigir, abra o app Ajustes, vá em **Apps › Cove** e ative a permissão. Depois, execute o script novamente.

> A permissão só é solicitada quando o Cove está aberto na tela. Execute um script novo uma vez dentro do Cove e responda às solicitações antes de iniciá-lo por um widget ou atalho.

<a id="terminal-approval"></a>

## O terminal pergunta "Permitir que programas do terminal usem …?"

Qualquer programa Linux pode rodar no terminal do Cove, incluindo programas que você instalou. Por isso, na primeira vez que um programa do terminal lê um tipo de dado privado com `cove call`, como o seu calendário, o Cove pergunta uma vez. Sua resposta fica salva para aquele tipo de dado.

- Scripts em Python e Node no Cove (`python3`, `node`, o botão Executar) não perguntam. Apenas outros programas do terminal fazem isso.
- Veja suas respostas: `cove call app.terminalAccess.list`.
- Mudou de ideia: `cove call app.terminalAccess.reset` esquece todas as respostas, para que você seja perguntado novamente na próxima vez. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` esquece apenas uma.

Se você respondeu não, a chamada falha com `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: o Cove não está na tela

Alguns métodos mostram algo na tela: alertas, listas, seletores, a câmera, a folha de compartilhamento. Outros precisam do Cove na tela por outros motivos, como obter sua localização atual ou ler a área de transferência. Eles só funcionam enquanto o Cove estiver aberto.

Scripts iniciados por um botão de widget, pelo script de atualização de um widget ou por uma ação do app Atalhos que não abre o Cove rodam sem janela. Nesses casos, esses métodos falham com `needs-foreground`.

- Em vez disso, execute o script no Cove, com ▶ ou no terminal.
- No app Atalhos, use **Executar Comando no Cove**: ele abre o Cove primeiro.
- Ou verifique antes e faça algo mais discreto, como uma notificação. `app.capabilities.get` informa o que funciona no momento. Veja [Primeiro plano e segundo plano](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: este aparelho não suporta o recurso

O método existe, mas este aparelho ou esta versão do iOS não consegue executá-lo. Motivos comuns:

- Falta hardware no aparelho: um iPad não lê etiquetas NFC nem reproduz padrões táteis, e o simulador não tem câmera.
- O iOS é antigo demais: IA no dispositivo (`ai.local`), tradução (`ai.translate`) e alarmes (`pim.alarm`) exigem iOS 26 ou posterior.
- Um ajuste está desativado: a IA no dispositivo exige que a Apple Intelligence esteja ativada em Ajustes.
- Não há internet: previsão do tempo e mapas precisam de conexão.

Digite `cove methods` no terminal para ver todos os métodos e saber se funcionam neste aparelho agora. Em um script, `app.capabilities.get` retorna a mesma lista, com o motivo. Os [exemplos](examples.md) pulam um recurso ausente com uma mensagem curta, então você pode copiar como eles fazem.

<a id="timeout"></a>

## `timeout`: demorou demais

Todo método tem um limite de tempo, para que um script nunca fique esperando para sempre. Alertas e seletores aguardam até dez minutos por você; a maioria das outras chamadas, 30 segundos. A página de cada método na referência informa o seu limite.

- Tente novamente: uma rede lenta ou o aparelho ocupado costuma ser o motivo.
- Páginas web (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` e downloads do iCloud aceitam um parâmetro `timeout`: dê mais segundos a eles.

<a id="invalid-input"></a>

## `invalid-input`: um valor está errado

Um parâmetro está faltando, escrito errado ou é do tipo incorreto (texto onde deveria haver um número). Verifique estes pontos primeiro:

- Nomes: Python usa sublinhados (`start_date`), Node usa camelCase em um objeto (`{ startDate }`), e o terminal usa os mesmos nomes do Node, em JSON.
- Datas são textos como `2026-12-15` ou `2026-12-15T09:30`.
- No terminal, coloque o JSON entre aspas simples: `cove call ui.toast '{"text":"Hi"}'`.

A mensagem de erro informa o nome do parâmetro. A página de cada método na [referência](reference/index.md) lista os parâmetros aceitos.

## As notificações não aparecem

- As notificações podem estar desativadas para o Cove. Verifique Ajustes › Apps › Cove › Notificações ou execute `cove call extension.notification.getStatus`.
- Um modo de Foco, como Não Perturbe ou Sono, pode estar ocultando as notificações.
- Uma notificação com `delay` ou `date` chega mais tarde. `extension.notification.getPending` lista as que ainda estão aguardando.
- Enviar novamente com o mesmo `id` substitui a anterior em vez de adicionar outra.

<a id="files"></a>

## Onde estão meus arquivos?

Arquivos que o SDK cria para você, como fotos escolhidas, digitalizações, gravações e capturas de páginas web, vão para uma pasta chamada `Cove SDK` na pasta pessoal do terminal: `~/Cove SDK/Photos`, `~/Cove SDK/Scans` e assim por diante. Os métodos retornam o caminho completo de cada arquivo, e esse caminho funciona em Python, Node e no terminal.

O app Arquivos não mostra essa pasta. Para manter um arquivo, mova-o para a pasta do Cove ou para um projeto, ou permita que a pessoa o salve com `data.fileExport.save`. Apague os arquivos de que não precisar mais.

Ao passar um caminho de arquivo para um método, o caminho completo é a opção mais segura. Caminhos relativos são explicados em [Arquivos e caminhos](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app` ou "No module named cove"

O módulo `cove` funciona apenas dentro do Cove no iPhone e no iPad.

- No computador, ele não funciona: não há aparelho com o qual se comunicar. Escreva o script no computador e execute-o no Cove.
- Não execute `pip install cove` nem `npm install cove`. Esses são pacotes de terceiros com o mesmo nome. O módulo próprio do Cove já vem incluído.
- No terminal do Cove, o `node-linux` do Linux não tem o módulo (`python3-linux` tem). Use o `python3` ou `node` do Cove, ou `cove call` a partir de qualquer outro programa Linux.

## Ainda com problemas?

- Execute `cove methods` e `cove call app.capabilities.get` e veja o que eles informam sobre o método.
- Teste o [exemplo](examples.md) correspondente. Se funcionar, compare-o com o seu script.
- Fale com a gente: [Suporte](https://coveide.app/support/).

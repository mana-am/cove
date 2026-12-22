# Conceitos

Esta página explica como funciona o SDK do Cove: como é feita uma chamada, o que pode correr mal, de que permissões precisa, o que funciona em segundo plano e onde vão parar os ficheiros. Leia-a uma vez; os guias e a referência partem daqui.

## Como funciona uma chamada

Cada método tem um nome completo, como `pim.calendar.getEvents`. O Cove mantém uma única tabela com estes métodos. O Python, o Node e o terminal acedem todos à mesma tabela, pelo que o mesmo método se comporta da mesma forma em todo o lado.

- **Python** (Cove Python: `python3` no terminal do Cove, o botão Run, notebooks, as ações dos Atalhos): `import cove`. A chamada aguarda até terminar e devolve o resultado. Os nomes usam underscores (`cove.pim.calendar.get_events`) e todos os parâmetros são nomeados (`start_date="2026-12-15"`). Enquanto uma chamada aguarda, as outras threads de Python continuam a correr.
- **Node** (Cove Node: `node` no terminal do Cove e o botão Run): `import { pim } from 'cove'` ou `const { pim } = require('cove')`. A chamada devolve uma Promise. Os nomes usam camelCase e os parâmetros são um único objeto (`{ startDate: '2026-12-15' }`).
- **O terminal**: `cove call <method> '<json>'` imprime o resultado em JSON, pronto para o `jq`; quando o resultado é nulo (um Cancelar, nada encontrado) não imprime nada, por isso `[ -z "$answer" ]` indica-lhe isso mesmo. Funciona a partir de qualquer linguagem e de qualquer programa Linux. Termina com 0 quando a chamada funciona, 1 quando falha, 2 quando o nome do método ou os parâmetros estão errados e 130 após Ctrl+C. Dois comandos curtos: `cove notify "Title" "Text"` e `cove methods`.

Os parâmetros e os resultados são JSON, uma forma simples de escrever dados como texto: texto, números, verdadeiro e falso, listas e objetos. As datas são texto ISO 8601, como `2026-12-15` ou `2026-12-15T09:30` (hora local sem fuso horário).

Os métodos mais usados têm nomes curtos em Python e Node: `cove.notify`, `cove.speak`, `cove.copy` e `cove.paste`.

O módulo `cove` vem incluído com o Cove e corresponde sempre à app. Não faça `pip install` nem `npm install` de um pacote chamado `cove`; o próprio módulo do Cove é sempre encontrado primeiro. Se o seu Cove for mais recente do que um método de que precisa no módulo, chame-o pelo nome: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` em Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` em Node.

O módulo só funciona dentro do Cove no iPhone e no iPad (`python3`, `python3-linux` e Cove `node`). Num computador, ou no `node-linux` do Linux, gera o erro `needs-app`. Outros programas Linux podem usar `cove call`.

<a id="errors"></a>

## Erros

Uma chamada que não funciona gera `cove.CoveError` em Python e `CoveError` em Node. No terminal, `cove call` imprime `cove: <code>: <message>`. O erro tem um `code`, uma mensagem e `retryable`, que indica se tentar novamente mais tarde pode funcionar.

| Código | O que aconteceu | Repetível |
| --- | --- | --- |
| `permission-denied` | O utilizador não permitiu (uma permissão do sistema ou acesso ao terminal). | não |
| `needs-foreground` | Precisa do Cove aberto no ecrã e não está (um botão de widget, uma execução dos Atalhos em segundo plano). | sim |
| `capability-unavailable` | Este dispositivo ou sistema não consegue fazê-lo: sem câmara, um iOS mais antigo, Apple Intelligence desativada, sem rede. | não |
| `invalid-input` | Falta um parâmetro, tem o tipo errado ou um valor que não pode aceitar. | não |
| `busy` | Outra coisa está a usá-lo neste momento. | sim |
| `timeout` | Demorou mais tempo do que o método permite. O Cove parou-o. | sim |
| `cancelled` | O programa parou-o: Ctrl+C, ou o programa terminou primeiro. | não |
| `unknown-method` | Não existe esse método neste Cove. Atualize o Cove ou verifique o nome. | não |
| `native-error` | O iOS comunicou um erro. A mensagem diz qual foi. | não |
| `needs-app` | O módulo está a correr fora do Cove. | não |

O que fazer em cada caso, em linguagem simples: [Quando algo corre mal](troubleshooting.md).

Um utilizador que cancela não é um erro. Quando alguém toca em Cancelar numa caixa de diálogo, fecha um seletor ou uma folha de partilha, a chamada devolve `None` em Python e `null` em Node. Verifique sempre esse caso.

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## Cancelar com Ctrl+C

Prima Ctrl+C no terminal enquanto uma chamada aguarda e a chamada também é cancelada: uma caixa de diálogo aberta fecha-se, a fala para, uma página web deixa de carregar. Em Python recebe o habitual `KeyboardInterrupt`. `cove call` termina com 130. Quando um programa Node termina, as suas chamadas por concluir são canceladas.

Cada método tem também um limite de tempo. Quando se esgota, o Cove cancela a chamada e esta falha com `timeout`. As caixas de diálogo e os seletores aguardam até dez minutos; a maioria das outras chamadas 30 segundos. A referência indica o limite de cada método.

## Permissões

Os métodos que leem dados pessoais ou usam hardware precisam da permissão do sistema na primeira vez: Calendários, Lembretes, Contactos, Localização, Fotografias, Câmara, Microfone, Reconhecimento de Voz, Notificações, Movimento e Fitness, Bluetooth, Saúde e Alarmes. A referência indica de que permissão cada método precisa.

- A primeira chamada mostra o pedido do sistema. Faça essa primeira chamada com o Cove aberto no ecrã, por exemplo executando o script uma vez a partir do editor.
- Se o utilizador disser que não, as chamadas falham com `permission-denied`. O utilizador pode alterar isto em Definições › Apps › Cove.
- Algumas áreas têm um método que apenas pede permissão, como `pim.calendar.requestAccess`. Não precisa dele: qualquer chamada pede quando necessário.

Os scripts no Cove são seus, pelo que o Cove não volta a perguntar para cada script. O iOS decide uma vez para todo o Cove.

### Aprovação única do terminal

Qualquer programa Linux pode correr no terminal do Cove, incluindo pacotes que instalou. Assim, na primeira vez que um programa de terminal (`cove call` ou um programa que o execute) lê um tipo de dados pessoais, como o seu calendário ou a sua localização, o Cove pergunta-lhe: "Permitir que os programas de terminal usem o calendário?". A sua resposta é guardada para esse tipo de dados.

- Os programas em Cove Python e Cove Node (`python3`, `node`, o botão Run) não precisam disto; apenas outros programas de terminal precisam.
- Veja as suas respostas com `cove call app.terminalAccess.list`. Esqueça-as com `cove call app.terminalAccess.reset`, para que lhe seja perguntado novamente.
- Se disse que não, a chamada falha com `permission-denied`. A pergunta precisa do Cove no ecrã; sem ele a chamada falha com `needs-foreground`.

<a id="foreground-and-background"></a>

## Primeiro e segundo plano

Alguns métodos mostram algo no ecrã: caixas de diálogo, listas, seletores, a folha de partilha, a câmara, pré-visualizações de ficheiros. Outros precisam do Cove no ecrã por outros motivos, como a localização atual. Só funcionam enquanto o Cove estiver aberto no ecrã.

Os scripts também podem correr sem janela: a partir de uma ação dos Atalhos que não abre o Cove, de um botão num widget do ecrã principal, ou do script de atualização de um widget. Aí, esses métodos falham com `needs-foreground`. Tudo o resto funciona: notificações, o calendário (depois de permitido), escritas na área de transferência, o Porta-chaves, ficheiros, páginas web fora de vista, widgets.

Verifique antes de chamar. `app.capabilities.get` devolve, para cada método, se pode ser usado aqui e agora e por que razão não pode:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

A razão é `device` (este dispositivo não o tem), `os` (precisa de um iOS mais recente), `needs-foreground` (o Cove não está no ecrã) ou `entry` (esta forma de execução não o pode usar). A partir do terminal, `cove methods` mostra a mesma lista.

<a id="files-and-paths"></a>

## Ficheiros e caminhos

Os ficheiros que o SDK cria para si vão para `~/Cove SDK/<kind>`: a pasta Cove SDK na pasta pessoal do terminal (`~`), que o Linux tem sempre, seja qual for a pasta que o editor tenha aberta. Fica dentro da app, pelo que a app Ficheiros não a mostra: para guardar um ficheiro, mova-o para a pasta do Cove ou para um projeto, ou deixe o utilizador guardá-lo com `data.fileExport.save`. Por exemplo:

- `Photos`: fotografias que escolheu, ou as mais recentes da sua biblioteca.
- `Camera`: fotografias e vídeos que tirou.
- `Scans`: páginas de documentos digitalizadas.
- `Imports`: ficheiros que escolheu com o seletor de ficheiros do sistema.
- `Clipboard`: imagens da área de transferência.
- `Recordings`: som que gravou.

As capturas de ecrã de páginas web (`web.screenshot`) também têm aí uma pasta. Os métodos devolvem o caminho completo de cada ficheiro. O mesmo caminho funciona em Cove Python, Cove Node e no terminal, seja qual for a pasta que tenha aberta. Mova ou apague estes ficheiros quando já não precisar deles.

Quando passa um caminho de ficheiro a um método:

- Os caminhos completos são os mais seguros: `os.path.abspath("notes.txt")` em Python, `path.resolve('notes.txt')` em Node.
- Os parâmetros cujo tipo é `path` na referência interpretam um caminho relativo em relação à pasta atual do programa (a pasta atual do terminal para `cove call`).
- Outros parâmetros de ficheiro interpretam um caminho relativo em relação à pasta do Cove (Documents), como `Scripts/water.py`. Os scripts indicados por um botão de widget, uma notificação ou uma ligação `cove://run` funcionam da mesma forma.
- A partir do terminal, o ficheiro tem de estar numa pasta que o Cove abriu (como a própria pasta do Cove ou um projeto que abriu), e não apenas dentro do Linux (como `/tmp`). A pasta pessoal `~` também funciona, que é onde estão os ficheiros acima.

## De onde veio uma execução

Os seus scripts podem começar fora do editor: uma ligação, um botão de um widget do ecrã principal, uma notificação tocada ou os Atalhos. O script descobre como começou em `cove.context` (Python) ou `context` (Node). É lido a partir da variável de ambiente `COVE_CONTEXT`, pelo que programas noutras linguagens também o podem ler. Quando executa um script manualmente, está vazio.

| `source` | Iniciado por | Outros campos |
| --- | --- | --- |
| `link` | uma ligação `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | uma ligação `cove://x-callback-url/run?script=...` de outra app | `url`, `input` |
| `notification` | tocar numa notificação enviada com `run` | `notification`: `{ id, action }` |
| `widget` | o botão de um widget, ou o seu script de atualização | `widget`, `action` (`button` ou `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Ligações:

- `cove://run?script=Scripts/report.py&arg=today` executa o script num novo terminal, para que veja a respetiva saída. Repita `arg` para mais argumentos; chegam como `sys.argv[1:]` ou `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` executa-o sem janela e abre `x-success` com `result=<output>` (`x-error` com `errorMessage=` quando falha). Apps que falem x-callback-url podem usá-lo.
- Na primeira vez que uma ligação indica um script, o Cove pergunta se deve executá-lo. "Permitir sempre" memoriza esse script.

A partir dos Atalhos, as ações do Cove Run Shell Command, Run Python Code e Run Python Script iniciam o seu script sem abrir o Cove. O script lê a entrada do atalho com `shortcuts.getInput` e define o resultado da ação com `shortcuts.setOutput`. Consulte o [guia dos Atalhos](guides/shortcuts.md).

## Verificar o que funciona

- `cove methods` no terminal lista todos os métodos e se podem ser usados agora.
- `app.capabilities.get` dá o mesmo num script, com a versão do SDK e a versão do sistema.
- Cada entrada da referência do método indica onde funciona, de que permissão precisa, o seu limite de tempo e a versão do Cove que o adicionou.

Para quem trabalha no próprio Cove: o SDK tem um autoteste em `sdk/tests` do código-fonte do Cove. Executa todos os métodos que consegue em Python, Node e no terminal, num simulador, e lista as verificações que só uma pessoa pode fazer.

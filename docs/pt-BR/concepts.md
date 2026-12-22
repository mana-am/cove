# Conceitos

Esta página explica como o Cove SDK funciona: como uma chamada é processada, o que pode dar errado, quais permissões são necessárias, o que funciona em segundo plano e onde os arquivos são salvos. Leia uma vez; os guias e a referência partem daqui.

## Como uma chamada funciona

Cada método tem um nome completo, como `pim.calendar.getEvents`. O Cove mantém uma única tabela com esses métodos. Python, Node e o terminal acessam a mesma tabela, então o mesmo método se comporta da mesma forma em qualquer lugar.

- **Python** (Cove Python: `python3` no terminal do Cove, o botão Executar, notebooks, as ações do app Atalhos): `import cove`. A chamada aguarda até terminar e retorna o resultado. Os nomes usam sublinhados (`cove.pim.calendar.get_events`) e todos os parâmetros são nomeados (`start_date="2026-12-15"`). Enquanto uma chamada aguarda, outras threads Python continuam rodando.
- **Node** (Cove Node: `node` no terminal do Cove e no botão Executar): `import { pim } from 'cove'` ou `const { pim } = require('cove')`. A chamada retorna uma Promise. Os nomes usam camelCase e os parâmetros são passados em um único objeto (`{ startDate: '2026-12-15' }`).
- **O terminal**: `cove call <method> '<json>'` imprime o resultado em JSON, pronto para o `jq`; quando o resultado é nulo (um Cancelar ou nada encontrado), ele não imprime nada, então `[ -z "$answer" ]` informa isso. Funciona a partir de qualquer linguagem e qualquer programa Linux. Ele encerra com 0 quando a chamada funciona, 1 quando falha, 2 quando o nome do método ou os parâmetros estão errados e 130 após Ctrl+C. Dois comandos curtos: `cove notify "Title" "Text"` e `cove methods`.

Parâmetros e resultados são JSON, uma forma simples de escrever dados como texto: textos, números, verdadeiro e falso, listas e objetos. Datas são textos no formato ISO 8601, como `2026-12-15` ou `2026-12-15T09:30` (hora local sem fuso horário).

Os métodos mais usados têm nomes curtos em Python e Node: `cove.notify`, `cove.speak`, `cove.copy` e `cove.paste`.

O módulo `cove` vem com o Cove e sempre corresponde à versão do app. Não use `pip install` ou `npm install` para instalar um pacote chamado `cove`; o do próprio Cove é encontrado primeiro de qualquer maneira. Se o seu Cove for mais novo que um método necessário no módulo, chame-o pelo nome: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` em Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` em Node.

O módulo funciona apenas dentro do Cove no iPhone e no iPad (`python3`, `python3-linux` e Cove `node`). Em um computador, ou no `node-linux` do Linux, ele gera o erro `needs-app`. Outros programas Linux podem usar `cove call`.

<a id="errors"></a>

## Erros

Uma chamada que não funciona gera `cove.CoveError` em Python e `CoveError` em Node. No terminal, `cove call` imprime `cove: <code>: <message>`. O erro tem um `code`, uma mensagem e `retryable`, que indica se tentar novamente mais tarde pode funcionar.

| Código | O que aconteceu | Pode tentar de novo |
| --- | --- | --- |
| `permission-denied` | O usuário não permitiu (uma permissão do sistema ou acesso ao terminal). | não |
| `needs-foreground` | Precisa do Cove aberto na tela, e ele não está (um botão de widget, uma execução do Atalhos em segundo plano). | sim |
| `capability-unavailable` | Este dispositivo ou sistema não pode fazer isso: sem câmera, iOS antigo, Apple Intelligence desativada, sem rede. | não |
| `invalid-input` | Um parâmetro está faltando, tem o tipo errado ou um valor que não pode aceitar. | não |
| `busy` | Outra coisa está usando isso no momento. | sim |
| `timeout` | Levou mais tempo do que o método permite. O Cove interrompeu. | sim |
| `cancelled` | O programa interrompeu: Ctrl+C, ou o programa terminou antes. | não |
| `unknown-method` | Esse método não existe neste Cove. Atualize o Cove ou verifique o nome. | não |
| `native-error` | O iOS relatou um erro. A mensagem diz o que foi. | não |
| `needs-app` | O módulo está rodando fora do Cove. | não |

O que fazer com cada um, em linguagem simples: [Quando algo dá errado](troubleshooting.md).

Um usuário que cancela não é um erro. Quando alguém toca em Cancelar em um diálogo, fecha um seletor ou uma folha de compartilhamento, a chamada retorna `None` em Python e `null` em Node. Sempre verifique isso.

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

## Cancelando com Ctrl+C

Pressione Ctrl+C no terminal enquanto uma chamada aguarda, e a chamada também é cancelada: um diálogo aberto fecha, a fala para, uma página web para de carregar. Em Python você recebe o `KeyboardInterrupt` habitual. `cove call` encerra com 130. Quando um programa Node termina, suas chamadas inacabadas são canceladas.

Cada método também tem um limite de tempo. Quando ele se esgota, o Cove cancela a chamada e ela falha com `timeout`. Diálogos e seletores aguardam até dez minutos; a maioria das outras chamadas, 30 segundos. A referência lista o limite de cada método.

## Permissões

Métodos que leem dados pessoais ou usam hardware precisam da permissão do sistema na primeira vez: Calendários, Lembretes, Contatos, Localização, Fotos, Câmera, Microfone, Reconhecimento de Fala, Notificações, Movimento e Preparo Físico, Bluetooth, Saúde e Alarmes. A referência informa qual permissão cada método precisa.

- A primeira chamada exibe o aviso do sistema. Faça essa primeira chamada com o Cove aberto na tela, por exemplo, executando o script uma vez pelo editor.
- Se o usuário recusar, as chamadas falham com `permission-denied`. O usuário pode alterar isso em Ajustes › Apps › Cove.
- Algumas áreas têm um método que apenas pede permissão, como `pim.calendar.requestAccess`. Você não precisa dele: qualquer chamada pede quando necessário.

Os scripts no Cove são seus, então o Cove não pergunta novamente para cada script. O iOS decide uma única vez para todo o Cove.

### Aprovação única do terminal

Qualquer programa Linux pode rodar no terminal do Cove, incluindo pacotes que você instalou. Por isso, na primeira vez que um programa do terminal (`cove call` ou um programa que o executa) lê um tipo de dado pessoal, como seu calendário ou sua localização, o Cove pergunta: "Permitir que programas do terminal usem o calendário?". Sua resposta fica salva para aquele tipo de dado.

- Programas no Cove Python e no Cove Node (`python3`, `node`, o botão Executar) não precisam disso; apenas outros programas do terminal.
- Veja suas respostas com `cove call app.terminalAccess.list`. Esqueça-as com `cove call app.terminalAccess.reset`, para que seja perguntado novamente.
- Se você respondeu não, a chamada falha com `permission-denied`. A pergunta precisa do Cove na tela; sem ele, a chamada falha com `needs-foreground`.

<a id="foreground-and-background"></a>

## Primeiro e segundo plano

Alguns métodos mostram algo na tela: diálogos, listas, seletores, a folha de compartilhamento, a câmera, pré-visualizações de arquivos. Alguns precisam do Cove na tela por outros motivos, como a localização atual. Eles funcionam apenas enquanto o Cove está aberto na tela.

Scripts também podem rodar sem uma janela: a partir de uma ação do Atalhos que não abre o Cove, de um botão em um widget da tela de início ou do script de atualização de um widget. Nesses casos, esses métodos falham com `needs-foreground`. Todo o resto funciona: notificações, o calendário (uma vez permitido), gravações na área de transferência, as Chaves, arquivos, páginas web em segundo plano, widgets.

Verifique antes de chamar. `app.capabilities.get` retorna, para cada método, se ele pode ser usado aqui e agora e por que não:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

O motivo é `device` (este dispositivo não tem o recurso), `os` (precisa de um iOS mais novo), `needs-foreground` (o Cove não está na tela) ou `entry` (essa forma de execução não pode usá-lo). No terminal, `cove methods` mostra a mesma lista.

<a id="files-and-paths"></a>

## Arquivos e caminhos

Os arquivos que o SDK cria para você vão para `~/Cove SDK/<kind>`: a pasta Cove SDK dentro da pasta inicial do terminal (`~`), que o Linux sempre tem, qualquer que seja a pasta aberta no editor. Ela fica dentro do app, então o app Arquivos não a exibe: para manter um arquivo, mova-o para a pasta do Cove ou para um projeto, ou deixe o usuário salvá-lo com `data.fileExport.save`. Por exemplo:

- `Photos`: fotos que você escolheu, ou as mais recentes da sua biblioteca.
- `Camera`: fotos e vídeos que você tirou.
- `Scans`: páginas de documentos escaneados.
- `Imports`: arquivos que você escolheu com o seletor de arquivos do sistema.
- `Clipboard`: imagens da área de transferência.
- `Recordings`: áudio que você gravou.

Capturas de tela de páginas web (`web.screenshot`) também ganham uma pasta lá. Os métodos retornam o caminho completo de cada arquivo. O mesmo caminho funciona no Cove Python, no Cove Node e no terminal, qualquer que seja a pasta aberta. Mova ou apague esses arquivos quando não precisar mais deles.

Quando você passa um caminho de arquivo para um método:

- Caminhos completos são mais seguros: `os.path.abspath("notes.txt")` em Python, `path.resolve('notes.txt')` em Node.
- Parâmetros cujo tipo é `path` na referência tratam um caminho relativo como relativo à pasta atual do programa (a pasta atual do terminal para `cove call`).
- Outros parâmetros de arquivo leem um caminho relativo como relativo à pasta do Cove (Documents), como `Scripts/water.py`. Scripts indicados por um botão de widget, uma notificação ou um link `cove://run` funcionam da mesma forma.
- No terminal, o arquivo precisa estar em uma pasta que o Cove abriu (como a própria pasta do Cove ou um projeto que você abriu), e não apenas dentro do Linux (como `/tmp`). A pasta inicial `~` também funciona, que é onde ficam os arquivos acima.

## De onde veio uma execução

Seus scripts podem iniciar de fora do editor: um link, o botão de um widget da tela de início, uma notificação tocada ou o app Atalhos. O script descobre como começou em `cove.context` (Python) ou `context` (Node). Isso é lido da variável de ambiente `COVE_CONTEXT`, então programas em outras linguagens também podem lê-la. Quando você executa um script manualmente, ela fica vazia.

| `source` | Iniciado por | Outros campos |
| --- | --- | --- |
| `link` | um link `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | um link `cove://x-callback-url/run?script=...` de outro app | `url`, `input` |
| `notification` | tocar em uma notificação enviada com `run` | `notification`: `{ id, action }` |
| `widget` | botão de um widget, ou seu script de atualização | `widget`, `action` (`button` ou `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Links:

- `cove://run?script=Scripts/report.py&arg=today` executa o script em um novo terminal, para que você veja a saída. Repita `arg` para mais argumentos; eles chegam como `sys.argv[1:]` ou `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` executa sem janela e abre `x-success` com `result=<output>` (`x-error` com `errorMessage=` quando falha). Apps compatíveis com x-callback-url podem usá-lo.
- Na primeira vez que um link aponta para um script, o Cove pergunta se deve executá-lo. "Sempre Permitir" memoriza esse script.

No app Atalhos, as ações do Cove Executar Comando Shell, Executar Código Python e Executar Script Python iniciam seu script sem abrir o Cove. O script lê a entrada do atalho com `shortcuts.getInput` e define o resultado da ação com `shortcuts.setOutput`. Veja o [guia do Atalhos](guides/shortcuts.md).

## Verificando o que funciona

- `cove methods` no terminal lista todos os métodos e se podem ser usados agora.
- `app.capabilities.get` fornece o mesmo em um script, com a versão do SDK e a versão do sistema.
- Cada entrada de método na referência diz onde ele funciona, de qual permissão precisa, seu limite de tempo e a versão do Cove que o adicionou.

Para quem trabalha no próprio Cove: o SDK tem um autoteste em `sdk/tests` no código-fonte do Cove. Ele executa todos os métodos que consegue em Python, Node e no terminal, em um simulador, e lista as verificações que apenas uma pessoa pode fazer.

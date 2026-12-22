# Execute scripts pelo app Atalhos e por links

As ações do Cove no app Atalhos executam scripts em Python, Node ou shell sem abrir o Cove. `shortcuts.getInput` recebe texto, `shortcuts.setOutput` devolve texto e `shortcuts.run` chama um atalho a partir de um script. Links `cove://run` permitem iniciar um script de qualquer lugar.

## Ações do Cove no app Atalhos

| Ação | O que faz |
| --- | --- |
| **Executar Código Python** | Executa o código digitado no Cove Python sem abrir o Cove. Os argumentos ficam em `sys.argv[1:]`. Retorna o que o código imprimiu. |
| **Executar Script Python** | Executa um arquivo `.py` da pasta do Cove, como `Scripts/report.py`, sem abrir o Cove. Os argumentos ficam em `sys.argv[1:]`. |
| **Executar Comando Shell** | Executa um comando no Linux do Cove, a partir da pasta do Cove, sem abrir o app. O valor de Entrada é enviado à entrada padrão. Use a ação com Node (`node Scripts/tool.mjs`), Bash e outras linguagens. |
| **Executar Comando no Cove** | Abre o Cove e executa o comando em um novo terminal, onde você pode ver a saída. |

Todas as ações funcionam em automações pessoais e com a Siri. Nas três primeiras, ative Parar em Caso de Falha para interromper o atalho se o script terminar com erro.

## Entrada e saída

`shortcuts.getInput()` retorna o texto enviado pelo atalho no campo Entrada da ação **Executar Comando Shell**. Se a execução tiver outra origem, retorna `None` (em Node, `null`). Nas ações de Python, passe o texto em Argumentos e leia `sys.argv`.

`shortcuts.setOutput` define o que a ação retorna no lugar da saída impressa pelo script. O texto é devolvido como está, e listas e objetos são devolvidos como texto JSON. O método retorna falso se a execução tiver outra origem que o app Atalhos.

Este script em Python usa **Executar Comando Shell** com o comando `python3 Scripts/words.py` e um texto no campo Entrada.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

O atalho recebe `{"words": 12, "characters": 64}`. Use Obter Dicionário da Entrada para ler os valores.

Em Node, use o comando `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Em Bash, use o comando de terminal abaixo.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## O que funciona sem janela

As ações acima, botões de widgets e links com x-callback-url podem executar o script com o Cove fechado. Nessa situação, vale o seguinte.

- Funcionam os métodos que dispensam interação na tela, como notificações, calendários, lembretes, contatos, arquivos, Chaves, iCloud, `web.evaluate`, o modelo no dispositivo e widgets.
- Métodos que exibem algo ou precisam do Cove na tela falham com `needs-foreground`. Isso inclui `ui.*`, seletores, câmera, folha de compartilhamento, leitura da área de transferência, localização atual, resposta tátil e `shortcuts.run`.
- O Cove só pede permissões quando está aberto. Execute o script uma vez no Cove, responda às solicitações e depois automatize a execução.
- Apps em segundo plano recebem menos memória. O sistema pode interromper scripts pesados, como os que usam arrays grandes do NumPy ou tabelas grandes do Pandas. Para esses casos, use **Executar Comando no Cove**.

Você pode verificar a disponibilidade antes de chamar um método. `cove.app.capabilities.get()["methods"]["ui.alert"]` retorna `{"available": false, "reason": "needs-foreground"}` quando não há janela.

## Execute um atalho a partir de um script

`shortcuts.run` abre o app Atalhos, executa um dos seus atalhos pelo nome exato, volta ao Cove e retorna a saída do atalho como texto. O Cove precisa estar aberto na tela.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

O método retorna `None` (`null`) se o atalho terminar sem saída ou se você o interromper. Se o app Atalhos não voltar ao Cove após `timeout` segundos (300 por padrão), a chamada falha com `timeout`. `shortcuts.open(name="Log Water")` só mostra o atalho.

## Inicie um script com um link

Qualquer app, página da web ou atalho (pela ação Abrir URLs) pode iniciar um script da pasta do Cove.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` é um caminho relativo à pasta do Cove ou um caminho absoluto. Funciona com scripts em Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby e shell.
- Cada `arg` vira um argumento (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` acrescenta um texto que o script encontra em `cove.context["input"]`.
- O Cove abre e executa o script em um novo terminal. Na primeira vez, escolha Executar, Sempre Permitir ou Cancelar. Qualquer página da web pode abrir um link assim. Só autorize scripts em que você confia.

Para executar um script sem abrir o terminal e receber sua saída, use o formato x-callback-url.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Se o script terminar com status 0, o Cove abre `x-success` com `result=<what it printed>`. Caso contrário, abre `x-error` com `errorMessage` e `errorCode`.

## De onde veio a execução

`cove.context` (Python) e `context` (Node) informam ao script como ele foi iniciado. O valor é `{}` nas execuções manuais e nas ações do app Atalhos. Para ler a entrada dessas ações, use `shortcuts.getInput()`.

| `source` | Iniciado por | Outros dados no contexto |
| --- | --- | --- |
| `link` | um link `cove://run` | `url`, `input` |
| `x-callback-url` | um link `cove://x-callback-url/run` | `url`, `input` |
| `notification` | um toque em uma notificação enviada com `run` | `notification` contém `{id, action}` (`open` ou o ID do botão) |
| `widget` | o botão de um widget ou seu script de atualização | `widget` (o ID do widget), `action` (`button` ou `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

O contexto fica em JSON na variável de ambiente `COVE_CONTEXT`. Scripts de shell e outras linguagens também podem lê-lo.

## O que pode dar errado

- A ação não retorna nada se o script não imprimiu nada nem chamou `setOutput`. Consulte Execuções Recentes no Cove, disponível também como widget, para ver o que aconteceu.
- `needs-foreground` indica que o script usou um método que precisa do Cove na tela. Confira a lista acima.
- `permission-denied` indica que uma permissão foi recusada. Ative-a em Ajustes › Apps › Cove.
- Se um link não fizer nada, confira se o caminho em `script` existe na pasta do Cove ou se você tocou em Cancelar.

## Próximos passos

- Na pasta `cove-sdk` dos Exemplos do Cove, `shortcuts_io.sh` demonstra a entrada e a saída da ação Executar Comando Shell. Já `run_from_link.py` mostra como um link `cove://run` ou um item do Spotlight inicia o script e quais informações aparecem em `cove.context`.
- [Seu dia em uma notificação pela manhã](morning-agenda.md) usa uma automação para rodar toda manhã.
- [Salve uma página da web como Markdown](save-web-page.md) usa um atalho no menu Compartilhar do Safari.
- [Conceitos](../concepts.md) explica permissões, execução em segundo plano e erros em detalhes.

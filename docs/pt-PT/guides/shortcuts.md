# Executar scripts a partir dos Atalhos e de ligações

As ações do Cove nos Atalhos executam scripts em Python, Node ou na shell sem abrir o Cove. `shortcuts.getInput` e `shortcuts.setOutput` recebem e devolvem texto, `shortcuts.run` executa um atalho a partir de um script e as ligações `cove://run` permitem iniciar um script a partir de qualquer lugar.

## Ações do Cove nos Atalhos

| Ação | O que faz |
| --- | --- |
| **Executar código Python** | Executa o código que escrever em Cove Python, sem abrir o Cove. Os argumentos ficam em `sys.argv[1:]`. Devolve o que o código escreveu na saída. |
| **Executar script Python** | Executa um ficheiro `.py` da pasta do Cove, como `Scripts/report.py`, sem abrir o Cove. Os argumentos ficam em `sys.argv[1:]`. |
| **Executar comando da shell** | Executa um comando no Linux do Cove, na pasta do Cove, sem abrir a aplicação. Os dados recebidos passam para a entrada padrão. Use esta ação para Node (`node Scripts/tool.mjs`), Bash e outras linguagens. |
| **Executar comando no Cove** | Abre o Cove e executa o comando num novo terminal, onde pode ver o resultado. |

Todas as ações funcionam com automatizações pessoais e com a Siri. Nas primeiras três, pode ativar Parar se falhar para que o atalho pare quando o script terminar com um erro.

## Entrada e saída

`shortcuts.getInput()` devolve o texto que o atalho passou nesta execução, através do campo Entrada da ação **Executar comando da shell**. Devolve `None` (em Node, `null`) quando a execução não foi iniciada nos Atalhos. Nas ações de Python, passe o texto como argumentos e leia `sys.argv`.

`shortcuts.setOutput` define o resultado da ação, substituindo a saída completa do script. O texto é devolvido tal como está, e as listas e os objetos são devolvidos como texto JSON. Devolve false quando a execução não foi iniciada nos Atalhos.

Um script em Python para a ação **Executar comando da shell**, com o comando `python3 Scripts/words.py` e algum texto no campo Entrada:

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

O atalho recebe `{"words": 12, "characters": 64}`. Use Obter dicionário da entrada para ler os valores.

O mesmo exemplo em Node, com o comando `node Scripts/words.mjs`:

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

E em Bash, através do comando do terminal:

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## O que funciona sem janela

As ações que mantêm o Cove fechado, os botões dos widgets e as ligações com x-callback-url executam o script sem abrir a aplicação. Nesse caso:

- Funcionam as notificações, o calendário, os lembretes, os contactos, os ficheiros, o Porta-chaves, o iCloud, `web.evaluate`, o modelo no dispositivo e os widgets.
- Os métodos que mostram algo ou precisam do Cove no ecrã falham com `needs-foreground`. É o caso de `ui.*`, dos seletores, da câmara, da folha de partilha, da leitura da área de transferência, da localização atual, dos efeitos hápticos e de `shortcuts.run`.
- As permissões só são pedidas com o Cove aberto. Execute o script uma vez no Cove e responda aos pedidos antes de o automatizar.
- As aplicações em segundo plano têm menos memória. O sistema pode interromper scripts exigentes, como os que usam grandes arrays de NumPy ou tabelas grandes de Pandas. Para esses casos, use **Executar comando no Cove**.

Pode verificar antes de experimentar. `cove.app.capabilities.get()["methods"]["ui.alert"]` devolve `{"available": false, "reason": "needs-foreground"}` quando não há janela.

## Executar um atalho a partir de um script

`shortcuts.run` abre a aplicação Atalhos, executa um dos seus atalhos pelo nome exato, regressa ao Cove e devolve o resultado do atalho em texto. O Cove tem de estar aberto no ecrã.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Devolve `None` (`null`) se o atalho não devolver um resultado ou se o tiver interrompido. Se a aplicação Atalhos não devolver o controlo ao Cove, falha com `timeout` ao fim de `timeout` segundos (300 por predefinição). `shortcuts.open(name="Log Water")` limita-se a mostrar o atalho.

## Iniciar um script através de uma ligação

Qualquer aplicação, página web ou atalho (Abrir URL) pode iniciar um script na pasta do Cove:

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` é um caminho relativo à pasta do Cove ou um caminho absoluto. Pode executar scripts em Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby e na shell.
- Cada `arg` passa a ser um argumento (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` acrescenta texto que o script pode ler em `cove.context["input"]`.
- O Cove abre e executa o script num novo terminal. Na primeira vez, apresenta as opções Executar, Permitir sempre e Cancelar. Qualquer página web pode abrir uma ligação deste tipo, por isso autorize apenas scripts em que confia.

Para executar um script sem abrir um terminal e receber o resultado, use o formato x-callback-url:

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Quando o script termina com o código de saída 0, o Cove abre `x-success` com `result=<what it printed>`. Nos outros casos, abre `x-error` com `errorMessage` e `errorCode`.

## Como foi iniciada a execução

`cove.context` (Python) e `context` (Node) indicam ao script como foi iniciado. O valor é `{}` se executar o script manualmente ou usar uma ação dos Atalhos. Nas ações dos Atalhos, use `shortcuts.getInput()`.

| `source` | Iniciado por | Também no contexto |
| --- | --- | --- |
| `link` | uma ligação `cove://run` | `url`, `input` |
| `x-callback-url` | uma ligação `cove://x-callback-url/run` | `url`, `input` |
| `notification` | um toque numa notificação enviada com `run` | `notification` contém `{id, action}` (`open` ou o identificador do botão) |
| `widget` | o botão ou o script de atualização de um widget | `widget` (o identificador), `action` (`button` ou `refresh`) |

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

O contexto fica disponível em JSON na variável de ambiente `COVE_CONTEXT`, para que os scripts da shell e de outras linguagens também o possam ler.

## O que pode correr mal

- Se a ação não devolver um resultado, o script não escreveu nada na saída nem chamou `setOutput`. Consulte Execuções recentes no Cove, também disponível como widget, para ver o que aconteceu.
- `needs-foreground` — O script usou um método que precisa do Cove no ecrã. Consulte a lista acima.
- `permission-denied` — Uma permissão foi recusada. Ative-a em Definições › Aplicações › Cove.
- Se uma ligação não fizer nada, o caminho em `script` não existe na pasta do Cove ou tocou em Cancelar.

## Próximos passos

- Na pasta `cove-sdk` dos exemplos do Cove, encontra `shortcuts_io.sh` (entrada e saída com Executar comando da shell) e `run_from_link.py` (como iniciar o script com uma ligação `cove://run` ou um elemento do Spotlight e o que aparece em `cove.context`).
- [O seu dia numa notificação matinal](morning-agenda.md) é executado todas as manhãs por uma automatização.
- [Guardar uma página web em Markdown](save-web-page.md) usa um atalho a partir do menu de partilha do Safari.
- [Conceitos](../concepts.md) explica as permissões, a execução em segundo plano e os erros em detalhe.

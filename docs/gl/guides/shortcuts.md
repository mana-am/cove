# Executa scripts desde Atallos e ligazóns

As accións de Cove en Atallos executan scripts de Python, Node ou shell sen abrir Cove. `shortcuts.getInput` recibe texto e `shortcuts.setOutput` devólveo. `shortcuts.run` chama un atallo desde un script e as ligazóns `cove://run` inician un script desde calquera lugar.

## Accións de Cove en Atallos

| Acción | Que fai |
| --- | --- |
| **Executar código Python** | Executa o código que escribas en Cove Python sen abrir Cove. Os argumentos pasan a `sys.argv[1:]`. Devolve o que imprimiu o código. |
| **Executar script de Python** | Executa un ficheiro `.py` do cartafol de Cove, como `Scripts/report.py`, sen abrir Cove. Os argumentos pasan a `sys.argv[1:]`. |
| **Executar comando de shell** | Executa un comando no Linux de Cove, no cartafol de Cove, sen abrir a app. Os datos de entrada pásanse á entrada estándar. Úsaa para Node (`node Scripts/tool.mjs`), Bash e outras linguaxes. |
| **Executar comando en Cove** | Abre Cove e executa o comando nun terminal novo, onde podes ver a saída. |

Todas funcionan nas automatizacións persoais e con Siri. Nas tres primeiras podes activar Deter se falla para que o atallo se deteña se o script remata cun erro.

## Entrada e saída

`shortcuts.getInput()` devolve o texto que o atallo lle pasou a esta execución, o valor do campo Entrada de **Executar comando de shell**. Devolve `None` (en Node, `null`) se a execución non se iniciou desde Atallos. Nas accións de Python, pasa o texto no campo Argumentos e le `sys.argv`.

Con `shortcuts.setOutput` podes escoller o que devolve a acción. Por defecto, devolve todo o que imprimiu o script. O texto devólvese tal cal e as listas e os obxectos, como texto en JSON. O método devolve falso se Atallos non iniciou a execución.

Podes probar este script de Python en **Executar comando de shell** co comando `python3 Scripts/words.py` e algo de texto no campo Entrada.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

O atallo recibe `{"words": 12, "characters": 64}`. Usa Obter dicionario da entrada para ler os valores.

O equivalente en Node execútase co comando `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

En Bash podes facelo co comando do terminal.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Que funciona sen ventá

As accións anteriores, os botóns de widgets e as ligazóns con x-callback-url executan o script mentres Cove permanece pechado. Nese caso:

- Funcionan os métodos que poden operar en segundo plano, como as notificacións, o calendario, os recordatorios, os contactos, os ficheiros, o chaveiro, iCloud, `web.evaluate`, o modelo no dispositivo e os widgets.
- Os métodos que amosan algo ou precisan que Cove estea na pantalla fallan con `needs-foreground`. É o caso de `ui.*`, os selectores, a cámara, o panel de compartir, a lectura do portapapeis, a localización actual, as vibracións e `shortcuts.run`.
- Os permisos só se poden pedir con Cove aberto. Executa o script unha vez en Cove, responde ás solicitudes e logo automatízao.
- As apps en segundo plano dispoñen de menos memoria. O sistema pode deter scripts que consumen moita memoria, como os que usan matrices grandes de NumPy ou táboas grandes de Pandas. Para eses scripts, usa **Executar comando en Cove**.

Podes comprobalo antes de facer a chamada. `cove.app.capabilities.get()["methods"]["ui.alert"]` indica `{"available": false, "reason": "needs-foreground"}` cando non hai ventá.

## Executa un atallo desde un script

`shortcuts.run` abre a app Atallos, executa un dos teus atallos polo seu nome exacto, volve a Cove e devolve o resultado do atallo como texto. Cove ten que estar aberto na pantalla.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Devolve `None` (`null`) se o atallo non devolveu ningún resultado ou se o detiveches. Se Atallos non volve a Cove, a chamada falla con `timeout` despois de `timeout` segundos (300 por defecto). `shortcuts.open(name="Log Water")` só amosa o atallo.

## Inicia un script cunha ligazón

Calquera app, páxina web ou atallo (Abrir URL) pode iniciar un script do cartafol de Cove.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` é unha ruta relativa ao cartafol de Cove ou unha ruta absoluta. Admite scripts de Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby e shell.
- Cada `arg` pasa como un argumento (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` engade texto que o script pode ler en `cove.context["input"]`.
- Cove ábrese e executa o script nun terminal novo. A primeira vez ofrece as opcións Executar, Permitir sempre e Cancelar. Calquera páxina web pode abrir unha ligazón así, polo que só debes permitir a execución de scripts nos que confíes.

Para executar un script sen abrir un terminal e recuperar a súa saída, usa o formato x-callback-url.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Cando o script remata co código 0, Cove abre `x-success` con `result=<what it printed>`. Se remata con outro código, abre `x-error` con `errorMessage` e `errorCode`.

## Como se iniciou o script

`cove.context` (Python) e `context` (Node) indícanlle ao script como se iniciou. O seu valor é `{}` cando o executas á man ou desde unha acción de Atallos. Para as accións de Atallos, usa `shortcuts.getInput()`.

| `source` | Orixe da execución | Outros datos do contexto |
| --- | --- | --- |
| `link` | unha ligazón `cove://run` | `url`, `input` |
| `x-callback-url` | unha ligazón `cove://x-callback-url/run` | `url`, `input` |
| `notification` | un toque nunha notificación enviada con `run` | `notification` con `{id, action}` (`open` ou o identificador do botón) |
| `widget` | un botón dun widget ou o seu script de actualización | `widget` (o seu identificador), `action` (`button` ou `refresh`) |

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

O contexto está en JSON na variable de contorno `COVE_CONTEXT`, polo que tamén poden lelo os scripts de shell e doutras linguaxes.

## Que pode fallar

- Se a acción non devolve nada, o script non imprimiu texto nin chamou a `setOutput`. Consulta Execucións recentes en Cove (tamén dispoñible como widget) para ver que pasou.
- `needs-foreground` indica que o script usou un método que precisa que Cove estea na pantalla. Consulta a lista anterior.
- `permission-denied` indica que se denegou un permiso. Actívao en Axustes › Apps › Cove.
- Se unha ligazón non fai nada, a ruta `script` non existe no cartafol de Cove ou tocaches Cancelar.

## Próximos pasos

- No cartafol `cove-sdk` dos exemplos de Cove atoparás `shortcuts_io.sh` (entrada e saída con Executar comando de shell) e `run_from_link.py` (unha ligazón `cove://run` e un elemento de Spotlight que o inician, e os datos que devolve `cove.context`).
- [O teu día nunha notificación pola mañá](morning-agenda.md) execútase cada mañá desde unha automatización.
- [Garda unha páxina web como Markdown](save-web-page.md) execútase desde o menú de compartir de Safari mediante un atallo.
- [Conceptos](../concepts.md) explica en detalle os permisos, os erros e a execución en segundo plano.

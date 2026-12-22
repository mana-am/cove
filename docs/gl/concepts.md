# Conceptos

Esta páxina explica como funciona o SDK de Cove: como viaxa unha chamada, que pode saír mal, que permisos necesita, que funciona en segundo plano e onde van os ficheiros. Léaa unha vez; as guías e a referencia baséanse nela.

## Como funciona unha chamada

Cada método ten un nome completo, como `pim.calendar.getEvents`. Cove garda unha única táboa con estes métodos. Python, Node e o terminal acceden á mesma táboa, polo que o mesmo método compórtase igual en todas partes.

- **Python** (Cove Python: `python3` no terminal de Cove, o botón Executar, cadernos, as accións de Atallos): `import cove`. Unha chamada agarda ata que remata e devolve o resultado. Os nomes usan guións baixos (`cove.pim.calendar.get_events`) e cada parámetro leva nome (`start_date="2026-12-15"`). Mentres unha chamada agarda, outros fíos de Python seguen executándose.
- **Node** (Cove Node: `node` no terminal de Cove e no botón Executar): `import { pim } from 'cove'` ou `const { pim } = require('cove')`. Unha chamada devolve unha Promise. Os nomes usan camelCase e os parámetros son un único obxecto (`{ startDate: '2026-12-15' }`).
- **O terminal**: `cove call <method> '<json>'` imprime o resultado como JSON, listo para `jq`; cando o resultado é nulo (unha cancelación, non se atopou nada) non imprime nada, polo que `[ -z "$answer" ]` cho indica. Funciona desde calquera linguaxe e calquera programa de Linux. Sae con 0 cando a chamada funcionou, 1 cando fallou, 2 cando o nome do método ou os parámetros son incorrectos e 130 despois de Ctrl+C. Dous comandos curtos: `cove notify "Title" "Text"` e `cove methods`.

Os parámetros e os resultados son JSON, un xeito sinxelo de escribir datos como texto: texto, números, verdadeiro e falso, listas e obxectos. As datas son texto ISO 8601, como `2026-12-15` ou `2026-12-15T09:30` (hora local sen fuso horario).

Os métodos máis usados teñen nomes curtos en Python e Node: `cove.notify`, `cove.speak`, `cove.copy` e `cove.paste`.

O módulo `cove` vén con Cove e sempre coincide coa aplicación. Non fagas `pip install` nin `npm install` dun paquete chamado `cove`; de todos os xeitos, o propio de Cove atópase primeiro. Se o teu Cove é máis novo ca un método que necesitas no módulo, chámao polo nome: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` en Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` en Node.

O módulo só funciona dentro de Cove en iPhone e iPad (`python3`, `python3-linux` e Cove `node`). Nun ordenador, ou no `node-linux` de Linux, lanza o erro `needs-app`. Outros programas de Linux poden usar `cove call`.

<a id="errors"></a>

## Erros

Unha chamada que non funciona lanza `cove.CoveError` en Python e `CoveError` en Node. No terminal, `cove call` imprime `cove: <code>: <message>`. O erro ten un `code`, unha mensaxe e `retryable`, que indica se volver tentalo máis tarde pode funcionar.

| Código | Que pasou | Reintentable |
| --- | --- | --- |
| `permission-denied` | O usuario non o permitiu (un permiso do sistema ou acceso ao terminal). | non |
| `needs-foreground` | Necesita que Cove estea aberto na pantalla, e non o está (un botón de widget, unha execución de Atallos en segundo plano). | si |
| `capability-unavailable` | Este dispositivo ou sistema non pode facelo: sen cámara, un iOS anterior, Apple Intelligence desactivado, sen rede. | non |
| `invalid-input` | Falta un parámetro, ten o tipo incorrecto ou un valor que non pode aceptar. | non |
| `busy` | Outra cousa está a usalo agora mesmo. | si |
| `timeout` | Tardou máis do que permite o método. Cove detívoo. | si |
| `cancelled` | O programa detívoo: Ctrl+C ou o programa rematou antes. | non |
| `unknown-method` | Non existe ese método neste Cove. Actualiza Cove ou comproba o nome. | non |
| `native-error` | iOS informou dun erro. A mensaxe di cal foi. | non |
| `needs-app` | O módulo execútase fóra de Cove. | non |

Que facer con cada un, en palabras sinxelas: [Cando algo sae mal](troubleshooting.md).

Que un usuario cancele non é un erro. Cando alguén toca Cancelar nun diálogo, pecha un selector ou unha folla de compartir, a chamada devolve `None` en Python e `null` en Node. Compróbao sempre.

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

## Cancelar con Ctrl+C

Preme Ctrl+C no terminal mentres unha chamada agarda e a chamada tamén se cancela: péchase un diálogo aberto, detense a voz, unha páxina web deixa de cargar. En Python obtés o `KeyboardInterrupt` habitual. `cove call` sae con 130. Cando remata un programa de Node, cancélanse as súas chamadas sen rematar.

Cada método tamén ten un límite de tempo. Cando se esgota, Cove cancela a chamada e falla con `timeout`. Os diálogos e selectores agardan ata dez minutos; a maioría das outras chamadas, 30 segundos. A referencia indica o límite de cada método.

## Permisos

Os métodos que len datos persoais ou usan hardware necesitan o permiso do sistema a primeira vez: Calendarios, Recordatorios, Contactos, Localización, Fotos, Cámara, Micrófono, Recoñecemento de voz, Notificacións, Movemento e condición física, Bluetooth, Saúde e Alarmas. A referencia indica que permiso necesita cada método.

- A primeira chamada mostra o aviso do sistema. Fai esa primeira chamada con Cove aberto na pantalla, por exemplo executando o script unha vez desde o editor.
- Se o usuario di que non, as chamadas fallan con `permission-denied`. O usuario cámbiao en Axustes › Apps › Cove.
- Algunhas áreas teñen un método que só pregunta, como `pim.calendar.requestAccess`. Non o necesitas: calquera chamada pregunta cando fai falta.

Os scripts en Cove son teus, polo que Cove non volve preguntar por cada script. iOS decide unha vez para todo Cove.

### A aprobación única do terminal

Calquera programa de Linux pode executarse no terminal de Cove, incluídos os paquetes que instalaches. Así que a primeira vez que un programa de terminal (`cove call` ou un programa que o execute) le un tipo de datos persoais, como o teu calendario ou a túa localización, Cove pregúntache: "Permitir que os programas de terminal usen o calendario?". A túa resposta gárdase para ese tipo de datos.

- Os programas en Cove Python e Cove Node (`python3`, `node`, o botón Executar) non necesitan isto; só outros programas de terminal.
- Consulta as túas respostas con `cove call app.terminalAccess.list`. Esquéceas con `cove call app.terminalAccess.reset`, para que che volva preguntar.
- Se dixeches que non, a chamada falla con `permission-denied`. A pregunta necesita que Cove estea na pantalla; sen el, a chamada falla con `needs-foreground`.

<a id="foreground-and-background"></a>

## Primeiro plano e segundo plano

Algúns métodos mostran algo na pantalla: diálogos, listas, selectores, a folla de compartir, a cámara, previsualizacións de ficheiros. Outros necesitan que Cove estea na pantalla por outros motivos, como a localización actual. Só funcionan mentres Cove está aberto na pantalla.

Os scripts tamén poden executarse sen xanela: desde unha acción de Atallos que non abre Cove, desde un botón nun widget da pantalla de inicio, desde o script de actualización dun widget. Aí, eses métodos fallan con `needs-foreground`. Todo o demais funciona: notificacións, o calendario (unha vez permitido), as escrituras no portapapeis, o Chaveiro, ficheiros, páxinas web fóra da vista, widgets.

Comproba antes de chamar. `app.capabilities.get` devolve, para cada método, se se pode usar aquí e agora e por que non:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

O motivo é `device` (este dispositivo non o ten), `os` (necesita un iOS máis novo), `needs-foreground` (Cove non está na pantalla) ou `entry` (este xeito de executarse non pode usalo). Desde o terminal, `cove methods` mostra a mesma lista.

<a id="files-and-paths"></a>

## Ficheiros e rutas

Os ficheiros que o SDK crea para ti van a `~/Cove SDK/<kind>`: o cartafol Cove SDK no cartafol persoal do terminal (`~`), que Linux sempre ten, sexa cal sexa o cartafol que teña aberto o editor. Está dentro da aplicación, polo que a app Ficheiros non o mostra: para gardar un ficheiro, móveo ao cartafol de Cove ou a un proxecto, ou deixa que o usuario o garde con `data.fileExport.save`. Por exemplo:

- `Photos`: fotos que escolliches ou as máis recentes da túa biblioteca.
- `Camera`: fotos e vídeos que fixeches.
- `Scans`: páxinas de documentos dixitalizados.
- `Imports`: ficheiros que escolliches co selector de ficheiros do sistema.
- `Clipboard`: imaxes do portapapeis.
- `Recordings`: son que gravaches.

As capturas de pantalla de páxinas web (`web.screenshot`) tamén reciben un cartafol alí. Os métodos devolven a ruta completa de cada ficheiro. A mesma ruta funciona en Cove Python, Cove Node e o terminal, sexa cal sexa o cartafol que teñas aberto. Move ou elimina estes ficheiros cando xa non os necesites.

Cando lle das unha ruta de ficheiro a un método:

- As rutas completas son o máis seguro: `os.path.abspath("notes.txt")` en Python, `path.resolve('notes.txt')` en Node.
- Os parámetros cuxo tipo é `path` na referencia toman unha ruta relativa como relativa ao cartafol actual do programa (o cartafol actual do terminal para `cove call`).
- Outros parámetros de ficheiro len unha ruta relativa como relativa ao cartafol de Cove (Documentos), como `Scripts/water.py`. Os scripts nomeados por un botón de widget, unha notificación ou unha ligazón `cove://run` funcionan igual.
- Desde o terminal, o ficheiro debe estar nun cartafol que Cove abrise (como o propio cartafol de Cove ou un proxecto que abriches), non só dentro de Linux (como `/tmp`). O cartafol persoal `~` tamén funciona, que é onde están os ficheiros anteriores.

## De onde veu unha execución

Os teus scripts poden iniciarse desde fóra do editor: unha ligazón, o botón dun widget da pantalla de inicio, unha notificación tocada ou Atallos. O script descobre como comezou en `cove.context` (Python) ou `context` (Node). Lese da variable de contorno `COVE_CONTEXT`, polo que programas noutras linguaxes tamén poden lela. Cando executas un script á man, está baleira.

| `source` | Iniciado por | Outros campos |
| --- | --- | --- |
| `link` | unha ligazón `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | unha ligazón `cove://x-callback-url/run?script=...` doutra app | `url`, `input` |
| `notification` | tocar unha notificación enviada con `run` | `notification`: `{ id, action }` |
| `widget` | o botón dun widget ou o seu script de actualización | `widget`, `action` (`button` ou `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Ligazóns:

- `cove://run?script=Scripts/report.py&arg=today` executa o script nun novo terminal, para que vexas a súa saída. Repite `arg` para máis argumentos; chegan como `sys.argv[1:]` ou `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` execútao sen xanela e abre `x-success` con `result=<output>` (`x-error` con `errorMessage=` cando falla). As apps que falan x-callback-url poden usalo.
- A primeira vez que unha ligazón nomea un script, Cove pregunta se debe executalo. "Permitir sempre" lembra ese script.

Desde Atallos, as accións de Cove Executar comando de shell, Executar código Python e Executar script Python inician o teu script sen abrir Cove. O script le a entrada do atallo con `shortcuts.getInput` e define o resultado da acción con `shortcuts.setOutput`. Consulta a [guía de Atallos](guides/shortcuts.md).

## Comprobar o que funciona

- `cove methods` no terminal lista todos os métodos e se se poden usar agora.
- `app.capabilities.get` dá o mesmo nun script, coa versión do SDK e a versión do sistema.
- A entrada de referencia de cada método indica onde funciona, que permiso necesita, o seu límite de tempo e a versión de Cove que o engadiu.

Para quen traballa no propio Cove: o SDK ten unha autoproba en `sdk/tests` do código fonte de Cove. Executa todos os métodos que pode en Python, Node e o terminal, nun simulador, e lista as comprobacións que só unha persoa pode facer.

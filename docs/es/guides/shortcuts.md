# Ejecuta scripts desde Atajos y enlaces

Las acciones de Cove en Atajos ejecutan tus scripts de Python, Node o shell sin abrir Cove. `shortcuts.getInput` y `shortcuts.setOutput` permiten recibir y devolver texto, `shortcuts.run` ejecuta un atajo desde un script y los enlaces `cove://run` ejecutan un script desde cualquier sitio.

## Acciones de Cove en Atajos

| Acción | Qué hace |
| --- | --- |
| **Ejecutar código de Python** | Ejecuta en Cove Python el código que escribas, sin abrir Cove. Los argumentos llegan en `sys.argv[1:]`. Devuelve lo que imprime el código. |
| **Ejecutar script de Python** | Ejecuta un archivo `.py` de la carpeta de Cove, como `Scripts/report.py`, sin abrir Cove. Los argumentos llegan en `sys.argv[1:]`. |
| **Ejecutar comando de shell** | Ejecuta un comando en el entorno Linux de Cove, dentro de su carpeta y sin abrir la app. La entrada se pasa a la entrada estándar. Úsala con Node (`node Scripts/tool.mjs`), Bash y otros lenguajes. |
| **Ejecutar comando en Cove** | Abre Cove y ejecuta el comando en una terminal nueva, donde puedes ver el resultado. |

Todas funcionan con las automatizaciones personales y con Siri. En las tres primeras puedes activar Detener si falla para que el atajo se detenga si el script termina con un error.

## Entrada y salida

`shortcuts.getInput()` devuelve el texto que el atajo pasó a esta ejecución mediante el campo Entrada de **Ejecutar comando de shell**. Devuelve `None` (en Node, `null`) si el script se inició por otra vía. En las acciones de Python, pasa el texto en Argumentos y léelo en `sys.argv`.

`shortcuts.setOutput` permite elegir qué devuelve la acción en lugar de recoger todo lo que imprimió el script. El texto se devuelve tal cual y las listas y objetos se devuelven como texto JSON. Devuelve falso si la ejecución se inició fuera de Atajos.

Este script de Python usa **Ejecutar comando de shell** con el comando `python3 Scripts/words.py` y un texto en Entrada.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

El atajo recibe `{"words": 12, "characters": 64}`. Usa Obtener diccionario de la entrada para leer los valores.

En Node puedes hacer lo mismo con el comando `node Scripts/words.mjs`.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

En Bash puedes hacerlo con el comando de la terminal.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## Qué funciona sin ventana

Las acciones anteriores, los botones de los widgets y los enlaces x-callback-url pueden ejecutar un script sin abrir Cove. En ese caso, se aplican estas condiciones.

- Funcionan los métodos que no necesitan mostrar nada en pantalla, como las notificaciones, el calendario, los recordatorios, los contactos, los archivos, el llavero, iCloud, `web.evaluate`, el modelo en el dispositivo y los widgets.
- Los métodos que muestran algo o requieren que Cove esté en pantalla devuelven `needs-foreground`. Esto incluye `ui.*`, los selectores, la cámara, la hoja para compartir, la lectura del portapapeles, la ubicación actual, las vibraciones y `shortcuts.run`.
- Cove solo puede pedir permisos mientras está abierto. Ejecuta el script una vez en Cove, responde a las solicitudes y después automatízalo.
- El sistema asigna menos memoria a las apps en segundo plano y puede detener scripts exigentes, como los que manejan matrices grandes de NumPy o tablas grandes de Pandas. Para esos casos, usa **Ejecutar comando en Cove**.

Puedes comprobarlo antes de llamar al método. `cove.app.capabilities.get()["methods"]["ui.alert"]` indica `{"available": false, "reason": "needs-foreground"}` cuando no hay una ventana.

## Ejecuta un atajo desde un script

`shortcuts.run` abre la app Atajos, ejecuta uno de tus atajos por su nombre exacto, vuelve a Cove y devuelve el resultado del atajo en forma de texto. Cove debe estar abierto en pantalla.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Devuelve `None` (`null`) si el atajo no produjo un resultado o si lo detuviste. Si Atajos no vuelve a Cove, da un error `timeout` al cabo de `timeout` segundos (300 por omisión). `shortcuts.open(name="Log Water")` solo muestra el atajo.

## Inicia un script con un enlace

Cualquier app, página web o atajo (con Abrir URL) puede iniciar un script de la carpeta de Cove mediante un enlace como este.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` es una ruta absoluta o relativa a la carpeta de Cove. Admite scripts de Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby y shell.
- Cada `arg` se convierte en un argumento (`sys.argv[1:]`, `process.argv.slice(2)`).
- `input=` añade un texto que el script puede leer en `cove.context["input"]`.
- Cove se abre y ejecuta el script en una terminal nueva. La primera vez, te ofrece Ejecutar, Permitir siempre o Cancelar. Cualquier página web puede abrir un enlace de este tipo, así que autoriza solo los scripts en los que confíes.

Para ejecutar un script sin abrir una terminal y recuperar su resultado, usa el formato x-callback-url.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Si el script termina con el estado 0, Cove abre `x-success` con `result=<what it printed>`. En los demás casos abre `x-error` con `errorMessage` y `errorCode`.

## Cómo se inició el script

`cove.context` (Python) y `context` (Node) indican al script cómo se inició. Su valor es `{}` si lo ejecutaste manualmente o si lo inició una acción de Atajos. En este último caso, usa `shortcuts.getInput()`.

| `source` | Qué lo inició | Otros datos del contexto |
| --- | --- | --- |
| `link` | Un enlace `cove://run` | `url`, `input` |
| `x-callback-url` | Un enlace `cove://x-callback-url/run` | `url`, `input` |
| `notification` | Un toque en una notificación enviada con `run` | `notification` contiene `{id, action}` (`open` o el identificador del botón) |
| `widget` | El botón de un widget o su script de actualización | `widget` (su identificador), `action` (`button` o `refresh`) |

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

El contexto se guarda en formato JSON en la variable de entorno `COVE_CONTEXT`, así que también se puede leer desde scripts de shell y otros lenguajes.

## Si algo falla

- Si la acción no devuelve nada, el script no imprimió nada ni llamó a `setOutput`. Consulta Ejecuciones recientes en Cove, disponible también como widget.
- `needs-foreground` indica que el script ha usado un método que requiere que Cove esté en pantalla. Consulta la lista anterior.
- `permission-denied` indica que se ha denegado un permiso. Actívalo en Ajustes › Apps › Cove.
- Si un enlace no hace nada, puede que la ruta de `script` no exista en la carpeta de Cove o que hayas tocado Cancelar.

## Siguientes pasos

- En la carpeta `cove-sdk` de los ejemplos de Cove tienes `shortcuts_io.sh` (entrada y salida con Ejecutar comando de shell) y `run_from_link.py` (un enlace `cove://run` y un elemento de Spotlight que lo inician, con el contenido de `cove.context`).
- [Tu agenda del día en una notificación matutina](morning-agenda.md) se ejecuta cada mañana mediante una automatización.
- [Guarda una página web como Markdown](save-web-page.md) se ejecuta desde el menú para compartir de Safari mediante un atajo.
- [Conceptos](../concepts.md) explica los permisos, la ejecución en segundo plano y los errores.

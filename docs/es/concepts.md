# Conceptos

Esta página explica cómo funciona el SDK de Cove: cómo viaja una llamada, qué puede fallar, qué permisos necesita, qué funciona en segundo plano y adónde van los archivos. Léela una vez; las guías y la referencia se apoyan en ella.

## Cómo funciona una llamada

Cada método tiene un nombre completo, como `pim.calendar.getEvents`. Cove mantiene una única tabla con estos métodos. Python, Node y la terminal acceden a la misma tabla, así que el mismo método se comporta igual en todas partes.

- **Python** (Cove Python: `python3` en la terminal de Cove, el botón Ejecutar, cuadernos, las acciones de Atajos): `import cove`. Una llamada espera hasta terminar y devuelve el resultado. Los nombres usan guiones bajos (`cove.pim.calendar.get_events`) y cada parámetro va con su nombre (`start_date="2026-12-15"`). Mientras una llamada espera, los demás hilos de Python siguen ejecutándose.
- **Node** (Cove Node: `node` en la terminal de Cove y el botón Ejecutar): `import { pim } from 'cove'` o `const { pim } = require('cove')`. Una llamada devuelve una Promise. Los nombres usan camelCase y los parámetros van en un único objeto (`{ startDate: '2026-12-15' }`).
- **La terminal**: `cove call <method> '<json>'` imprime el resultado como JSON, listo para `jq`; cuando el resultado es null (una cancelación, nada encontrado) no imprime nada, así que `[ -z "$answer" ]` te lo indica. Funciona desde cualquier lenguaje y cualquier programa de Linux. Sale con 0 si la llamada funcionó, 1 si falló, 2 si el nombre del método o los parámetros son incorrectos y 130 tras pulsar Ctrl+C. Dos comandos cortos: `cove notify "Title" "Text"` y `cove methods`.

Los parámetros y resultados son JSON, una forma sencilla de escribir datos como texto: texto, números, true y false, listas y objetos. Las fechas son texto ISO 8601, como `2026-12-15` o `2026-12-15T09:30` (hora local sin zona horaria).

Los métodos más usados tienen nombres cortos en Python y Node: `cove.notify`, `cove.speak`, `cove.copy` y `cove.paste`.

El módulo `cove` viene incluido con Cove y siempre coincide con la app. No hagas `pip install` ni `npm install` de un paquete llamado `cove`; de todas formas se encuentra primero el propio de Cove. Si tu versión de Cove es más reciente que un método que necesitas en el módulo, llámalo por su nombre: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` en Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` en Node.

El módulo funciona solo dentro de Cove en iPhone y iPad (`python3`, `python3-linux` y `node` de Cove). En un ordenador, o en el `node-linux` de Linux, lanza el error `needs-app`. Otros programas de Linux pueden usar `cove call`.

<a id="errors"></a>

## Errores

Una llamada que no funciona lanza `cove.CoveError` en Python y `CoveError` en Node. En la terminal, `cove call` imprime `cove: <code>: <message>`. El error tiene un `code`, un mensaje y `retryable`, que indica si volver a intentarlo más tarde puede funcionar.

| Código | Qué ocurrió | Reintentable |
| --- | --- | --- |
| `permission-denied` | El usuario no lo permitió (un permiso del sistema o el acceso de la terminal). | no |
| `needs-foreground` | Necesita que Cove esté abierto en pantalla y no lo está (un botón de widget, una ejecución de Atajos en segundo plano). | sí |
| `capability-unavailable` | Este dispositivo o sistema no puede hacerlo: sin cámara, una versión anterior de iOS, Apple Intelligence desactivado, sin red. | no |
| `invalid-input` | Falta un parámetro, tiene el tipo incorrecto o un valor que no puede aceptar. | no |
| `busy` | Algo más lo está usando en este momento. | sí |
| `timeout` | Tardó más de lo que permite el método. Cove lo detuvo. | sí |
| `cancelled` | El programa lo detuvo: Ctrl+C, o el programa terminó antes. | no |
| `unknown-method` | No existe ese método en esta versión de Cove. Actualiza Cove o comprueba el nombre. | no |
| `native-error` | iOS informó de un error. El mensaje indica qué fue. | no |
| `needs-app` | El módulo se está ejecutando fuera de Cove. | no |

Qué hacer con cada uno, explicado de forma sencilla: [Cuando algo sale mal](troubleshooting.md).

Que un usuario cancele no es un error. Cuando alguien toca Cancelar en un diálogo, cierra un selector o una hoja para compartir, la llamada devuelve `None` en Python y `null` en Node. Compruébalo siempre.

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

Pulsa Ctrl+C en la terminal mientras una llamada espera y la llamada también se cancelará: se cierra un diálogo abierto, se detiene la voz, deja de cargarse una página web. En Python obtienes el `KeyboardInterrupt` habitual. `cove call` sale con 130. Cuando termina un programa de Node, sus llamadas pendientes se cancelan.

Cada método tiene también un límite de tiempo. Cuando se agota, Cove cancela la llamada y falla con `timeout`. Los diálogos y selectores esperan hasta diez minutos; la mayoría de las demás llamadas, 30 segundos. La referencia indica el límite de cada método.

## Permisos

Los métodos que leen datos personales o usan hardware necesitan permiso del sistema la primera vez: Calendarios, Recordatorios, Contactos, Localización, Fotos, Cámara, Micrófono, Reconocimiento de voz, Notificaciones, Movimiento y actividad física, Bluetooth, Salud y Alarmas. La referencia indica qué permiso necesita cada método.

- La primera llamada muestra el aviso del sistema. Haz esa primera llamada con Cove abierto en pantalla, por ejemplo ejecutando el script una vez desde el editor.
- Si el usuario dice que no, las llamadas fallan con `permission-denied`. El usuario puede cambiarlo en Ajustes › Apps › Cove.
- Algunas áreas tienen un método que solo pide permiso, como `pim.calendar.requestAccess`. No lo necesitas: cualquier llamada lo pide cuando hace falta.

Los scripts en Cove son tuyos, así que Cove no vuelve a preguntar para cada script. iOS decide una sola vez para todo Cove.

### La aprobación única de la terminal

Cualquier programa de Linux puede ejecutarse en la terminal de Cove, incluidos los paquetes que hayas instalado. Por eso, la primera vez que un programa de terminal (`cove call` o un programa que lo ejecute) lee un tipo de datos personales, como tu calendario o tu ubicación, Cove te pregunta: "¿Permitir que los programas de terminal usen el calendario?". Tu respuesta se guarda para ese tipo de datos.

- Los programas en Cove Python y Cove Node (`python3`, `node`, el botón Ejecutar) no necesitan esto; solo otros programas de terminal.
- Consulta tus respuestas con `cove call app.terminalAccess.list`. Olvídalas con `cove call app.terminalAccess.reset` para que vuelva a preguntarte.
- Si dijiste que no, la llamada falla con `permission-denied`. La pregunta necesita que Cove esté en pantalla; sin él, la llamada falla con `needs-foreground`.

<a id="foreground-and-background"></a>

## Primer plano y segundo plano

Algunos métodos muestran algo en pantalla: diálogos, listas, selectores, la hoja para compartir, la cámara, previsualizaciones de archivos. Otros necesitan que Cove esté en pantalla por otros motivos, como la ubicación actual. Solo funcionan mientras Cove está abierto en pantalla.

Los scripts también pueden ejecutarse sin ventana: desde una acción de Atajos que no abre Cove, desde un botón en un widget de la pantalla de inicio o desde el script de actualización de un widget. Ahí, esos métodos fallan con `needs-foreground`. Todo lo demás funciona: notificaciones, el calendario (una vez permitido), escrituras en el portapapeles, el Llavero, archivos, páginas web en segundo plano, widgets.

Comprueba antes de llamar. `app.capabilities.get` devuelve, para cada método, si puede usarse aquí y ahora y por qué no:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

El motivo es `device` (este dispositivo no lo tiene), `os` (necesita una versión más reciente de iOS), `needs-foreground` (Cove no está en pantalla) o `entry` (esta forma de ejecución no puede usarlo). Desde la terminal, `cove methods` muestra la misma lista.

<a id="files-and-paths"></a>

## Archivos y rutas

Los archivos que el SDK crea para ti van a `~/Cove SDK/<kind>`: la carpeta Cove SDK en la carpeta personal de la terminal (`~`), que Linux siempre tiene, sea cual sea la carpeta que tenga abierta el editor. Está dentro de la app, así que la app Archivos no la muestra: para conservar un archivo, muévelo a la carpeta de Cove o a un proyecto, o deja que el usuario lo guarde con `data.fileExport.save`. Por ejemplo:

- `Photos`: fotos que elegiste, o las más recientes de tu fototeca.
- `Camera`: fotos y vídeos que hiciste.
- `Scans`: páginas de documentos escaneados.
- `Imports`: archivos que elegiste con el selector de archivos del sistema.
- `Clipboard`: imágenes del portapapeles.
- `Recordings`: audio que grabaste.

Las capturas de páginas web (`web.screenshot`) también tienen allí su carpeta. Los métodos devuelven la ruta completa de cada archivo. La misma ruta funciona en Cove Python, Cove Node y la terminal, tengas la carpeta que tengas abierta. Mueve o elimina estos archivos cuando ya no los necesites.

Cuando pasas una ruta de archivo a un método:

- Las rutas completas son lo más seguro: `os.path.abspath("notes.txt")` en Python, `path.resolve('notes.txt')` en Node.
- Los parámetros cuyo tipo es `path` en la referencia interpretan una ruta relativa respecto a la carpeta actual del programa (la carpeta actual de la terminal para `cove call`).
- Otros parámetros de archivo leen una ruta relativa respecto a la carpeta de Cove (Documents), como `Scripts/water.py`. Los scripts indicados por un botón de widget, una notificación o un enlace `cove://run` funcionan igual.
- Desde la terminal, el archivo debe estar en una carpeta que Cove haya abierto (como la propia carpeta de Cove o un proyecto que hayas abierto), no solo dentro de Linux (como `/tmp`). La carpeta personal `~` también sirve, que es donde están los archivos anteriores.

## De dónde viene una ejecución

Tus scripts pueden iniciarse desde fuera del editor: un enlace, el botón de un widget de la pantalla de inicio, una notificación tocada o Atajos. El script descubre cómo empezó en `cove.context` (Python) o `context` (Node). Se lee de la variable de entorno `COVE_CONTEXT`, así que programas en otros lenguajes también pueden leerla. Cuando ejecutas un script a mano, está vacía.

| `source` | Iniciado por | Otros campos |
| --- | --- | --- |
| `link` | un enlace `cove://run?script=...` | `url`, `input` |
| `x-callback-url` | un enlace `cove://x-callback-url/run?script=...` desde otra app | `url`, `input` |
| `notification` | tocar una notificación enviada con `run` | `notification`: `{ id, action }` |
| `widget` | el botón de un widget o su script de actualización | `widget`, `action` (`button` o `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Enlaces:

- `cove://run?script=Scripts/report.py&arg=today` ejecuta el script en una nueva terminal, para que veas su salida. Repite `arg` para añadir más argumentos; llegan como `sys.argv[1:]` o `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` lo ejecuta sin ventana y abre `x-success` con `result=<output>` (`x-error` con `errorMessage=` cuando falla). Las apps compatibles con x-callback-url pueden usarlo.
- La primera vez que un enlace nombra un script, Cove pregunta si debe ejecutarlo. "Permitir siempre" recuerda ese script.

Desde Atajos, las acciones de Cove Ejecutar comando de shell, Ejecutar código Python y Ejecutar script de Python inician tu script sin abrir Cove. El script lee la entrada del atajo con `shortcuts.getInput` y establece el resultado de la acción con `shortcuts.setOutput`. Consulta la [guía de Atajos](guides/shortcuts.md).

## Comprobar qué funciona

- `cove methods` en la terminal lista cada método y si puede usarse ahora.
- `app.capabilities.get` ofrece lo mismo en un script, con la versión del SDK y la versión del sistema.
- Cada entrada de la referencia de métodos indica dónde funciona, qué permiso necesita, su límite de tiempo y la versión de Cove que lo añadió.

Para quienes trabajan en el propio Cove: el SDK incluye una autoprueba en `sdk/tests` del código fuente de Cove. Ejecuta cada método que puede en Python, Node y la terminal, en un simulador, y lista las comprobaciones que solo puede hacer una persona.

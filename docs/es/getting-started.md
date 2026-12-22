# Primeros pasos

Tu primer script del SDK de Cove lleva unos minutos: envía una notificación y dice hola en voz alta. Solo necesitas Cove y nada más: el módulo `cove` (la parte de Cove con la que hablan tus scripts) viene integrado, así que no hay nada que instalar.

## Python

Crea un archivo llamado `hello.py` en cualquier carpeta que tengas abierta en Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Pulsa ▶ (Ejecutar) arriba a la derecha del editor, o escribe `python3 hello.py` en el terminal de Cove. La primera vez, iOS te preguntará si Cove puede enviar notificaciones: toca Permitir. Luego aparecerá la notificación y tu dispositivo dirá «Hello from Cove».

En Python cada llamada espera hasta terminar y devuelve el resultado. Los nombres usan guiones bajos y cada parámetro (un valor que pasas a la llamada) tiene nombre: `title="..."`.

### Cove Python y Linux Python

Cove incluye dos entornos de Python, y el módulo `cove` funciona en ambos:

- **Cove Python (`python3`, `pip`, el botón ▶ Ejecutar, notebooks y Atajos)**: Python 3.14 ejecutándose de forma nativa dentro de la app. Arranca en milisegundos, funciona sin conexión con NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` y `apple_fm_sdk` ya integrados, y te permite instalar paquetes puros de Python con `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` o `COVE_PYTHON_DISABLE=1`)**: el Python completo de Linux dentro del entorno de terminal de Cove. Úsalo cuando un paquete necesite compilación nativa en C/Rust o bibliotecas del sistema Linux, o al trabajar con archivos fuera de las carpetas de Cove.

## JavaScript y TypeScript

Crea un archivo llamado `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Pulsa ▶ (Ejecutar) o escribe `node hello.mjs` en el terminal. En Node cada llamada devuelve una Promise: la forma que tiene JavaScript de decir «la respuesta llega un poco después». Escribe `await` delante de la llamada para esperarla. Los parámetros son un único objeto, `{ title: '...' }`. La extensión `.mjs` te permite usar `await` al principio del archivo. En un archivo `.js`, usa `const { notify } = require('cove')` dentro de una función `async`. ¿Prefieres TypeScript? Llama al archivo `hello.ts`: Cove lo ejecuta tal cual y el editor conoce los tipos de cada método.

## El terminal

Cualquier programa en el terminal de Cove puede usar el SDK con `cove call`, así que también funciona desde Bash, PHP, Ruby y programas de Linux:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` recibe el nombre completo del método y sus parámetros en JSON (datos escritos como texto, por ejemplo `{"text":"Hi"}`), e imprime el resultado en JSON. Cuando no hay resultado (`null`, por ejemplo tras Cancelar), no imprime nada. `cove methods` lista cada método y si se puede usar en este momento.

## Haz una pregunta

Los diálogos funcionan igual. Este script te pregunta tu nombre y te saluda:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

Cuando tocas Cancelar, la llamada devuelve `None` en Python y `null` en Node. No es un error.

## Cuando algo falla

Una llamada que no funciona lanza un error con un código que indica el motivo:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

Los códigos más habituales: `permission-denied` (rechazaste un permiso; cámbialo en Ajustes › Apps › Cove) y `needs-foreground` (el método muestra algo en pantalla, así que Cove debe estar abierto). Todos los códigos, explicados de forma sencilla y con qué hacer: [Cuando algo falla](troubleshooting.md).

## Ejemplos listos para ejecutar

Cove incluye scripts de ejemplo breves para cada parte del SDK. Elige **Archivo › Abrir ejemplos** en Cove (o mantén pulsado el icono de Cove y elige **Ejemplos y cursos**), abre la carpeta `cove-sdk`, abre un archivo y pulsa ▶. [Ejemplos](examples.md) los lista todos, con lo que hace cada uno y el permiso que puede pedir.

- `hello_device.py`: los scripts anteriores en un solo archivo: información del dispositivo, un toque háptico y una frase en voz alta.
- `dialogs.py`: campos de texto, listas, fechas, alertas y avisos.
- `notifications.py`: una notificación con botones que vuelve a ejecutar el script al tocarla.
- `device_status.sh`: lo mismo desde bash, con `cove call` y `jq`.

Cada ejemplo gestiona con un mensaje breve cualquier función que el dispositivo no tenga (un simulador no tiene cámara), así que puedes ejecutarlos todos.

## Siguientes pasos

- Crea un widget para la pantalla de inicio: [Widget de agua](guides/water-widget.md).
- Obtén los eventos de hoy cada mañana: [Agenda de la mañana](guides/morning-agenda.md).
- Ejecuta un script desde Atajos o Siri: [Atajos](guides/shortcuts.md).
- Habla con el modelo local de Apple usando el paquete oficial de Python de Apple, el mismo código que en un Mac: [Paquete de Python de Apple (apple_fm_sdk)](apple-foundation-models.md).
- Deja que un asistente de IA escriba scripts por ti: ejecuta **Cove SDK: Add Instructions for AI to This Project** desde la paleta de comandos, o consulta [Uso con asistentes de IA](ai-assistants.md).
- Abre esta documentación desde Cove: ejecuta **Cove SDK: Open Documentation** desde la paleta de comandos o el menú Ayuda. La abre en el sitio web en tu idioma, o en la copia en inglés integrada en Cove si estás sin conexión.
- Consulta todos los métodos: [Referencia](reference/index.md).

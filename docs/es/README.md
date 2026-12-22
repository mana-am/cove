# Cove SDK

Haz que tu iPhone o iPad haga cosas con unas pocas líneas de código: un recordatorio cada mañana, un widget con un botón, el texto de una foto. El Cove SDK viene integrado en Cove. No hay nada que instalar, funciona sin conexión y es igual en Python, Node y la terminal.

## Qué puedes crear

Cada una de estas guías es una receta breve con el script completo, listo para copiar.

- **[Un widget con un botón](guides/water-widget.md)**: Cuenta vasos de agua desde la pantalla de inicio, sin abrir Cove.
- **[Tu día en una notificación](guides/morning-agenda.md)**: Los eventos de hoy de tu calendario, cada mañana.
- **[Texto de una foto](guides/photo-ocr.md)**: Elige una foto y copia el texto que contiene.
- **[Resume lo que copiaste](guides/summarize-clipboard.md)**: La IA integrada en el dispositivo de Apple, gratuita y privada.
- **[Guarda una página web](guides/save-web-page.md)**: Conserva cualquier artículo en Markdown limpio.
- **[Safari y la hoja para compartir](guides/safari-and-share.md)**: Ejecuta scripts de usuario en Safari y envía páginas, texto o fotos a Cove.
- **[Ejecútalo desde Atajos o Siri](guides/shortcuts.md)**: Pasa datos de entrada y obtén un resultado.
- **[Dónde estoy y el tiempo](guides/location-weather.md)**: Tu dirección, el pronóstico y cafeterías cercanas.
- **[Ejemplos listos para usar](examples.md)**: Ya están en tu dispositivo. Abre uno y pulsa Ejecutar.

## Tu primer script

Esto lleva menos de un minuto. Abre Cove, crea un archivo nuevo llamado `hello.py` (o `hello.mjs` para Node) y pega esto:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

Pulsa ▶ (Ejecutar) arriba a la derecha del editor. La primera vez, iOS te preguntará si Cove puede enviar notificaciones: toca Permitir. Aparecerá una notificación y tu dispositivo te saludará.

Eso es todo lo que es una llamada al SDK: un nombre, como `notify`, y algunos valores, como el título. [Primeros pasos](getting-started.md) va un paso más allá, con una pregunta y una respuesta.

## Qué puede hacer

- Notificaciones, widgets de la pantalla de inicio, Actividades en directo y búsqueda con Spotlight.
- Tus calendarios, recordatorios y contactos, tu ubicación, mapas, alarmas y temporizadores, el tiempo y Salud.
- Fotos y la cámara, lectura de texto y códigos QR, voz y escucha, reproducción y grabación de sonido.
- El portapapeles, el Llavero para contraseñas y claves, el selector de archivos e iCloud Drive.
- Alertas, listas, selectores de fecha, vistas previas de archivos y páginas web en pantalla.
- Atajos y Siri, enlaces que ejecutan tus scripts, y la IA y traducción integradas en el dispositivo de Apple.

Todo se ejecuta en tu dispositivo. Cove no tiene ningún servidor intermedio: tu calendario, tus fotos y tu ubicación nunca salen de tu iPhone o iPad a menos que tu propio script los envíe a algún sitio.

## Términos que verás

- **Método**: una acción que puede realizar el SDK, como `pim.calendar.getEvents` (leer eventos del calendario). La parte anterior al último punto es su grupo: `pim` para datos personales, `media` para fotos y sonido, y así sucesivamente.
- **Parámetro**: un valor que le pasas a un método, como el `title` de una notificación.
- **Permiso**: iOS te pregunta una vez antes de que Cove pueda usar tu calendario, fotos, ubicación y otros datos privados. Puedes cambiar tu respuesta más adelante en Ajustes › Apps › Cove.
- **JSON**: una forma sencilla de escribir datos como texto, como `{"title": "Hi"}`. La terminal lo usa para parámetros y resultados.
- **Promise y await**: en Node, una llamada devuelve una Promise, lo que significa que "la respuesta llega un poco después". Escribe `await` delante de la llamada para esperarla.

## Cómo seguir

- [Primeros pasos](getting-started.md): tus primeros scripts en Python, Node y la terminal, paso a paso.
- [Ejemplos](examples.md): los scripts listos para usar, qué hace cada uno y cómo abrirlo.
- [Cuando algo falla](troubleshooting.md): cada error explicado de forma sencilla y qué hacer.
- [Uso con asistentes de IA](ai-assistants.md): deja que ChatGPT, Claude, Codex o Cursor escriban scripts de Cove por ti.
- [Conceptos](concepts.md): cómo funcionan las llamadas, los permisos, el segundo plano y los archivos.
- [Si vienes de Scriptable](from-scriptable.md): cada API de Scriptable y qué usar en su lugar en Cove.
- [Si vienes de Pythonista](from-pythonista.md): los módulos de Pythonista en Cove, qué funciona y qué no.
- [El paquete de Python de Apple (apple_fm_sdk)](apple-foundation-models.md): el paquete oficial de Apple para su modelo integrado en el dispositivo, incluido en Cove: conversaciones, streaming y herramientas, con el mismo código que en un Mac.
- [Referencia](reference/index.md): cada método, con su uso en Python, Node y la terminal, y un ejemplo.

Para abrir esta documentación desde Cove, ejecuta **Cove SDK: Open Documentation** desde el menú Ayuda o desde la paleta de comandos (la lista con búsqueda de todos los comandos de Cove; ⇧⌘P en un teclado). Se abrirá en este sitio web en tu idioma. Hay una copia en inglés integrada en Cove para cuando no tengas conexión.

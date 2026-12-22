# Cuando algo sale mal

Busca abajo el mensaje que viste. Cada sección explica qué significa en palabras sencillas y qué puedes hacer al respecto.

## Errores de un vistazo

Cuando una llamada no funciona, tu script se detiene con un error que incluye un código corto. Python y Node muestran un `CoveError`, y el terminal imprime `cove: <code>: <message>`.

| Código | Qué significa | Qué hacer |
| --- | --- | --- |
| `permission-denied` | Tú (o la persona que usa el script) rechazaste un permiso. | Actívalo en Ajustes › Apps › Cove. [Más](#permission-denied) |
| `needs-foreground` | El método muestra algo en pantalla, pero Cove no está abierto. | Abre Cove y ejecútalo ahí. [Más](#needs-foreground) |
| `capability-unavailable` | Este dispositivo o esta versión de iOS no puede hacerlo. | Compruébalo con `cove methods`. [Más](#capability-unavailable) |
| `timeout` | Tardó demasiado, así que Cove lo detuvo. | Inténtalo de nuevo o dale más tiempo. [Más](#timeout) |
| `invalid-input` | Falta un valor que pasaste, está mal escrito o es del tipo incorrecto. | Compáralo con la página del método en la referencia. [Más](#invalid-input) |
| `busy` | Otra cosa lo está usando en este momento. | Espera un momento e inténtalo de nuevo. |
| `cancelled` | El programa detuvo la llamada: Ctrl+C, o terminó antes. | En Node, usa `await` en cada llamada. |
| `unknown-method` | Esta versión de Cove no tiene ese método. | Revisa cómo está escrito o actualiza Cove. |
| `native-error` | iOS informó un problema. | Lee el mensaje: indica lo que dijo iOS. |
| `needs-app` | El script se está ejecutando fuera de Cove. | Ejecútalo en Cove. [Más](#needs-app) |

Tocar Cancelar en un diálogo o en un selector no es un error. La llamada devuelve `None` en Python y `null` en Node, así que compruébalo.

<a id="permission-denied"></a>

## `permission-denied`: dijiste que no

iOS pregunta una vez antes de que Cove pueda usar datos privados: tus calendarios, recordatorios, contactos, fotos, ubicación, cámara, micrófono, etc. Si tocaste No permitir, todas las llamadas posteriores fallarán con `permission-denied`, y iOS no volverá a preguntar.

Para solucionarlo, abre la app Ajustes, ve a **Apps › Cove** y activa el permiso. Luego vuelve a ejecutar el script.

> Solo se pide permiso mientras Cove está abierto en pantalla. Ejecuta un script nuevo una vez dentro de Cove y responde a las preguntas antes de iniciarlo desde un widget o un atajo.

<a id="terminal-approval"></a>

## El terminal pregunta «¿Permitir que los programas del terminal usen …?»

Cualquier programa de Linux puede ejecutarse en el terminal de Cove, incluidos los que hayas instalado. Por eso, la primera vez que un programa del terminal lee un tipo de dato privado con `cove call`, como tu calendario, Cove te pregunta una vez. Tu respuesta se guarda para ese tipo de dato.

- Los scripts de Python y Node en Cove (`python3`, `node`, el botón Ejecutar) no preguntan. Solo lo hacen otros programas del terminal.
- Ver tus respuestas: `cove call app.terminalAccess.list`.
- Cambiar de opinión: `cove call app.terminalAccess.reset` olvida todas las respuestas para que te vuelva a preguntar la próxima vez. `cove call app.terminalAccess.reset '{"kind":"calendar"}'` olvida solo una.

Si dijiste que no, la llamada falla con `permission-denied`.

<a id="needs-foreground"></a>

## `needs-foreground`: Cove no está en pantalla

Algunos métodos muestran algo: alertas, listas, selectores, la cámara, la hoja de compartir. Otros necesitan que Cove esté en pantalla por otros motivos, como obtener tu ubicación actual o leer el portapapeles. Solo funcionan mientras Cove está abierto.

Los scripts iniciados desde el botón de un widget, el script de actualización de un widget o una acción de Atajos que no abre Cove se ejecutan sin ventana. Allí, estos métodos fallan con `needs-foreground`.

- En su lugar, ejecuta el script en Cove, con ▶ o en el terminal.
- En Atajos, usa **Run Command in Cove**: abre Cove primero.
- O compruébalo antes y haz algo más discreto, como una notificación. `app.capabilities.get` te dice qué funciona en este momento. Consulta [Primer plano y segundo plano](concepts.md#foreground-and-background).

<a id="capability-unavailable"></a>

## `capability-unavailable`: este dispositivo no puede hacerlo

El método existe, pero este dispositivo o esta versión de iOS no puede hacerlo. Motivos habituales:

- Al dispositivo le falta el hardware: un iPad no puede leer etiquetas NFC ni reproducir patrones hápticos, y el simulador no tiene cámara.
- iOS es demasiado antiguo: la IA en el dispositivo (`ai.local`), la traducción (`ai.translate`) y las alarmas (`pim.alarm`) requieren iOS 26 o posterior.
- Hay un ajuste desactivado: la IA en el dispositivo necesita que Apple Intelligence esté activado en Ajustes.
- No hay conexión a internet: el tiempo y los mapas la necesitan.

Escribe `cove methods` en el terminal para ver todos los métodos y si funcionan en este dispositivo ahora mismo. En un script, `app.capabilities.get` devuelve la misma lista, con el motivo. Los [ejemplos](examples.md) omiten una función que falta con un mensaje breve, así que puedes copiar cómo lo hacen.

<a id="timeout"></a>

## `timeout`: tardó demasiado

Cada método tiene un límite de tiempo, para que un script nunca se quede esperando para siempre. Las alertas y los selectores esperan hasta diez minutos; la mayoría de las demás llamadas, 30 segundos. La página de cada método en la referencia indica su límite.

- Inténtalo de nuevo: una red lenta o un dispositivo ocupado suele ser la causa.
- Las páginas web (`web.getHTML`, `web.evaluate`, `web.screenshot`), `shortcuts.run` y las descargas de iCloud aceptan un parámetro `timeout`: dales más segundos.

<a id="invalid-input"></a>

## `invalid-input`: un valor es incorrecto

Falta un parámetro, está mal escrito o es del tipo incorrecto (texto donde debería ir un número). Revisa esto primero:

- Nombres: Python usa guiones bajos (`start_date`), Node usa camelCase en un objeto (`{ startDate }`), y el terminal usa los mismos nombres que Node, en JSON.
- Las fechas son texto como `2026-12-15` o `2026-12-15T09:30`.
- En el terminal, pon el JSON entre comillas simples: `cove call ui.toast '{"text":"Hi"}'`.

El mensaje de error indica el nombre del parámetro. La página de cada método en la [referencia](reference/index.md) enumera sus parámetros.

## Las notificaciones no aparecen

- Puede que las notificaciones estén desactivadas para Cove. Revisa Ajustes › Apps › Cove › Notificaciones, o ejecuta `cove call extension.notification.getStatus`.
- Un modo de concentración, como No molestar o Descanso, puede ocultarlas.
- Una notificación con `delay` o `date` llega más tarde. `extension.notification.getPending` lista las que siguen esperando.
- Volver a enviar con el mismo `id` reemplaza la anterior en lugar de añadir otra.

<a id="files"></a>

## ¿Dónde están mis archivos?

Los archivos que el SDK crea para ti, como fotos que elegiste, escaneos, grabaciones y capturas de páginas web, van a una carpeta llamada `Cove SDK` en la carpeta personal del terminal: `~/Cove SDK/Photos`, `~/Cove SDK/Scans`, etc. Los métodos devuelven la ruta completa de cada archivo, y esa ruta funciona en Python, Node y el terminal.

La app Archivos no muestra esta carpeta. Para conservar un archivo, muévelo a la carpeta de Cove o a un proyecto, o deja que la persona lo guarde con `data.fileExport.save`. Elimina los archivos que ya no necesites.

Cuando le pasas una ruta de archivo a un método, una ruta completa es lo más seguro. Las rutas relativas se explican en [Archivos y rutas](concepts.md#files-and-paths).

<a id="needs-app"></a>

## `needs-app`, o "No module named cove"

El módulo `cove` solo funciona dentro de Cove en iPhone y iPad.

- En un ordenador no puede funcionar: no hay ningún dispositivo con el que hablar. Escribe el script en el ordenador y luego ejecútalo en Cove.
- No hagas `pip install cove` ni `npm install cove`. Son paquetes de otras personas con el mismo nombre. El módulo propio de Cove ya está ahí.
- En el terminal de Cove, `node-linux` de Linux no lo tiene (`python3-linux` sí). Usa `python3` o `node` de Cove, o `cove call` desde cualquier otro programa de Linux.

## ¿Sigues atascado?

- Ejecuta `cove methods` y `cove call app.capabilities.get` y mira qué dicen sobre el método.
- Prueba el [ejemplo](examples.md) correspondiente. Si funciona, compáralo con tu script.
- Pregúntanos: [Soporte](https://coveide.app/support/).

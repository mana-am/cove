# Resume el portapapeles con el modelo del dispositivo

`ai.local.generate` responde a una instrucción con el modelo de Apple integrado en el dispositivo. Así, un script puede leer lo que has copiado, resumirlo y devolver el resumen al portapapeles. Todo ocurre en el dispositivo y sin conexión.

## Qué vas a crear

Copia un artículo o un mensaje largo y ejecuta el script. Verás un aviso con un resumen de tres frases. Toca «Copy» para reemplazar el contenido del portapapeles por el resumen.

## Qué necesitas

- iOS o iPadOS 26 o posterior, un dispositivo compatible con Apple Intelligence y Apple Intelligence activado en Ajustes.
- Cove abierto en pantalla, tanto para leer el portapapeles como para mostrar el aviso.
- El script funciona sin conexión ni clave de API. Todo se queda en el dispositivo.

El modelo es pequeño. Funciona bien para resumir, reescribir y extraer detalles, pero tiene un conocimiento limitado de hechos.

## Comprueba si el modelo está disponible

```python
import cove

print(cove.ai.local.get_status())
```

`available` es verdadero cuando puedes usar el modelo. Si no está disponible, `reason` indica el motivo, `os` (la versión del sistema es anterior a la 26) o `device`. `detail` aporta más información, como `appleIntelligenceNotEnabled` o `modelNotReady` (aún se está descargando). `message` contiene una frase que puedes mostrar.

<a id="in-python"></a>

## El script en Python

Guárdalo como `Scripts/summarize.py`.

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` y `cove.copy()` son los nombres cortos de `cove.data.clipboard.read()` y `cove.data.clipboard.write()`.
- `ui.alert` devuelve el índice del botón que toques. El 0 corresponde a «Copy». Si cierras el aviso sin elegir, devuelve `None`.
- El texto se recorta a 12.000 caracteres. El modelo solo puede leer una cantidad limitada de texto de una vez. Si el texto es demasiado largo, la llamada falla.

<a id="in-node"></a>

## El script en Node

Guárdalo como `Scripts/summarize.mjs`.

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## Ejecuta el script

Copia un texto, vuelve a Cove y toca Ejecutar o escribe lo siguiente en el terminal:

```sh
python3 Scripts/summarize.py
```

El sistema puede preguntarte si permites que Cove pegue contenido de otra app. Toca «Permitir pegar».

## Respuestas estructuradas

`ai.local.generate_object` (en Node, `ai.local.generateObject`) devuelve datos con la estructura de un esquema JSON. Por ejemplo, puedes extraer las tareas pendientes de un mensaje:

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

La respuesta siempre respeta esa estructura. El campo `description` de cada propiedad orienta al modelo.

## Si algo falla

- `capability-unavailable` indica que aquí no puedes usar el modelo. `ai.local.getStatus()` te dice por qué.
- `needs-foreground` indica que el portapapeles y los avisos requieren que Cove esté en pantalla. Si quieres usar un atajo en segundo plano, pásale el texto como entrada y envía el resumen en una notificación. El script de esta guía requiere que Cove esté abierto, incluso si lo llamas desde un botón de widget.
- `invalid-input` indica que la instrucción y la respuesta superan el límite del modelo o que el texto está en un idioma incompatible (`status["languages"]` enumera los compatibles).

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Próximos pasos

- En la carpeta `cove-sdk` de los ejemplos de Cove tienes dos scripts listos para ejecutar: `web_summary.mjs` (resume una página web o explica por qué el modelo no está disponible) y `clipboard.mjs` (limpia el texto copiado).
- Traduce el resumen sin conexión con [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Léelo en voz alta con `cove.speak(text=summary)`.
- Para resumir páginas web, consulta [Guarda una página web como Markdown](save-web-page.md).

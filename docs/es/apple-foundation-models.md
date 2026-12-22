# El paquete de Python de Apple (apple_fm_sdk)

`apple_fm_sdk` es el paquete oficial de Python de Apple para su modelo en el dispositivo, el modelo detrás de Apple Intelligence. En un Mac se instala con `pip install apple-fm-sdk`. Cove es el único lugar donde funciona en iPhone y iPad. Viene integrado, así que `import apple_fm_sdk` funciona sin instalar nada, y un script que hayas escrito en un Mac se ejecuta en Cove sin cambios.

Usa el mismo modelo que [`cove.ai.local`](reference/ai.md#ai.local.generate). Para una pregunta rápida, `cove.ai.local.generate` es más corto y funciona en Python, Node y la terminal. Usa `apple_fm_sdk` para conversaciones, respuestas que aparecen a medida que se escriben, herramientas que el modelo puede llamar, respuestas tipadas y código que compartas con un Mac.

## Qué necesitas

- iOS 26 o posterior, en un iPhone o iPad compatible con Apple Intelligence.
- Apple Intelligence activado en Ajustes › Apple Intelligence y Siri, y el modelo descargado. La descarga empieza cuando lo activas.
- Un dispositivo real. El simulador no incluye el modelo.
- `token_count` necesita iOS 26.4 o posterior.

No se pide ningún permiso. Todo se ejecuta en el dispositivo, sin conexión y gratis.

Cove tiene dos Python y ambos incluyen el paquete. Tu código es el mismo en los dos:

- `python3` en la terminal y el botón Ejecutar del editor usan Cove Python (CPython 3.14 dentro de la app). Tiene el paquete propio de Apple, sin cambios.
- `python3-linux` es el Python de Debian en el Linux de Cove. Tiene la copia del paquete hecha por Cove, con los mismos nombres, argumentos, resultados y errores. Algunas cosas cambian: consulta [Diferencias con el Mac](#differences-from-the-mac).

## Una pregunta y una respuesta

```python
import asyncio
import apple_fm_sdk as fm


async def main():
    model = fm.SystemLanguageModel()
    available, reason = model.is_available()
    if not available:
        print("The on-device model is not available here:", reason)
        return

    session = fm.LanguageModelSession(instructions="Answer in one or two short sentences.")
    print(await session.respond("What is a haiku?"))


asyncio.run(main())
```

`respond`, `stream_response` y el `call` de una herramienta son `async`, igual que en el paquete de Apple. Ejecútalos con `asyncio.run`.

Para cambiar cómo escribe el modelo, pasa opciones:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` elige un caso de uso (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) o barreras más permisivas (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Pasa el modelo a la sesión con `fm.LanguageModelSession(model=model)`.

## Mostrar la respuesta mientras se escribe

`stream_response` devuelve la respuesta mientras el modelo la escribe. Cada valor es toda la respuesta hasta ese momento, no solo la parte nueva:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

El streaming solo devuelve texto. Pulsa Ctrl+C para detenerlo: el modelo también se detiene en la app.

## Respuestas tipadas con @generable

Describe la respuesta como una clase y el modelo la rellena. `fm.guide` indica qué es cada campo y limita sus valores:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` también acepta `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` y `regex`. Sin una clase, pasa `schema=` (un `fm.GenerationSchema`) o `json_schema=` (un diccionario). Obtendrás un `fm.GeneratedContent`; lee un campo con `content.value(str, for_property="name")`.

## Herramientas que el modelo puede llamar

Una herramienta es una función de tu script que el modelo llama mientras responde, para cosas que no puede saber:

```python
@fm.generable("Which city")
class CityArguments:
    city: str = fm.guide("The city's name")


class LocalTime(fm.Tool):
    name = "local_time"
    description = "The current time in a city"

    @property
    def arguments_schema(self) -> fm.GenerationSchema:
        return CityArguments.generation_schema()

    async def call(self, args: fm.GeneratedContent) -> str:
        city = args.value(str, for_property="city")
        times = {"tokyo": "21:30", "paris": "13:30"}
        return f"It is {times.get(city.lower(), '12:00')} in {city}."


session = fm.LanguageModelSession(tools=[LocalTime()])
print(await session.respond("What time is it in Tokyo right now?"))
```

Si `call` lanza una excepción, el modelo recibe "Tool error: " seguido del mensaje y continúa.

## Una conversación

Una sesión recuerda lo que se dijo, así que la siguiente pregunta puede basarse en la anterior:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Una sesión responde a una petición a la vez. Una segunda petición espera hasta que termine la primera. Usa una sesión por conversación.

## Guardar una conversación y continuarla más tarde

`session.transcript` contiene toda la conversación. Guárdala como JSON y empieza una nueva sesión a partir de ella más tarde:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Una transcripción guardada en un Mac también funciona, y al revés.

## El ejemplo completo

Cove incluye todo esto como un script listo para ejecutar: elige **Archivo › Abrir ejemplos**, abre la carpeta `cove-sdk` y luego `apple_foundation_models.py`. Hace una pregunta, muestra la respuesta en streaming, genera una respuesta tipada, llama a una herramienta y guarda la conversación. Consulta [Ejemplos](examples.md).

## Diferencias con el Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Instalación | Integrado | Integrado. `pip install apple-fm-sdk` indica que ya está instalado | `pip install apple-fm-sdk`, que compila la biblioteca Swift de Apple |
| Imágenes (`fm.ImageAttachment`) | Funcionan en iOS 27 | Lanza `fm.ImagePromptError` (también un `NotImplementedError`) que indica usar `python3` | Funcionan en macOS 27 |
| `model.variant` | En iOS 27 | Siempre `None` | Como en la documentación de Apple |
| `token_count` | iOS 26.4 o posterior | iOS 26.4 o posterior | Como en la documentación de Apple |
| Todo lo demás | Funciona | Funciona | Funciona |

"Todo lo demás" significa: `SystemLanguageModel` con `is_available`, `context_size` y `token_count`; `LanguageModelSession` con `respond` (texto, `generating=`, `schema=`, `json_schema=`, `options=`) y `stream_response`; transcripciones; herramientas; `@fm.generable` y `fm.guide`; y todas las clases de error. Lo que Cove no puede hacer lanza un error que lo indica. Nunca finge funcionar.

En `python3-linux`, la app cierra una sesión que nadie ha usado durante 10 minutos, y como máximo puede haber 16 sesiones abiertas a la vez. Importar la copia de Cove fuera de Cove lanza `ImportError` e indica usar `pip install apple-fm-sdk` en un Mac.

## Errores

Los errores son los de Apple, en ambos Python. Todos son `fm.FoundationModelsError`; los errores mientras el modelo responde también son `fm.GenerationError`:

```python
try:
    print(await session.respond("Summarize this chapter: ..."))
except fm.ExceededContextWindowSizeError:
    print("The conversation is too long. Start a new session.")
except fm.GuardrailViolationError:
    print("The model will not answer this.")
except fm.FoundationModelsError as error:
    print("The model failed:", error)
```

Los demás: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` y `fm.InvalidGenerationSchemaError`.

Una sesión admite `model.context_size` tokens. `await model.token_count(prompt)` indica cuántos ocupa un prompt. También cuenta `instructions=`, un esquema, una lista de herramientas o una transcripción.

## Desde Node y la terminal

`apple_fm_sdk` es solo para Python. Node y `cove call` obtienen las mismas funciones mediante los métodos de sesión sobre los que está construida la copia de Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) y [close](reference/ai.md#ai.local.session.close), con [ai.local.countTokens](reference/ai.md#ai.local.countTokens) para los tokens. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) también devuelve `contextSize`.

```js
import { ai } from 'cove';

const { id } = await ai.local.session.create({ instructions: 'Answer in one sentence.' });
const { requestId } = await ai.local.session.respond({ id, prompt: 'What is a haiku?' });
let event;
do {
  event = await ai.local.session.next({ id, requestId });
} while (event?.type !== 'done');
console.log(event.content);
await ai.local.session.close({ id });
```

Para una sola pregunta, [ai.local.generate](reference/ai.md#ai.local.generate) es más sencillo.

## Cuando algo falla

- **`is_available()` devuelve `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: activa Apple Intelligence en Ajustes › Apple Intelligence y Siri. `MODEL_NOT_READY`: el modelo aún se está descargando; mantén el dispositivo conectado al Wi-Fi y a la corriente, e inténtalo más tarde. `DEVICE_NOT_ELIGIBLE`: este dispositivo no puede ejecutar el modelo, o iOS es anterior a 26.
- **En el simulador.** El simulador no tiene el modelo. Usa un iPhone o iPad real.
- **`token_count` falla.** Necesita iOS 26.4 o posterior. Actualiza iOS.
- **`ImagePromptError` en `python3-linux`.** Ejecuta el script con `python3`, que admite imágenes en iOS 27.
- **`ImportError` en un Mac.** La copia de Cove solo funciona en Cove. En un Mac, ejecuta `pip install apple-fm-sdk` para obtener el paquete de Apple.

Más errores explicados de forma sencilla: [Cuando algo falla](troubleshooting.md).

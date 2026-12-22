# O paquete de Python de Apple (apple_fm_sdk)

`apple_fm_sdk` é o paquete oficial de Python de Apple para o seu modelo no dispositivo, o modelo detrás de Apple Intelligence. Nun Mac instálase con `pip install apple-fm-sdk`. Cove é o único lugar onde funciona en iPhone e iPad. Xa vén integrado, así que `import apple_fm_sdk` funciona sen instalar nada, e un script que escribiches nun Mac funciona en Cove sen cambios.

Usa o mesmo modelo ca [`cove.ai.local`](reference/ai.md#ai.local.generate). Para unha pregunta rápida, `cove.ai.local.generate` é máis curto e funciona en Python, Node e no terminal. Usa `apple_fm_sdk` para conversas, respostas que aparecen mentres se escriben, ferramentas que o modelo pode chamar, respostas tipadas e código que compartes cun Mac.

## O que necesitas

- iOS 26 ou posterior, nun iPhone ou iPad compatible con Apple Intelligence.
- Apple Intelligence activado en Axustes › Apple Intelligence e Siri, e o modelo descargado. A descarga comeza ao activalo.
- Un dispositivo real. O simulador non ten o modelo.
- `token_count` precisa iOS 26.4 ou posterior.

Non se pide ningún permiso. Todo se executa no dispositivo, sen conexión e de balde.

Cove ten dous Python, e ambos teñen o paquete. O teu código é o mesmo nos dous:

- `python3` no terminal, e o botón Executar do editor, usan Cove Python (CPython 3.14 dentro da app). Ten o paquete propio de Apple, sen cambios.
- `python3-linux` é o Python de Debian no Linux de Cove. Ten a copia do paquete feita por Cove, cos mesmos nomes, argumentos, resultados e erros. Hai algunhas diferenzas: consulta [Diferenzas co Mac](#differences-from-the-mac).

## Unha pregunta e unha resposta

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

`respond`, `stream_response` e o `call` dunha ferramenta son `async`, coma no paquete de Apple. Execútaos con `asyncio.run`.

Para cambiar como escribe o modelo, pasa opcións:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` escolle un caso de uso (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) ou controis máis permisivos (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Pásalle o modelo á sesión con `fm.LanguageModelSession(model=model)`.

## Amosar a resposta mentres se escribe

`stream_response` devolve a resposta mentres o modelo a escribe. Cada valor é a resposta completa ata ese momento, non só a parte nova:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

O streaming só devolve texto. Preme Ctrl+C para parar: o modelo tamén se detén na app.

## Respostas tipadas con @generable

Describe a resposta como unha clase, e o modelo encherá os campos. `fm.guide` indica que é cada campo e limita os seus valores:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` tamén acepta `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` e `regex`. Sen unha clase, pasa `schema=` (un `fm.GenerationSchema`) ou `json_schema=` (un dicionario). Entón obterás un `fm.GeneratedContent`; le un campo con `content.value(str, for_property="name")`.

## Ferramentas que o modelo pode chamar

Unha ferramenta é unha función no teu script que o modelo chama mentres responde, para cousas que non pode saber:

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

Se `call` lanza unha excepción, o modelo recibe "Tool error: " seguido da mensaxe, e continúa.

## Unha conversa

Unha sesión lembra o que se dixo, así que a seguinte pregunta pode basearse na anterior:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Unha sesión responde unha petición de cada vez. Unha segunda petición agarda ata que remate a primeira. Usa unha sesión por conversa.

## Gardar unha conversa e continuala máis tarde

`session.transcript` garda toda a conversa. Gárdaa como JSON e inicia unha nova sesión a partir dela máis tarde:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Unha transcrición gardada nun Mac tamén funciona, e viceversa.

## O exemplo completo

Cove inclúe isto como un script que podes executar: escolle **File › Open Examples**, abre o cartafol `cove-sdk` e despois `apple_foundation_models.py`. Fai unha pregunta, transmite unha resposta en streaming, crea unha resposta tipada, chama a unha ferramenta e garda a conversa. Consulta [Exemplos](examples.md).

## Diferenzas co Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Instalación | Integrado | Integrado. `pip install apple-fm-sdk` di que xa está instalado | `pip install apple-fm-sdk`, que compila a biblioteca Swift de Apple |
| Imaxes (`fm.ImageAttachment`) | Funcionan en iOS 27 | Lanzan `fm.ImagePromptError` (tamén un `NotImplementedError`) que indica usar `python3` | Funcionan en macOS 27 |
| `model.variant` | En iOS 27 | Sempre `None` | Como na documentación de Apple |
| `token_count` | iOS 26.4 ou posterior | iOS 26.4 ou posterior | Como na documentación de Apple |
| Todo o demais | Funciona | Funciona | Funciona |

"Todo o demais" significa: `SystemLanguageModel` con `is_available`, `context_size` e `token_count`; `LanguageModelSession` con `respond` (texto, `generating=`, `schema=`, `json_schema=`, `options=`) e `stream_response`; transcricións; ferramentas; `@fm.generable` e `fm.guide`; e todas as clases de erro. O que Cove non pode facer lanza un erro que o indica. Nunca finxe que funciona.

En `python3-linux`, a app pecha unha sesión que ninguén usou durante 10 minutos, e como máximo hai 16 sesións abertas ao mesmo tempo. Importar a copia de Cove fóra de Cove lanza `ImportError` e indica executar `pip install apple-fm-sdk` nun Mac.

## Erros

Os erros son os de Apple, en ambos os Python. Todos son `fm.FoundationModelsError`; os erros mentres o modelo responde tamén son `fm.GenerationError`:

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

Os outros: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` e `fm.InvalidGenerationSchemaError`.

Unha sesión garda `model.context_size` tokens. `await model.token_count(prompt)` indica cantos ocupa un prompt. Tamén conta `instructions=`, un esquema, unha lista de ferramentas ou unha transcrición.

## Desde Node e o terminal

`apple_fm_sdk` só é para Python. Node e `cove call` obteñen as mesmas funcións cos métodos de sesión nos que se basea a copia de Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) e [close](reference/ai.md#ai.local.session.close), con [ai.local.countTokens](reference/ai.md#ai.local.countTokens) para os tokens. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) tamén devolve `contextSize`.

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

Para unha soa pregunta, [ai.local.generate](reference/ai.md#ai.local.generate) é máis sinxelo.

## Cando algo sae mal

- **`is_available()` devolve `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: activa Apple Intelligence en Axustes › Apple Intelligence e Siri. `MODEL_NOT_READY`: o modelo aínda se está descargando; mantén o dispositivo conectado á wifi e á corrente, e téntao de novo máis tarde. `DEVICE_NOT_ELIGIBLE`: este dispositivo non pode executar o modelo, ou iOS é anterior á versión 26.
- **No simulador.** O simulador non ten o modelo. Usa un iPhone ou iPad real.
- **`token_count` falla.** Precisa iOS 26.4 ou posterior. Actualiza iOS.
- **`ImagePromptError` en `python3-linux`.** Executa o script con `python3`, que acepta imaxes en iOS 27.
- **`ImportError` nun Mac.** A copia de Cove só funciona en Cove. Nun Mac, executa `pip install apple-fm-sdk` para obter o paquete de Apple.

Máis erros en palabras sinxelas: [Cando algo sae mal](troubleshooting.md).

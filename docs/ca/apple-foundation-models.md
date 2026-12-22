# El paquet Python d'Apple (apple_fm_sdk)

`apple_fm_sdk` és el paquet Python oficial d'Apple per al seu model al dispositiu, el model que hi ha darrere d'Apple Intelligence. En un Mac l'instal·les amb `pip install apple-fm-sdk`. Cove és l'únic lloc on s'executa a l'iPhone i l'iPad. Ve integrat, així que `import apple_fm_sdk` funciona sense instal·lar res, i un script que hagis escrit en un Mac s'executa a Cove sense canvis.

Fa servir el mateix model que [`cove.ai.local`](reference/ai.md#ai.local.generate). Per a una pregunta ràpida, `cove.ai.local.generate` és més curt i funciona en Python, Node i al terminal. Fes servir `apple_fm_sdk` per a converses, respostes que van apareixent a mesura que s'escriuen, eines que el model pot cridar, respostes tipades i codi que comparteixis amb un Mac.

## Què necessites

- iOS 26 o posterior, en un iPhone o iPad compatible amb Apple Intelligence.
- Apple Intelligence activat a Configuració › Apple Intelligence i Siri, i el model descarregat. La descàrrega comença quan l'actives.
- Un dispositiu real. El simulador no té el model.
- `token_count` necessita iOS 26.4 o posterior.

No es demana cap permís. Tot s'executa al dispositiu, sense connexió i de franc.

Cove té dos Python, i tots dos tenen el paquet. El teu codi és el mateix en tots dos:

- `python3` al terminal, i el botó Run de l'editor, fan servir Cove Python (CPython 3.14 dins de l'app). Té el paquet propi d'Apple, sense canvis.
- `python3-linux` és el Python de Debian dins del Linux de Cove. Té la còpia de Cove del paquet, amb els mateixos noms, arguments, resultats i errors. Algunes coses difereixen: consulta [Diferències respecte al Mac](#differences-from-the-mac).

## Una pregunta i una resposta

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

`respond`, `stream_response` i el `call` d'una eina són `async`, com al paquet d'Apple. Executa'ls amb `asyncio.run`.

Per canviar com escriu el model, passa-li opcions:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` tria un cas d'ús (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) o restriccions més flexibles (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Passa el model a la sessió amb `fm.LanguageModelSession(model=model)`.

## Mostra la resposta a mesura que s'escriu

`stream_response` retorna la resposta mentre el model l'escriu. Cada valor és tota la resposta fins al moment, no només la part nova:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

L'streaming només retorna text. Prem Ctrl+C per aturar-lo: el model també s'atura a l'app.

## Respostes tipades amb @generable

Descriu la resposta com una classe i el model l'omplirà. `fm.guide` indica què és cada camp i en limita els valors:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` també accepta `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` i `regex`. Sense classe, passa `schema=` (un `fm.GenerationSchema`) o `json_schema=` (un diccionari). Llavors obtindràs un `fm.GeneratedContent`; llegeix un camp amb `content.value(str, for_property="name")`.

## Eines que el model pot cridar

Una eina és una funció del teu script que el model crida mentre respon, per a coses que no pot saber:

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

Si `call` llança una excepció, el model rep "Tool error: " i el missatge, i continua.

## Una conversa

Una sessió recorda el que s'ha dit, així que la següent pregunta pot continuar a partir de l'anterior:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Una sessió respon una petició cada vegada. Una segona petició espera que acabi la primera. Fes servir una sessió per conversa.

## Desa una conversa i continua-la més tard

`session.transcript` conté tota la conversa. Desa-la com a JSON i inicia una nova sessió a partir d'ella més tard:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Una transcripció desada en un Mac també funciona, i a l'inrevés.

## L'exemple complet

Cove inclou això com un script que pots executar: tria **File › Open Examples**, obre la carpeta `cove-sdk` i després `apple_foundation_models.py`. Fa una pregunta, mostra la resposta en streaming, genera una resposta tipada, crida una eina i desa la conversa. Consulta [Exemples](examples.md).

## Diferències respecte al Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Instal·lació | Integrat | Integrat. `pip install apple-fm-sdk` diu que ja està instal·lat | `pip install apple-fm-sdk`, que compila la llibreria Swift d'Apple |
| Imatges (`fm.ImageAttachment`) | Funcionen a iOS 27 | Llancen `fm.ImagePromptError` (també un `NotImplementedError`) que diu que facis servir `python3` | Funcionen a macOS 27 |
| `model.variant` | A iOS 27 | Sempre `None` | Com a la documentació d'Apple |
| `token_count` | iOS 26.4 o posterior | iOS 26.4 o posterior | Com a la documentació d'Apple |
| Tota la resta | Funciona | Funciona | Funciona |

"Tota la resta" vol dir: `SystemLanguageModel` amb `is_available`, `context_size` i `token_count`; `LanguageModelSession` amb `respond` (text, `generating=`, `schema=`, `json_schema=`, `options=`) i `stream_response`; transcripcions; eines; `@fm.generable` i `fm.guide`; i totes les classes d'error. Si alguna cosa no es pot fer a Cove, llança un error que ho indica. Mai fa veure que funciona.

A `python3-linux`, l'app tanca una sessió que ningú ha fet servir durant 10 minuts, i hi ha un màxim de 16 sessions obertes alhora. Importar la còpia de Cove fora de Cove llança `ImportError` i indica que facis `pip install apple-fm-sdk` en un Mac.

## Errors

Els errors són els d'Apple, en tots dos Python. Tots són `fm.FoundationModelsError`; els errors mentre el model respon també són `fm.GenerationError`:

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

La resta: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` i `fm.InvalidGenerationSchemaError`.

Una sessió admet `model.context_size` tokens. `await model.token_count(prompt)` diu quants n'ocupa un prompt. També compta `instructions=`, un esquema, una llista d'eines o una transcripció.

## Des de Node i el terminal

`apple_fm_sdk` és només per a Python. Node i `cove call` tenen les mateixes funcions mitjançant els mètodes de sessió sobre els quals es basa la còpia de Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) i [close](reference/ai.md#ai.local.session.close), amb [ai.local.countTokens](reference/ai.md#ai.local.countTokens) per als tokens. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) també retorna `contextSize`.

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

Per a una sola pregunta, [ai.local.generate](reference/ai.md#ai.local.generate) és més senzill.

## Quan alguna cosa va malament

- **`is_available()` retorna `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: activa Apple Intelligence a Configuració › Apple Intelligence i Siri. `MODEL_NOT_READY`: el model encara s'està descarregant; mantén el dispositiu connectat al Wi-Fi i al corrent, i torna-ho a provar més tard. `DEVICE_NOT_ELIGIBLE`: aquest dispositiu no pot executar el model, o l'iOS és anterior al 26.
- **Al simulador.** El simulador no té el model. Fes servir un iPhone o iPad real.
- **`token_count` falla.** Necessita iOS 26.4 o posterior. Actualitza l'iOS.
- **`ImagePromptError` a `python3-linux`.** Executa l'script amb `python3`, que admet imatges a iOS 27.
- **`ImportError` en un Mac.** La còpia de Cove només funciona dins de Cove. En un Mac, executa `pip install apple-fm-sdk` per obtenir el paquet d'Apple.

Més errors explicats de manera clara: [Quan alguna cosa va malament](troubleshooting.md).

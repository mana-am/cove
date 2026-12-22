# Apples Python-pakke (apple_fm_sdk)

`apple_fm_sdk` er Apples officielle Python-pakke til den lokale model – modellen bag Apple Intelligence. På en Mac installerer du den med `pip install apple-fm-sdk`. Cove er det eneste sted, den kører på iPhone og iPad. Den er indbygget, så `import apple_fm_sdk` virker uden at skulle installere noget, og et script, du har skrevet på en Mac, kører uændret i Cove.

Den bruger den samme model som [`cove.ai.local`](reference/ai.md#ai.local.generate). Til et enkelt hurtigt spørgsmål er `cove.ai.local.generate` kortere, og den virker i Python, Node og terminalen. Brug `apple_fm_sdk` til samtaler, svar der vises, mens de bliver skrevet, værktøjer som modellen kan kalde, typede svar og kode, du deler med en Mac.

## Det skal du bruge

- iOS 26 eller nyere på en iPhone eller iPad, der understøtter Apple Intelligence.
- Apple Intelligence slået til under Indstillinger › Apple Intelligence & Siri, og modellen hentet. Overførslen starter, når du slår funktionen til.
- En rigtig enhed. Simulatoren har ikke modellen.
- `token_count` kræver iOS 26.4 eller nyere.

Der bliver ikke bedt om tilladelse. Alt kører på enheden, offline og gratis.

Cove har to Python-versioner, og begge har pakken. Din kode er den samme i begge:

- `python3` i terminalen og editorens Kør-knap bruger Cove Python (CPython 3.14 inde i appen). Den har Apples egen pakke, uændret.
- `python3-linux` er Debians Python i Coves Linux. Den har Coves kopi af pakken med de samme navne, argumenter, resultater og fejl. Et par ting er anderledes: se [Forskelle fra Mac](#differences-from-the-mac).

## Et spørgsmål og et svar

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

`respond`, `stream_response` og et værktøjs `call` er `async`, ligesom i Apples pakke. Kør dem med `asyncio.run`.

For at ændre, hvordan modellen skriver, kan du give den indstillinger:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` vælger et brugsscenarie (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) eller mindre strenge begrænsninger (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Giv modellen til sessionen med `fm.LanguageModelSession(model=model)`.

## Vis svaret, mens det bliver skrevet

`stream_response` giver svaret, mens modellen skriver det. Hver værdi er hele svaret indtil videre, ikke kun den nye del:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Streaming giver kun tekst. Tryk på Ctrl+C for at stoppe: modellen stopper også i appen.

## Typede svar med @generable

Beskriv svaret som en klasse, så udfylder modellen den. `fm.guide` fortæller, hvad hvert felt er, og begrænser dets værdier:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` tager også `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` og `regex`. Uden en klasse kan du sende `schema=` (en `fm.GenerationSchema`) eller `json_schema=` (en dict). Så får du en `fm.GeneratedContent`; læs et felt med `content.value(str, for_property="name")`.

## Værktøjer modellen kan kalde

Et værktøj er en funktion i dit script, som modellen kalder, mens den svarer, til ting den ikke kan vide:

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

Hvis `call` kaster en undtagelse, får modellen "Tool error: " og beskeden, og fortsætter.

## En samtale

En session husker, hvad der blev sagt, så det næste spørgsmål kan bygge videre på det forrige:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

En session besvarer én forespørgsel ad gangen. En anden forespørgsel venter, indtil den første er færdig. Brug én session pr. samtale.

## Gem en samtale, og fortsæt den senere

`session.transcript` indeholder hele samtalen. Gem den som JSON, og start en ny session fra den senere:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

En udskrift gemt på en Mac virker også, og omvendt.

## Hele eksemplet

Cove leveres med dette som et script, du kan køre: vælg **Arkiv › Åbn eksempler**, åbn mappen `cove-sdk` og derefter `apple_foundation_models.py`. Det stiller et spørgsmål, streamer et svar, laver et typet svar, kalder et værktøj og gemmer samtalen. Se [Eksempler](examples.md).

## Forskelle fra Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Installation | Indbygget | Indbygget. `pip install apple-fm-sdk` siger, at den allerede er installeret | `pip install apple-fm-sdk`, som bygger Apples Swift-bibliotek |
| Billeder (`fm.ImageAttachment`) | Virker på iOS 27 | Kaster `fm.ImagePromptError` (også en `NotImplementedError`), der siger, at du skal bruge `python3` | Virker på macOS 27 |
| `model.variant` | På iOS 27 | Altid `None` | Som i Apples dokumentation |
| `token_count` | iOS 26.4 eller nyere | iOS 26.4 eller nyere | Som i Apples dokumentation |
| Alt andet | Virker | Virker | Virker |

"Alt andet" betyder: `SystemLanguageModel` med `is_available`, `context_size` og `token_count`; `LanguageModelSession` med `respond` (tekst, `generating=`, `schema=`, `json_schema=`, `options=`) og `stream_response`; udskrifter; værktøjer; `@fm.generable` og `fm.guide`; samt alle fejlklasser. Noget Cove ikke kan gøre, kaster en fejl, der siger det. Den lader aldrig som om, det virker.

I `python3-linux` lukker appen en session, ingen har brugt i 10 minutter, og der kan højst være 16 sessioner åbne ad gangen. Hvis du importerer Coves kopi uden for Cove, kaster den `ImportError` og siger, at du skal køre `pip install apple-fm-sdk` på en Mac.

## Fejl

Fejlene er Apples, i begge Python-versioner. Alle er `fm.FoundationModelsError`; fejl, mens modellen svarer, er også `fm.GenerationError`:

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

De andre: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` og `fm.InvalidGenerationSchemaError`.

En session rummer `model.context_size` tokens. `await model.token_count(prompt)` fortæller, hvor mange en prompt bruger. Den tæller også `instructions=`, et skema, en liste af værktøjer eller en udskrift med.

## Fra Node og terminalen

`apple_fm_sdk` er kun til Python. Node og `cove call` får de samme funktioner fra de sessionsmetoder, som Coves kopi er bygget på: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) og [close](reference/ai.md#ai.local.session.close), med [ai.local.countTokens](reference/ai.md#ai.local.countTokens) til tokens. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) giver også `contextSize`.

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

Til et enkelt spørgsmål er [ai.local.generate](reference/ai.md#ai.local.generate) enklere.

## Når noget går galt

- **`is_available()` returnerer `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: slå Apple Intelligence til under Indstillinger › Apple Intelligence & Siri. `MODEL_NOT_READY`: modellen hentes stadig; hold enheden på Wi-Fi og strøm, og prøv igen senere. `DEVICE_NOT_ELIGIBLE`: denne enhed kan ikke køre modellen, eller iOS er ældre end 26.
- **I simulatoren.** Simulatoren har ikke modellen. Brug en rigtig iPhone eller iPad.
- **`token_count` fejler.** Den kræver iOS 26.4 eller nyere. Opdater iOS.
- **`ImagePromptError` i `python3-linux`.** Kør scriptet med `python3`, som tager billeder på iOS 27.
- **`ImportError` på en Mac.** Coves kopi virker kun i Cove. På en Mac skal du køre `pip install apple-fm-sdk` for at hente Apples pakke.

Flere fejl i almindeligt sprog: [Når noget går galt](troubleshooting.md).

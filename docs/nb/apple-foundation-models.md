# Apples Python-pakke (apple_fm_sdk)

`apple_fm_sdk` er Apples offisielle Python-pakke for den lokale modellen på enheten – modellen bak Apple Intelligence. På en Mac installerer du den med `pip install apple-fm-sdk`. Cove er det eneste stedet den kjører på iPhone og iPad. Den er innebygd, så `import apple_fm_sdk` fungerer uten at du trenger å installere noe, og et skript du har skrevet på Mac, kjører uendret i Cove.

Den bruker den samme modellen som [`cove.ai.local`](reference/ai.md#ai.local.generate). For ett raskt spørsmål er `cove.ai.local.generate` kortere, og den fungerer i Python, Node og terminalen. Bruk `apple_fm_sdk` til samtaler, svar som vises mens de skrives, verktøy modellen kan kalle, typede svar og kode du deler med en Mac.

## Dette trenger du

- iOS 26 eller nyere, på en iPhone eller iPad som støtter Apple Intelligence.
- Apple Intelligence slått på i Innstillinger › Apple Intelligence og Siri, og modellen lastet ned. Nedlastingen starter når du slår den på.
- En fysisk enhet. Simulatoren har ikke modellen.
- `token_count` krever iOS 26.4 eller nyere.

Ingen tillatelse blir spurt om. Alt kjører på enheten, offline og gratis.

Cove har to Python-versjoner, og begge har pakken. Koden din er den samme i begge:

- `python3` i terminalen, og Kjør-knappen i redigeringsprogrammet, bruker Cove Python (CPython 3.14 inne i appen). Den har Apples egen pakke, uendret.
- `python3-linux` er Debians Python i Coves Linux. Den har Coves kopi av pakken, med de samme navnene, argumentene, resultatene og feilene. Noen få ting er forskjellige: se [Forskjeller fra Mac](#differences-from-the-mac).

## Et spørsmål og et svar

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

`respond`, `stream_response` og et verktøys `call` er `async`, som i Apples pakke. Kjør dem med `asyncio.run`.

For å endre hvordan modellen skriver, sender du inn alternativer:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` velger et bruksområde (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) eller mindre strenge retningslinjer (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Gi modellen til økten med `fm.LanguageModelSession(model=model)`.

## Vis svaret mens det skrives

`stream_response` gir svaret mens modellen skriver det. Hver verdi er hele svaret så langt, ikke bare den nye delen:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Strømming gir bare tekst. Trykk Ctrl+C for å stoppe: modellen stopper i appen også.

## Typede svar med @generable

Beskriv svaret som en klasse, så fyller modellen den ut. `fm.guide` sier hva hvert felt er og begrenser verdiene:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` tar også `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` og `regex`. Uten en klasse sender du `schema=` (en `fm.GenerationSchema`) eller `json_schema=` (en dict). Da får du en `fm.GeneratedContent`; les et felt med `content.value(str, for_property="name")`.

## Verktøy modellen kan kalle

Et verktøy er en funksjon i skriptet ditt som modellen kaller mens den svarer, for ting den ikke kan vite:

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

Hvis `call` utløser et unntak, får modellen "Tool error: " og meldingen, og fortsetter.

## En samtale

En økt husker det som ble sagt, slik at neste spørsmål kan bygge videre på det forrige:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

En økt svarer på én forespørsel om gangen. En ny forespørsel venter til den første er ferdig. Bruk én økt per samtale.

## Lagre en samtale og fortsett senere

`session.transcript` inneholder hele samtalen. Lagre den som JSON, og start en ny økt fra den senere:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

En transkripsjon lagret på en Mac fungerer også, og omvendt.

## Hele eksempelet

Cove leveres med dette som et skript du kan kjøre: velg **Arkiv › Åpne eksempler**, åpne mappen `cove-sdk` og deretter `apple_foundation_models.py`. Det stiller et spørsmål, strømmer et svar, lager et typet svar, kaller et verktøy og lagrer samtalen. Se [Eksempler](examples.md).

## Forskjeller fra Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Installering | Innebygd | Innebygd. `pip install apple-fm-sdk` sier at den allerede er installert | `pip install apple-fm-sdk`, som bygger Apples Swift-bibliotek |
| Bilder (`fm.ImageAttachment`) | Fungerer på iOS 27 | Utløser `fm.ImagePromptError` (også en `NotImplementedError`) som sier at du skal bruke `python3` | Fungerer på macOS 27 |
| `model.variant` | På iOS 27 | Alltid `None` | Som i Apples dokumentasjon |
| `token_count` | iOS 26.4 eller nyere | iOS 26.4 eller nyere | Som i Apples dokumentasjon |
| Alt annet | Fungerer | Fungerer | Fungerer |

«Alt annet» betyr: `SystemLanguageModel` med `is_available`, `context_size` og `token_count`; `LanguageModelSession` med `respond` (tekst, `generating=`, `schema=`, `json_schema=`, `options=`) og `stream_response`; transkripsjoner; verktøy; `@fm.generable` og `fm.guide`; og alle feilklasser. Noe Cove ikke kan gjøre, utløser en feil som sier det. Den later aldri som den fungerer.

I `python3-linux` lukker appen en økt ingen har brukt på 10 minutter, og maksimalt 16 økter er åpne samtidig. Å importere Coves kopi utenfor Cove utløser `ImportError` og sier at du skal kjøre `pip install apple-fm-sdk` på en Mac.

## Feil

Feilene er Apples, i begge Python-versjonene. Alle er `fm.FoundationModelsError`; feil mens modellen svarer er også `fm.GenerationError`:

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

En økt rommer `model.context_size` tokener. `await model.token_count(prompt)` sier hvor mange en ledetekst tar. Den teller også `instructions=`, et skjema, en liste med verktøy eller en transkripsjon.

## Fra Node og terminalen

`apple_fm_sdk` er bare for Python. Node og `cove call` får de samme funksjonene fra øktmetodene som Coves kopi er bygget på: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) og [close](reference/ai.md#ai.local.session.close), med [ai.local.countTokens](reference/ai.md#ai.local.countTokens) for tokener. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) gir også `contextSize`.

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

For ett spørsmål er [ai.local.generate](reference/ai.md#ai.local.generate) enklere.

## Når noe går galt

- **`is_available()` returnerer `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: slå på Apple Intelligence i Innstillinger › Apple Intelligence og Siri. `MODEL_NOT_READY`: modellen lastes fortsatt ned; hold enheten koblet til Wi-Fi og strøm, og prøv igjen senere. `DEVICE_NOT_ELIGIBLE`: denne enheten kan ikke kjøre modellen, eller iOS er eldre enn 26.
- **I simulatoren.** Simulatoren har ikke modellen. Bruk en fysisk iPhone eller iPad.
- **`token_count` feiler.** Den krever iOS 26.4 eller nyere. Oppdater iOS.
- **`ImagePromptError` i `python3-linux`.** Kjør skriptet med `python3`, som tar bilder på iOS 27.
- **`ImportError` på Mac.** Coves kopi fungerer bare i Cove. På en Mac kjører du `pip install apple-fm-sdk` for å få Apples pakke.

Flere feil i klartekst: [Når noe går galt](troubleshooting.md).

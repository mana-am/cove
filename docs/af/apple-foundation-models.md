# Apple se Python-pakket (apple_fm_sdk)

`apple_fm_sdk` is Apple se amptelike Python-pakket vir sy toestelmodel, die model agter Apple Intelligence. Op 'n Mac installeer jy dit met `pip install apple-fm-sdk`. Cove is die enigste plek waar dit op iPhone en iPad loop. Dit is ingebou, so `import apple_fm_sdk` werk sonder om iets te installeer, en 'n skrip wat jy op 'n Mac geskryf het, loop onveranderd in Cove.

Dit gebruik dieselfde model as [`cove.ai.local`](reference/ai.md#ai.local.generate). Vir een vinnige vraag is `cove.ai.local.generate` korter, en dit werk in Python, Node en die terminaal. Gebruik `apple_fm_sdk` vir gesprekke, antwoorde wat verskyn soos dit geskryf word, nutsgoed wat die model kan roep, getipeerde antwoorde, en kode wat jy met 'n Mac deel.

## Wat jy nodig het

- iOS 26 of nuwer, op 'n iPhone of iPad wat Apple Intelligence ondersteun.
- Apple Intelligence aangeskakel in Instellings › Apple Intelligence & Siri, en die model afgelaai. Die aflaai begin wanneer jy dit aanskakel.
- 'n Regte toestel. Die simulator het nie die model nie.
- `token_count` benodig iOS 26.4 of nuwer.

Geen toestemming word gevra nie. Alles loop op die toestel, vanlyn en gratis.

Cove het twee Pythons, en albei het die pakket. Jou kode is dieselfde in albei:

- `python3` in die terminaal, en die redigeerder se Run-knoppie, gebruik Cove Python (CPython 3.14 binne die app). Dit het Apple se eie pakket, onveranderd.
- `python3-linux` is Debian se Python in Cove se Linux. Dit het Cove se kopie van die pakket, met dieselfde name, argumente, resultate en foute. 'n Paar dinge verskil: sien [Verskille van die Mac](#differences-from-the-mac).

## 'n Vraag en 'n antwoord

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

`respond`, `stream_response` en 'n nutsgoed se `call` is `async`, soos in Apple se pakket. Loop hulle met `asyncio.run`.

Om te verander hoe die model skryf, gee opsies deur:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` kies 'n gebruiksgeval (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) of losser veiligheidsrelings (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Gee die model vir die sessie met `fm.LanguageModelSession(model=model)`.

## Wys die antwoord soos dit geskryf word

`stream_response` gee die antwoord terwyl die model dit skryf. Elke waarde is die hele antwoord tot dusver, nie net die nuwe deel nie:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Stroom gee slegs teks. Druk Ctrl+C om te stop: die model stop ook in die app.

## Getipeerde antwoorde met @generable

Beskryf die antwoord as 'n klas, en die model vul dit in. `fm.guide` sê wat elke veld is en beperk die waardes daarvan:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` aanvaar ook `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` en `regex`. Sonder 'n klas, gee `schema=` ('n `fm.GenerationSchema`) of `json_schema=` ('n dict) deur. Jy kry dan 'n `fm.GeneratedContent`; lees 'n veld met `content.value(str, for_property="name")`.

## Nutsgoed wat die model kan roep

'n Nutsgoed is 'n funksie in jou skrip wat die model roep terwyl dit antwoord, vir dinge wat dit nie kan weet nie:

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

As `call` 'n uitsondering gooi, kry die model "Tool error: " en die boodskap, en gaan aan.

## 'n Gesprek

'n Sessie onthou wat gesê is, so die volgende vraag kan voortbou op die vorige een:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

'n Sessie beantwoord een versoek op 'n slag. 'n Tweede versoek wag totdat die eerste een klaar is. Gebruik een sessie per gesprek.

## Stoor 'n gesprek en gaan later voort

`session.transcript` hou die hele gesprek. Stoor dit as JSON, en begin later 'n nuwe sessie daaruit:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

'n Transkripsie wat op 'n Mac gestoor is, werk ook, en andersom.

## Die volledige voorbeeld

Cove kom hiermee as 'n skrip wat jy kan loop: kies **File › Open Examples**, maak die `cove-sdk`-gids oop en dan `apple_foundation_models.py`. Dit vra 'n vraag, stroom 'n antwoord, maak 'n getipeerde antwoord, roep 'n nutsgoed en stoor die gesprek. Sien [Voorbeelde](examples.md).

## Verskille van die Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Installeer | Ingeboou | Ingebou. `pip install apple-fm-sdk` sê dit is reeds geïnstalleer | `pip install apple-fm-sdk`, wat Apple se Swift-biblioteek bou |
| Prente (`fm.ImageAttachment`) | Werk op iOS 27 | Gooi `fm.ImagePromptError` (ook 'n `NotImplementedError`) wat sê om `python3` te gebruik | Werk op macOS 27 |
| `model.variant` | Op iOS 27 | Altyd `None` | Soos in Apple se dokumentasie |
| `token_count` | iOS 26.4 of nuwer | iOS 26.4 of nuwer | Soos in Apple se dokumentasie |
| Alles anders | Werk | Werk | Werk |

"Alles anders" beteken: `SystemLanguageModel` met `is_available`, `context_size` en `token_count`; `LanguageModelSession` met `respond` (teks, `generating=`, `schema=`, `json_schema=`, `options=`) en `stream_response`; transkripsies; nutsgoed; `@fm.generable` en `fm.guide`; en elke foutklas. Iets wat Cove nie kan doen nie, gooi 'n fout wat so sê. Dit maak nooit of dit werk nie.

In `python3-linux` maak die app 'n sessie toe wat niemand vir 10 minute gebruik het nie, en hoogstens 16 sessies is op 'n slag oop. Die invoer van Cove se kopie buite Cove gooi `ImportError` en sê om `pip install apple-fm-sdk` op 'n Mac te loop.

## Foute

Die foute is Apple s'n, in albei Pythons. Almal van hulle is `fm.FoundationModelsError`; foute terwyl die model antwoord is ook `fm.GenerationError`:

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

Die ander: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` en `fm.InvalidGenerationSchemaError`.

'n Sessie hou `model.context_size` tokens. `await model.token_count(prompt)` sê hoeveel 'n prompt neem. Dit tel ook `instructions=`, 'n skema, 'n lys nutsgoed of 'n transkripsie.

## Vanaf Node en die terminaal

`apple_fm_sdk` is slegs Python. Node en `cove call` kry dieselfde funksies van die sessiemetodes waarop Cove se kopie gebou is: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) en [close](reference/ai.md#ai.local.session.close), met [ai.local.countTokens](reference/ai.md#ai.local.countTokens) vir tokens. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) gee ook `contextSize`.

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

Vir een vraag is [ai.local.generate](reference/ai.md#ai.local.generate) eenvoudiger.

## Wanneer iets verkeerd loop

- **`is_available()` gee `(False, reason)` terug.** `APPLE_INTELLIGENCE_NOT_ENABLED`: skakel Apple Intelligence aan in Instellings › Apple Intelligence & Siri. `MODEL_NOT_READY`: die model laai nog af; hou die toestel op Wi-Fi en krag, en probeer later weer. `DEVICE_NOT_ELIGIBLE`: hierdie toestel kan nie die model loop nie, of iOS is ouer as 26.
- **In die simulator.** Die simulator het nie die model nie. Gebruik 'n regte iPhone of iPad.
- **`token_count` misluk.** Dit benodig iOS 26.4 of nuwer. Dateer iOS op.
- **`ImagePromptError` in `python3-linux`.** Loop die skrip met `python3`, wat prente op iOS 27 neem.
- **`ImportError` op 'n Mac.** Cove se kopie werk slegs in Cove. Op 'n Mac, loop `pip install apple-fm-sdk` om Apple se pakket te kry.

Meer foute in gewone taal: [Wanneer iets verkeerd loop](troubleshooting.md).

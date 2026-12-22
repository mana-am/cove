# Het Python-pakket van Apple (apple_fm_sdk)

`apple_fm_sdk` is het officiële Python-pakket van Apple voor het model op het apparaat, het model achter Apple Intelligence. Op een Mac installeer je het met `pip install apple-fm-sdk`. Cove is de enige plek waar het op iPhone en iPad draait. Het is ingebouwd, dus `import apple_fm_sdk` werkt zonder dat je iets hoeft te installeren, en een script dat je op een Mac hebt geschreven draait ongewijzigd in Cove.

Het gebruikt hetzelfde model als [`cove.ai.local`](reference/ai.md#ai.local.generate). Voor één snelle vraag is `cove.ai.local.generate` korter en het werkt in Python, Node en de terminal. Gebruik `apple_fm_sdk` voor gesprekken, antwoorden die verschijnen terwijl ze worden geschreven, tools die het model kan aanroepen, getypeerde antwoorden en code die je deelt met een Mac.

## Wat je nodig hebt

- iOS 26 of nieuwer, op een iPhone of iPad die Apple Intelligence ondersteunt.
- Apple Intelligence ingeschakeld in Instellingen › Apple Intelligence en Siri, en het model gedownload. De download start zodra je het inschakelt.
- Een echt apparaat. De simulator heeft het model niet.
- Voor `token_count` is iOS 26.4 of nieuwer vereist.

Er wordt geen toestemming gevraagd. Alles draait op het apparaat, offline en gratis.

Cove heeft twee Python-versies en beide hebben het pakket. Je code is in beide hetzelfde:

- `python3` in de terminal en de knop Uitvoeren van de editor gebruiken Cove Python (CPython 3.14 in de app). Dit bevat het eigen pakket van Apple, ongewijzigd.
- `python3-linux` is de Python van Debian in de Linux-omgeving van Cove. Dit bevat de kopie van Cove van het pakket, met dezelfde namen, argumenten, resultaten en fouten. Een paar dingen verschillen: zie [Verschillen met de Mac](#differences-from-the-mac).

## Een vraag en een antwoord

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

`respond`, `stream_response` en de `call` van een tool zijn `async`, net als in het pakket van Apple. Voer ze uit met `asyncio.run`.

Om aan te passen hoe het model schrijft, geef je opties mee:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` kiest een toepassing (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) of ruimere richtlijnen (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Geef het model aan de sessie mee met `fm.LanguageModelSession(model=model)`.

## Het antwoord tonen terwijl het wordt geschreven

`stream_response` geeft het antwoord terwijl het model het schrijft. Elke waarde is het volledige antwoord tot nu toe, niet alleen het nieuwe deel:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Streaming geeft alleen tekst. Druk op Ctrl+C om te stoppen: het model stopt dan ook in de app.

## Getypeerde antwoorden met @generable

Beschrijf het antwoord als een class en het model vult het in. `fm.guide` geeft aan wat elk veld is en beperkt de waarden:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` accepteert ook `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` en `regex`. Zonder een class geef je `schema=` (een `fm.GenerationSchema`) of `json_schema=` (een dict) mee. Je krijgt dan een `fm.GeneratedContent`; lees een veld uit met `content.value(str, for_property="name")`.

## Tools die het model kan aanroepen

Een tool is een functie in je script die het model aanroept terwijl het antwoordt, voor dingen die het niet kan weten:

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

Als `call` een uitzondering genereert, krijgt het model "Tool error: " gevolgd door het bericht, en gaat het verder.

## Een gesprek

Een sessie onthoudt wat er is gezegd, zodat de volgende vraag kan voortbouwen op de vorige:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Een sessie beantwoordt één verzoek tegelijk. Een tweede verzoek wacht tot het eerste klaar is. Gebruik één sessie per gesprek.

## Een gesprek opslaan en later voortzetten

`session.transcript` bevat het volledige gesprek. Sla het op als JSON en start er later een nieuwe sessie mee:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Een transcript dat op een Mac is opgeslagen werkt ook, en andersom.

## Het volledige voorbeeld

Cove wordt geleverd met dit als een uitvoerbaar script: kies **Archief › Open voorbeelden**, open de map `cove-sdk` en vervolgens `apple_foundation_models.py`. Het stelt een vraag, streamt een antwoord, maakt een getypeerd antwoord, roept een tool aan en slaat het gesprek op. Zie [Voorbeelden](examples.md).

## Verschillen met de Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Installatie | Ingebouwd | Ingebouwd. `pip install apple-fm-sdk` meldt dat het al is geïnstalleerd | `pip install apple-fm-sdk`, waarmee de Swift-bibliotheek van Apple wordt gebouwd |
| Afbeeldingen (`fm.ImageAttachment`) | Werken op iOS 27 | Genereren `fm.ImagePromptError` (ook een `NotImplementedError`) met de melding om `python3` te gebruiken | Werken op macOS 27 |
| `model.variant` | Op iOS 27 | Altijd `None` | Zoals in de documentatie van Apple |
| `token_count` | iOS 26.4 of nieuwer | iOS 26.4 of nieuwer | Zoals in de documentatie van Apple |
| Al het andere | Werkt | Werkt | Werkt |

"Al het andere" betekent: `SystemLanguageModel` met `is_available`, `context_size` en `token_count`; `LanguageModelSession` met `respond` (tekst, `generating=`, `schema=`, `json_schema=`, `options=`) en `stream_response`; transcripten; tools; `@fm.generable` en `fm.guide`; en elke foutklasse. Iets wat Cove niet kan, genereert een foutmelding die dat aangeeft. Het doet nooit alsof het werkt.

In `python3-linux` sluit de app een sessie die 10 minuten niet is gebruikt, en er staan maximaal 16 sessies tegelijk open. Het importeren van de kopie van Cove buiten Cove genereert een `ImportError` en geeft aan dat je `pip install apple-fm-sdk` op een Mac moet uitvoeren.

## Fouten

De fouten zijn die van Apple, in beide Python-versies. Ze vallen allemaal onder `fm.FoundationModelsError`; fouten terwijl het model antwoordt zijn ook `fm.GenerationError`:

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

De overige fouten: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` en `fm.InvalidGenerationSchemaError`.

Een sessie bevat `model.context_size` tokens. `await model.token_count(prompt)` geeft aan hoeveel tokens een prompt gebruikt. Het telt ook `instructions=`, een schema, een lijst met tools of een transcript mee.

## Vanuit Node en de terminal

`apple_fm_sdk` is alleen voor Python. Node en `cove call` krijgen dezelfde functies via de sessiemethoden waarop de kopie van Cove is gebouwd: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) en [close](reference/ai.md#ai.local.session.close), met [ai.local.countTokens](reference/ai.md#ai.local.countTokens) voor tokens. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) geeft ook `contextSize` terug.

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

Voor één vraag is [ai.local.generate](reference/ai.md#ai.local.generate) eenvoudiger.

## Als er iets misgaat

- **`is_available()` geeft `(False, reason)` terug.** `APPLE_INTELLIGENCE_NOT_ENABLED`: schakel Apple Intelligence in via Instellingen › Apple Intelligence en Siri. `MODEL_NOT_READY`: het model wordt nog gedownload; houd het apparaat verbonden met wifi en stroom, en probeer het later opnieuw. `DEVICE_NOT_ELIGIBLE`: dit apparaat kan het model niet draaien, of iOS is ouder dan versie 26.
- **In de simulator.** De simulator heeft het model niet. Gebruik een echte iPhone of iPad.
- **`token_count` mislukt.** Hiervoor is iOS 26.4 of nieuwer vereist. Werk iOS bij.
- **`ImagePromptError` in `python3-linux`.** Voer het script uit met `python3`, dat afbeeldingen ondersteunt op iOS 27.
- **`ImportError` op een Mac.** De kopie van Cove werkt alleen in Cove. Voer op een Mac `pip install apple-fm-sdk` uit om het pakket van Apple te krijgen.

Meer fouten in gewone taal: [Als er iets misgaat](troubleshooting.md).

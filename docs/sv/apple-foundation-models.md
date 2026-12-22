# Apples Python-paket (apple_fm_sdk)

`apple_fm_sdk` är Apples officiella Python-paket för sin modell på enheten, modellen bakom Apple Intelligence. På en Mac installerar du det med `pip install apple-fm-sdk`. Cove är den enda platsen där det körs på iPhone och iPad. Det är inbyggt, så `import apple_fm_sdk` fungerar utan att något behöver installeras, och ett skript du skrev på en Mac körs i Cove utan ändringar.

Det använder samma modell som [`cove.ai.local`](reference/ai.md#ai.local.generate). För en snabb fråga är `cove.ai.local.generate` kortare, och det fungerar i Python, Node och terminalen. Använd `apple_fm_sdk` för konversationer, svar som visas medan de skrivs, verktyg som modellen kan anropa, typade svar och kod som du delar med en Mac.

## Vad du behöver

- iOS 26 eller senare på en iPhone eller iPad som stöder Apple Intelligence.
- Apple Intelligence aktiverat i Inställningar › Apple Intelligence och Siri, samt att modellen är nedladdad. Nedladdningen startar när du slår på det.
- En riktig enhet. Simulatorn har inte modellen.
- `token_count` kräver iOS 26.4 eller senare.

Ingen behörighet begärs. Allt körs på enheten, offline och gratis.

Cove har två Python-miljöer, och båda har paketet. Din kod är densamma i båda:

- `python3` i terminalen och editorns Kör-knapp använder Cove Python (CPython 3.14 inuti appen). Den har Apples eget paket, oförändrat.
- `python3-linux` är Debians Python i Coves Linux. Den har Coves kopia av paketet, med samma namn, argument, resultat och fel. Några saker skiljer sig åt: se [Skillnader från Mac](#differences-from-the-mac).

## En fråga och ett svar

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

`respond`, `stream_response` och ett verktygs `call` är `async`, precis som i Apples paket. Kör dem med `asyncio.run`.

För att ändra hur modellen skriver kan du skicka med alternativ:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` väljer ett användningsfall (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) eller mindre strikta skyddsräcken (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Ge modellen till sessionen med `fm.LanguageModelSession(model=model)`.

## Visa svaret medan det skrivs

`stream_response` ger svaret medan modellen skriver det. Varje värde är hela svaret hittills, inte bara den nya delen:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Strömning ger endast text. Tryck på Ctrl+C för att stoppa: modellen stoppar också i appen.

## Typade svar med @generable

Beskriv svaret som en klass, så fyller modellen i det. `fm.guide` talar om vad varje fält är och begränsar dess värden:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` tar också emot `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` och `regex`. Utan en klass kan du skicka `schema=` (en `fm.GenerationSchema`) eller `json_schema=` (en dict). Du får då ett `fm.GeneratedContent`; läs ett fält med `content.value(str, for_property="name")`.

## Verktyg som modellen kan anropa

Ett verktyg är en funktion i ditt skript som modellen anropar medan den svarar, för saker den inte kan veta:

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

Om `call` kastar ett undantag får modellen "Tool error: " och meddelandet, och fortsätter.

## En konversation

En session kommer ihåg vad som sades, så nästa fråga kan bygga vidare på den förra:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

En session besvarar en begäran i taget. En andra begäran väntar tills den första är klar. Använd en session per konversation.

## Spara en konversation och fortsätt senare

`session.transcript` innehåller hela konversationen. Spara den som JSON och starta en ny session från den senare:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

En transkription som sparats på en Mac fungerar också, och tvärtom.

## Hela exemplet

Cove levereras med detta som ett skript du kan köra: välj **Arkiv › Öppna exempel**, öppna mappen `cove-sdk` och sedan `apple_foundation_models.py`. Det ställer en fråga, strömmar ett svar, skapar ett typat svar, anropar ett verktyg och sparar konversationen. Se [Exempel](examples.md).

## Skillnader från Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Installation | Inbyggt | Inbyggt. `pip install apple-fm-sdk` säger att det redan är installerat | `pip install apple-fm-sdk`, som bygger Apples Swift-bibliotek |
| Bilder (`fm.ImageAttachment`) | Fungerar på iOS 27 | Kastar `fm.ImagePromptError` (även ett `NotImplementedError`) som säger att `python3` ska användas | Fungerar på macOS 27 |
| `model.variant` | På iOS 27 | Alltid `None` | Som i Apples dokumentation |
| `token_count` | iOS 26.4 eller senare | iOS 26.4 eller senare | Som i Apples dokumentation |
| Allt annat | Fungerar | Fungerar | Fungerar |

"Allt annat" betyder: `SystemLanguageModel` med `is_available`, `context_size` och `token_count`; `LanguageModelSession` med `respond` (text, `generating=`, `schema=`, `json_schema=`, `options=`) och `stream_response`; transkriptioner; verktyg; `@fm.generable` och `fm.guide`; samt varje felklass. Något som Cove inte kan göra kastar ett fel som säger det. Det låtsas aldrig fungera.

I `python3-linux` stänger appen en session som ingen har använt på 10 minuter, och högst 16 sessioner är öppna samtidigt. Att importera Coves kopia utanför Cove kastar `ImportError` och säger att du ska köra `pip install apple-fm-sdk` på en Mac.

## Fel

Felen är Apples, i båda Python-miljöerna. Alla är `fm.FoundationModelsError`; fel medan modellen svarar är också `fm.GenerationError`:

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

De övriga: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` och `fm.InvalidGenerationSchemaError`.

En session rymmer `model.context_size` tokens. `await model.token_count(prompt)` talar om hur många en prompt tar. Den räknar också `instructions=`, ett schema, en lista med verktyg eller en transkription.

## Från Node och terminalen

`apple_fm_sdk` är endast för Python. Node och `cove call` får samma funktioner från de sessionsmetoder som Coves kopia bygger på: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) och [close](reference/ai.md#ai.local.session.close), med [ai.local.countTokens](reference/ai.md#ai.local.countTokens) för tokens. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) ger också `contextSize`.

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

För en enstaka fråga är [ai.local.generate](reference/ai.md#ai.local.generate) enklare.

## När något går fel

- **`is_available()` returnerar `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: slå på Apple Intelligence i Inställningar › Apple Intelligence och Siri. `MODEL_NOT_READY`: modellen laddas fortfarande ner; håll enheten ansluten till Wi-Fi och ström, och försök igen senare. `DEVICE_NOT_ELIGIBLE`: den här enheten kan inte köra modellen, eller så är iOS äldre än 26.
- **I simulatorn.** Simulatorn har inte modellen. Använd en riktig iPhone eller iPad.
- **`token_count` misslyckas.** Det kräver iOS 26.4 eller senare. Uppdatera iOS.
- **`ImagePromptError` i `python3-linux`.** Kör skriptet med `python3`, som tar emot bilder på iOS 27.
- **`ImportError` på en Mac.** Coves kopia fungerar bara i Cove. På en Mac kör du `pip install apple-fm-sdk` för att få Apples paket.

Fler fel i klartext: [När något går fel](troubleshooting.md).

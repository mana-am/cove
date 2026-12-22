# Pachetul Python de la Apple (apple_fm_sdk)

`apple_fm_sdk` este pachetul Python oficial de la Apple pentru modelul său de pe dispozitiv, modelul din spatele Apple Intelligence. Pe Mac îl instalezi cu `pip install apple-fm-sdk`. Cove este singurul loc în care rulează pe iPhone și iPad. Este încorporat, așa că `import apple_fm_sdk` funcționează fără nimic de instalat, iar un script pe care l-ai scris pe Mac rulează neschimbat în Cove.

Folosește același model ca [`cove.ai.local`](reference/ai.md#ai.local.generate). Pentru o întrebare rapidă, `cove.ai.local.generate` este mai scurt și funcționează în Python, Node și în terminal. Folosește `apple_fm_sdk` pentru conversații, răspunsuri care apar pe măsură ce sunt scrise, unelte pe care modelul le poate apela, răspunsuri tipizate și cod pe care îl împarți cu un Mac.

## De ce ai nevoie

- iOS 26 sau o versiune ulterioară, pe un iPhone sau iPad care acceptă Apple Intelligence.
- Apple Intelligence activat în Configurări › Apple Intelligence și Siri, iar modelul descărcat. Descărcarea începe când îl activezi.
- Un dispozitiv real. Simulatorul nu are modelul.
- `token_count` necesită iOS 26.4 sau o versiune ulterioară.

Nu se cere nicio permisiune. Totul rulează pe dispozitiv, offline și gratuit.

Cove are două versiuni de Python, și ambele au pachetul. Codul tău este identic în ambele:

- `python3` în terminal și butonul Run din editor folosesc Cove Python (CPython 3.14 în interiorul aplicației). Are pachetul propriu-zis de la Apple, neschimbat.
- `python3-linux` este Python-ul din Debian în Linux-ul din Cove. Are copia Cove a pachetului, cu aceleași nume, argumente, rezultate și erori. Câteva lucruri diferă: vezi [Diferențe față de Mac](#differences-from-the-mac).

## O întrebare și un răspuns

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

`respond`, `stream_response` și `call` al unei unelte sunt `async`, ca în pachetul Apple. Rulează-le cu `asyncio.run`.

Pentru a schimba modul în care scrie modelul, transmite opțiuni:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` alege un caz de utilizare (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) sau limite mai permisive (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Oferă modelul sesiunii cu `fm.LanguageModelSession(model=model)`.

## Afișează răspunsul pe măsură ce este scris

`stream_response` oferă răspunsul în timp ce modelul îl scrie. Fiecare valoare este întregul răspuns de până acum, nu doar partea nouă:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Streamingul oferă doar text. Apasă Ctrl+C pentru a opri: modelul se oprește și în aplicație.

## Răspunsuri tipizate cu @generable

Descrie răspunsul ca o clasă, iar modelul o completează. `fm.guide` spune ce este fiecare câmp și îi limitează valorile:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` acceptă și `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` și `regex`. Fără o clasă, transmite `schema=` (un `fm.GenerationSchema`) sau `json_schema=` (un dict). Vei primi un `fm.GeneratedContent`; citește un câmp cu `content.value(str, for_property="name")`.

## Unelte pe care modelul le poate apela

O unealtă este o funcție din scriptul tău pe care modelul o apelează în timp ce răspunde, pentru lucruri pe care nu le poate ști:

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

Dacă `call` ridică o excepție, modelul primește "Tool error: " și mesajul, apoi continuă.

## O conversație

O sesiune reține ce s-a spus, astfel încât următoarea întrebare se poate baza pe cea anterioară:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

O sesiune răspunde la o singură cerere pe rând. O a doua cerere așteaptă până când prima se termină. Folosește o sesiune per conversație.

## Salvează o conversație și continu-o mai târziu

`session.transcript` păstrează întreaga conversație. Salveaz-o ca JSON și pornește o sesiune nouă din ea mai târziu:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

O transcriere salvată pe Mac funcționează și ea, și invers.

## Exemplul complet

Cove vine cu acesta ca script pe care îl poți rula: alege **Fișier › Deschide exemple**, deschide dosarul `cove-sdk` și apoi `apple_foundation_models.py`. Pune o întrebare, transmite răspunsul în streaming, creează un răspuns tipizat, apelează o unealtă și salvează conversația. Vezi [Exemple](examples.md).

## Diferențe față de Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Instalare | Încorporat | Încorporat. `pip install apple-fm-sdk` spune că este deja instalat | `pip install apple-fm-sdk`, care compilează biblioteca Swift de la Apple |
| Imagini (`fm.ImageAttachment`) | Funcționează pe iOS 27 | Ridică `fm.ImagePromptError` (de asemenea un `NotImplementedError`) care spune să folosești `python3` | Funcționează pe macOS 27 |
| `model.variant` | Pe iOS 27 | Întotdeauna `None` | Ca în documentația Apple |
| `token_count` | iOS 26.4 sau ulterior | iOS 26.4 sau ulterior | Ca în documentația Apple |
| Tot restul | Funcționează | Funcționează | Funcționează |

"Tot restul" înseamnă: `SystemLanguageModel` cu `is_available`, `context_size` și `token_count`; `LanguageModelSession` cu `respond` (text, `generating=`, `schema=`, `json_schema=`, `options=`) și `stream_response`; transcrieri; unelte; `@fm.generable` și `fm.guide`; și fiecare clasă de eroare. Ceva ce Cove nu poate face ridică o eroare care spune acest lucru. Nu pretinde niciodată că funcționează.

În `python3-linux`, aplicația închide o sesiune pe care nimeni nu a folosit-o timp de 10 minute și cel mult 16 sesiuni sunt deschise simultan. Importarea copiei Cove în afara Cove ridică `ImportError` și spune să rulezi `pip install apple-fm-sdk` pe Mac.

## Erori

Erorile sunt cele de la Apple, în ambele versiuni de Python. Toate sunt `fm.FoundationModelsError`; erorile din timpul răspunsului modelului sunt și `fm.GenerationError`:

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

Celelalte: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` și `fm.InvalidGenerationSchemaError`.

O sesiune reține `model.context_size` tokeni. `await model.token_count(prompt)` spune câți ocupă un prompt. Numără și `instructions=`, o schemă, o listă de unelte sau o transcriere.

## Din Node și terminal

`apple_fm_sdk` este doar pentru Python. Node și `cove call` primesc aceleași funcționalități din metodele de sesiune pe care este construită copia Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) și [close](reference/ai.md#ai.local.session.close), cu [ai.local.countTokens](reference/ai.md#ai.local.countTokens) pentru tokeni. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) oferă și `contextSize`.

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

Pentru o singură întrebare, [ai.local.generate](reference/ai.md#ai.local.generate) este mai simplu.

## Când ceva nu merge bine

- **`is_available()` returnează `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: activează Apple Intelligence în Configurări › Apple Intelligence și Siri. `MODEL_NOT_READY`: modelul încă se descarcă; ține dispozitivul conectat la Wi-Fi și la alimentare și încearcă din nou mai târziu. `DEVICE_NOT_ELIGIBLE`: acest dispozitiv nu poate rula modelul sau iOS este mai vechi de 26.
- **În simulator.** Simulatorul nu are modelul. Folosește un iPhone sau iPad real.
- **`token_count` eșuează.** Necesită iOS 26.4 sau o versiune ulterioară. Actualizează iOS.
- **`ImagePromptError` în `python3-linux`.** Rulează scriptul cu `python3`, care acceptă imagini pe iOS 27.
- **`ImportError` pe Mac.** Copia Cove funcționează doar în Cove. Pe Mac, rulează `pip install apple-fm-sdk` pentru a obține pachetul Apple.

Mai multe erori pe înțelesul tuturor: [Când ceva nu merge bine](troubleshooting.md).

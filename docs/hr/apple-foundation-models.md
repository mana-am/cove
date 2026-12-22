# Appleov Python paket (apple_fm_sdk)

`apple_fm_sdk` je Appleov službeni Python paket za njegov model na uređaju, model koji pokreće Apple Intelligence. Na Macu ga instalirate naredbom `pip install apple-fm-sdk`. Cove je jedino mjesto gdje radi na iPhoneu i iPadu. Ugrađen je, pa `import apple_fm_sdk` radi bez ikakve instalacije, a skripta koju ste napisali na Macu radi u aplikaciji Cove bez promjena.

Koristi isti model kao [`cove.ai.local`](reference/ai.md#ai.local.generate). Za jedno brzo pitanje, `cove.ai.local.generate` je kraći, a radi u Pythonu, Nodeu i terminalu. Koristite `apple_fm_sdk` za razgovore, odgovore koji se pojavljuju dok se pišu, alate koje model može pozvati, tipizirane odgovore i kod koji dijelite s Macom.

## Što vam je potrebno

- iOS 26 ili noviji, na iPhoneu ili iPadu koji podržava Apple Intelligence.
- Apple Intelligence uključen u Postavke › Apple Intelligence i Siri te preuzet model. Preuzimanje počinje kada ga uključite.
- Pravi uređaj. Simulator nema model.
- `token_count` zahtijeva iOS 26.4 ili noviji.

Ne traži se nikakvo dopuštenje. Sve radi na uređaju, izvanmrežno i besplatno.

Cove ima dva Pythona i oba imaju ovaj paket. Vaš kod je isti u oba:

- `python3` u terminalu i gumb Run u uređivaču koriste Cove Python (CPython 3.14 unutar aplikacije). On sadrži Appleov vlastiti paket, nepromijenjen.
- `python3-linux` je Debianov Python u Linuxu unutar aplikacije Cove. Sadrži kopiju paketa aplikacije Cove s istim nazivima, argumentima, rezultatima i pogreškama. Nekoliko se stvari razlikuje: pogledajte [Razlike u odnosu na Mac](#differences-from-the-mac).

## Pitanje i odgovor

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

`respond`, `stream_response` i `call` alata su `async`, kao u Appleovom paketu. Pokrenite ih pomoću `asyncio.run`.

Da biste promijenili način na koji model piše, proslijedite opcije:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` odabire slučaj upotrebe (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) ili labavije zaštitne ograde (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Predajte model sesiji pomoću `fm.LanguageModelSession(model=model)`.

## Prikaz odgovora dok se piše

`stream_response` daje odgovor dok ga model piše. Svaka vrijednost je cijeli odgovor dosad, ne samo novi dio:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Streaming daje samo tekst. Pritisnite Ctrl+C za zaustavljanje: model se zaustavlja i u aplikaciji.

## Tipizirani odgovori s @generable

Opišite odgovor kao klasu, a model će ga ispuniti. `fm.guide` govori što je svako polje i ograničava njegove vrijednosti:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` također prima `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` i `regex`. Bez klase, proslijedite `schema=` (`fm.GenerationSchema`) ili `json_schema=` (rječnik). Tada dobivate `fm.GeneratedContent`; pročitajte polje pomoću `content.value(str, for_property="name")`.

## Alati koje model može pozvati

Alat je funkcija u vašoj skripti koju model poziva dok odgovara, za stvari koje ne može znati:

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

Ako `call` izbaci iznimku, model dobiva "Tool error: " i poruku, te nastavlja dalje.

## Razgovor

Sesija pamti što je rečeno, pa se sljedeće pitanje može nadovezati na prethodno:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Sesija odgovara na jedan zahtjev odjednom. Drugi zahtjev čeka dok prvi ne završi. Koristite jednu sesiju po razgovoru.

## Spremanje razgovora i nastavak kasnije

`session.transcript` čuva cijeli razgovor. Spremite ga kao JSON i kasnije pokrenite novu sesiju iz njega:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Transkript spremljen na Macu također radi, kao i obrnuto.

## Cijeli primjer

Cove dolazi s ovim kao skriptom koju možete pokrenuti: odaberite **Datoteka › Otvori primjere**, otvorite mapu `cove-sdk` i zatim `apple_foundation_models.py`. Postavlja pitanje, streama odgovor, izrađuje tipizirani odgovor, poziva alat i sprema razgovor. Pogledajte [Primjeri](examples.md).

## Razlike u odnosu na Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Instalacija | Ugrađeno | Ugrađeno. `pip install apple-fm-sdk` javlja da je već instalirano | `pip install apple-fm-sdk`, što gradi Appleovu Swift biblioteku |
| Slike (`fm.ImageAttachment`) | Rade na iOS-u 27 | Izbacuju `fm.ImagePromptError` (ujedno `NotImplementedError`) koji kaže da koristite `python3` | Rade na macOS-u 27 |
| `model.variant` | Na iOS-u 27 | Uvijek `None` | Kao u Appleovoj dokumentaciji |
| `token_count` | iOS 26.4 ili noviji | iOS 26.4 ili noviji | Kao u Appleovoj dokumentaciji |
| Sve ostalo | Radi | Radi | Radi |

"Sve ostalo" znači: `SystemLanguageModel` s `is_available`, `context_size` i `token_count`; `LanguageModelSession` s `respond` (tekst, `generating=`, `schema=`, `json_schema=`, `options=`) i `stream_response`; transkripti; alati; `@fm.generable` i `fm.guide`; te svaka klasa pogreške. Ono što Cove ne može učiniti izbacuje pogrešku koja to i kaže. Nikada se ne pretvara da radi.

U `python3-linux`, aplikacija zatvara sesiju koju nitko nije koristio 10 minuta, a istovremeno je otvoreno najviše 16 sesija. Uvoz kopije aplikacije Cove izvan nje izbacuje `ImportError` i kaže da na Macu pokrenete `pip install apple-fm-sdk`.

## Pogreške

Pogreške su Appleove, u oba Pythona. Sve su `fm.FoundationModelsError`; pogreške dok model odgovara također su `fm.GenerationError`:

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

Ostale su: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` i `fm.InvalidGenerationSchemaError`.

Sesija sadrži `model.context_size` tokena. `await model.token_count(prompt)` govori koliko ih upit zauzima. Također broji `instructions=`, shemu, popis alata ili transkript.

## Iz Nodea i terminala

`apple_fm_sdk` je samo za Python. Node i `cove call` dobivaju iste značajke iz metoda sesije na kojima je izgrađena kopija aplikacije Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) i [close](reference/ai.md#ai.local.session.close), uz [ai.local.countTokens](reference/ai.md#ai.local.countTokens) za tokene. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) također daje `contextSize`.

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

Za jedno pitanje, [ai.local.generate](reference/ai.md#ai.local.generate) je jednostavniji.

## Kada nešto pođe po zlu

- **`is_available()` vraća `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: uključite Apple Intelligence u Postavke › Apple Intelligence i Siri. `MODEL_NOT_READY`: model se još uvijek preuzima; ostavite uređaj na Wi-Fi mreži i napajanju te pokušajte ponovno kasnije. `DEVICE_NOT_ELIGIBLE`: ovaj uređaj ne može pokrenuti model ili je iOS stariji od 26.
- **U simulatoru.** Simulator nema model. Koristite pravi iPhone ili iPad.
- **`token_count` ne uspijeva.** Zahtijeva iOS 26.4 ili noviji. Ažurirajte iOS.
- **`ImagePromptError` u `python3-linux`.** Pokrenite skriptu pomoću `python3`, koji prima slike na iOS-u 27.
- **`ImportError` na Macu.** Kopija aplikacije Cove radi samo u aplikaciji Cove. Na Macu pokrenite `pip install apple-fm-sdk` da biste dobili Appleov paket.

Više pogrešaka jednostavnim riječima: [Kada nešto pođe po zlu](troubleshooting.md).

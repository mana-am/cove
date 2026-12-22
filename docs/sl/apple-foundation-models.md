# Applov paket Python (apple_fm_sdk)

`apple_fm_sdk` je Applov uradni paket Python za model v napravi, ki poganja Apple Intelligence. Na Macu ga namestite z ukazom `pip install apple-fm-sdk`. Cove je edino mesto, kjer deluje na iPhonu in iPadu. Vgrajen je v aplikacijo, zato `import apple_fm_sdk` deluje brez kakršne koli namestitve, skript, ki ste ga napisali na Macu, pa v aplikaciji Cove teče nespremenjen.

Uporablja isti model kot [`cove.ai.local`](reference/ai.md#ai.local.generate). Za eno hitro vprašanje je `cove.ai.local.generate` krajši in deluje v Pythonu, Node.js ter terminalu. `apple_fm_sdk` uporabite za pogovore, odgovore, ki se prikazujejo sproti med pisanjem, orodja, ki jih model lahko pokliče, tipizirane odgovore in kodo, ki jo delite z Macom.

## Kaj potrebujete

- iOS 26 ali novejši na iPhonu ali iPadu, ki podpira Apple Intelligence.
- Vklopljeno funkcijo Apple Intelligence v Nastavitve › Apple Intelligence in Siri ter prenesen model. Prenos se začne, ko jo vklopite.
- Pravo napravo. Simulator nima modela.
- `token_count` zahteva iOS 26.4 ali novejši.

Dovoljenje ni potrebno. Vse teče v napravi, brez povezave in brezplačno.

Cove ima dva Pythona in oba vsebujeta ta paket. Vaša koda je v obeh enaka:

- `python3` v terminalu in gumb Zaženi v urejevalniku uporabljata Cove Python (CPython 3.14 znotraj aplikacije). Vsebuje Applov lastni paket, nespremenjen.
- `python3-linux` je Debianov Python v Linuxu znotraj aplikacije Cove. Vsebuje kopijo paketa aplikacije Cove z enakimi imeni, argumenti, rezultati in napakami. Nekaj stvari se razlikuje: glejte [Razlike v primerjavi z Macom](#differences-from-the-mac).

## Vprašanje in odgovor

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

`respond`, `stream_response` in metoda `call` orodja so `async`, tako kot v Applovem paketu. Zaženite jih z `asyncio.run`.

Če želite spremeniti način pisanja modela, posredujte možnosti:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` izbere primer uporabe (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) ali ohlapnejše varnostne omejitve (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Model posredujte seji z `fm.LanguageModelSession(model=model)`.

## Prikaz odgovora sproti med pisanjem

`stream_response` vrača odgovor, medtem ko ga model piše. Vsaka vrednost je celoten odgovor do tistega trenutka, ne le novi del:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Pretakanje vrača samo besedilo. Pritisnite Ctrl+C za zaustavitev: model se ustavi tudi v aplikaciji.

## Tipizirani odgovori z @generable

Odgovor opišite kot razred in model ga bo izpolnil. `fm.guide` pove, kaj je posamezno polje, in omeji njegove vrednosti:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` sprejme tudi `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` in `regex`. Brez razreda posredujte `schema=` (`fm.GenerationSchema`) ali `json_schema=` (slovar). Nato prejmete `fm.GeneratedContent`; polje preberete z `content.value(str, for_property="name")`.

## Orodja, ki jih model lahko pokliče

Orodje je funkcija v vašem skriptu, ki jo model pokliče med odgovarjanjem za stvari, ki jih ne more vedeti:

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

Če `call` sproži izjemo, model prejme "Tool error: " in sporočilo ter nadaljuje.

## Pogovor

Seja si zapomni, kaj je bilo rečeno, zato se lahko naslednje vprašanje navezuje na prejšnje:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Seja odgovarja na eno zahtevo naenkrat. Druga zahteva počaka, dokler se prva ne konča. Uporabite eno sejo na pogovor.

## Shranjevanje pogovora in nadaljevanje pozneje

`session.transcript` hrani celoten pogovor. Shranite ga kot JSON in pozneje iz njega začnite novo sejo:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Prepis, shranjen na Macu, prav tako deluje, in obratno.

## Celoten primer

Cove vključuje ta primer kot skript, ki ga lahko zaženete: izberite **File › Open Examples**, odprite mapo `cove-sdk` in nato `apple_foundation_models.py`. Postavi vprašanje, pretaka odgovor, ustvari tipiziran odgovor, pokliče orodje in shrani pogovor. Glejte [Primeri](examples.md).

## Razlike v primerjavi z Macom

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Namestitev | Vgrajeno | Vgrajeno. `pip install apple-fm-sdk` sporoči, da je že nameščen | `pip install apple-fm-sdk`, ki zgradi Applovo knjižnico Swift |
| Slike (`fm.ImageAttachment`) | Delujejo v iOS 27 | Sprožijo `fm.ImagePromptError` (tudi `NotImplementedError`), ki svetuje uporabo `python3` | Delujejo v macOS 27 |
| `model.variant` | V iOS 27 | Vedno `None` | Kot v Applovi dokumentaciji |
| `token_count` | iOS 26.4 ali novejši | iOS 26.4 ali novejši | Kot v Applovi dokumentaciji |
| Vse ostalo | Deluje | Deluje | Deluje |

»Vse ostalo« pomeni: `SystemLanguageModel` z `is_available`, `context_size` in `token_count`; `LanguageModelSession` z `respond` (besedilo, `generating=`, `schema=`, `json_schema=`, `options=`) in `stream_response`; prepise; orodja; `@fm.generable` in `fm.guide`; ter vse razrede napak. Če česa Cove ne zmore, sproži napako, ki to jasno pove. Nikoli se ne pretvarja, da deluje.

V `python3-linux` aplikacija zapre sejo, ki je nihče ni uporabil 10 minut, hkrati pa je lahko odprtih največ 16 sej. Uvoz kopije aplikacije Cove zunaj aplikacije Cove sproži `ImportError` in sporoči, naj na Macu zaženete `pip install apple-fm-sdk`.

## Napake

Napake so Applove, v obeh Pythonih. Vse so `fm.FoundationModelsError`; napake med odgovarjanjem modela so tudi `fm.GenerationError`:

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

Preostale: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` in `fm.InvalidGenerationSchemaError`.

Seja hrani `model.context_size` žetonov. `await model.token_count(prompt)` pove, koliko jih porabi poziv. Šteje tudi `instructions=`, shemo, seznam orodij ali prepis.

## Iz Node.js in terminala

`apple_fm_sdk` je na voljo samo za Python. Node.js in `cove call` dobita enake zmožnosti prek metod seje, na katerih temelji kopija v aplikaciji Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) in [close](reference/ai.md#ai.local.session.close), z [ai.local.countTokens](reference/ai.md#ai.local.countTokens) za žetone. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) vrne tudi `contextSize`.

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

Za eno samo vprašanje je [ai.local.generate](reference/ai.md#ai.local.generate) preprostejši.

## Ko gre kaj narobe

- **`is_available()` vrne `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: vklopite Apple Intelligence v Nastavitve › Apple Intelligence in Siri. `MODEL_NOT_READY`: model se še prenaša; napravo pustite povezano z omrežjem Wi-Fi in napajanjem ter poskusite pozneje. `DEVICE_NOT_ELIGIBLE`: ta naprava ne more poganjati modela ali pa je iOS starejši od različice 26.
- **V simulatorju.** Simulator nima modela. Uporabite pravi iPhone ali iPad.
- **`token_count` ne uspe.** Zahteva iOS 26.4 ali novejši. Posodobite iOS.
- **`ImagePromptError` v `python3-linux`.** Zaženite skript s `python3`, ki v iOS 27 podpira slike.
- **`ImportError` na Macu.** Kopija aplikacije Cove deluje samo v aplikaciji Cove. Na Macu zaženite `pip install apple-fm-sdk`, da pridobite Applov paket.

Več napak v preprostem jeziku: [Ko gre kaj narobe](troubleshooting.md).

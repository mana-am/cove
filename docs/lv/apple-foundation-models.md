# Apple Python pakotne (apple_fm_sdk)

`apple_fm_sdk` ir Apple oficiālā Python pakotne ierīcē esošajam modelim, kas nodrošina Apple Intelligence darbību. Uz Mac to instalē ar `pip install apple-fm-sdk`. Cove ir vienīgā vieta, kur tā darbojas uz iPhone un iPad. Tā ir iebūvēta, tāpēc `import apple_fm_sdk` darbojas bez jebkādas instalēšanas, un uz Mac rakstīts skripts lietotnē Cove darbojas bez izmaiņām.

Tā izmanto to pašu modeli kā [`cove.ai.local`](reference/ai.md#ai.local.generate). Vienam ātram jautājumam `cove.ai.local.generate` ir īsāks, un tas darbojas Python, Node un terminālī. Izmantojiet `apple_fm_sdk` sarunām, atbildēm, kas parādās rakstīšanas gaitā, rīkiem, ko modelis var izsaukt, tipizētām atbildēm un kodam, ko koplietojat ar Mac.

## Kas jums nepieciešams

- iOS 26 vai jaunāka versija iPhone vai iPad ierīcē, kas atbalsta Apple Intelligence.
- Ieslēgts Apple Intelligence sadaļā Iestatījumi › Apple Intelligence un Siri, un lejupielādēts modelis. Lejupielāde sākas, kad to ieslēdzat.
- Īsta ierīce. Simulatorā modeļa nav.
- `token_count` nepieciešama iOS 26.4 vai jaunāka versija.

Atļauja netiek prasīta. Viss darbojas ierīcē, bezsaistē un bez maksas.

Lietotnē Cove ir divi Python, un abos ir šī pakotne. Jūsu kods abos ir vienāds:

- `python3` terminālī un redaktora poga Run izmanto Cove Python (CPython 3.14 lietotnē). Tajā ir Apple oriģinālā pakotne bez izmaiņām.
- `python3-linux` ir Debian Python lietotnes Cove Linux vidē. Tajā ir Cove pakotnes kopija ar tiem pašiem nosaukumiem, argumentiem, rezultātiem un kļūdām. Dažas lietas atšķiras: skatiet [Atšķirības no Mac](#differences-from-the-mac).

## Jautājums un atbilde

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

`respond`, `stream_response` un rīka `call` ir `async`, tāpat kā Apple pakotnē. Palaidiet tos ar `asyncio.run`.

Lai mainītu, kā modelis raksta, padodiet opcijas:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` izvēlas lietošanas gadījumu (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) vai brīvākus ierobežojumus (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Nododiet modeli sesijai ar `fm.LanguageModelSession(model=model)`.

## Rādīt atbildi rakstīšanas gaitā

`stream_response` sniedz atbildi, kamēr modelis to raksta. Katra vērtība ir visa līdzšinējā atbilde, nevis tikai jaunā daļa:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Straumēšana sniedz tikai tekstu. Nospiediet Ctrl+C, lai apturētu: modelis apstājas arī lietotnē.

## Tipizētas atbildes ar @generable

Aprakstiet atbildi kā klasi, un modelis to aizpildīs. `fm.guide` norāda, kas ir katrs lauks, un ierobežo tā vērtības:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` pieņem arī `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` un `regex`. Bez klases padodiet `schema=` (`fm.GenerationSchema`) vai `json_schema=` (vārdnīcu). Tad saņemsiet `fm.GeneratedContent`; nolasiet lauku ar `content.value(str, for_property="name")`.

## Rīki, ko modelis var izsaukt

Rīks ir funkcija jūsu skriptā, ko modelis izsauc atbildēšanas laikā lietām, ko tas nevar zināt:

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

Ja `call` izmet izņēmumu, modelis saņem "Tool error: " un ziņojumu, un turpina darbu.

## Saruna

Sesija atceras iepriekš teikto, tāpēc nākamais jautājums var balstīties uz iepriekšējo:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Sesija atbild uz vienu pieprasījumu vienlaikus. Otrs pieprasījums gaida, līdz pirmais ir pabeigts. Izmantojiet vienu sesiju katrai sarunai.

## Saglabāt sarunu un turpināt to vēlāk

`session.transcript` satur visu sarunu. Saglabājiet to kā JSON un vēlāk sāciet no tā jaunu sesiju:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Darbojas arī uz Mac saglabāts transkripts un otrādi.

## Pilns piemērs

Lietotnē Cove tas ir pieejams kā palaižams skripts: izvēlieties **File › Open Examples**, atveriet mapi `cove-sdk` un pēc tam `apple_foundation_models.py`. Tas uzdod jautājumu, straumē atbildi, izveido tipizētu atbildi, izsauc rīku un saglabā sarunu. Skatiet [Piemēri](examples.md).

## Atšķirības no Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Instalēšana | Iebūvēts | Iebūvēts. `pip install apple-fm-sdk` ziņo, ka jau ir instalēts | `pip install apple-fm-sdk`, kas uzbūvē Apple Swift bibliotēku |
| Attēli (`fm.ImageAttachment`) | Darbojas uz iOS 27 | Izmet `fm.ImagePromptError` (arī `NotImplementedError`), kas iesaka izmantot `python3` | Darbojas uz macOS 27 |
| `model.variant` | Uz iOS 27 | Vienmēr `None` | Kā Apple dokumentācijā |
| `token_count` | iOS 26.4 vai jaunāka versija | iOS 26.4 vai jaunāka versija | Kā Apple dokumentācijā |
| Viss pārējais | Darbojas | Darbojas | Darbojas |

"Viss pārējais" nozīmē: `SystemLanguageModel` ar `is_available`, `context_size` un `token_count`; `LanguageModelSession` ar `respond` (teksts, `generating=`, `schema=`, `json_schema=`, `options=`) un `stream_response`; transkripti; rīki; `@fm.generable` un `fm.guide`; kā arī visas kļūdu klases. Viss, ko Cove nevar izdarīt, izmet kļūdu, kas par to paziņo. Tā nekad neizliekas, ka darbojas.

`python3-linux` vidē lietotne aizver sesiju, ko neviens nav izmantojis 10 minūtes, un vienlaikus var būt atvērtas ne vairāk kā 16 sesijas. Cove kopijas importēšana ārpus Cove izmet `ImportError` un iesaka uz Mac palaist `pip install apple-fm-sdk`.

## Kļūdas

Abos Python ir Apple kļūdas. Visas tās ir `fm.FoundationModelsError`; kļūdas modeļa atbildēšanas laikā ir arī `fm.GenerationError`:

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

Pārējās: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` un `fm.InvalidGenerationSchemaError`.

Sesijā ietilpst `model.context_size` marķieri. `await model.token_count(prompt)` parāda, cik daudz aizņem uzvedne. Tas saskaita arī `instructions=`, shēmu, rīku sarakstu vai transkriptu.

## No Node un termināļa

`apple_fm_sdk` ir tikai Python valodai. Node un `cove call` iegūst tās pašas iespējas no sesijas metodēm, uz kurām balstīta Cove kopija: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) un [close](reference/ai.md#ai.local.session.close), kā arī [ai.local.countTokens](reference/ai.md#ai.local.countTokens) marķieriem. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) sniedz arī `contextSize`.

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

Vienam jautājumam vienkāršāks ir [ai.local.generate](reference/ai.md#ai.local.generate).

## Ja kaut kas noiet greizi

- **`is_available()` atgriež `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: ieslēdziet Apple Intelligence sadaļā Iestatījumi › Apple Intelligence un Siri. `MODEL_NOT_READY`: modelis joprojām tiek lejupielādēts; turiet ierīci pie Wi-Fi un barošanas un mēģiniet vēlāk. `DEVICE_NOT_ELIGIBLE`: šī ierīce nevar darbināt modeli, vai iOS versija ir vecāka par 26.
- **Simulatorā.** Simulatorā modeļa nav. Izmantojiet īstu iPhone vai iPad.
- **`token_count` neizdodas.** Nepieciešama iOS 26.4 vai jaunāka versija. Atjauniniet iOS.
- **`ImagePromptError` vidē `python3-linux`.** Palaidiet skriptu ar `python3`, kas pieņem attēlus uz iOS 27.
- **`ImportError` uz Mac.** Cove kopija darbojas tikai lietotnē Cove. Uz Mac palaidiet `pip install apple-fm-sdk`, lai iegūtu Apple pakotni.

Vairāk kļūdu vienkāršiem vārdiem: [Ja kaut kas noiet greizi](troubleshooting.md).

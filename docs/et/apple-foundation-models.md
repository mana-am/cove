# Apple'i Pythoni pakett (apple_fm_sdk)

`apple_fm_sdk` on Apple'i ametlik Pythoni pakett selle seadmesisesele mudelile – mudelile, mis toetab Apple Intelligence'i. Macis installid selle käsuga `pip install apple-fm-sdk`. Cove on ainus koht, kus see töötab iPhone'is ja iPadis. See on sisse ehitatud, nii et `import apple_fm_sdk` töötab ilma midagi installimata ja Macis kirjutatud skript töötab Cove'is muutmata kujul.

See kasutab sama mudelit nagu [`cove.ai.local`](reference/ai.md#ai.local.generate). Ühe kiire küsimuse jaoks on `cove.ai.local.generate` lühem ning see töötab Pythonis, Node'is ja terminalis. Kasuta paketti `apple_fm_sdk` vestluste, kirjutamise ajal ilmuvate vastuste, mudeli kutsutavate tööriistade, tüübiga vastuste ja Maciga jagatava koodi jaoks.

## Mida sul vaja on

- iOS 26 või uuem iPhone'is või iPadis, mis toetab Apple Intelligence'i.
- Apple Intelligence on sisse lülitatud jaotises Seaded › Apple Intelligence ja Siri ning mudel on alla laaditud. Allalaadimine algab selle sisselülitamisel.
- Päris seade. Simulaatoris seda mudelit ei ole.
- `token_count` vajab iOS 26.4 või uuemat versiooni.

Ühtegi luba ei küsita. Kõik töötab seadmes, võrguühenduseta ja tasuta.

Cove'il on kaks Pythonit ja mõlemas on see pakett olemas. Sinu kood on mõlemas sama:

- `python3` terminalis ja redaktori nupp Run kasutavad Cove Pythonit (CPython 3.14 rakenduse sees). Selles on Apple'i enda pakett muutmata kujul.
- `python3-linux` on Debiani Python Cove'i Linuxis. Selles on Cove'i koopia paketist samade nimede, argumentide, tulemuste ja vigadega. Mõned asjad erinevad: vaata [Erinevused Macist](#differences-from-the-mac).

## Küsimus ja vastus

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

`respond`, `stream_response` ja tööriista `call` on `async`, nagu Apple'i paketis. Käivita neid käsuga `asyncio.run`.

Mudeli kirjutamisstiili muutmiseks anna kaasa valikud:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` valib kasutusjuhu (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) või leebemad piirangud (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Anna mudel seansile käsuga `fm.LanguageModelSession(model=model)`.

## Kuva vastus kirjutamise ajal

`stream_response` annab vastuse sel ajal, kui mudel seda kirjutab. Iga väärtus on kogu senine vastus, mitte ainult uus osa:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Voogedastus annab ainult teksti. Peatamiseks vajuta Ctrl+C: mudel peatub ka rakenduses.

## Tüübiga vastused funktsiooniga @generable

Kirjelda vastust klassina ja mudel täidab selle. `fm.guide` ütleb, mis iga väli on, ja piirab selle väärtusi:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` aktsepteerib ka parameetreid `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` ja `regex`. Ilma klassita anna kaasa `schema=` (`fm.GenerationSchema`) või `json_schema=` (sõnastik). Seejärel saad objekti `fm.GeneratedContent`; loe välja käsuga `content.value(str, for_property="name")`.

## Tööriistad, mida mudel saab kutsuda

Tööriist on sinu skriptis olev funktsioon, mida mudel kutsub vastamise ajal asjade jaoks, mida ta ei saa teada:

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

Kui `call` viskab erindi, saab mudel teate "Tool error: " koos sõnumiga ja jätkab.

## Vestlus

Seanss mäletab öeldut, nii et järgmine küsimus saab tugineda eelmisele:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Seanss vastab ühele päringule korraga. Teine päring ootab, kuni esimene on lõppenud. Kasuta iga vestluse jaoks eraldi seanssi.

## Salvesta vestlus ja jätka seda hiljem

`session.transcript` hoiab kogu vestlust. Salvesta see JSON-ina ja alusta sellest hiljem uut seanssi:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Macis salvestatud transkriptsioon töötab samuti ja vastupidi.

## Kogu näide

Cove'iga on see kaasas käivitatava skriptina: vali **File › Open Examples**, ava kaust `cove-sdk` ja seejärel `apple_foundation_models.py`. See esitab küsimuse, voogedastab vastuse, loob tüübiga vastuse, kutsub tööriista ja salvestab vestluse. Vaata [Näited](examples.md).

## Erinevused Macist

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Installimine | Sisse ehitatud | Sisse ehitatud. `pip install apple-fm-sdk` ütleb, et see on juba installitud | `pip install apple-fm-sdk`, mis ehitab Apple'i Swifti teegi |
| Pildid (`fm.ImageAttachment`) | Töötab operatsioonisüsteemis iOS 27 | Viskab erindi `fm.ImagePromptError` (ka `NotImplementedError`), mis käsib kasutada käsku `python3` | Töötab operatsioonisüsteemis macOS 27 |
| `model.variant` | Operatsioonisüsteemis iOS 27 | Alati `None` | Nagu Apple'i dokumentatsioonis |
| `token_count` | iOS 26.4 või uuem | iOS 26.4 või uuem | Nagu Apple'i dokumentatsioonis |
| Kõik muu | Töötab | Töötab | Töötab |

"Kõik muu" tähendab: `SystemLanguageModel` koos meetoditega `is_available`, `context_size` ja `token_count`; `LanguageModelSession` koos meetoditega `respond` (tekst, `generating=`, `schema=`, `json_schema=`, `options=`) ja `stream_response`; transkriptsioonid; tööriistad; `@fm.generable` ja `fm.guide`; ning kõik veaklassid. Kui midagi ei saa Cove'is teha, visatakse sellekohane viga. See ei teeskle kunagi töötamist.

Keskkonnas `python3-linux` sulgeb rakendus seansi, mida keegi pole 10 minutit kasutanud, ja korraga saab avatud olla kuni 16 seanssi. Cove'i koopia importimine väljaspool Cove'i viskab erindi `ImportError` ja käsib Macis käivitada `pip install apple-fm-sdk`.

## Vead

Vead on Apple'i omad mõlemas Pythonis. Kõik need on `fm.FoundationModelsError`; mudeli vastamise ajal tekkivad vead on ka `fm.GenerationError`:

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

Teised vead: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` ja `fm.InvalidGenerationSchemaError`.

Seanss mahutab `model.context_size` tokenit. `await model.token_count(prompt)` ütleb, mitu tokenit viip võtab. See loeb ka parameetrit `instructions=`, skeemi, tööriistade loendit või transkriptsiooni.

## Node'ist ja terminalist

`apple_fm_sdk` on ainult Pythoni jaoks. Node ja `cove call` saavad samad funktsioonid seansimeetoditest, millele Cove'i koopia tugineb: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) ja [close](reference/ai.md#ai.local.session.close), ning tokenite jaoks [ai.local.countTokens](reference/ai.md#ai.local.countTokens). [ai.local.getStatus](reference/ai.md#ai.local.getStatus) annab ka väärtuse `contextSize`.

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

Ühe küsimuse jaoks on [ai.local.generate](reference/ai.md#ai.local.generate) lihtsam.

## Kui midagi läheb valesti

- **`is_available()` tagastab `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: lülita Apple Intelligence sisse jaotises Seaded › Apple Intelligence ja Siri. `MODEL_NOT_READY`: mudel laadib veel alla; hoia seade Wi-Fi ja toitega ühendatuna ning proovi hiljem uuesti. `DEVICE_NOT_ELIGIBLE`: see seade ei saa mudelit käitada või iOS on vanem kui 26.
- **Simulaatoris.** Simulaatoris seda mudelit ei ole. Kasuta päris iPhone'i või iPadi.
- **`token_count` ebaõnnestub.** See vajab iOS 26.4 või uuemat versiooni. Uuenda iOS-i.
- **`ImagePromptError` keskkonnas `python3-linux`.** Käivita skript käsuga `python3`, mis toetab pilte operatsioonisüsteemis iOS 27.
- **`ImportError` Macis.** Cove'i koopia töötab ainult Cove'is. Macis käivita Apple'i paketi saamiseks `pip install apple-fm-sdk`.

Rohkem vigu lihtsas keeles: [Kui midagi läheb valesti](troubleshooting.md).

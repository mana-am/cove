# Python-pakki Apple (apple_fm_sdk)

`apple_fm_sdk` er opinberi Python-pakki Apple fyrir staðbundna líkanið, líkanið á bak við Apple Intelligence. Á Mac seturðu hann upp með `pip install apple-fm-sdk`. Cove er eini staðurinn þar sem hann keyrir á iPhone og iPad. Hann er innbyggður, svo `import apple_fm_sdk` virkar án þess að setja neitt upp, og skrifta sem þú skrifaðir á Mac keyrir óbreytt í Cove.

Hann notar sama líkan og [`cove.ai.local`](reference/ai.md#ai.local.generate). Fyrir eina stutta spurningu er `cove.ai.local.generate` styttri og virkar í Python, Node og flugstöðinni. Notaðu `apple_fm_sdk` fyrir samtöl, svör sem birtast jafnóðum og þau eru skrifuð, verkfæri sem líkanið getur kallað í, týpuð svör og kóða sem þú deilir með Mac.

## Það sem þú þarft

- iOS 26 eða nýrra, á iPhone eða iPad sem styður Apple Intelligence.
- Kveikt á Apple Intelligence í Stillingar › Apple Intelligence og Siri og líkanið sótt. Niðurhalið hefst þegar þú kveikir á því.
- Raunverulegt tæki. Hermirinn er ekki með líkanið.
- `token_count` þarf iOS 26.4 eða nýrra.

Engin heimild er beðin um. Allt keyrir á tækinu, án nettengingar og ókeypis.

Cove er með tvö Python og bæði eru með pakkann. Kóðinn þinn er sá sami í báðum:

- `python3` í flugstöðinni, og Keyra-hnappurinn í ritlinum, nota Cove Python (CPython 3.14 inni í appinu). Þar er eigin pakki Apple óbreyttur.
- `python3-linux` er Python í Debian í Linux-umhverfi Cove. Þar er afrit Cove af pakkanum, með sömu nöfnum, breytum, niðurstöðum og villum. Nokkrir hlutir eru öðruvísi: sjá [Munur frá Mac](#differences-from-the-mac).

## Spurning og svar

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

`respond`, `stream_response` og `call` í verkfæri eru `async`, eins og í pakka Apple. Keyrðu þau með `asyncio.run`.

Til að breyta því hvernig líkanið skrifar skaltu senda inn valkosti:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` velur notkunartilvik (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) eða rýmri skorður (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Gefðu lotunni líkanið með `fm.LanguageModelSession(model=model)`.

## Sýna svarið jafnóðum og það er skrifað

`stream_response` gefur svarið á meðan líkanið skrifar það. Hvert gildi er allt svarið hingað til, ekki bara nýi hlutinn:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Streymi gefur aðeins texta. Ýttu á Ctrl+C til að stöðva: líkanið stöðvast líka í appinu.

## Týpuð svör með @generable

Lýstu svarinu sem klasa og líkanið fyllir hann út. `fm.guide` segir hvað hver reitur er og takmarkar gildi hans:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` tekur líka við `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` og `regex`. Án klasa skaltu senda `schema=` (`fm.GenerationSchema`) eða `json_schema=` (dict). Þá færðu `fm.GeneratedContent`; lestu reit með `content.value(str, for_property="name")`.

## Verkfæri sem líkanið getur kallað í

Verkfæri er fall í skriftunni þinni sem líkanið kallar í á meðan það svarar, fyrir hluti sem það getur ekki vitað:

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

Ef `call` kastar villu fær líkanið „Tool error: “ og skilaboðin og heldur áfram.

## Samtal

Lota man hvað var sagt, svo næsta spurning getur byggt á þeirri síðustu:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Lota svarar einni beiðni í einu. Önnur beiðni bíður þar til þeirri fyrstu er lokið. Notaðu eina lotu fyrir hvert samtal.

## Vista samtal og halda áfram síðar

`session.transcript` geymir allt samtalið. Vistaðu það sem JSON og ræstu nýja lotu út frá því síðar:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Endurrit sem vistað er á Mac virkar líka, og öfugt.

## Dæmið í heild

Cove fylgir þetta sem skrifta sem þú getur keyrt: veldu **File › Open Examples**, opnaðu möppuna `cove-sdk` og síðan `apple_foundation_models.py`. Hún spyr spurningar, streymir svari, býr til týpað svar, kallar í verkfæri og vistar samtalið. Sjá [Dæmi](examples.md).

## Munur frá Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Uppsetning | Innbyggt | Innbyggt. `pip install apple-fm-sdk` segir að hann sé þegar uppsettur | `pip install apple-fm-sdk`, sem byggir Swift-safn Apple |
| Myndir (`fm.ImageAttachment`) | Virka í iOS 27 | Kasta `fm.ImagePromptError` (einnig `NotImplementedError`) sem segir að nota eigi `python3` | Virka í macOS 27 |
| `model.variant` | Í iOS 27 | Alltaf `None` | Eins og í skjölun Apple |
| `token_count` | iOS 26.4 eða nýrra | iOS 26.4 eða nýrra | Eins og í skjölun Apple |
| Allt annað | Virkar | Virkar | Virkar |

„Allt annað“ þýðir: `SystemLanguageModel` með `is_available`, `context_size` og `token_count`; `LanguageModelSession` með `respond` (texta, `generating=`, `schema=`, `json_schema=`, `options=`) og `stream_response`; endurrit; verkfæri; `@fm.generable` og `fm.guide`; og alla villuklasa. Eitthvað sem Cove getur ekki gert kastar villu sem segir svo. Það þykist aldrei virka.

Í `python3-linux` lokar appið lotu sem enginn hefur notað í 10 mínútur, og að hámarki eru 16 lotur opnar í einu. Að flytja inn afrit Cove utan Cove kastar `ImportError` og segir að keyra eigi `pip install apple-fm-sdk` á Mac.

## Villur

Villurnar eru frá Apple, í báðum Python-útgáfunum. Allar eru þær `fm.FoundationModelsError`; villur á meðan líkanið svarar eru einnig `fm.GenerationError`:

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

Hinar: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` og `fm.InvalidGenerationSchemaError`.

Lota geymir `model.context_size` tóka. `await model.token_count(prompt)` segir hversu marga tóka kvaðning tekur. Það telur líka `instructions=`, skema, lista yfir verkfæri eða endurrit.

## Úr Node og flugstöðinni

`apple_fm_sdk` er eingöngu fyrir Python. Node og `cove call` fá sömu eiginleika frá lotuaðferðunum sem afrit Cove byggir á: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) og [close](reference/ai.md#ai.local.session.close), með [ai.local.countTokens](reference/ai.md#ai.local.countTokens) fyrir tóka. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) gefur einnig `contextSize`.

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

Fyrir eina spurningu er [ai.local.generate](reference/ai.md#ai.local.generate) einfaldara.

## Þegar eitthvað fer úrskeiðis

- **`is_available()` skilar `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: kveiktu á Apple Intelligence í Stillingar › Apple Intelligence og Siri. `MODEL_NOT_READY`: líkanið er enn í niðurhali; hafðu tækið tengt við Wi-Fi og rafmagn og reyndu aftur síðar. `DEVICE_NOT_ELIGIBLE`: þetta tæki getur ekki keyrt líkanið, eða iOS er eldra en 26.
- **Í herminum.** Hermirinn er ekki með líkanið. Notaðu raunverulegan iPhone eða iPad.
- **`token_count` bregst.** Það þarf iOS 26.4 eða nýrra. Uppfærðu iOS.
- **`ImagePromptError` í `python3-linux`.** Keyrðu skriftuna með `python3`, sem tekur við myndum í iOS 27.
- **`ImportError` á Mac.** Afrit Cove virkar aðeins í Cove. Á Mac skaltu keyra `pip install apple-fm-sdk` til að ná í pakka Apple.

Fleiri villur á mannamáli: [Þegar eitthvað fer úrskeiðis](troubleshooting.md).

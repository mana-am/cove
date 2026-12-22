# Apple-ren Python paketea (apple_fm_sdk)

`apple_fm_sdk` Apple-ren gailuko eredurako Python pakete ofiziala da, Apple Intelligence-ren atzean dagoen eredua. Mac-en `pip install apple-fm-sdk` bidez instalatzen da. Cove da iPhone eta iPad-en exekutatzen den leku bakarra. Barnean dator, beraz, `import apple_fm_sdk` ezer instalatu gabe dabil, eta Mac-en idatzitako script bat aldaketarik gabe dabil Cove-n.

[`cove.ai.local`](reference/ai.md#ai.local.generate)-ren eredu bera erabiltzen du. Galdera azkar baterako, `cove.ai.local.generate` laburragoa da, eta Python, Node eta terminalean dabil. Erabili `apple_fm_sdk` elkarrizketetarako, idatzi ahala agertzen diren erantzunetarako, ereduak dei ditzakeen tresnetarako, motadun erantzunetarako eta Mac batekin partekatzen duzun koderako.

## Zer behar duzu

- iOS 26 edo berriagoa, Apple Intelligence onartzen duen iPhone edo iPad batean.
- Apple Intelligence aktibatuta Ezarpenak › Apple Intelligence eta Siri atalean, eta eredua deskargatuta. Deskarga aktibatzean hasten da.
- Benetako gailu bat. Simulagailuak ez du eredua.
- `token_count`-ek iOS 26.4 edo berriagoa behar du.

Ez da baimenik eskatzen. Dena gailuan exekutatzen da, konexiorik gabe eta doan.

Cove-k bi Python ditu, eta biek dute paketea. Zure kodea berdina da bietan:

- Terminaleko `python3`-k, eta editoreko Exekutatu botoiak, Cove Python erabiltzen dute (CPython 3.14 aplikazioaren barruan). Apple-ren pakete bera du, aldaketarik gabe.
- `python3-linux` Debian-en Python da Cove-ren Linux-en. Paketearen Cove-ren kopia du, izen, argumentu, emaitza eta errore berekin. Gauza gutxi batzuk desberdinak dira: ikusi [Mac-arekiko desberdintasunak](#differences-from-the-mac).

## Galdera bat eta erantzun bat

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

`respond`, `stream_response` eta tresna baten `call` `async` dira, Apple-ren paketean bezala. Exekutatu `asyncio.run` bidez.

Ereduak nola idazten duen aldatzeko, pasa aukerak:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)`-ek erabilera-kasu bat (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) edo muga lasaiagoak (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) hautatzen ditu. Eman eredua saioari `fm.LanguageModelSession(model=model)` bidez.

## Erakutsi erantzuna idatzi ahala

`stream_response`-k erantzuna ematen du ereduak idazten duen bitartean. Balio bakoitza ordura arteko erantzun osoa da, ez zati berria bakarrik:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Streaming-ak testua bakarrik ematen du. Sakatu Ctrl+C gelditzeko: eredua aplikazioan ere gelditzen da.

## Motadun erantzunak @generable-rekin

Deskribatu erantzuna klase gisa, eta ereduak betetzen du. `fm.guide`-k eremu bakoitza zer den esaten du eta bere balioak mugatzen ditu:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide`-k `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` eta `regex` ere hartzen ditu. Klase bat gabe, pasa `schema=` (`fm.GenerationSchema` bat) edo `json_schema=` (hiztegi bat). Orduan `fm.GeneratedContent` bat lortzen duzu; irakurri eremu bat `content.value(str, for_property="name")` bidez.

## Ereduak dei ditzakeen tresnak

Tresna zure scripteko funtzio bat da, ereduak erantzuten duen bitartean deitzen duena, jakin ezin dituen gauzetarako:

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

`call`-ek salbuespen bat jaurtitzen badu, ereduak "Tool error: " eta mezua jasotzen ditu, eta aurrera jarraitzen du.

## Elkarrizketa bat

Saio batek esandakoa gogoratzen du, beraz, hurrengo galdera aurrekoan oinarritu daiteke:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Saio batek eskaera bat erantzuten du aldi berean. Bigarren eskaera batek lehenengoa amaitu arte itxaroten du. Erabili saio bat elkarrizketa bakoitzeko.

## Gorde elkarrizketa bat eta jarraitu geroago

`session.transcript`-ek elkarrizketa osoa gordetzen du. Gorde JSON gisa, eta hasi saio berri bat hortik geroago:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac batean gordetako transkripzio batek ere balio du, eta alderantziz.

## Adibide osoa

Cove-k hau exekuta dezakezun script gisa dakar: aukeratu **Fitxategia › Ireki adibideak**, ireki `cove-sdk` karpeta eta gero `apple_foundation_models.py`. Galdera bat egiten du, erantzun bat stream bidez ematen du, motadun erantzun bat sortzen du, tresna bat deitzen du eta elkarrizketa gordetzen du. Ikusi [Adibideak](examples.md).

## Mac-arekiko desberdintasunak

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Instalazioa | Barnean | Barnean. `pip install apple-fm-sdk`-k dagoeneko instalatuta dagoela dio | `pip install apple-fm-sdk`, Apple-ren Swift liburutegia eraikitzen duena |
| Irudiak (`fm.ImageAttachment`) | iOS 27-n dabiltza | `fm.ImagePromptError` jaurtitzen dute (`NotImplementedError` ere bada) `python3` erabiltzeko esanez | macOS 27-n dabiltza |
| `model.variant` | iOS 27-n | Beti `None` | Apple-ren dokumentazioan bezala |
| `token_count` | iOS 26.4 edo berriagoa | iOS 26.4 edo berriagoa | Apple-ren dokumentazioan bezala |
| Gainerako guztia | Dabil | Dabil | Dabil |

"Gainerako guztia"-k esan nahi du: `SystemLanguageModel` `is_available`, `context_size` eta `token_count`-ekin; `LanguageModelSession` `respond` (testua, `generating=`, `schema=`, `json_schema=`, `options=`) eta `stream_response`-rekin; transkripzioak; tresnak; `@fm.generable` eta `fm.guide`; eta errore-klase guztiak. Cove-k egin ezin duen zerbaitek hala dioen errore bat jaurtitzen du. Ez du inoiz funtzionatzen duenik itxuratzen.

`python3-linux`-en, aplikazioak inork 10 minutuz erabili ez duen saio bat ixten du, eta gehienez 16 saio daude irekita aldi berean. Cove-ren kopia Cove-tik kanpo inportatzeak `ImportError` jaurtitzen du eta Mac batean `pip install apple-fm-sdk` egiteko esaten du.

## Erroreak

Erroreak Apple-renak dira, bi Python-etan. Guztiak `fm.FoundationModelsError` dira; ereduak erantzuten duen bitarteko erroreak `fm.GenerationError` ere badira:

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

Besteak: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` eta `fm.InvalidGenerationSchemaError`.

Saio batek `model.context_size` token gordetzen ditu. `await model.token_count(prompt)`-ek gonbita batek zenbat hartzen dituen esaten du. `instructions=`, eskema bat, tresna-zerrenda bat edo transkripzio bat ere zenbatzen ditu.

## Node-tik eta terminaletik

`apple_fm_sdk` Python-erako bakarrik da. Node-k eta `cove call`-ek ezaugarri berberak lortzen dituzte Cove-ren kopia oinarritzen den saio-metodoetatik: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) eta [close](reference/ai.md#ai.local.session.close), [ai.local.countTokens](reference/ai.md#ai.local.countTokens)-ekin tokenetarako. [ai.local.getStatus](reference/ai.md#ai.local.getStatus)-ek `contextSize` ere ematen du.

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

Galdera baterako, [ai.local.generate](reference/ai.md#ai.local.generate) sinpleagoa da.

## Zerbait gaizki doanean

- **`is_available()`-k `(False, reason)` itzultzen du.** `APPLE_INTELLIGENCE_NOT_ENABLED`: aktibatu Apple Intelligence Ezarpenak › Apple Intelligence eta Siri atalean. `MODEL_NOT_READY`: eredua oraindik deskargatzen ari da; mantendu gailua Wi-Fi-ra eta korrontera konektatuta, eta saiatu berriro geroago. `DEVICE_NOT_ELIGIBLE`: gailu honek ezin du eredua exekutatu, edo iOS 26 baino zaharragoa da.
- **Simulagailuan.** Simulagailuak ez du eredua. Erabili benetako iPhone edo iPad bat.
- **`token_count`-ek huts egiten du.** iOS 26.4 edo berriagoa behar du. Eguneratu iOS.
- **`ImagePromptError` `python3-linux`-en.** Exekutatu scripta `python3`-rekin, iOS 27-n irudiak hartzen baititu.
- **`ImportError` Mac batean.** Cove-ren kopia Cove-n bakarrik dabil. Mac batean, exekutatu `pip install apple-fm-sdk` Apple-ren paketea lortzeko.

Errore gehiago hitz arruntetan: [Zerbait gaizki doanean](troubleshooting.md).

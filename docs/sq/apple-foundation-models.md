# Paketa e Apple në Python (apple_fm_sdk)

`apple_fm_sdk` është paketa zyrtare e Apple në Python për modelin e saj në pajisje, modelin pas Apple Intelligence. Në një Mac e instaloni me `pip install apple-fm-sdk`. Cove është vendi i vetëm ku ajo funksionon në iPhone dhe iPad. Është e integruar, kështu që `import apple_fm_sdk` funksionon pa instaluar asgjë, dhe një skript që keni shkruar në Mac funksionon në Cove pa ndryshime.

Ajo përdor të njëjtin model si [`cove.ai.local`](reference/ai.md#ai.local.generate). Për një pyetje të shpejtë, `cove.ai.local.generate` është më e shkurtër dhe funksionon në Python, Node dhe terminal. Përdorni `apple_fm_sdk` për biseda, përgjigje që shfaqen ndërsa shkruhen, mjete që modeli mund t'i thërrasë, përgjigje të tipizuara dhe kod që e ndani me një Mac.

## Çfarë ju nevojitet

- iOS 26 ose më i ri, në një iPhone ose iPad që mbështet Apple Intelligence.
- Apple Intelligence i aktivizuar te Settings › Apple Intelligence & Siri, dhe modeli i shkarkuar. Shkarkimi fillon kur e aktivizoni.
- Një pajisje reale. Simulatori nuk e ka modelin.
- `token_count` kërkon iOS 26.4 ose më të ri.

Nuk kërkohet asnjë leje. Gjithçka ekzekutohet në pajisje, jashtë linje dhe falas.

Cove ka dy Python, dhe të dy e kanë paketën. Kodi juaj është i njëjtë në të dy:

- `python3` në terminal dhe butoni Run i editorit përdorin Cove Python (CPython 3.14 brenda aplikacionit). Ai ka paketën e vet të Apple, të pandryshuar.
- `python3-linux` është Python i Debian në Linux të Cove. Ai ka kopjen e Cove të paketës, me të njëjtat emra, argumente, rezultate dhe gabime. Disa gjëra ndryshojnë: shihni [Ndryshimet nga Mac](#differences-from-the-mac).

## Një pyetje dhe një përgjigje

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

`respond`, `stream_response` dhe `call` i një mjeti janë `async`, si në paketën e Apple. Ekzekutojini me `asyncio.run`.

Për të ndryshuar mënyrën se si shkruan modeli, kaloni opsione:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` zgjedh një rast përdorimi (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) ose kufizime më të buta (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Jepjani modelin sesionit me `fm.LanguageModelSession(model=model)`.

## Shfaqni përgjigjen ndërsa shkruhet

`stream_response` e jep përgjigjen ndërsa modeli e shkruan atë. Çdo vlerë është e gjithë përgjigjja deri tani, jo vetëm pjesa e re:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Transmetimi jep vetëm tekst. Shtypni Ctrl+C për të ndaluar: modeli ndalon edhe në aplikacion.

## Përgjigje të tipizuara me @generable

Përshkruajeni përgjigjen si një klasë, dhe modeli e plotëson atë. `fm.guide` tregon se çfarë është secila fushë dhe kufizon vlerat e saj:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` pranon gjithashtu `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` dhe `regex`. Pa një klasë, kaloni `schema=` (një `fm.GenerationSchema`) ose `json_schema=` (një dict). Pastaj merrni një `fm.GeneratedContent`; lexoni një fushë me `content.value(str, for_property="name")`.

## Mjete që modeli mund t'i thërrasë

Një mjet është një funksion në skriptin tuaj që modeli e thërret ndërsa përgjigjet, për gjëra që nuk mund t'i dijë:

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

Nëse `call` ngre një përjashtim, modeli merr "Tool error: " dhe mesazhin, dhe vazhdon.

## Një bisedë

Një sesion mban mend çfarë u tha, kështu që pyetja tjetër mund të bazohet te e fundit:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Një sesion përgjigjet një kërkese në të njëjtën kohë. Kërkesa e dytë pret derisa e para të përfundojë. Përdorni një sesion për bisedë.

## Ruani një bisedë dhe vazhdojeni më vonë

`session.transcript` ruan të gjithë bisedën. Ruajeni si JSON, dhe filloni një sesion të ri prej saj më vonë:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Një transkript i ruajtur në një Mac funksionon gjithashtu, dhe anasjelltas.

## Shembulli i plotë

Cove vjen me këtë si një skript që mund ta ekzekutoni: zgjidhni **File › Open Examples**, hapni dosjen `cove-sdk` dhe pastaj `apple_foundation_models.py`. Ai bën një pyetje, transmeton një përgjigje, krijon një përgjigje të tipizuar, thërret një mjet dhe ruan bisedën. Shihni [Shembujt](examples.md).

## Ndryshimet nga Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Instalimi | I integruar | I integruar. `pip install apple-fm-sdk` thotë se është tashmë i instaluar | `pip install apple-fm-sdk`, i cili ndërton bibliotekën Swift të Apple |
| Imazhet (`fm.ImageAttachment`) | Funksionojnë në iOS 27 | Ngrenë `fm.ImagePromptError` (gjithashtu një `NotImplementedError`) që thotë të përdorni `python3` | Funksionojnë në macOS 27 |
| `model.variant` | Në iOS 27 | Gjithmonë `None` | Si në dokumentacionin e Apple |
| `token_count` | iOS 26.4 ose më i ri | iOS 26.4 ose më i ri | Si në dokumentacionin e Apple |
| Gjithçka tjetër | Funksionon | Funksionon | Funksionon |

"Gjithçka tjetër" do të thotë: `SystemLanguageModel` me `is_available`, `context_size` dhe `token_count`; `LanguageModelSession` me `respond` (tekst, `generating=`, `schema=`, `json_schema=`, `options=`) dhe `stream_response`; transkriptet; mjetet; `@fm.generable` dhe `fm.guide`; dhe çdo klasë gabimi. Diçka që Cove nuk mund ta bëjë ngre një gabim që e thotë këtë. Nuk shtiret kurrë sikur funksionon.

Në `python3-linux`, aplikacioni mbyll një sesion që askush nuk e ka përdorur për 10 minuta, dhe më së shumti 16 sesione janë të hapura në të njëjtën kohë. Importimi i kopjes së Cove jashtë Cove ngre `ImportError` dhe thotë të ekzekutoni `pip install apple-fm-sdk` në një Mac.

## Gabimet

Gabimet janë të Apple, në të dy Python-ët. Të gjitha janë `fm.FoundationModelsError`; gabimet ndërsa modeli përgjigjet janë gjithashtu `fm.GenerationError`:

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

Të tjerat: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` dhe `fm.InvalidGenerationSchemaError`.

Një sesion mban `model.context_size` tokenë. `await model.token_count(prompt)` tregon sa merr një prompt. Ai numëron gjithashtu `instructions=`, një skemë, një listë mjetesh ose një transkript.

## Nga Node dhe terminali

`apple_fm_sdk` është vetëm për Python. Node dhe `cove call` marrin të njëjtat veçori nga metodat e sesionit mbi të cilat është ndërtuar kopja e Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) dhe [close](reference/ai.md#ai.local.session.close), me [ai.local.countTokens](reference/ai.md#ai.local.countTokens) për tokenët. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) jep gjithashtu `contextSize`.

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

Për një pyetje, [ai.local.generate](reference/ai.md#ai.local.generate) është më e thjeshtë.

## Kur diçka shkon keq

- **`is_available()` kthen `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: aktivizoni Apple Intelligence te Settings › Apple Intelligence & Siri. `MODEL_NOT_READY`: modeli është ende duke u shkarkuar; mbajeni pajisjen në Wi-Fi dhe në karikim, dhe provoni përsëri më vonë. `DEVICE_NOT_ELIGIBLE`: kjo pajisje nuk mund ta ekzekutojë modelin, ose iOS është më i vjetër se 26.
- **Në simulator.** Simulatori nuk e ka modelin. Përdorni një iPhone ose iPad real.
- **`token_count` dështon.** Kërkon iOS 26.4 ose më të ri. Përditësoni iOS.
- **`ImagePromptError` në `python3-linux`.** Ekzekutoni skriptin me `python3`, i cili pranon imazhe në iOS 27.
- **`ImportError` në një Mac.** Kopja e Cove funksionon vetëm në Cove. Në një Mac, ekzekutoni `pip install apple-fm-sdk` për të marrë paketën e Apple.

Më shumë gabime me fjalë të thjeshta: [Kur diçka shkon keq](troubleshooting.md).

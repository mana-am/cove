# Pecyn Python Apple (apple_fm_sdk)

`apple_fm_sdk` yw pecyn Python swyddogol Apple ar gyfer ei fodel ar y ddyfais, y model y tu ôl i Apple Intelligence. Ar Mac rydych chi'n ei osod gyda `pip install apple-fm-sdk`. Cove yw'r unig le mae'n rhedeg ar iPhone ac iPad. Mae wedi'i adeiladu i mewn, felly mae `import apple_fm_sdk` yn gweithio heb osod dim, ac mae sgript a ysgrifennwyd ar Mac yn rhedeg yn Cove heb ei newid.

Mae'n defnyddio'r un model â [`cove.ai.local`](reference/ai.md#ai.local.generate). Ar gyfer un cwestiwn cyflym, mae `cove.ai.local.generate` yn fyrrach, ac mae'n gweithio yn Python, Node a'r derfynell. Defnyddiwch `apple_fm_sdk` ar gyfer sgyrsiau, atebion sy'n ymddangos wrth iddynt gael eu hysgrifennu, offer y gall y model eu galw, atebion wedi'u teipio, a chod rydych chi'n ei rannu gyda Mac.

## Beth sydd ei angen arnoch

- iOS 26 neu ddiweddarach, ar iPhone neu iPad sy'n cefnogi Apple Intelligence.
- Apple Intelligence wedi'i droi ymlaen yn Gosodiadau › Apple Intelligence a Siri, a'r model wedi'i lawrlwytho. Mae'r lawrlwythiad yn dechrau pan fyddwch chi'n ei droi ymlaen.
- Dyfais go iawn. Nid oes gan yr efelychydd y model.
- Mae angen iOS 26.4 neu ddiweddarach ar `token_count`.

Ni ofynnir am unrhyw ganiatâd. Mae popeth yn rhedeg ar y ddyfais, all-lein ac am ddim.

Mae gan Cove ddau Python, ac mae gan y ddau y pecyn. Mae eich cod yr un fath yn y ddau:

- Mae `python3` yn y derfynell, a botwm Rhedeg y golygydd, yn defnyddio Cove Python (CPython 3.14 y tu mewn i'r ap). Mae ganddo becyn Apple ei hun, heb ei newid.
- `python3-linux` yw Python Debian yn Linux Cove. Mae ganddo gopi Cove o'r pecyn, gyda'r un enwau, dadleuon, canlyniadau a gwallau. Mae ychydig o bethau'n wahanol: gweler [Gwahaniaethau oddi wrth y Mac](#differences-from-the-mac).

## Cwestiwn ac ateb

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

Mae `respond`, `stream_response` a `call` offeryn yn `async`, fel ym mhecyn Apple. Rhedwch nhw gyda `asyncio.run`.

I newid sut mae'r model yn ysgrifennu, pasiwch opsiynau:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

Mae `fm.SystemLanguageModel(use_case=..., guardrails=...)` yn dewis achos defnydd (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) neu ganllawiau llai caeth (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Rhowch y model i'r sesiwn gyda `fm.LanguageModelSession(model=model)`.

## Dangos yr ateb wrth iddo gael ei ysgrifennu

Mae `stream_response` yn rhoi'r ateb tra bod y model yn ei ysgrifennu. Pob gwerth yw'r ateb cyfan hyd yma, nid dim ond y rhan newydd:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Mae ffrydio yn rhoi testun yn unig. Pwyswch Ctrl+C i stopio: mae'r model yn stopio yn yr ap hefyd.

## Atebion wedi'u teipio gyda @generable

Disgrifiwch yr ateb fel dosbarth, ac mae'r model yn ei lenwi. Mae `fm.guide` yn dweud beth yw pob maes ac yn cyfyngu ar ei werthoedd:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

Mae `fm.guide` hefyd yn cymryd `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` a `regex`. Heb ddosbarth, pasiwch `schema=` (`fm.GenerationSchema`) neu `json_schema=` (dict). Yna rydych chi'n cael `fm.GeneratedContent`; darllenwch faes gyda `content.value(str, for_property="name")`.

## Offer y gall y model eu galw

Mae offeryn yn ffwythiant yn eich sgript y mae'r model yn ei galw wrth iddo ateb, ar gyfer pethau na all eu gwybod:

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

Os yw `call` yn codi eithriad, mae'r model yn cael "Tool error: " a'r neges, ac yn mynd ymlaen.

## Sgwrs

Mae sesiwn yn cofio'r hyn a ddywedwyd, felly gall y cwestiwn nesaf adeiladu ar yr un diwethaf:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Mae sesiwn yn ateb un cais ar y tro. Mae ail gais yn aros nes bod y cyntaf wedi gorffen. Defnyddiwch un sesiwn fesul sgwrs.

## Cadw sgwrs a'i pharhau yn ddiweddarach

Mae `session.transcript` yn dal y sgwrs gyfan. Cadwch hi fel JSON, a dechreuwch sesiwn newydd ohoni yn ddiweddarach:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mae trawsgrifiad a gadwyd ar Mac yn gweithio hefyd, ac i'r gwrthwyneb.

## Yr enghraifft gyfan

Mae Cove yn dod gyda hyn fel sgript y gallwch chi ei rhedeg: dewiswch **File › Open Examples**, agorwch y ffolder `cove-sdk` ac yna `apple_foundation_models.py`. Mae'n gofyn cwestiwn, yn ffrydio ateb, yn gwneud ateb wedi'i deipio, yn galw offeryn ac yn cadw'r sgwrs. Gweler [Enghreifftiau](examples.md).

## Gwahaniaethau oddi wrth y Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Gosod | Wedi'i adeiladu i mewn | Wedi'i adeiladu i mewn. Mae `pip install apple-fm-sdk` yn dweud ei fod eisoes wedi'i osod | `pip install apple-fm-sdk`, sy'n adeiladu llyfrgell Swift Apple |
| Delweddau (`fm.ImageAttachment`) | Yn gweithio ar iOS 27 | Yn codi `fm.ImagePromptError` (hefyd `NotImplementedError`) sy'n dweud defnyddio `python3` | Yn gweithio ar macOS 27 |
| `model.variant` | Ar iOS 27 | Bob amser yn `None` | Fel yn nogfennau Apple |
| `token_count` | iOS 26.4 neu ddiweddarach | iOS 26.4 neu ddiweddarach | Fel yn nogfennau Apple |
| Popeth arall | Yn gweithio | Yn gweithio | Yn gweithio |

Mae "Popeth arall" yn golygu: `SystemLanguageModel` gyda `is_available`, `context_size` a `token_count`; `LanguageModelSession` gyda `respond` (testun, `generating=`, `schema=`, `json_schema=`, `options=`) a `stream_response`; trawsgrifiadau; offer; `@fm.generable` a `fm.guide`; a phob dosbarth gwall. Mae rhywbeth na all Cove ei wneud yn codi gwall sy'n dweud hynny. Nid yw byth yn esgus ei fod yn gweithio.

Yn `python3-linux`, mae'r ap yn cau sesiwn nad oes neb wedi'i defnyddio am 10 munud, ac mae ar y mwyaf 16 sesiwn ar agor ar y tro. Mae mewnforio copi Cove y tu allan i Cove yn codi `ImportError` ac yn dweud `pip install apple-fm-sdk` ar Mac.

## Gwallau

Y gwallau yw rhai Apple, yn y ddau Python. Mae pob un ohonynt yn `fm.FoundationModelsError`; mae gwallau tra bod y model yn ateb hefyd yn `fm.GenerationError`:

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

Y lleill: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` a `fm.InvalidGenerationSchemaError`.

Mae sesiwn yn dal `model.context_size` o docynnau. Mae `await model.token_count(prompt)` yn dweud faint mae angen ar ysgogiad. Mae hefyd yn cyfrif `instructions=`, sgema, rhestr o offer neu drawsgrifiad.

## O Node a'r derfynell

Mae `apple_fm_sdk` ar gyfer Python yn unig. Mae Node a `cove call` yn cael yr un nodweddion o'r dulliau sesiwn y mae copi Cove wedi'i adeiladu arnynt: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) a [close](reference/ai.md#ai.local.session.close), gyda [ai.local.countTokens](reference/ai.md#ai.local.countTokens) ar gyfer tocynnau. Mae [ai.local.getStatus](reference/ai.md#ai.local.getStatus) hefyd yn rhoi `contextSize`.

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

Ar gyfer un cwestiwn, mae [ai.local.generate](reference/ai.md#ai.local.generate) yn symlach.

## Pan fydd rhywbeth yn mynd o'i le

- **Mae `is_available()` yn dychwelyd `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: trowch Apple Intelligence ymlaen yn Gosodiadau › Apple Intelligence a Siri. `MODEL_NOT_READY`: mae'r model yn dal i lawrlwytho; cadwch y ddyfais ar Wi-Fi a phŵer, a rhowch gynnig arall arni yn ddiweddarach. `DEVICE_NOT_ELIGIBLE`: ni all y ddyfais hon redeg y model, neu mae iOS yn hŷn na 26.
- **Yn yr efelychydd.** Nid oes gan yr efelychydd y model. Defnyddiwch iPhone neu iPad go iawn.
- **Mae `token_count` yn methu.** Mae angen iOS 26.4 neu ddiweddarach arno. Diweddarwch iOS.
- **`ImagePromptError` yn `python3-linux`.** Rhedwch y sgript gyda `python3`, sy'n cymryd delweddau ar iOS 27.
- **`ImportError` ar Mac.** Dim ond yn Cove mae copi Cove yn gweithio. Ar Mac, rhedwch `pip install apple-fm-sdk` i gael pecyn Apple.

Mwy o wallau mewn geiriau plaen: [Pan fydd rhywbeth yn mynd o'i le](troubleshooting.md).

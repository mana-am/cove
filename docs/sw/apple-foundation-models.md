# Kifurushi cha Python cha Apple (apple_fm_sdk)

`apple_fm_sdk` ni kifurushi rasmi cha Python cha Apple kwa modeli yake iliyo kwenye kifaa, modeli iliyo nyuma ya Apple Intelligence. Kwenye Mac unakisakinisha kwa `pip install apple-fm-sdk`. Cove ndiyo sehemu pekee kinapofanya kazi kwenye iPhone na iPad. Kimejengwa ndani, kwa hivyo `import apple_fm_sdk` hufanya kazi bila kusakinisha chochote, na hati uliyoandika kwenye Mac hufanya kazi katika Cove bila mabadiliko.

Kinatumia modeli ileile kama [`cove.ai.local`](reference/ai.md#ai.local.generate). Kwa swali moja la haraka, `cove.ai.local.generate` ni fupi zaidi, na inafanya kazi katika Python, Node na terminal. Tumia `apple_fm_sdk` kwa mazungumzo, majibu yanayoonekana yanapoandikwa, zana ambazo modeli inaweza kuita, majibu yaliyo na aina maalum, na msimbo unaoshiriki na Mac.

## Unachohitaji

- iOS 26 au mpya zaidi, kwenye iPhone au iPad inayoauni Apple Intelligence.
- Apple Intelligence ikiwa imewashwa katika Mipangilio › Apple Intelligence na Siri, na modeli ikiwa imepakuliwa. Upakuaji huanza unapoiwasha.
- Kifaa halisi. Kiigaji hakina modeli hiyo.
- `token_count` inahitaji iOS 26.4 au mpya zaidi.

Hakuna ruhusa inayoombwa. Kila kitu hufanya kazi kwenye kifaa, nje ya mtandao na bure.

Cove ina Python mbili, na zote mbili zina kifurushi hicho. Msimbo wako ni uleule katika zote mbili:

- `python3` katika terminal, na kitufe cha Run cha kihariri, hutumia Cove Python (CPython 3.14 ndani ya programu). Ina kifurushi cha Apple chenyewe, bila mabadiliko.
- `python3-linux` ni Python ya Debian katika Linux ya Cove. Ina nakala ya Cove ya kifurushi hicho, ikiwa na majina, hoja, matokeo na hitilafu zilezile. Mambo machache yanatofautiana: angalia [Tofauti na Mac](#differences-from-the-mac).

## Swali na jibu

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

`respond`, `stream_response` na `call` ya zana ni `async`, kama katika kifurushi cha Apple. Ziendeshe kwa `asyncio.run`.

Ili kubadilisha jinsi modeli inavyoandika, pitisha chaguo:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` huchagua matumizi (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) au vizuizi vyepesi zaidi (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Ipe kikao modeli kwa `fm.LanguageModelSession(model=model)`.

## Onyesha jibu linapoandikwa

`stream_response` hutoa jibu wakati modeli inaliandika. Kila thamani ni jibu lote kufikia sasa, si sehemu mpya pekee:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Utiririshaji hutoa maandishi pekee. Bonyeza Ctrl+C ili kusimamisha: modeli husimama katika programu pia.

## Majibu yaliyo na aina maalum kwa @generable

Eleza jibu kama darasa, na modeli inalijaza. `fm.guide` inasema kila sehemu ni nini na inaweka mipaka ya thamani zake:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` pia hupokea `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` na `regex`. Bila darasa, pitisha `schema=` (`fm.GenerationSchema`) au `json_schema=` (dict). Kisha unapata `fm.GeneratedContent`; soma sehemu kwa `content.value(str, for_property="name")`.

## Zana ambazo modeli inaweza kuita

Zana ni kitendakazi katika hati yako ambacho modeli huita inapojibu, kwa mambo ambayo haiwezi kujua:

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

Ikiwa `call` itatoa hitilafu, modeli hupata "Tool error: " na ujumbe, na kuendelea.

## Mazungumzo

Kikao hukumbuka kilichosemwa, ili swali linalofuata liweze kujengwa juu ya la mwisho:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Kikao hujibu ombi moja kwa wakati. Ombi la pili husubiri hadi la kwanza likamilike. Tumia kikao kimoja kwa kila mazungumzo.

## Hifadhi mazungumzo na uyaendeleze baadaye

`session.transcript` huhifadhi mazungumzo yote. Yahifadhi kama JSON, na uanze kikao kipya kutoka kwake baadaye:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Nakala iliyohifadhiwa kwenye Mac hufanya kazi pia, na kinyume chake.

## Mfano mzima

Cove huja na hii kama hati unayoweza kuendesha: chagua **File › Open Examples**, fungua folda ya `cove-sdk` kisha `apple_foundation_models.py`. Inauliza swali, inatiririsha jibu, inatengeneza jibu lenye aina maalum, inaita zana na kuhifadhi mazungumzo. Angalia [Mifano](examples.md).

## Tofauti na Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Usakinishaji | Imejengwa ndani | Imejengwa ndani. `pip install apple-fm-sdk` inasema tayari imesakinishwa | `pip install apple-fm-sdk`, ambayo hujenga maktaba ya Swift ya Apple |
| Picha (`fm.ImageAttachment`) | Hufanya kazi kwenye iOS 27 | Hutoa `fm.ImagePromptError` (pia ni `NotImplementedError`) inayosema utumie `python3` | Hufanya kazi kwenye macOS 27 |
| `model.variant` | Kwenye iOS 27 | Daima `None` | Kama katika nyaraka za Apple |
| `token_count` | iOS 26.4 au mpya zaidi | iOS 26.4 au mpya zaidi | Kama katika nyaraka za Apple |
| Kila kitu kingine | Hufanya kazi | Hufanya kazi | Hufanya kazi |

"Kila kitu kingine" inamaanisha: `SystemLanguageModel` yenye `is_available`, `context_size` na `token_count`; `LanguageModelSession` yenye `respond` (maandishi, `generating=`, `schema=`, `json_schema=`, `options=`) na `stream_response`; nakala za mazungumzo; zana; `@fm.generable` na `fm.guide`; na kila darasa la hitilafu. Kitu ambacho Cove haiwezi kufanya hutoa hitilafu inayosema hivyo. Haijifanyi kamwe kuwa inafanya kazi.

Katika `python3-linux`, programu hufunga kikao ambacho hakuna aliyekitumia kwa dakika 10, na visivyo zaidi ya vikao 16 huwa wazi kwa wakati mmoja. Kuleta nakala ya Cove nje ya Cove hutoa `ImportError` na kusema ufanye `pip install apple-fm-sdk` kwenye Mac.

## Hitilafu

Hitilafu ni za Apple, katika Python zote mbili. Zote ni `fm.FoundationModelsError`; hitilafu wakati modeli inajibu pia ni `fm.GenerationError`:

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

Nyingine: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` na `fm.InvalidGenerationSchemaError`.

Kikao hushikilia tokeni `model.context_size`. `await model.token_count(prompt)` husema ni ngapi ambazo kidokezo kinachukua. Pia huhesabu `instructions=`, schema, orodha ya zana au nakala ya mazungumzo.

## Kutoka Node na terminal

`apple_fm_sdk` ni ya Python pekee. Node na `cove call` hupata vipengele vilevile kutoka kwa mbinu za kikao ambazo nakala ya Cove imejengwa juu yake: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) na [close](reference/ai.md#ai.local.session.close), pamoja na [ai.local.countTokens](reference/ai.md#ai.local.countTokens) kwa tokeni. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) pia hutoa `contextSize`.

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

Kwa swali moja, [ai.local.generate](reference/ai.md#ai.local.generate) ni rahisi zaidi.

## Wakati kitu kinakwenda kombo

- **`is_available()` inarudisha `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: washa Apple Intelligence katika Mipangilio › Apple Intelligence na Siri. `MODEL_NOT_READY`: modeli bado inapakuliwa; weka kifaa kwenye Wi-Fi na chaja, na ujaribu tena baadaye. `DEVICE_NOT_ELIGIBLE`: kifaa hiki hakiwezi kuendesha modeli, au iOS ni ya zamani kuliko 26.
- **Katika kiigaji.** Kiigaji hakina modeli. Tumia iPhone au iPad halisi.
- **`token_count` inashindwa.** Inahitaji iOS 26.4 au mpya zaidi. Sasisha iOS.
- **`ImagePromptError` katika `python3-linux`.** Endesha hati kwa `python3`, ambayo hupokea picha kwenye iOS 27.
- **`ImportError` kwenye Mac.** Nakala ya Cove hufanya kazi katika Cove pekee. Kwenye Mac, endesha `pip install apple-fm-sdk` ili kupata kifurushi cha Apple.

Hitilafu zaidi kwa maneno rahisi: [Wakati kitu kinakwenda kombo](troubleshooting.md).

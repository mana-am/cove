# Apple-ов Python пакет (apple_fm_sdk)

`apple_fm_sdk` је званични Apple Python пакет за његов модел на уређају, модел који покреће Apple Intelligence. На Mac-у га инсталирате помоћу `pip install apple-fm-sdk`. Cove је једино место где ради на iPhone-у и iPad-у. Уграђен је, тако да `import apple_fm_sdk` ради без икакве инсталације, а скрипта коју сте написали на Mac-у ради у Cove-у без измена.

Користи исти модел као [`cove.ai.local`](reference/ai.md#ai.local.generate). За једно брзо питање, `cove.ai.local.generate` је краћи и ради у Python-у, Node-у и терминалу. Користите `apple_fm_sdk` за разговоре, одговоре који се појављују док се пишу, алате које модел може да позове, типизиране одговоре и кôд који делите са Mac-ом.

## Шта вам је потребно

- iOS 26 или новији, на iPhone-у или iPad-у који подржава Apple Intelligence.
- Apple Intelligence укључен у Подешавања › Apple Intelligence и Siri, и преузет модел. Преузимање почиње када га укључите.
- Прави уређај. Симулатор нема модел.
- `token_count` захтева iOS 26.4 или новији.

Не тражи се никаква дозвола. Све ради на уређају, офлајн и бесплатно.

Cove има два Python-а, и оба имају овај пакет. Ваш кôд је исти у оба:

- `python3` у терминалу, као и дугме Run у едитору, користе Cove Python (CPython 3.14 унутар апликације). Он има Apple-ов сопствени пакет, неизмењен.
- `python3-linux` је Debian-ов Python у Cove-овом Linux-у. Он има Cove-ову копију пакета, са истим именима, аргументима, резултатима и грешкама. Неколико ствари се разликује: погледајте [Разлике у односу на Mac](#differences-from-the-mac).

## Питање и одговор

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

`respond`, `stream_response` и `call` алата су `async`, као у Apple-овом пакету. Покрећите их помоћу `asyncio.run`.

Да бисте променили начин на који модел пише, проследите опције:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` бира случај употребе (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) или блажа ограничења (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Проследите модел сесији помоћу `fm.LanguageModelSession(model=model)`.

## Прикажите одговор док се пише

`stream_response` даје одговор док га модел пише. Свака вредност је цео одговор до тог тренутка, не само нови део:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Стримовање даје само текст. Притисните Ctrl+C да зауставите: модел се зауставља и у апликацији.

## Типизирани одговори уз @generable

Опишите одговор као класу и модел ће је попунити. `fm.guide` каже шта је свако поље и ограничава његове вредности:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` такође прима `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` и `regex`. Без класе, проследите `schema=` (`fm.GenerationSchema`) или `json_schema=` (dict). Тада добијате `fm.GeneratedContent`; прочитајте поље помоћу `content.value(str, for_property="name")`.

## Алати које модел може да позове

Алат је функција у вашој скрипти коју модел позива док одговара, за ствари које не може да зна:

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

Ако `call` подигне изузетак, модел добија „Tool error: “ и поруку, и наставља даље.

## Разговор

Сесија памти шта је речено, тако да следеће питање може да се надовеже на претходно:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Сесија одговара на један захтев у исто време. Други захтев чека док се први не заврши. Користите по једну сесију за сваки разговор.

## Сачувајте разговор и наставите га касније

`session.transcript` чува цео разговор. Сачувајте га као JSON и касније покрените нову сесију из њега:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Транскрипт сачуван на Mac-у такође ради, и обрнуто.

## Цео пример

Cove долази са овим као скриптом коју можете покренути: изаберите **File › Open Examples**, отворите фасциклу `cove-sdk` и затим `apple_foundation_models.py`. Поставља питање, стримује одговор, прави типизирани одговор, позива алат и чува разговор. Погледајте [Примери](examples.md).

## Разлике у односу на Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Инсталација | Уграђено | Уграђено. `pip install apple-fm-sdk` каже да је већ инсталиран | `pip install apple-fm-sdk`, који гради Apple-ову Swift библиотеку |
| Слике (`fm.ImageAttachment`) | Ради на iOS 27 | Подиже `fm.ImagePromptError` (такође `NotImplementedError`) који каже да користите `python3` | Ради на macOS 27 |
| `model.variant` | На iOS 27 | Увек `None` | Као у Apple-овој документацији |
| `token_count` | iOS 26.4 или новији | iOS 26.4 или новији | Као у Apple-овој документацији |
| Све остало | Ради | Ради | Ради |

„Све остало“ значи: `SystemLanguageModel` са `is_available`, `context_size` и `token_count`; `LanguageModelSession` са `respond` (текст, `generating=`, `schema=`, `json_schema=`, `options=`) и `stream_response`; транскрипти; алати; `@fm.generable` и `fm.guide`; и свака класа грешке. Нешто што Cove не може да уради подиже грешку која то каже. Никада се не претвара да ради.

У `python3-linux`, апликација затвара сесију коју нико није користио 10 минута, а највише 16 сесија може бити отворено у исто време. Увоз Cove-ове копије ван Cove-а подиже `ImportError` и каже да покренете `pip install apple-fm-sdk` на Mac-у.

## Грешке

Грешке су Apple-ове, у оба Python-а. Све су `fm.FoundationModelsError`; грешке док модел одговара су такође `fm.GenerationError`:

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

Остале: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` и `fm.InvalidGenerationSchemaError`.

Сесија држи `model.context_size` токена. `await model.token_count(prompt)` каже колико их упит заузима. Такође броји `instructions=`, шему, листу алата или транскрипт.

## Из Node-а и терминала

`apple_fm_sdk` је само за Python. Node и `cove call` добијају исте могућности преко метода сесије на којима је изграђена Cove-ова копија: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) и [close](reference/ai.md#ai.local.session.close), уз [ai.local.countTokens](reference/ai.md#ai.local.countTokens) за токене. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) такође даје `contextSize`.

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

За једно питање, [ai.local.generate](reference/ai.md#ai.local.generate) је једноставнији.

## Када нешто пође по злу

- **`is_available()` враћа `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: укључите Apple Intelligence у Подешавања › Apple Intelligence и Siri. `MODEL_NOT_READY`: модел се још преузима; држите уређај на Wi-Fi мрежи и пуњачу и покушајте поново касније. `DEVICE_NOT_ELIGIBLE`: овај уређај не може да покрене модел или је iOS старији од 26.
- **У симулатору.** Симулатор нема модел. Користите прави iPhone или iPad.
- **`token_count` не успева.** Захтева iOS 26.4 или новији. Ажурирајте iOS.
- **`ImagePromptError` у `python3-linux`.** Покрените скрипту помоћу `python3`, који прихвата слике на iOS 27.
- **`ImportError` на Mac-у.** Cove-ова копија ради само у Cove-у. На Mac-у покрените `pip install apple-fm-sdk` да бисте добили Apple-ов пакет.

Више грешака једноставним речима: [Када нешто пође по злу](troubleshooting.md).

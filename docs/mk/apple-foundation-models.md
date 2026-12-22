# Python пакетот на Apple (apple_fm_sdk)

`apple_fm_sdk` е официјалниот Python пакет на Apple за неговиот модел на уредот, моделот зад Apple Intelligence. На Mac го инсталирате со `pip install apple-fm-sdk`. Cove е единственото место каде што работи на iPhone и iPad. Вграден е, па `import apple_fm_sdk` работи без ништо да инсталирате, а скрипта што сте ја напишале на Mac работи во Cove без промени.

Го користи истиот модел како [`cove.ai.local`](reference/ai.md#ai.local.generate). За едно брзо прашање, `cove.ai.local.generate` е пократок и работи во Python, Node и терминалот. Користете `apple_fm_sdk` за разговори, одговори што се појавуваат додека се пишуваат, алатки што моделот може да ги повика, типизирани одговори и код што го делите со Mac.

## Што ви треба

- iOS 26 или понов, на iPhone или iPad што поддржува Apple Intelligence.
- Вклучен Apple Intelligence во Settings › Apple Intelligence & Siri и преземен модел. Преземањето започнува кога ќе го вклучите.
- Вистински уред. Симулаторот го нема моделот.
- `token_count` бара iOS 26.4 или понов.

Не се бара никаква дозвола. Сè работи на уредот, офлајн и бесплатно.

Cove има два Python-и и двата го имаат пакетот. Вашиот код е ист во двата:

- `python3` во терминалот и копчето Run во уредникот го користат Cove Python (CPython 3.14 внатре во апликацијата). Тој го има сопствениот пакет на Apple, непроменет.
- `python3-linux` е Python-от на Debian во Linux-от на Cove. Тој ја има копијата на пакетот на Cove, со истите имиња, аргументи, резултати и грешки. Неколку работи се разликуваат: видете [Разлики од Mac](#differences-from-the-mac).

## Прашање и одговор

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

`respond`, `stream_response` и `call` на алатката се `async`, како во пакетот на Apple. Извршете ги со `asyncio.run`.

За да промените како пишува моделот, предадете опции:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` избира случај на употреба (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) или поблаги заштитни огради (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Предадете го моделот на сесијата со `fm.LanguageModelSession(model=model)`.

## Прикажете го одговорот додека се пишува

`stream_response` го дава одговорот додека моделот го пишува. Секоја вредност е целиот одговор досега, не само новиот дел:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Стримингот дава само текст. Притиснете Ctrl+C за да запрете: моделот запира и во апликацијата.

## Типизирани одговори со @generable

Опишете го одговорот како класа, а моделот го пополнува. `fm.guide` кажува што е секое поле и ги ограничува неговите вредности:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` исто така прима `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` и `regex`. Без класа, предадете `schema=` (`fm.GenerationSchema`) или `json_schema=` (dict). Тогаш добивате `fm.GeneratedContent`; прочитајте поле со `content.value(str, for_property="name")`.

## Алатки што моделот може да ги повика

Алатката е функција во вашата скрипта што моделот ја повикува додека одговара, за работи што не може да ги знае:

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

Ако `call` подигне исклучок, моделот добива "Tool error: " и пораката, и продолжува понатаму.

## Разговор

Сесијата памети што било кажано, па следното прашање може да се надоврзе на претходното:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Сесијата одговара на едно барање истовремено. Второто барање чека додека првото не заврши. Користете по една сесија за секој разговор.

## Зачувајте разговор и продолжете го подоцна

`session.transcript` го содржи целиот разговор. Зачувајте го како JSON и започнете нова сесија од него подоцна:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Транскрипт зачуван на Mac исто така работи, и обратно.

## Целиот пример

Cove доаѓа со ова како скрипта што можете да ја извршите: изберете **File › Open Examples**, отворете ја папката `cove-sdk` и потоа `apple_foundation_models.py`. Поставува прашање, стримува одговор, прави типизиран одговор, повикува алатка и го зачувува разговорот. Видете [Примери](examples.md).

## Разлики од Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Инсталација | Вграден | Вграден. `pip install apple-fm-sdk` вели дека е веќе инсталиран | `pip install apple-fm-sdk`, што ја гради Swift библиотеката на Apple |
| Слики (`fm.ImageAttachment`) | Работат на iOS 27 | Подигаат `fm.ImagePromptError` (исто така `NotImplementedError`) што вели да се користи `python3` | Работат на macOS 27 |
| `model.variant` | На iOS 27 | Секогаш `None` | Како во документацијата на Apple |
| `token_count` | iOS 26.4 или понов | iOS 26.4 или понов | Како во документацијата на Apple |
| Сè друго | Работи | Работи | Работи |

„Сè друго“ значи: `SystemLanguageModel` со `is_available`, `context_size` и `token_count`; `LanguageModelSession` со `respond` (текст, `generating=`, `schema=`, `json_schema=`, `options=`) и `stream_response`; транскрипти; алатки; `@fm.generable` и `fm.guide`; и секоја класа за грешки. Нешто што Cove не може да го направи подига грешка што го кажува тоа. Никогаш не се преправа дека работи.

Во `python3-linux`, апликацијата затвора сесија што никој не ја користел 10 минути, а најмногу 16 сесии можат да бидат отворени истовремено. Увезувањето на копијата на Cove надвор од Cove подига `ImportError` и вели да извршите `pip install apple-fm-sdk` на Mac.

## Грешки

Грешките се на Apple, во двата Python-и. Сите се `fm.FoundationModelsError`; грешките додека моделот одговара се исто така `fm.GenerationError`:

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

Останатите: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` и `fm.InvalidGenerationSchemaError`.

Сесијата држи `model.context_size` токени. `await model.token_count(prompt)` кажува колку зафаќа еден промпт. Исто така брои `instructions=`, шема, листа на алатки или транскрипт.

## Од Node и терминалот

`apple_fm_sdk` е само за Python. Node и `cove call` ги добиваат истите можности од методите на сесијата на кои се темели копијата на Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) и [close](reference/ai.md#ai.local.session.close), со [ai.local.countTokens](reference/ai.md#ai.local.countTokens) за токени. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) исто така дава `contextSize`.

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

За едно прашање, [ai.local.generate](reference/ai.md#ai.local.generate) е поедноставен.

## Кога нешто ќе тргне наопаку

- **`is_available()` враќа `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: вклучете Apple Intelligence во Settings › Apple Intelligence & Siri. `MODEL_NOT_READY`: моделот сè уште се презема; оставете го уредот на Wi-Fi и напојување, и обидете се повторно подоцна. `DEVICE_NOT_ELIGIBLE`: овој уред не може да го извршува моделот, или iOS е постар од 26.
- **Во симулаторот.** Симулаторот го нема моделот. Користете вистински iPhone или iPad.
- **`token_count` не успева.** Бара iOS 26.4 или понов. Ажурирајте го iOS.
- **`ImagePromptError` во `python3-linux`.** Извршете ја скриптата со `python3`, кој прима слики на iOS 27.
- **`ImportError` на Mac.** Копијата на Cove работи само во Cove. На Mac, извршете `pip install apple-fm-sdk` за да го добиете пакетот на Apple.

Повеќе грешки со едноставни зборови: [Кога нешто ќе тргне наопаку](troubleshooting.md).

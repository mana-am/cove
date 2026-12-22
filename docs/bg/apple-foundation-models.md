# Пакетът за Python на Apple (apple_fm_sdk)

`apple_fm_sdk` е официалният Python пакет на Apple за локалния модел – модела зад Apple Intelligence. На Mac го инсталирате с `pip install apple-fm-sdk`. Cove е единственото място, където работи на iPhone и iPad. Той е вграден, така че `import apple_fm_sdk` работи без да инсталирате нищо, а скрипт, написан на Mac, върви в Cove без промени.

Използва същия модел като [`cove.ai.local`](reference/ai.md#ai.local.generate). За един бърз въпрос `cove.ai.local.generate` е по-кратък и работи в Python, Node и терминала. Използвайте `apple_fm_sdk` за разговори, отговори, които се появяват докато се пишат, инструменти, които моделът може да извиква, типизирани отговори и код, който споделяте с Mac.

## Какво ви е нужно

- iOS 26 или по-нова версия, на iPhone или iPad, който поддържа Apple Intelligence.
- Включен Apple Intelligence в Настройки › Apple Intelligence и Siri, и изтеглен модел. Изтеглянето започва, когато го включите.
- Реално устройство. Симулаторът няма модела.
- `token_count` изисква iOS 26.4 или по-нова версия.

Не се иска разрешение. Всичко се изпълнява на устройството, офлайн и безплатно.

Cove има два Python-а и двата съдържат пакета. Кодът ви е еднакъв и в двата:

- `python3` в терминала и бутонът Run в редактора използват Cove Python (CPython 3.14 в приложението). Той има собствения пакет на Apple, непроменен.
- `python3-linux` е Python на Debian в Linux средата на Cove. Той има копието на пакета от Cove, със същите имена, аргументи, резултати и грешки. Има няколко разлики: вижте [Разлики спрямо Mac](#differences-from-the-mac).

## Въпрос и отговор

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

`respond`, `stream_response` и `call` на даден инструмент са `async`, както в пакета на Apple. Изпълнявайте ги с `asyncio.run`.

За да промените начина, по който моделът пише, подайте опции:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` избира сценарий на употреба (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) или по-свободни ограничения (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Подайте модела на сесията с `fm.LanguageModelSession(model=model)`.

## Показване на отговора докато се пише

`stream_response` връща отговора, докато моделът го пише. Всяка стойност е целият отговор до момента, а не само новата част:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Стриймингът връща само текст. Натиснете Ctrl+C, за да спрете: моделът спира и в приложението.

## Типизирани отговори с @generable

Опишете отговора като клас и моделът го попълва. `fm.guide` указва какво представлява всяко поле и ограничава стойностите му:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` приема също `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` и `regex`. Без клас подайте `schema=` (`fm.GenerationSchema`) или `json_schema=` (dict). Тогава получавате `fm.GeneratedContent`; прочетете поле с `content.value(str, for_property="name")`.

## Инструменти, които моделът може да извиква

Инструментът е функция във вашия скрипт, която моделът извиква, докато отговаря, за неща, които не може да знае:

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

Ако `call` хвърли изключение, моделът получава "Tool error: " и съобщението, и продължава.

## Разговор

Сесията помни казаното, така че следващият въпрос може да надгражда върху предишния:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Една сесия отговаря на една заявка в даден момент. Втора заявка изчаква, докато първата приключи. Използвайте по една сесия за разговор.

## Запазване на разговор и продължаване по-късно

`session.transcript` съдържа целия разговор. Запазете го като JSON и стартирайте нова сесия от него по-късно:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Стенограма, запазена на Mac, също работи, както и обратното.

## Целият пример

Cove идва с това като скрипт, който можете да изпълните: изберете **File › Open Examples**, отворете папката `cove-sdk` и след това `apple_foundation_models.py`. Той задава въпрос, стриймва отговор, създава типизиран отговор, извиква инструмент и запазва разговора. Вижте [Примери](examples.md).

## Разлики спрямо Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Инсталация | Вграден | Вграден. `pip install apple-fm-sdk` казва, че вече е инсталиран | `pip install apple-fm-sdk`, което компилира Swift библиотеката на Apple |
| Изображения (`fm.ImageAttachment`) | Работят на iOS 27 | Хвърлят `fm.ImagePromptError` (също `NotImplementedError`), което казва да се използва `python3` | Работят на macOS 27 |
| `model.variant` | На iOS 27 | Винаги `None` | Както е в документацията на Apple |
| `token_count` | iOS 26.4 или по-нова | iOS 26.4 или по-нова | Както е в документацията на Apple |
| Всичко останало | Работи | Работи | Работи |

„Всичко останало“ означава: `SystemLanguageModel` с `is_available`, `context_size` и `token_count`; `LanguageModelSession` с `respond` (текст, `generating=`, `schema=`, `json_schema=`, `options=`) и `stream_response`; стенограми; инструменти; `@fm.generable` и `fm.guide`; и всеки клас за грешка. Нещо, което Cove не може да направи, хвърля грешка, която го казва. Никога не се преструва, че работи.

В `python3-linux` приложението затваря сесия, която никой не е използвал 10 минути, и най-много 16 сесии са отворени едновременно. Импортирането на копието на Cove извън Cove хвърля `ImportError` и казва да изпълните `pip install apple-fm-sdk` на Mac.

## Грешки

Грешките са тези на Apple и в двата Python-а. Всички те са `fm.FoundationModelsError`; грешките, докато моделът отговаря, са също `fm.GenerationError`:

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

Останалите: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` и `fm.InvalidGenerationSchemaError`.

Една сесия побира `model.context_size` токена. `await model.token_count(prompt)` казва колко заема дадена подкана. Брои също `instructions=`, схема, списък с инструменти или стенограма.

## От Node и терминала

`apple_fm_sdk` е само за Python. Node и `cove call` получават същите функции от методите на сесията, върху които е изградено копието на Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) и [close](reference/ai.md#ai.local.session.close), с [ai.local.countTokens](reference/ai.md#ai.local.countTokens) за токените. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) дава също `contextSize`.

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

За един въпрос [ai.local.generate](reference/ai.md#ai.local.generate) е по-прост.

## Когато нещо се обърка

- **`is_available()` връща `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: включете Apple Intelligence в Настройки › Apple Intelligence и Siri. `MODEL_NOT_READY`: моделът все още се изтегля; дръжте устройството на Wi-Fi и захранване и опитайте отново по-късно. `DEVICE_NOT_ELIGIBLE`: това устройство не може да изпълнява модела или iOS е по-стара от 26.
- **В симулатора.** Симулаторът няма модела. Използвайте реален iPhone или iPad.
- **`token_count` не успява.** Изисква iOS 26.4 или по-нова версия. Актуализирайте iOS.
- **`ImagePromptError` в `python3-linux`.** Изпълнете скрипта с `python3`, който приема изображения на iOS 27.
- **`ImportError` на Mac.** Копието на Cove работи само в Cove. На Mac изпълнете `pip install apple-fm-sdk`, за да получите пакета на Apple.

Повече грешки с прости думи: [Когато нещо се обърка](troubleshooting.md).

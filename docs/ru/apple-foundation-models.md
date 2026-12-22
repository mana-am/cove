# Пакет Python от Apple (apple_fm_sdk)

`apple_fm_sdk` — это официальный пакет Python от Apple для её встроенной модели, которая лежит в основе Apple Intelligence. На Mac его устанавливают командой `pip install apple-fm-sdk`. Cove — единственное место, где он работает на iPhone и iPad. Пакет уже встроен в приложение, поэтому `import apple_fm_sdk` работает без всякой установки, а скрипт, написанный на Mac, запускается в Cove без изменений.

Он использует ту же модель, что и [`cove.ai.local`](reference/ai.md#ai.local.generate). Для одного быстрого вопроса удобнее `cove.ai.local.generate`, который работает в Python, Node и терминале. Используйте `apple_fm_sdk` для диалогов, ответов, которые появляются по мере генерации, инструментов, вызываемых моделью, типизированных ответов и кода, которым вы делитесь с Mac.

## Что вам понадобится

- iOS 26 или новее на iPhone или iPad с поддержкой Apple Intelligence.
- Включённый Apple Intelligence в Настройки › Apple Intelligence и Siri и загруженная модель. Загрузка начинается сразу после включения.
- Реальное устройство. В симуляторе модели нет.
- Для `token_count` требуется iOS 26.4 или новее.

Никаких разрешений не требуется. Всё работает на устройстве, офлайн и бесплатно.

В Cove есть два интерпретатора Python, и пакет доступен в обоих. Ваш код в них одинаков:

- `python3` в терминале и кнопка «Запустить» в редакторе используют Cove Python (CPython 3.14 внутри приложения). В нём установлен оригинальный пакет Apple без изменений.
- `python3-linux` — это Python из Debian в Linux-среде Cove. В нём используется копия пакета от Cove с теми же именами, аргументами, результатами и ошибками. Небольшие отличия есть: см. [Отличия от Mac](#differences-from-the-mac).

## Вопрос и ответ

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

`respond`, `stream_response` и метод `call` у инструмента — асинхронные (`async`), как и в пакете Apple. Запускайте их через `asyncio.run`.

Чтобы настроить стиль ответа модели, передайте параметры:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` задаёт сценарий использования (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) или более мягкие ограничения (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Передайте модель в сессию через `fm.LanguageModelSession(model=model)`.

## Потоковый вывод ответа по мере генерации

`stream_response` возвращает ответ по мере того, как модель его пишет. Каждое значение содержит весь ответ целиком на текущий момент, а не только новую часть:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Потоковый вывод возвращает только текст. Нажмите Ctrl+C, чтобы остановить генерацию: в приложении модель тоже остановится.

## Типизированные ответы с @generable

Опишите ответ в виде класса, и модель заполнит его поля. `fm.guide` задаёт описание каждого поля и ограничивает его значения:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` также принимает `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` и `regex`. Если не использовать класс, передайте `schema=` (объект `fm.GenerationSchema`) или `json_schema=` (словарь dict). В этом случае вы получите `fm.GeneratedContent`; прочитать поле можно через `content.value(str, for_property="name")`.

## Инструменты, которые может вызывать модель

Инструмент — это функция в вашем скрипте, которую модель вызывает во время ответа для получения данных, которых она не может знать:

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

Если `call` выбрасывает исключение, модель получает сообщение «Tool error: » с текстом ошибки и продолжает работу.

## Диалог

Сессия запоминает всё сказанное, поэтому следующий вопрос может опираться на предыдущий:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Сессия обрабатывает запросы по одному. Второй запрос будет ждать завершения первого. Используйте отдельную сессию для каждого диалога.

## Сохранение диалога и его продолжение позже

`session.transcript` хранит весь диалог. Сохраните его в JSON, чтобы позже возобновить сессию:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Транскрипт, сохранённый на Mac, также подойдёт, и наоборот.

## Полный пример

В Cove есть готовый скрипт с этим примером: выберите **Файл › Открыть примеры**, откройте папку `cove-sdk` и затем `apple_foundation_models.py`. Он задаёт вопрос, выводит ответ потоком, создаёт типизированный ответ, вызывает инструмент и сохраняет диалог. См. [Примеры](examples.md).

## Отличия от Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Установка | Встроен | Встроен. `pip install apple-fm-sdk` сообщает, что пакет уже установлен | `pip install apple-fm-sdk`, который собирает Swift-библиотеку Apple |
| Изображения (`fm.ImageAttachment`) | Работают на iOS 27 | Выбрасывают `fm.ImagePromptError` (также `NotImplementedError`) с предложением использовать `python3` | Работают на macOS 27 |
| `model.variant` | На iOS 27 | Всегда `None` | Как в документации Apple |
| `token_count` | iOS 26.4 или новее | iOS 26.4 или новее | Как в документации Apple |
| Всё остальное | Работает | Работает | Работает |

«Всё остальное» означает: `SystemLanguageModel` с `is_available`, `context_size` и `token_count`; `LanguageModelSession` с `respond` (текст, `generating=`, `schema=`, `json_schema=`, `options=`) и `stream_response`; транскрипты; инструменты; `@fm.generable` и `fm.guide`; а также все классы ошибок. То, что Cove не может выполнить, вызывает соответствующую ошибку. Приложение никогда не делает вид, что функция работает, если это не так.

В `python3-linux` приложение закрывает сессию, если она не используется 10 минут, и одновременно может быть открыто не более 16 сессий. Импорт копии пакета от Cove вне Cove вызывает `ImportError` с предложением выполнить `pip install apple-fm-sdk` на Mac.

## Ошибки

Ошибки в обоих интерпретаторах Python соответствуют ошибкам Apple. Все они наследуются от `fm.FoundationModelsError`; ошибки, возникающие во время генерации ответа, также являются `fm.GenerationError`:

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

Другие ошибки: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` и `fm.InvalidGenerationSchemaError`.

Сессия вмещает `model.context_size` токенов. `await model.token_count(prompt)` показывает, сколько токенов занимает промпт. Метод также учитывает `instructions=`, схему, список инструментов или транскрипт.

## Из Node и терминала

`apple_fm_sdk` доступен только в Python. В Node и `cove call` те же возможности предоставляют методы сессии, на которых построена копия пакета в Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) и [close](reference/ai.md#ai.local.session.close), а также [ai.local.countTokens](reference/ai.md#ai.local.countTokens) для подсчёта токенов. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) также возвращает `contextSize`.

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

Для одного вопроса проще использовать [ai.local.generate](reference/ai.md#ai.local.generate).

## Если что-то пошло не так

- **`is_available()` возвращает `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: включите Apple Intelligence в Настройки › Apple Intelligence и Siri. `MODEL_NOT_READY`: модель ещё загружается; подключите устройство к Wi-Fi и питанию и попробуйте позже. `DEVICE_NOT_ELIGIBLE`: это устройство не поддерживает модель, либо установлена iOS ниже 26.
- **В симуляторе.** В симуляторе нет модели. Используйте реальный iPhone или iPad.
- **`token_count` не работает.** Требуется iOS 26.4 или новее. Обновите iOS.
- **`ImagePromptError` в `python3-linux`.** Запустите скрипт через `python3`, который поддерживает изображения на iOS 27.
- **`ImportError` на Mac.** Копия от Cove работает только в Cove. На Mac выполните `pip install apple-fm-sdk`, чтобы установить пакет Apple.

Больше описаний ошибок простыми словами: [Если что-то пошло не так](troubleshooting.md).

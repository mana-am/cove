# Пакет Python від Apple (apple_fm_sdk)

`apple_fm_sdk` — це офіційний пакет Python від Apple для її локальної моделі, що лежить в основі Apple Intelligence. На Mac його встановлюють командою `pip install apple-fm-sdk`. Cove — єдине місце, де він працює на iPhone та iPad. Пакет уже вбудовано, тому `import apple_fm_sdk` працює без жодного встановлення, а скрипт, написаний на Mac, запускається в Cove без змін.

Він використовує ту саму модель, що й [`cove.ai.local`](reference/ai.md#ai.local.generate). Для одного швидкого запитання `cove.ai.local.generate` коротший і працює в Python, Node та терміналі. Використовуйте `apple_fm_sdk` для діалогів, відповідей, що з’являються під час написання, інструментів, які модель може викликати, типізованих відповідей і коду, яким ви ділитеся з Mac.

## Що вам знадобиться

- iOS 26 або новішої версії на iPhone чи iPad із підтримкою Apple Intelligence.
- Увімкнений Apple Intelligence у меню Параметри › Apple Intelligence та Siri і завантажена модель. Завантаження починається після ввімкнення.
- Справжній пристрій. У симуляторі моделі немає.
- Для `token_count` потрібна iOS 26.4 або новіша версія.

Дозволи не запитуються. Усе працює на пристрої, офлайн і безкоштовно.

У Cove є два Python, і в обох є цей пакет. Ваш код однаковий в обох:

- `python3` у терміналі та кнопка Run у редакторі використовують Cove Python (CPython 3.14 усередині програми). Він містить власний пакет Apple без змін.
- `python3-linux` — це Python із Debian у Linux середовищі Cove. Він має копію пакета від Cove з тими самими іменами, аргументами, результатами та помилками. Є кілька відмінностей: див. [Відмінності від Mac](#differences-from-the-mac).

## Запитання та відповідь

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

`respond`, `stream_response` і `call` інструмента є `async`, як у пакеті Apple. Запускайте їх через `asyncio.run`.

Щоб змінити стиль відповідей моделі, передайте параметри:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` вибирає сценарій використання (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) або м’якші обмеження (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Передайте модель у сесію через `fm.LanguageModelSession(model=model)`.

## Показ відповіді під час написання

`stream_response` повертає відповідь у міру того, як модель її пише. Кожне значення — це вся відповідь на цей момент, а не лише нова частина:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Потокове виведення повертає лише текст. Натисніть Ctrl+C, щоб зупинити: модель також зупиниться в програмі.

## Типізовані відповіді з @generable

Опишіть відповідь як клас, і модель заповнить його. `fm.guide` задає призначення кожного поля та обмежує його значення:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` також приймає `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` і `regex`. Без класу передайте `schema=` (`fm.GenerationSchema`) або `json_schema=` (словник). Тоді ви отримаєте `fm.GeneratedContent`; зчитуйте поле через `content.value(str, for_property="name")`.

## Інструменти, які може викликати модель

Інструмент — це функція у вашому скрипті, яку модель викликає під час формування відповіді для даних, яких не може знати:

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

Якщо `call` викликає виняток, модель отримує "Tool error: " із повідомленням і продовжує роботу.

## Діалог

Сесія запам’ятовує сказане, тому наступне запитання може спиратися на попереднє:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Сесія обробляє один запит за раз. Другий запит чекає, доки завершиться перший. Використовуйте окрему сесію для кожного діалогу.

## Збереження та продовження діалогу пізніше

`session.transcript` містить увесь діалог. Збережіть його як JSON і запустіть нову сесію з нього пізніше:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Транскрипт, збережений на Mac, також працюватиме, і навпаки.

## Повний приклад

У Cove є готовий скрипт, який можна запустити: виберіть **File › Open Examples**, відкрийте папку `cove-sdk`, а потім `apple_foundation_models.py`. Він ставить запитання, виводить відповідь потоком, створює типізовану відповідь, викликає інструмент і зберігає діалог. Див. [Приклади](examples.md).

## Відмінності від Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Встановлення | Вбудовано | Вбудовано. `pip install apple-fm-sdk` повідомляє, що пакет уже встановлено | `pip install apple-fm-sdk`, що збирає бібліотеку Swift від Apple |
| Зображення (`fm.ImageAttachment`) | Працюють в iOS 27 | Викликають `fm.ImagePromptError` (також `NotImplementedError`) із підказкою використовувати `python3` | Працюють у macOS 27 |
| `model.variant` | В iOS 27 | Завжди `None` | Як у документації Apple |
| `token_count` | iOS 26.4 або новіша | iOS 26.4 або новіша | Як у документації Apple |
| Усе інше | Працює | Працює | Працює |

«Усе інше» означає: `SystemLanguageModel` із `is_available`, `context_size` і `token_count`; `LanguageModelSession` із `respond` (текст, `generating=`, `schema=`, `json_schema=`, `options=`) і `stream_response`; транскрипти; інструменти; `@fm.generable` та `fm.guide`; а також усі класи помилок. Якщо Cove чогось не підтримує, виникає відповідна помилка. Програма ніколи не вдає, що це працює.

У `python3-linux` програма закриває сесію, якою ніхто не користувався 10 хвилин, і одночасно може бути відкрито щонайбільше 16 сесій. Імпорт копії Cove поза межами Cove викликає `ImportError` із порадою виконати `pip install apple-fm-sdk` на Mac.

## Помилки

Помилки в обох Python такі самі, як у Apple. Усі вони успадковуються від `fm.FoundationModelsError`; помилки під час формування відповіді моделлю також є `fm.GenerationError`:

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

Інші помилки: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` та `fm.InvalidGenerationSchemaError`.

Сесія вміщує `model.context_size` токенів. `await model.token_count(prompt)` показує, скільки токенів займає запит. Вона також підраховує `instructions=`, схему, список інструментів або транскрипт.

## Із Node та термінала

`apple_fm_sdk` доступний лише в Python. Node та `cove call` отримують ті самі можливості через методи сесії, на яких побудовано копію Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) та [close](reference/ai.md#ai.local.session.close), а також [ai.local.countTokens](reference/ai.md#ai.local.countTokens) для підрахунку токенів. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) також повертає `contextSize`.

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

Для одного запитання простіше використати [ai.local.generate](reference/ai.md#ai.local.generate).

## Якщо щось пішло не так

- **`is_available()` повертає `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: увімкніть Apple Intelligence у меню Параметри › Apple Intelligence та Siri. `MODEL_NOT_READY`: модель ще завантажується; підключіть пристрій до Wi-Fi та живлення і спробуйте пізніше. `DEVICE_NOT_ELIGIBLE`: цей пристрій не підтримує модель або версія iOS старіша за 26.
- **У симуляторі.** У симуляторі немає моделі. Використовуйте справжній iPhone або iPad.
- **`token_count` не працює.** Потрібна iOS 26.4 або новіша версія. Оновіть iOS.
- **`ImagePromptError` у `python3-linux`.** Запустіть скрипт через `python3`, який підтримує зображення в iOS 27.
- **`ImportError` на Mac.** Копія Cove працює лише в Cove. На Mac виконайте `pip install apple-fm-sdk`, щоб установити пакет Apple.

Більше помилок простими словами: [Якщо щось пішло не так](troubleshooting.md).

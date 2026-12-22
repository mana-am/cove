# Пакет Python ад Apple (apple_fm_sdk)

`apple_fm_sdk` — гэта афіцыйны пакет Python ад Apple для лакальнай мадэлі на прыладзе, якая ляжыць у аснове Apple Intelligence. На Mac яго ўсталёўваюць камандай `pip install apple-fm-sdk`. Cove — адзінае месца, дзе ён працуе на iPhone і iPad. Ён ужо ўбудаваны, таму `import apple_fm_sdk` працуе без дадатковай усталёўкі, і скрыпт, напісаны на Mac, запускаецца ў Cove без змяненняў.

Ён выкарыстоўвае тую ж мадэль, што і [`cove.ai.local`](reference/ai.md#ai.local.generate). Для аднаго хуткага пытання прасцей узяць `cove.ai.local.generate`, які працуе ў Python, Node і тэрмінале. Выкарыстоўвайце `apple_fm_sdk` для дыялогаў, адказаў, якія з'яўляюцца па меры напісання, інструментаў, якія можа выклікаць мадэль, тыпізаваных адказаў і кода, якім вы дзеліцеся з Mac.

## Што вам спатрэбіцца

- iOS 26 або навейшая версія на iPhone або iPad з падтрымкай Apple Intelligence.
- Уключаны Apple Intelligence у Налады › Apple Intelligence і Siri і спампаваная мадэль. Спампоўка пачынаецца пасля ўключэння.
- Рэальная прылада. На сімулятары мадэлі няма.
- Для `token_count` патрэбна iOS 26.4 або навейшая.

Ніякіх дазволаў не патрабуецца. Усё працуе на прыладзе, афлайн і бясплатна.

У Cove ёсць два Python, і ў абодвух ёсць гэты пакет. Ваш код у абодвух аднолькавы:

- `python3` у тэрмінале і кнопка Run у рэдактары выкарыстоўваюць Cove Python (CPython 3.14 унутры праграмы). Там знаходзіцца ўласны пакет Apple без змяненняў.
- `python3-linux` — гэта Python ад Debian у Linux-асяроддзі Cove. Там стаіць копія пакета ад Cove з тымі ж назвамі, аргументамі, вынікамі і памылкамі. Некаторыя дэталі адрозніваюцца: глядзіце [Адрозненні ад Mac](#differences-from-the-mac).

## Пытанне і адказ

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

`respond`, `stream_response` і метад `call` інструмента з'яўляюцца `async`, як і ў пакеце Apple. Запускайце іх праз `asyncio.run`.

Каб змяніць стыль адказаў мадэлі, перадайце параметры:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` выбірае сцэнар выкарыстання (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) або больш мяккія абмежаванні (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Перадайце мадэль у сесію праз `fm.LanguageModelSession(model=model)`.

## Паказ адказу па меры напісання

`stream_response` вяртае адказ пакуль мадэль яго піша. Кожнае значэнне — гэта ўвесь адказ на гэты момант, а не толькі новая частка:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Стрымінг вяртае толькі тэкст. Націсніце Ctrl+C, каб спыніць: мадэль спыніцца і ў праграме.

## Тыпізаваныя адказы з @generable

Апішыце адказ як клас, і мадэль запоўніць яго. `fm.guide` тлумачыць, што азначае кожнае поле, і абмяжоўвае яго значэнні:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` таксама прымае `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` і `regex`. Без класа перадайце `schema=` (аб'ект `fm.GenerationSchema`) або `json_schema=` (слоўнік). Тады вы атрымаеце `fm.GeneratedContent`; прачытаць поле можна праз `content.value(str, for_property="name")`.

## Інструменты, якія можа выклікаць мадэль

Інструмент — гэта функцыя ў вашым скрыпце, якую мадэль выклікае падчас адказу, каб даведацца тое, чаго не ведае:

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

Калі `call` выкліча выключэнне, мадэль атрымае "Tool error: " і паведамленне пра памылку, і працягне працу.

## Дыялог

Сесія запамінае сказанае, таму наступнае пытанне можа абапірацца на папярэдняе:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Сесія апрацоўвае адзін запыт за раз. Другі запыт чакае, пакуль завершыцца першы. Выкарыстоўвайце асобную сесію для кожнага дыялогу.

## Захаванне дыялогу і працяг пазней

`session.transcript` захоўвае ўвесь дыялог. Захавайце яго ў JSON, каб пазней запусціць з яго новую сесію:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Гісторыя дыялогу, захаваная на Mac, таксама падыдзе, і наадварот.

## Поўны прыклад

У Cove гэты прыклад ужо ёсць у выглядзе гатовага скрыпта: выберыце **File › Open Examples**, адкрыйце папку `cove-sdk`, а потым `apple_foundation_models.py`. Ён задае пытанне, стрыміць адказ, стварае тыпізаваны адказ, выклікае інструмент і захоўвае дыялог. Глядзіце [Прыклады](examples.md).

## Адрозненні ад Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Усталёўка | Убудаваны | Убудаваны. `pip install apple-fm-sdk` пакажа, што пакет ужо ўсталяваны | `pip install apple-fm-sdk`, які збірае бібліятэку Swift ад Apple |
| Выявы (`fm.ImageAttachment`) | Працуюць на iOS 27 | Выклікаюць `fm.ImagePromptError` (таксама `NotImplementedError`) з парадай выкарыстоўваць `python3` | Працуюць на macOS 27 |
| `model.variant` | На iOS 27 | Заўсёды `None` | Як у дакументацыі Apple |
| `token_count` | iOS 26.4 або навейшая | iOS 26.4 або навейшая | Як у дакументацыі Apple |
| Усё астатняе | Працуе | Працуе | Працуе |

«Усё астатняе» азначае: `SystemLanguageModel` з `is_available`, `context_size` і `token_count`; `LanguageModelSession` з `respond` (тэкст, `generating=`, `schema=`, `json_schema=`, `options=`) і `stream_response`; гісторыі дыялогаў; інструменты; `@fm.generable` і `fm.guide`; і ўсе класы памылак. Тое, што Cove не можа выканаць, выклікае адпаведную памылку. Праграма ніколі не робіць выгляд, што ўсё працуе.

У `python3-linux` праграма закрывае сесію, якой ніхто не карыстаўся 10 хвілін, і адначасова можа быць адкрыта не больш за 16 сесій. Імпарт копіі Cove па-за межамі Cove выклікае `ImportError` і падкажа выканаць `pip install apple-fm-sdk` на Mac.

## Памылкі

У абодвух Python памылкі такія ж, як у Apple. Усе яны з'яўляюцца `fm.FoundationModelsError`; памылкі падчас адказу мадэлі таксама належаць да `fm.GenerationError`:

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

Іншыя памылкі: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` і `fm.InvalidGenerationSchemaError`.

Сесія змяшчае `model.context_size` токенаў. `await model.token_count(prompt)` паказвае, колькі токенаў займае запыт. Таксама можна палічыць `instructions=`, схему, спіс інструментаў або гісторыю дыялогу.

## З Node і тэрмінала

`apple_fm_sdk` працуе толькі ў Python. Node і `cove call` атрымліваюць тыя ж магчымасці праз метады сесіі, на якіх пабудавана копія ў Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) і [close](reference/ai.md#ai.local.session.close), а таксама [ai.local.countTokens](reference/ai.md#ai.local.countTokens) для падліку токенаў. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) таксама вяртае `contextSize`.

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

Для аднаго пытання прасцей выкарыстоўваць [ai.local.generate](reference/ai.md#ai.local.generate).

## Калі нешта пайшло не так

- **`is_available()` вяртае `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: уключыце Apple Intelligence у Налады › Apple Intelligence і Siri. `MODEL_NOT_READY`: мадэль яшчэ спампоўваецца; пакіньце прыладу на Wi-Fi і зарадцы і паспрабуйце пазней. `DEVICE_NOT_ELIGIBLE`: гэта прылада не можа запускаць мадэль або версія iOS старэйшая за 26.
- **На сімулятары.** На сімулятары мадэлі няма. Выкарыстоўвайце рэальны iPhone або iPad.
- **`token_count` не працуе.** Патрэбна iOS 26.4 або навейшая. Абнавіце iOS.
- **`ImagePromptError` у `python3-linux`.** Запусціце скрыпт праз `python3`, які падтрымлівае выявы на iOS 27.
- **`ImportError` на Mac.** Копія ад Cove працуе толькі ў Cove. На Mac выканайце `pip install apple-fm-sdk`, каб усталяваць пакет Apple.

Больш падрабязна пра памылкі простымі словамі: [Калі нешта пайшло не так](troubleshooting.md).

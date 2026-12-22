# Apple'дын Python пакети (apple_fm_sdk)

`apple_fm_sdk` — Apple'дын түзмөктөгү модели, башкача айтканда Apple Intelligence'тин артында турган модель үчүн расмий Python пакети. Mac'та аны `pip install apple-fm-sdk` менен орнотосуз. Cove — бул пакет iPhone жана iPad'да иштеген жалгыз жер. Ал ичине камтылган, андыктан `import apple_fm_sdk` эч нерсе орнотпостон иштейт жана Mac'та жазылган скрипт Cove'до өзгөртүүсүз иштей берет.

Ал [`cove.ai.local`](reference/ai.md#ai.local.generate) сыяктуу эле моделди колдонот. Бир тез суроо үчүн `cove.ai.local.generate` кыскараак болуп, Python, Node жана терминалда иштейт. Баарлашуулар, жазылып жаткан учурда көрүнгөн жооптор, модель чакыра алган куралдар, типтештирилген жооптор жана Mac менен бөлүшкөн код үчүн `apple_fm_sdk` колдонуңуз.

## Эмнелер керек

- iOS 26 же андан кийинкиси, Apple Intelligence'ти колдогон iPhone же iPad'да.
- Жөндөөлөр › Apple Intelligence & Siri бөлүмүндө Apple Intelligence күйгүзүлгөн жана модель жүктөлгөн болушу керек. Күйгүзгөндө жүктөө башталат.
- Чыныгы түзмөк. Симулятордо модель жок.
- `token_count` үчүн iOS 26.4 же андан кийинкиси керек.

Эч кандай уруксат суралбайт. Баары түзмөктө, оффлайн жана акысыз иштейт.

Cove'до эки Python бар жана экөөндө тең пакет бар. Кодуңуз экөөндө тең бирдей:

- Терминалдагы `python3` жана редактордун Run баскычы Cove Python'ду (колдонмонун ичиндеги CPython 3.14) колдонот. Анда Apple'дын өз пакети өзгөртүүсүз турат.
- `python3-linux` — Cove'дун Linux'ундагы Debian'дын Python'у. Анда Cove'дун пакет көчүрмөсү бар, аталыштары, аргументтери, натыйжалары жана каталары бирдей. Айрым нерселер айырмаланат: [Mac'тан айырмачылыктары](#differences-from-the-mac) бөлүмүн караңыз.

## Суроо жана жооп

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

Apple'дын пакетиндегидей эле `respond`, `stream_response` жана куралдын `call` функциялары `async` болуп саналат. Аларды `asyncio.run` менен иштетиңиз.

Модель кандай жазарын өзгөртүү үчүн параметрлерди бериңиз:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` колдонуу сценарийин (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) же жумшагыраак чектөөлөрдү (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) тандайт. Моделди сессияга `fm.LanguageModelSession(model=model)` аркылуу бериңиз.

## Жоопту жазылып жатканда көрсөтүү

`stream_response` жоопту модель жазып жаткан учурда берет. Ар бир маани жаңы бөлүктү гана эмес, ошол учурга чейинки бүтүндөй жоопту камтыйт:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Агым аркылуу текст гана берилет. Токтотуу үчүн Ctrl+C басыңыз: модель колдонмодо да токтойт.

## @generable менен типтештирилген жооптор

Жоопту класс катары сүрөттөңүз, ошондо модель аны толтурат. `fm.guide` ар бир талаа эмне экенин көрсөтүп, анын маанилерин чектейт:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` ошондой эле `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` жана `regex` параметрлерин кабыл алат. Класссыз `schema=` (`fm.GenerationSchema`) же `json_schema=` (dict) бериңиз. Анда `fm.GeneratedContent` аласыз; талааны `content.value(str, for_property="name")` менен окуңуз.

## Модель чакыра алган куралдар

Курал — бул модель билбей турган нерселер үчүн жооп берип жатканда чакыра алган скриптиндеги функция:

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

Эгер `call` ката чыгарса, модель "Tool error: " жана билдирүүнү алып, ишин улантат.

## Баарлашуу

Сессия айтылгандарды эстеп калат, андыктан кийинки суроо мурункусуна таяна алат:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Сессия бир убакта бир гана сурамга жооп берет. Экинчи сурам биринчиси бүткөнчө күтөт. Ар бир баарлашуу үчүн өзүнчө сессия колдонуңуз.

## Баарлашууну сактоо жана кийин улантуу

`session.transcript` бүт баарлашууну сактайт. Аны JSON катары сактап, кийинчерээк андан жаңы сессия баштаңыз:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac'та сакталган транскрипт да иштейт, ошондой эле тескерисинче да иштейт.

## Толук мисал

Cove'до муну иштетүүгө боло турган скрипт катары таба аласыз: **File › Open Examples** тандап, `cove-sdk` папкасын, андан соң `apple_foundation_models.py` файлын ачыңыз. Ал суроо берет, жоопту агым менен көрсөтөт, типтештирилген жооп түзөт, курал чакырат жана баарлашууну сактайт. [Мисалдар](examples.md) бөлүмүн караңыз.

## Mac'тан айырмачылыктары

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Орнотуу | Ичине камтылган | Ичине камтылган. `pip install apple-fm-sdk` мурунтан эле орнотулганын айтат | `pip install apple-fm-sdk`, ал Apple'дын Swift китепканасын чогултат |
| Сүрөттөр (`fm.ImageAttachment`) | iOS 27'де иштейт | `python3` колдонууну айткан `fm.ImagePromptError` (ошондой эле `NotImplementedError`) катасын чыгарат | macOS 27'де иштейт |
| `model.variant` | iOS 27'де | Ар дайым `None` | Apple'дын документтериндегидей |
| `token_count` | iOS 26.4 же андан кийинкиси | iOS 26.4 же андан кийинкиси | Apple'дын документтериндегидей |
| Калган баары | Иштейт | Иштейт | Иштейт |

"Калган баары" дегенге булар кирет: `is_available`, `context_size` жана `token_count` менен `SystemLanguageModel`; `respond` (текст, `generating=`, `schema=`, `json_schema=`, `options=`) жана `stream_response` менен `LanguageModelSession`; транскрипттер; куралдар; `@fm.generable` жана `fm.guide`; ошондой эле бардык ката класстары. Cove аткара албаган нерсе ошону айткан катаны чыгарат. Ал эч качан иштеп жаткандай түр көрсөтпөйт.

`python3-linux` чөйрөсүндө колдонмо эч ким 10 мүнөт колдонбогон сессияны жабат жана бир убакта эң көп дегенде 16 сессия ачык болот. Cove'дун көчүрмөсүн Cove'дон тышкары импорттоо `ImportError` катасын чыгарып, Mac'та `pip install apple-fm-sdk` иштетүүнү айтат.

## Каталар

Каталар эки Python'до тең Apple'дыкы. Алардын баары `fm.FoundationModelsError`; модель жооп берип жаткандагы каталар ошондой эле `fm.GenerationError` болуп саналат:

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

Башкалары: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` жана `fm.InvalidGenerationSchemaError`.

Сессия `model.context_size` токенди кармайт. `await model.token_count(prompt)` сурам канча токен аларын көрсөтөт. Ал ошондой эле `instructions=`, схеманы, куралдардын тизмесин же транскриптти эсептейт.

## Node жана терминалдан

`apple_fm_sdk` Python үчүн гана. Node жана `cove call` ошол эле мүмкүнчүлүктөрдү Cove'дун көчүрмөсү негизделген сессия методдорунан алышат: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) жана [close](reference/ai.md#ai.local.session.close), ал эми токендер үчүн [ai.local.countTokens](reference/ai.md#ai.local.countTokens). [ai.local.getStatus](reference/ai.md#ai.local.getStatus) ошондой эле `contextSize` маанисин берет.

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

Бир суроо үчүн [ai.local.generate](reference/ai.md#ai.local.generate) жөнөкөйүрөөк.

## Бир нерсе туура эмес болгондо

- **`is_available()` `(False, reason)` кайтарат.** `APPLE_INTELLIGENCE_NOT_ENABLED`: Жөндөөлөр › Apple Intelligence & Siri бөлүмүнөн Apple Intelligence'ти күйгүзүңүз. `MODEL_NOT_READY`: модель дагы эле жүктөлүүдө; түзмөктү Wi-Fi жана кубаттоого коюп, кийинчерээк кайра аракет кылыңыз. `DEVICE_NOT_ELIGIBLE`: бул түзмөк моделди иштете албайт же iOS 26'дан эски.
- **Симулятордо.** Симулятордо модель жок. Чыныгы iPhone же iPad колдонуңуз.
- **`token_count` иштебей жатат.** Ага iOS 26.4 же андан кийинкиси керек. iOS'ту жаңыртыңыз.
- **`python3-linux` чөйрөсүндө `ImagePromptError`.** Скриптти `python3` менен иштетиңиз, ал iOS 27'де сүрөттөрдү кабыл алат.
- **Mac'та `ImportError`.** Cove'дун көчүрмөсү Cove'до гана иштейт. Mac'та Apple'дын пакетин алуу үчүн `pip install apple-fm-sdk` иштетиңиз.

Жөнөкөй сөз менен көбүрөөк каталар: [Бир нерсе туура эмес болгондо](troubleshooting.md).

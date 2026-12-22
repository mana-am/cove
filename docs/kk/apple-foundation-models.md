# Apple-дың Python пакеті (apple_fm_sdk)

`apple_fm_sdk` — Apple-дың құрылғыдағы моделіне, яғни Apple Intelligence негізіндегі модельге арналған ресми Python пакеті. Mac-та оны `pip install apple-fm-sdk` арқылы орнатасыз. Cove — оны iPhone мен iPad-та іске қоса алатын жалғыз орын. Ол кіріктірілген, сондықтан `import apple_fm_sdk` ештеңе орнатпай-ақ жұмыс істейді, ал Mac-та жазылған скрипт Cove-та өзгеріссіз іске қосылады.

Ол [`cove.ai.local`](reference/ai.md#ai.local.generate) сияқты модельді пайдаланады. Бір жылдам сұрақ үшін `cove.ai.local.generate` қысқарақ әрі Python, Node және терминалда жұмыс істейді. Диалогтар, жазылу барысында көрінетін жауаптар, модель шақыра алатын құралдар, типтелген жауаптар және Mac-пен бөлісетін код үшін `apple_fm_sdk` қолданыңыз.

## Не қажет

- iOS 26 немесе одан кейінгі нұсқасы, Apple Intelligence қолдайтын iPhone немесе iPad құрылғысында.
- Settings › Apple Intelligence & Siri бөлімінде Apple Intelligence қосулы болуы және модель жүктелген болуы тиіс. Оны қосқан кезде жүктеу басталады.
- Нақты құрылғы. Симуляторда бұл модель жоқ.
- `token_count` үшін iOS 26.4 немесе одан кейінгі нұсқасы қажет.

Ешқандай рұқсат сұралмайды. Бәрі құрылғыда, офлайн және тегін жұмыс істейді.

Cove-та екі Python бар және екеуінде де бұл пакет бар. Екеуінде де кодыңыз бірдей:

- Терминалдағы `python3` және редактордың Run батырмасы Cove Python (қолданба ішіндегі CPython 3.14) қолданады. Онда Apple-дың өз пакеті өзгеріссіз орнатылған.
- `python3-linux` — Cove-тың Linux ортасындағы Debian Python-ы. Онда Cove-тың пакет көшірмесі бар, атаулары, аргументтері, нәтижелері мен қателері бірдей. Бірнеше айырмашылық бар: [Mac-тан айырмашылықтары](#differences-from-the-mac) бөлімін қараңыз.

## Сұрақ пен жауап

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

Apple пакетіндегідей `respond`, `stream_response` және құралдың `call` әдісі `async` болып табылады. Оларды `asyncio.run` арқылы іске қосыңыз.

Модельдің қалай жазатынын өзгерту үшін опцияларды беріңіз:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` қолдану сценарийін (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) немесе жұмсағырақ шектеулерді (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) таңдайды. Модельді сессияға `fm.LanguageModelSession(model=model)` арқылы беріңіз.

## Жауапты жазылу барысында көрсету

`stream_response` модель жазып жатқан кезде жауапты береді. Әр мән тек жаңа бөлікті емес, осы уақытқа дейінгі бүкіл жауапты қамтиды:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Ағын тек мәтін береді. Тоқтату үшін Ctrl+C пернелерін басыңыз: модель қолданбада да тоқтайды.

## @generable арқылы типтелген жауаптар

Жауапты класс ретінде сипаттаңыз, сонда модель оны толтырады. `fm.guide` әр өрістің не екенін айтады және оның мәндерін шектейді:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` сондай-ақ `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` және `regex` параметрлерін қабылдайды. Классыз қолдану үшін `schema=` (`fm.GenerationSchema`) немесе `json_schema=` (dict) беріңіз. Сонда сіз `fm.GeneratedContent` аласыз; өрісті `content.value(str, for_property="name")` арқылы оқыңыз.

## Модель шақыра алатын құралдар

Құрал — бұл модель жауап беру кезінде өзі біле алмайтын нәрселер үшін шақыратын скриптіңіздегі функция:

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

Егер `call` ерекше жағдай (exception) тудырса, модель "Tool error: " және хабарламаны алады да, жұмысын жалғастырады.

## Диалог

Сессия айтылғандарды есте сақтайды, сондықтан келесі сұрақ алдыңғысына сүйене алады:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Сессия бір уақытта бір сұрауға жауап береді. Екінші сұрау біріншісі аяқталғанша күтеді. Әр диалог үшін бөлек сессия қолданыңыз.

## Диалогты сақтау және кейін жалғастыру

`session.transcript` бүкіл диалогты сақтайды. Оны JSON ретінде сақтап, кейін одан жаңа сессия бастаңыз:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac-та сақталған транскрипт те жұмыс істейді, және керісінше де солай.

## Толық мысал

Cove-та мұны іске қосуға болатын скрипт ретінде таба аласыз: **File › Open Examples** таңдап, `cove-sdk` қалтасын, содан кейін `apple_foundation_models.py` файлын ашыңыз. Ол сұрақ қояды, жауапты ағынмен береді, типтелген жауап жасайды, құралды шақырады және диалогты сақтайды. [Мысалдар](examples.md) бөлімін қараңыз.

## Mac-тан айырмашылықтары

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Орнату | Кіріктірілген | Кіріктірілген. `pip install apple-fm-sdk` орнатылғанын айтады | Apple-дың Swift кітапханасын құрастыратын `pip install apple-fm-sdk` |
| Суреттер (`fm.ImageAttachment`) | iOS 27-де жұмыс істейді | `python3` қолдануды айтатын `fm.ImagePromptError` (сондай-ақ `NotImplementedError`) тудырады | macOS 27-де жұмыс істейді |
| `model.variant` | iOS 27-де | Әрқашан `None` | Apple құжаттамасындағыдай |
| `token_count` | iOS 26.4 немесе одан кейінгі | iOS 26.4 немесе одан кейінгі | Apple құжаттамасындағыдай |
| Қалғанының бәрі | Жұмыс істейді | Жұмыс істейді | Жұмыс істейді |

"Қалғанының бәрі" мыналарды білдіреді: `is_available`, `context_size` және `token_count` бар `SystemLanguageModel`; `respond` (мәтін, `generating=`, `schema=`, `json_schema=`, `options=`) және `stream_response` бар `LanguageModelSession`; транскрипттер; құралдар; `@fm.generable` және `fm.guide`; және барлық қате кластары. Cove істей алмайтын нәрсе осыны айтатын қате тудырады. Ол ешқашан жұмыс істеп тұрғандай кейіп танытпайды.

`python3-linux` ішінде қолданба 10 минут бойы ешкім пайдаланбаған сессияны жабады және бір уақытта ең көбі 16 сессия ашық бола алады. Cove-тың көшірмесін Cove-тан тыс импорттау `ImportError` тудырады және Mac-та `pip install apple-fm-sdk` орындауды сұрайды.

## Қателер

Екі Python-да да қателер Apple-дікі. Олардың барлығы `fm.FoundationModelsError` болып табылады; модель жауап беру кезіндегі қателер сонымен қатар `fm.GenerationError` болады:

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

Басқалары: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` және `fm.InvalidGenerationSchemaError`.

Сессия `model.context_size` токенін сақтайды. `await model.token_count(prompt)` сұраудың қанша токен алатынын айтады. Ол сондай-ақ `instructions=`, схеманы, құралдар тізімін немесе транскриптті де есептейді.

## Node және терминалдан

`apple_fm_sdk` тек Python-ға арналған. Node және `cove call` дәл сол мүмкіндіктерді Cove-тың көшірмесі негізделген сессия әдістерінен алады: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) және [close](reference/ai.md#ai.local.session.close), токендер үшін [ai.local.countTokens](reference/ai.md#ai.local.countTokens) бар. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) сондай-ақ `contextSize` береді.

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

Бір сұрақ үшін [ai.local.generate](reference/ai.md#ai.local.generate) қарапайымдау.

## Бірдеңе дұрыс болмағанда

- **`is_available()` `(False, reason)` қайтарады.** `APPLE_INTELLIGENCE_NOT_ENABLED`: Settings › Apple Intelligence & Siri бөлімінде Apple Intelligence қосыңыз. `MODEL_NOT_READY`: модель әлі жүктеліп жатыр; құрылғыны Wi-Fi мен қуат көзіне қосып, кейінірек қайталап көріңіз. `DEVICE_NOT_ELIGIBLE`: бұл құрылғы модельді іске қоса алмайды немесе iOS 26-дан ескі.
- **Симуляторда.** Симуляторда модель жоқ. Нақты iPhone немесе iPad қолданыңыз.
- **`token_count` істемейді.** Оған iOS 26.4 немесе одан кейінгі нұсқасы қажет. iOS-ты жаңартыңыз.
- **`python3-linux` ішінде `ImagePromptError`.** Скриптті iOS 27-де суреттерді қабылдайтын `python3` арқылы іске қосыңыз.
- **Mac-та `ImportError`.** Cove-тың көшірмесі тек Cove ішінде жұмыс істейді. Mac-та Apple пакетін алу үшін `pip install apple-fm-sdk` іске қосыңыз.

Қарапайым тілдегі басқа қателер: [Бірдеңе дұрыс болмағанда](troubleshooting.md).

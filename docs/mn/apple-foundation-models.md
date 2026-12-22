# Apple-ийн Python багц (apple_fm_sdk)

`apple_fm_sdk` нь Apple Intelligence-ийн ард байдаг төхөөрөмж дээрх загварт зориулсан Apple-ийн албан ёсны Python багц юм. Mac дээр та үүнийг `pip install apple-fm-sdk`-ээр суулгадаг. Cove бол үүнийг iPhone болон iPad дээр ажиллуулдаг цорын ганц газар юм. Энэ нь дотроо суурилагдсан тул юу ч суулгалгүйгээр `import apple_fm_sdk` ажиллах ба Mac дээр бичсэн скрипт тань Cove дээр өөрчлөлтгүй ажиллана.

Энэ нь [`cove.ai.local`](reference/ai.md#ai.local.generate)-тай ижил загварыг ашигладаг. Нэг шуурхай асуултад `cove.ai.local.generate` нь илүү богино бөгөөд Python, Node болон терминал дээр ажилладаг. Харилцан яриа, бичигдэж байхдаа харагдах хариулт, загварын дуудаж чадах хэрэгслүүд, төрөлжүүлсэн хариулт болон Mac-тай хуваалцах кодын хувьд `apple_fm_sdk`-г ашиглаарай.

## Танд юу хэрэгтэй вэ

- Apple Intelligence-ийг дэмждэг iPhone эсвэл iPad дээрх iOS 26 буюу түүнээс хойших хувилбар.
- Тохиргоо › Apple Intelligence & Siri хэсэгт Apple Intelligence-ийг асааж, загварыг татсан байх. Асаах үед таталт эхэлнэ.
- Бодит төхөөрөмж. Симулятор дээр загвар байхгүй.
- `token_count`-д iOS 26.4 буюу түүнээс хойших хувилбар шаардлагатай.

Ямар ч зөвшөөрөл асуухгүй. Бүх зүйл төхөөрөмж дээр, офлайн бөгөөд үнэгүй ажиллана.

Cove нь хоёр Python-той бөгөөд хоёуланд нь энэ багц бий. Таны код хоёуланд нь ижил байна:

- Терминал дахь `python3` болон засварлагчийн Run товч нь Cove Python-г (апп доторх CPython 3.14) ашигладаг. Үүнд Apple-ийн өөрийн багц өөрчлөлтгүйгээр бий.
- `python3-linux` нь Cove-ийн Linux дахь Debian-ийн Python юм. Үүнд ижил нэр, аргумент, үр дүн болон алдаануудтай Cove-ийн хуулбар бий. Цөөн хэдэн зүйл ялгаатай: [Mac-аас ялгаатай талууд](#differences-from-the-mac)-г үзнэ үү.

## Асуулт ба хариулт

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

Apple-ийн багцын адилаар `respond`, `stream_response` болон хэрэгслийн `call` нь `async` байна. Тэдгээрийг `asyncio.run`-аар ажиллуулна уу.

Загвар хэрхэн бичихийг өөрчлөхийн тулд сонголтуудыг дамжуулна уу:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` нь хэрэглээний тохиолдол (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) эсвэл илүү сул хязгаарлалтыг (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) сонгодог. Загварыг `fm.LanguageModelSession(model=model)`-оор сесс рүү өгнө үү.

## Хариултыг бичигдэж байх үед нь харуулах

`stream_response` нь загвар бичиж байх зуур хариултыг өгдөг. Утга бүр нь зөвхөн шинэ хэсэг биш, өмнөх бүх хариултыг агуулна:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Урсгал нь зөвхөн текст өгнө. Зогсоохын тулд Ctrl+C дарна уу: загвар апп дотор ч мөн зогсоно.

## @generable ашиглан төрөлжүүлсэн хариулт авах

Хариултыг класс хэлбэрээр тодорхойлоход загвар түүнийг бөглөж өгнө. `fm.guide` нь талбар бүр юу болохыг хэлж, утгыг нь хязгаарладаг:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` нь мөн `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` болон `regex`-г авдаг. Классгүйгээр ашиглах бол `schema=` (`fm.GenerationSchema`) эсвэл `json_schema=` (dict) дамжуулна уу. Тэгвэл та `fm.GeneratedContent` авах ба талбарыг `content.value(str, for_property="name")`-ээр уншина.

## Загварын дуудаж чадах хэрэгслүүд

Хэрэгсэл гэдэг нь загварын мэдэх боломжгүй зүйлсийн талаар хариулах зуураа дууддаг таны скрипт дэх функц юм:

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

Хэрэв `call` нь алдаа гаргавал загвар "Tool error: " болон зурвасыг хүлээн авч, цааш үргэлжлүүлнэ.

## Харилцан яриа

Сесс нь юу яригдсаныг санадаг тул дараагийн асуулт нь өмнөх дээрээ тулгуурлан үргэлжилж чадна:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Сесс нь нэг удаад нэг хүсэлтэд хариулдаг. Хоёр дахь хүсэлт нь эхнийх нь дуусах хүртэл хүлээнэ. Харилцан яриа бүрд нэг сесс ашиглаарай.

## Харилцан яриаг хадгалж, дараа нь үргэлжлүүлэх

`session.transcript` нь бүх харилцан яриаг хадгалдаг. Үүнийг JSON хэлбэрээр хадгалаад, дараа нь түүнээс шинэ сесс эхлүүлээрэй:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac дээр хадгалсан бичлэг ч мөн ажиллах ба эсрэгээрээ ч мөн адил.

## Бүрэн жишээ

Cove нь таны ажиллуулж болох скрипттэй хамт ирдэг: **File › Open Examples**-г сонгоод, `cove-sdk` хавтас болон `apple_foundation_models.py`-г нээнэ үү. Энэ нь асуулт асууж, хариултыг урсгалаар харуулж, төрөлжүүлсэн хариулт үүсгэж, хэрэгсэл дуудаж, харилцан яриаг хадгалдаг. [Жишээнүүд](examples.md)-г үзнэ үү.

## Mac-аас ялгаатай талууд

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Суулгалт | Дотроо суурилагдсан | Дотроо суурилагдсан. `pip install apple-fm-sdk` нь аль хэдийн суусан гэж хэлнэ | `pip install apple-fm-sdk`, энэ нь Apple-ийн Swift санг бүтээнэ |
| Зураг (`fm.ImageAttachment`) | iOS 27 дээр ажиллана | `python3` ашиглахыг зөвлөсөн `fm.ImagePromptError` (мөн `NotImplementedError`) гаргана | macOS 27 дээр ажиллана |
| `model.variant` | iOS 27 дээр | Үргэлж `None` | Apple-ийн баримт бичигт зааснаар |
| `token_count` | iOS 26.4 буюу түүнээс хойших | iOS 26.4 буюу түүнээс хойших | Apple-ийн баримт бичигт зааснаар |
| Бусад бүх зүйл | Ажиллана | Ажиллана | Ажиллана |

"Бусад бүх зүйл" гэдэгт: `is_available`, `context_size` ба `token_count`-тай `SystemLanguageModel`; `respond` (текст, `generating=`, `schema=`, `json_schema=`, `options=`) ба `stream_response`-тай `LanguageModelSession`; бичлэгүүд; хэрэгслүүд; `@fm.generable` ба `fm.guide`; болон бүх алдааны ангиуд орно. Cove-ийн хийж чадахгүй зүйл нь үүнийг мэдэгдсэн алдаа гаргана. Энэ нь хэзээ ч ажиллаж байгаа мэт дүр эсгэхгүй.

`python3-linux` дээр апп нь 10 минутын турш хэн ч ашиглаагүй сессийг хаадаг бөгөөд нэг дор хамгийн ихдээ 16 сесс нээлттэй байх боломжтой. Cove-ийн хуулбарыг Cove-оос гадна импортлоход `ImportError` гарч, Mac дээр `pip install apple-fm-sdk` хийхийг зөвлөнө.

## Алдаанууд

Хоёр Python-д хоёуланд нь алдаанууд нь Apple-ийнх байна. Бүгд `fm.FoundationModelsError` бөгөөд загвар хариулах үеийн алдаанууд нь мөн `fm.GenerationError` байна:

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

Бусад нь: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` болон `fm.InvalidGenerationSchemaError`.

Нэг сесс нь `model.context_size` токен хадгалдаг. `await model.token_count(prompt)` нь тухайн промпт хэдэн токен зарцуулахыг хэлнэ. Мөн энэ нь `instructions=`, схем, хэрэгслүүдийн жагсаалт эсвэл бичлэгийг тоолдог.

## Node болон терминалаас ашиглах

`apple_fm_sdk` нь зөвхөн Python-д зориулагдсан. Node болон `cove call` нь Cove-ийн хуулбар дээр суурилсан сессийн функцүүдээс ижил боломжуудыг авдаг: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) болон [close](reference/ai.md#ai.local.session.close), мөн токен тоолоход [ai.local.countTokens](reference/ai.md#ai.local.countTokens). [ai.local.getStatus](reference/ai.md#ai.local.getStatus) нь мөн `contextSize`-г өгдөг.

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

Нэг асуултад [ai.local.generate](reference/ai.md#ai.local.generate) нь илүү энгийн.

## Ямар нэг зүйл буруу болбол

- **`is_available()` нь `(False, reason)` буцаавал.** `APPLE_INTELLIGENCE_NOT_ENABLED`: Тохиргоо › Apple Intelligence & Siri хэсгээс Apple Intelligence-ийг асаана уу. `MODEL_NOT_READY`: загвар татагдсаар байна; төхөөрөмжийг Wi-Fi болон тэжээлд залгаатай байлгаад дараа дахин оролдоно уу. `DEVICE_NOT_ELIGIBLE`: энэ төхөөрөмж загварыг ажиллуулж чадахгүй, эсвэл iOS нь 26-аас хуучин байна.
- **Симулятор дээр.** Симулятор дээр загвар байхгүй. Бодит iPhone эсвэл iPad ашиглана уу.
- **`token_count` амжилтгүй болбол.** Үүнд iOS 26.4 буюу түүнээс хойших хувилбар шаардлагатай. iOS-оо шинэчилнэ үү.
- **`python3-linux` дээр `ImagePromptError` гарвал.** Скриптийг iOS 27 дээр зураг авдаг `python3`-аар ажиллуулна уу.
- **Mac дээр `ImportError` гарвал.** Cove-ийн хуулбар зөвхөн Cove дотор ажиллана. Mac дээр Apple-ийн багцыг авахын тулд `pip install apple-fm-sdk` ажиллуулна уу.

Энгийн үгээр тайлбарласан бусад алдаанууд: [Ямар нэг зүйл буруу болбол](troubleshooting.md).

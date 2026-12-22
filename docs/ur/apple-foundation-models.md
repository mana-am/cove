# Apple کا Python پیکیج (apple_fm_sdk)

`apple_fm_sdk` Apple کے آن ڈیوائس ماڈل کے لیے آفیشل Python پیکیج ہے، جو Apple Intelligence کے پیچھے کام کرنے والا ماڈل ہے۔ Mac پر آپ اسے `pip install apple-fm-sdk` کے ذریعے انسٹال کرتے ہیں۔ iPhone اور iPad پر یہ صرف Cove میں چلتا ہے۔ یہ پہلے سے موجود ہے، اس لیے کچھ انسٹال کیے بغیر `import apple_fm_sdk` کام کرتا ہے، اور جو اسکرپٹ آپ نے Mac پر لکھا ہے وہ Cove میں بغیر کسی تبدیلی کے چلتا ہے۔

یہ وہی ماڈل استعمال کرتا ہے جو [`cove.ai.local`](reference/ai.md#ai.local.generate) استعمال کرتا ہے۔ ایک فوری سوال کے لیے `cove.ai.local.generate` مختصر ہے، اور یہ Python، Node اور ٹرمینل میں کام کرتا ہے۔ گفتگو، لکھے جانے کے ساتھ ساتھ ظاہر ہونے والے جوابات، ماڈل کے کال کرنے کے قابل ٹولز، ٹائپ شدہ جوابات، اور Mac کے ساتھ شیئر کیے جانے والے کوڈ کے لیے `apple_fm_sdk` استعمال کریں۔

## آپ کو کیا چاہیے

- iOS 26 یا اس سے نیا ورژن، ایسے iPhone یا iPad پر جو Apple Intelligence کو سپورٹ کرتا ہو۔
- Settings › Apple Intelligence & Siri میں Apple Intelligence آن ہو، اور ماڈل ڈاؤن لوڈ ہو۔ جب آپ اسے آن کرتے ہیں تو ڈاؤن لوڈ شروع ہو جاتا ہے۔
- ایک حقیقی ڈیوائس۔ سمیولیٹر میں ماڈل موجود نہیں ہوتا۔
- `token_count` کے لیے iOS 26.4 یا اس سے نیا ورژن درکار ہے۔

کوئی اجازت نہیں مانگی جاتی۔ سب کچھ ڈیوائس پر، آف لائن اور مفت چلتا ہے۔

Cove میں دو Python ہیں، اور دونوں میں یہ پیکیج موجود ہے۔ دونوں میں آپ کا کوڈ ایک جیسا ہے:

- ٹرمینل میں `python3`، اور ایڈیٹر کا Run بٹن، Cove Python (ایپ کے اندر CPython 3.14) استعمال کرتے ہیں۔ اس میں Apple کا اپنا پیکیج بغیر کسی تبدیلی کے موجود ہے۔
- `python3-linux` Cove کے Linux میں Debian کا Python ہے۔ اس میں پیکیج کی Cove کی کاپی موجود ہے، جس کے نام، آرگیومنٹس، نتائج اور ایررز وہی ہیں۔ چند چیزیں مختلف ہیں: دیکھیں [Mac سے فرق](#differences-from-the-mac)۔

## ایک سوال اور ایک جواب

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

`respond`، `stream_response` اور ٹول کا `call` سب `async` ہیں، جیسا کہ Apple کے پیکیج میں ہے۔ انہیں `asyncio.run` کے ساتھ چلائیں۔

ماڈل کے لکھنے کا انداز بدلنے کے لیے آپشنز پاس کریں:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` استعمال کی نوعیت (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) یا نرم گارڈ ریلز (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) منتخب کرتا ہے۔ `fm.LanguageModelSession(model=model)` کے ذریعے سیشن کو ماڈل دیں۔

## جواب کو لکھے جانے کے ساتھ ساتھ دکھائیں

`stream_response` ماڈل کے لکھنے کے دوران ہی جواب دیتا ہے۔ ہر ویلیو اب تک کا پورا جواب ہوتی ہے، نہ کہ صرف نیا حصہ:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

سٹریمنگ صرف ٹیکسٹ دیتی ہے۔ روکنے کے لیے Ctrl+C دبائیں: ایپ میں بھی ماڈل رک جاتا ہے۔

## @generable کے ساتھ ٹائپ شدہ جوابات

جواب کو ایک کلاس کے طور پر بیان کریں، اور ماڈل اسے پُر کر دیتا ہے۔ `fm.guide` بتاتا ہے کہ ہر فیلڈ کیا ہے اور اس کی قدروں کو محدود کرتا ہے:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` میں `anyOf`، `constant`، `count`، `element`، `max_items`، `maximum`، `min_items`، `minimum` اور `regex` بھی استعمال ہوتے ہیں۔ کلاس کے بغیر، `schema=` (ایک `fm.GenerationSchema`) یا `json_schema=` (ایک dict) پاس کریں۔ تب آپ کو `fm.GeneratedContent` ملتا ہے؛ `content.value(str, for_property="name")` کے ساتھ فیلڈ پڑھیں۔

## ٹولز جنہیں ماڈل کال کر سکتا ہے

ٹول آپ کے اسکرپٹ میں ایک فنکشن ہے جسے ماڈل جواب دیتے وقت ان چیزوں کے لیے کال کرتا ہے جو وہ نہیں جان سکتا:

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

اگر `call` کوئی ایکسیپشن ریز کرتا ہے، تو ماڈل کو "Tool error: " اور پیغام ملتا ہے، اور وہ آگے بڑھ جاتا ہے۔

## ایک گفتگو

سیشن کو یاد رہتا ہے کہ کیا کہا گیا تھا، اس لیے اگلا سوال پچھلے سوال کی بنیاد پر پوچھا جا سکتا ہے:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

سیشن ایک وقت میں ایک درخواست کا جواب دیتا ہے۔ دوسری درخواست پہلی مکمل ہونے تک انتظار کرتی ہے۔ ہر گفتگو کے لیے الگ سیشن استعمال کریں۔

## گفتگو محفوظ کریں اور بعد میں جاری رکھیں

`session.transcript` میں پوری گفتگو موجود ہوتی ہے۔ اسے JSON کے طور پر محفوظ کریں، اور بعد میں اس سے نیا سیشن شروع کریں:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac پر محفوظ کی گئی ٹرانسکرپٹ بھی کام کرتی ہے، اور اس کے برعکس بھی۔

## مکمل مثال

Cove میں یہ ایک قابلِ عمل اسکرپٹ کے طور پر موجود ہے: **File › Open Examples** منتخب کریں، `cove-sdk` فولڈر کھولیں اور پھر `apple_foundation_models.py` کھولیں۔ یہ ایک سوال پوچھتا ہے، جواب کو سٹریم کرتا ہے، ٹائپ شدہ جواب بناتا ہے، ٹول کال کرتا ہے اور گفتگو محفوظ کرتا ہے۔ دیکھیں [مثالیں](examples.md)۔

## Mac سے فرق

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| انسٹال | پہلے سے موجود | پہلے سے موجود۔ `pip install apple-fm-sdk` کہتا ہے کہ یہ پہلے ہی انسٹال ہے | `pip install apple-fm-sdk`، جو Apple کی Swift لائبریری بناتا ہے |
| تصاویر (`fm.ImageAttachment`) | iOS 27 پر کام کرتی ہیں | `fm.ImagePromptError` (جو ایک `NotImplementedError` بھی ہے) ریز کرتی ہیں اور `python3` استعمال کرنے کا کہتی ہیں | macOS 27 پر کام کرتی ہیں |
| `model.variant` | iOS 27 پر | ہمیشہ `None` | جیسا Apple کی دستاویزات میں ہے |
| `token_count` | iOS 26.4 یا اس سے نیا | iOS 26.4 یا اس سے نیا | جیسا Apple کی دستاویزات میں ہے |
| باقی سب کچھ | کام کرتا ہے | کام کرتا ہے | کام کرتا ہے |

"باقی سب کچھ" کا مطلب ہے: `SystemLanguageModel` بمع `is_available`، `context_size` اور `token_count`؛ `LanguageModelSession` بمع `respond` (ٹیکسٹ، `generating=`، `schema=`، `json_schema=`، `options=`) اور `stream_response`؛ ٹرانسکرپٹس؛ ٹولز؛ `@fm.generable` اور `fm.guide`؛ اور ہر ایرر کلاس۔ جو چیز Cove نہیں کر سکتا وہ ایک ایرر ریز کرتا ہے جو یہی بتاتا ہے۔ یہ کبھی کام کرنے کا دکھاوا نہیں کرتا۔

`python3-linux` میں، ایپ اس سیشن کو بند کر دیتی ہے جسے کسی نے 10 منٹ تک استعمال نہ کیا ہو، اور ایک وقت میں زیادہ سے زیادہ 16 سیشنز کھلے رہ سکتے ہیں۔ Cove سے باہر Cove کی کاپی امپورٹ کرنے پر `ImportError` آتا ہے اور Mac پر `pip install apple-fm-sdk` چلانے کا کہا جاتا ہے۔

## ایررز

دونوں Python میں ایررز Apple کے ہی ہیں۔ یہ سب `fm.FoundationModelsError` ہیں؛ ماڈل کے جواب دیتے وقت آنے والے ایررز `fm.GenerationError` بھی ہوتے ہیں:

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

دیگر ایررز: `fm.AssetsUnavailableError`، `fm.RateLimitedError`، `fm.ConcurrentRequestsError`، `fm.RefusalError`، `fm.UnsupportedLanguageOrLocaleError`، `fm.UnsupportedGuideError`، `fm.DecodingFailureError` اور `fm.InvalidGenerationSchemaError`۔

ایک سیشن میں `model.context_size` ٹوکنز ہوتے ہیں۔ `await model.token_count(prompt)` بتاتا ہے کہ ایک پرامپٹ کتنے ٹوکنز لیتا ہے۔ یہ `instructions=`، اسکیما، ٹولز کی فہرست یا ٹرانسکرپٹ کے ٹوکنز بھی گنتا ہے۔

## Node اور ٹرمینل سے

`apple_fm_sdk` صرف Python کے لیے ہے۔ Node اور `cove call` کو یہی فیچرز ان سیشن میتھڈز سے ملتے ہیں جن پر Cove کی کاپی بنی ہے: [ai.local.session.create](reference/ai.md#ai.local.session.create)، [respond](reference/ai.md#ai.local.session.respond)، [next](reference/ai.md#ai.local.session.next)، [toolResult](reference/ai.md#ai.local.session.toolResult)، [cancel](reference/ai.md#ai.local.session.cancel)، [getTranscript](reference/ai.md#ai.local.session.getTranscript) اور [close](reference/ai.md#ai.local.session.close)، اور ٹوکنز کے لیے [ai.local.countTokens](reference/ai.md#ai.local.countTokens)۔ [ai.local.getStatus](reference/ai.md#ai.local.getStatus) بھی `contextSize` دیتا ہے۔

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

ایک سوال کے لیے [ai.local.generate](reference/ai.md#ai.local.generate) زیادہ آسان ہے۔

## جب کوئی مسئلہ پیش آئے

- **`is_available()` `(False, reason)` واپس کرتا ہے۔** `APPLE_INTELLIGENCE_NOT_ENABLED`: Settings › Apple Intelligence & Siri میں Apple Intelligence آن کریں۔ `MODEL_NOT_READY`: ماڈل ابھی ڈاؤن لوڈ ہو رہا ہے؛ ڈیوائس کو Wi-Fi اور پاور پر رکھیں، اور بعد میں دوبارہ کوشش کریں۔ `DEVICE_NOT_ELIGIBLE`: یہ ڈیوائس ماڈل نہیں چلا سکتی، یا iOS 26 سے پرانا ہے۔
- **سمیولیٹر میں۔** سمیولیٹر میں ماڈل موجود نہیں ہوتا۔ حقیقی iPhone یا iPad استعمال کریں۔
- **`token_count` ناکام ہو جاتا ہے۔** اس کے لیے iOS 26.4 یا اس سے نیا ورژن درکار ہے۔ iOS اپ ڈیٹ کریں۔
- **`python3-linux` میں `ImagePromptError`۔** اسکرپٹ کو `python3` کے ساتھ چلائیں، جو iOS 27 پر تصاویر لیتا ہے۔
- **Mac پر `ImportError`۔** Cove کی کاپی صرف Cove میں کام کرتی ہے۔ Mac پر Apple کا پیکیج حاصل کرنے کے لیے `pip install apple-fm-sdk` چلائیں۔

سادہ الفاظ میں مزید ایررز: [جب کوئی مسئلہ پیش آئے](troubleshooting.md)۔

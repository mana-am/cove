# حزمة Python من Apple (apple_fm_sdk)

`apple_fm_sdk` هي حزمة Python الرسمية من Apple لنموذجها على الجهاز، وهو النموذج الذي يشغّل Apple Intelligence. على جهاز Mac تثبّتها بالأمر `pip install apple-fm-sdk`. تطبيق Cove هو المكان الوحيد الذي تعمل فيه على iPhone وiPad. الحزمة مدمجة فيه، لذا يعمل `import apple_fm_sdk` دون الحاجة إلى تثبيت أي شيء، وأي نص برمجي كتبته على Mac يعمل في Cove كما هو دون تعديل.

تستخدم الحزمة النموذج نفسه الذي يستخدمه [`cove.ai.local`](reference/ai.md#ai.local.generate). لطرح سؤال سريع واحد، يكون `cove.ai.local.generate` أقصر، ويعمل في Python وNode والطرفية. استخدم `apple_fm_sdk` للمحادثات، والإجابات التي تظهر أثناء كتابتها، والأدوات التي يمكن للنموذج استدعاؤها، والإجابات المهيكلة بأنواع محددة، والشفرة البرمجية التي تشاركها مع Mac.

## ما تحتاجه

- نظام iOS 26 أو أحدث، على جهاز iPhone أو iPad يدعم Apple Intelligence.
- تفعيل Apple Intelligence من الإعدادات › Apple Intelligence وSiri، وتنزيل النموذج. يبدأ التنزيل فور تفعيل الميزة.
- جهاز حقيقي. المحاكي لا يحتوي على النموذج.
- يتطلب `token_count` نظام iOS 26.4 أو أحدث.

لا يُطلب أي إذن. يعمل كل شيء على الجهاز، دون اتصال بالإنترنت ومجانًا.

يحتوي Cove على نسختين من Python، وكلاهما تتضمن الحزمة. شفرتك البرمجية متطابقة في كلتيهما:

- `python3` في الطرفية، وزر التشغيل في المحرر، يستخدمان Cove Python (CPython 3.14 داخل التطبيق). وهو يتضمن حزمة Apple نفسها دون أي تغيير.
- `python3-linux` هو Python الخاص بنظام Debian داخل بيئة Linux في Cove. يتضمن نسخة Cove من الحزمة، بالأسماء والوسائط والنتائج والأخطاء نفسها. تختلف بضعة أمور بسيطة: راجع [الفروق عن Mac](#differences-from-the-mac).

## سؤال وجواب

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

دوال `respond` و`stream_response` و`call` الخاصة بالأداة هي دوال `async`، كما في حزمة Apple. شغّلها باستخدام `asyncio.run`.

لتغيير طريقة كتابة النموذج، مرّر خيارات:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

يختار `fm.SystemLanguageModel(use_case=..., guardrails=...)` حالة استخدام (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) أو ضوابط أكثر مرونة (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). مرّر النموذج إلى الجلسة عبر `fm.LanguageModelSession(model=model)`.

## عرض الإجابة أثناء كتابتها

تُرجع `stream_response` الإجابة أثناء قيام النموذج بكتابتها. كل قيمة تمثل الإجابة الكاملة حتى تلك اللحظة، وليس الجزء الجديد فقط:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

يعرض البث المباشر نصًا فقط. اضغط Ctrl+C للإيقاف: يتوقف النموذج في التطبيق أيضًا.

## إجابات مهيكلة باستخدام @generable

صِف الإجابة كفئة (class)، وسيقوم النموذج بملء حقولها. يوضح `fm.guide` ماهية كل حقل ويحدد قيوده:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

يقبل `fm.guide` أيضًا `anyOf` و`constant` و`count` و`element` و`max_items` و`maximum` و`min_items` و`minimum` و`regex`. دون استخدام فئة، مرّر `schema=` (من نوع `fm.GenerationSchema`) أو `json_schema=` (قاموس dict). ستحصل حينها على `fm.GeneratedContent`؛ اقرأ أي حقل عبر `content.value(str, for_property="name")`.

## أدوات يمكن للنموذج استدعاؤها

الأداة هي دالة في نصك البرمجي يستدعيها النموذج أثناء الإجابة للأمور التي لا يمكنه معرفتها:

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

إذا أطلقت `call` استثناءً، يتلقى النموذج الرسالة "Tool error: " متبوعة بنص الخطأ، ثم يواصل العمل.

## محادثة

تتذكر الجلسة ما قيل، بحيث يمكن للسؤال التالي البناء على ما سبقه:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

تجيب الجلسة عن طلب واحد في كل مرة. أي طلب ثانٍ ينتظر حتى ينتهي الطلب الأول. استخدم جلسة مستقلة لكل محادثة.

## حفظ محادثة ومتابعتها لاحقًا

يحتفظ `session.transcript` بالمحادثة كاملة. احفظه بصيغة JSON، وابدأ جلسة جديدة منه لاحقًا:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

يعمل السجل المحفوظ على Mac أيضًا، والعكس صحيح.

## المثال الكامل

يأتي Cove مع هذا المثال كنص برمجي جاهز للتشغيل: اختر **File › Open Examples**، وافتح مجلد `cove-sdk` ثم `apple_foundation_models.py`. يطرح المثال سؤالًا، ويبث الإجابة، وينشئ إجابة مهيكلة، ويستدعي أداة، ويحفظ المحادثة. راجع [الأمثلة](examples.md).

## الفروق عن Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| التثبيت | مدمجة | مدمجة. يذكر `pip install apple-fm-sdk` أنها مثبتة بالفعل | `pip install apple-fm-sdk`، الذي يبني مكتبة Swift من Apple |
| الصور (`fm.ImageAttachment`) | تعمل على iOS 27 | تطلق `fm.ImagePromptError` (وهو أيضًا `NotImplementedError`) يطلب استخدام `python3` | تعمل على macOS 27 |
| `model.variant` | على iOS 27 | تكون `None` دائمًا | كما في وثائق Apple |
| `token_count` | iOS 26.4 أو أحدث | iOS 26.4 أو أحدث | كما في وثائق Apple |
| كل شيء آخر | يعمل | يعمل | يعمل |

"كل شيء آخر" يعني: `SystemLanguageModel` مع `is_available` و`context_size` و`token_count`؛ و`LanguageModelSession` مع `respond` (نص، `generating=`، `schema=`، `json_schema=`، `options=`) و`stream_response`؛ والسجلات (transcripts)؛ والأدوات؛ و`@fm.generable` و`fm.guide`؛ وجميع فئات الأخطاء. أي ميزة لا يستطيع Cove تنفيذها تطلق خطأً يوضح ذلك، ولا يتظاهر أبدًا بأنها تعمل.

في `python3-linux`، يغلق التطبيق أي جلسة لم تُستخدم لمدة 10 دقائق، ويمكن فتح 16 جلسة كحد أقصى في الوقت نفسه. استيراد نسخة Cove خارج التطبيق يطلق `ImportError` ويطلب تشغيل `pip install apple-fm-sdk` على Mac.

## الأخطاء

الأخطاء هي أخطاء Apple نفسها في كلتا نسختي Python. جميعها من نوع `fm.FoundationModelsError`؛ والأخطاء التي تحدث أثناء إجابة النموذج هي أيضًا من نوع `fm.GenerationError`:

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

الأخطاء الأخرى: `fm.AssetsUnavailableError` و`fm.RateLimitedError` و`fm.ConcurrentRequestsError` و`fm.RefusalError` و`fm.UnsupportedLanguageOrLocaleError` و`fm.UnsupportedGuideError` و`fm.DecodingFailureError` و`fm.InvalidGenerationSchemaError`.

تستوعب الجلسة `model.context_size` من الرموز (tokens). يوضح `await model.token_count(prompt)` عدد الرموز التي يستهلكها الموجه، كما يحسب `instructions=` أو المخطط (schema) أو قائمة الأدوات أو السجل.

## من Node والطرفية

حزمة `apple_fm_sdk` خاصة بلغة Python فقط. تحصل Node و`cove call` على الميزات نفسها عبر دوال الجلسة التي بُنيت عليها نسخة Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create) و[respond](reference/ai.md#ai.local.session.respond) و[next](reference/ai.md#ai.local.session.next) و[toolResult](reference/ai.md#ai.local.session.toolResult) و[cancel](reference/ai.md#ai.local.session.cancel) و[getTranscript](reference/ai.md#ai.local.session.getTranscript) و[close](reference/ai.md#ai.local.session.close)، مع [ai.local.countTokens](reference/ai.md#ai.local.countTokens) لحساب الرموز. كما يعطي [ai.local.getStatus](reference/ai.md#ai.local.getStatus) قيمة `contextSize`.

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

لسؤال واحد فقط، يكون [ai.local.generate](reference/ai.md#ai.local.generate) أبسط.

## عند حدوث مشكلة

- **`is_available()` تُرجع `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: فعّل Apple Intelligence من الإعدادات › Apple Intelligence وSiri. `MODEL_NOT_READY`: النموذج لا يزال قيد التنزيل؛ أبقِ الجهاز متصلًا بشبكة Wi-Fi ومصدر طاقة، وحاول مرة أخرى لاحقًا. `DEVICE_NOT_ELIGIBLE`: هذا الجهاز لا يدعم تشغيل النموذج، أو أن نظام iOS أقدم من 26.
- **في المحاكي.** المحاكي لا يحتوي على النموذج. استخدم جهاز iPhone أو iPad حقيقيًا.
- **فشل `token_count`.** يتطلب نظام iOS 26.4 أو أحدث. حدّث نظام iOS.
- **`ImagePromptError` في `python3-linux`.** شغّل النص البرمجي باستخدام `python3`، الذي يدعم الصور على iOS 27.
- **`ImportError` على Mac.** تعمل نسخة Cove داخل Cove فقط. على Mac، شغّل `pip install apple-fm-sdk` للحصول على حزمة Apple.

المزيد من الأخطاء بعبارات واضحة: [عند حدوث مشكلة](troubleshooting.md).

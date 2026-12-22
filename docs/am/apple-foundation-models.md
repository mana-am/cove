# የApple የPython ጥቅል (apple_fm_sdk)

`apple_fm_sdk` የApple ኦፊሴላዊ የPython ጥቅል ሲሆን በመሳሪያው ላይ ላለው ሞዴል፣ ማለትም ከApple Intelligence በስተጀርባ ላለው ሞዴል ነው። በMac ላይ በ`pip install apple-fm-sdk` ይጫናል። Cove በiPhone እና iPad ላይ የሚሰራበት ብቸኛው ቦታ ነው። አብሮ የተሰራ ስለሆነ `import apple_fm_sdk` ያለ ምንም መጫን ይሰራል፣ እንዲሁም በMac ላይ የጻፉት ስክሪፕት በCove ውስጥ ሳይቀየር ይሰራል።

ከ[`cove.ai.local`](reference/ai.md#ai.local.generate) ጋር ተመሳሳይ ሞዴል ይጠቀማል። ለአንድ ፈጣን ጥያቄ፣ `cove.ai.local.generate` አጭር ሲሆን በPython፣ Node እና በተርሚናል ውስጥ ይሰራል። `apple_fm_sdk`ን ለውይይቶች፣ ሲጻፉ ለሚታዩ መልሶች፣ ሞዴሉ ሊጠራቸው ለሚችሉ መሳሪያዎች፣ አይነታቸው ለተወሰነ መልሶች እና ከMac ጋር ለሚያጋሩት ኮድ ይጠቀሙ።

## የሚያስፈልጉዎት ነገሮች

- iOS 26 ወይም ከዚያ በላይ፣ Apple Intelligenceን በሚደግፍ iPhone ወይም iPad ላይ።
- በSettings › Apple Intelligence & Siri ውስጥ Apple Intelligence መብራቱን እና ሞዴሉ መውረዱን ያረጋግጡ። ሲያበሩት ማውረዱ ይጀምራል።
- እውነተኛ መሳሪያ። ሲሙሌተሩ ሞዴሉ የለውም።
- `token_count` iOS 26.4 ወይም ከዚያ በላይ ይፈልጋል።

ምንም ፈቃድ አይጠየቅም። ሁሉም ነገር በመሳሪያው ላይ፣ ከመስመር ውጭ እና በነጻ ይሰራል።

Cove ሁለት Python አሉት፣ ሁለቱም ጥቅሉ አላቸው። ኮድዎ በሁለቱም ውስጥ ተመሳሳይ ነው፡-

- በተርሚናል ውስጥ ያለው `python3` እና የአርታኢው Run ቁልፍ Cove Pythonን (በመተግበሪያው ውስጥ ያለው CPython 3.14) ይጠቀማሉ። የApple የራሱ ጥቅል ሳይቀየር አለው።
- `python3-linux` በCove Linux ውስጥ ያለው የDebian Python ነው። የCoveን የጥቅሉ ቅጂ አለው፣ ተመሳሳይ ስሞች፣ ነጋሪ እሴቶች፣ ውጤቶች እና ስህተቶች ያሉት። ጥቂት ነገሮች ይለያያሉ፡ [ከMac ያሉ ልዩነቶች](#differences-from-the-mac)ን ይመልከቱ።

## አንድ ጥያቄ እና አንድ መልስ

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

`respond`፣ `stream_response` እና የመሳሪያ `call` ልክ እንደ Apple ጥቅል `async` ናቸው። በ`asyncio.run` ያስኪዷቸው።

ሞዴሉ እንዴት እንደሚጽፍ ለመቀየር አማራጮችን ያስተላልፉ፡-

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` የአጠቃቀም ሁኔታን (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) ወይም ላላ ያሉ ጥበቃዎችን (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) ይመርጣል። ሞዴሉን በ`fm.LanguageModelSession(model=model)` ለክፍለ ጊዜው ይስጡት።

## መልሱ ሲጻፍ ማሳየት

`stream_response` ሞዴሉ በሚጽፍበት ጊዜ መልሱን ይሰጣል። እያንዳንዱ እሴት አዲሱን ክፍል ብቻ ሳይሆን እስካሁን ያለውን ሙሉ መልስ ነው፡-

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Streaming ጽሑፍ ብቻ ይሰጣል። ለማቆም Ctrl+Cን ይጫኑ፡ ሞዴሉ በመተግበሪያው ውስጥም ይቆማል።

## በ@generable አይነታቸው የተወሰኑ መልሶች

መልሱን እንደ ክፍል ይግለጹ፣ እና ሞዴሉ ይሞላዋል። `fm.guide` እያንዳንዱ መስክ ምን እንደሆነ ይናገራል እና እሴቶቹን ይገድባል፡-

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` እንዲሁም `anyOf`፣ `constant`፣ `count`፣ `element`፣ `max_items`፣ `maximum`፣ `min_items`፣ `minimum` እና `regex`ን ይወስዳል። ያለ ክፍል፣ `schema=` (አንድ `fm.GenerationSchema`) ወይም `json_schema=` (አንድ dict) ያስተላልፉ። ከዚያ `fm.GeneratedContent` ያገኛሉ፤ መስክን በ`content.value(str, for_property="name")` ያንብቡ።

## ሞዴሉ ሊጠራቸው የሚችሉ መሳሪያዎች

መሳሪያ በስክሪፕትዎ ውስጥ ያለ ተግባር ሲሆን ሞዴሉ በሚመልስበት ጊዜ ለማያውቃቸው ነገሮች ይጠራዋል፡-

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

`call` ልዩ ሁኔታን (exception) ካነሳ፣ ሞዴሉ "Tool error: " እና መልእክቱን ያገኛል፣ እና ይቀጥላል።

## ውይይት

ክፍለ ጊዜ የተባለውን ያስታውሳል፣ ስለዚህ ቀጣዩ ጥያቄ በመጨረሻው ላይ መገንባት ይችላል፡-

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

ክፍለ ጊዜ በአንድ ጊዜ አንድ ጥያቄ ይመልሳል። ሁለተኛ ጥያቄ የመጀመሪያው እስኪያልቅ ይጠብቃል። ለእያንዳንዱ ውይይት አንድ ክፍለ ጊዜ ይጠቀሙ።

## ውይይትን ያስቀምጡ እና በኋላ ይቀጥሉ

`session.transcript` ሙሉውን ውይይት ይይዛል። እንደ JSON ያስቀምጡት፣ እና በኋላ ከእሱ አዲስ ክፍለ ጊዜ ይጀምሩ፡-

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

በMac ላይ የተቀመጠ ግልባጭም ይሰራል፣ እንዲሁም በተቃራኒው።

## ሙሉው ምሳሌ

Cove ይህንን ማስኬድ ከሚችሉት ስክሪፕት ጋር አብሮ ይመጣል፡ **File › Open Examples**ን ይምረጡ፣ `cove-sdk` አቃፊን እና ከዚያ `apple_foundation_models.py`ን ይክፈቱ። ጥያቄ ይጠይቃል፣ መልስ stream ያደርጋል፣ አይነቱ የተወሰነ መልስ ይሰራል፣ መሳሪያ ይጠራል እና ውይይቱን ያስቀምጣል። [ምሳሌዎች](examples.md)ን ይመልከቱ።

## ከMac ያሉ ልዩነቶች

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| መጫን | አብሮ የተሰራ | አብሮ የተሰራ። `pip install apple-fm-sdk` ቀድሞውኑ መጫኑን ይናገራል | `pip install apple-fm-sdk`፣ የApple Swift ቤተ-መጽሐፍትን የሚገነባ |
| ምስሎች (`fm.ImageAttachment`) | በiOS 27 ላይ ይሰራሉ | `python3`ን እንዲጠቀሙ የሚናገር `fm.ImagePromptError` (እንዲሁም `NotImplementedError`) ያነሳሉ | በmacOS 27 ላይ ይሰራሉ |
| `model.variant` | በiOS 27 ላይ | ሁልጊዜ `None` | በApple ሰነዶች ውስጥ እንዳለው |
| `token_count` | iOS 26.4 ወይም ከዚያ በላይ | iOS 26.4 ወይም ከዚያ በላይ | በApple ሰነዶች ውስጥ እንዳለው |
| ሌላው ሁሉ | ይሰራል | ይሰራል | ይሰራል |

"ሌላው ሁሉ" ማለት፡ `SystemLanguageModel` ከ`is_available`፣ `context_size` እና `token_count` ጋር፤ `LanguageModelSession` ከ`respond` (ጽሑፍ፣ `generating=`፣ `schema=`፣ `json_schema=`፣ `options=`) እና `stream_response` ጋር፤ ግልባጮች፤ መሳሪያዎች፤ `@fm.generable` እና `fm.guide`፤ እና እያንዳንዱ የስህተት ክፍል ማለት ነው። Cove ማድረግ የማይችለው ነገር ይህንን የሚናገር ስህተት ያነሳል። በፍጹም እንደሚሰራ አያስመስልም።

በ`python3-linux` ውስጥ፣ መተግበሪያው ለ10 ደቂቃ ማንም ያልተጠቀመበትን ክፍለ ጊዜ ይዘጋል፣ እና በአንድ ጊዜ ቢበዛ 16 ክፍለ ጊዜዎች ክፍት ይሆናሉ። የCoveን ቅጂ ከCove ውጭ ማስመጣት `ImportError`ን ያነሳል እና በMac ላይ `pip install apple-fm-sdk`ን እንዲያደርጉ ይናገራል።

## ስህተቶች

ስህተቶቹ በሁለቱም Python ውስጥ የApple ናቸው። ሁሉም `fm.FoundationModelsError` ናቸው፤ ሞዴሉ በሚመልስበት ጊዜ የሚከሰቱ ስህተቶች ደግሞ `fm.GenerationError` ናቸው፡-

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

ሌሎቹ፡ `fm.AssetsUnavailableError`፣ `fm.RateLimitedError`፣ `fm.ConcurrentRequestsError`፣ `fm.RefusalError`፣ `fm.UnsupportedLanguageOrLocaleError`፣ `fm.UnsupportedGuideError`፣ `fm.DecodingFailureError` እና `fm.InvalidGenerationSchemaError`።

አንድ ክፍለ ጊዜ `model.context_size` ቶከኖችን ይይዛል። `await model.token_count(prompt)` አንድ ጥያቄ ስንት እንደሚወስድ ይናገራል። እንዲሁም `instructions=`፣ schema፣ የመሳሪያዎች ዝርዝር ወይም ግልባጭን ይቆጥራል።

## ከNode እና ከተርሚናል

`apple_fm_sdk` ለPython ብቻ ነው። Node እና `cove call` የCove ቅጂ ከተገነባባቸው የክፍለ ጊዜ ዘዴዎች ተመሳሳይ ባህሪያትን ያገኛሉ፡ [ai.local.session.create](reference/ai.md#ai.local.session.create)፣ [respond](reference/ai.md#ai.local.session.respond)፣ [next](reference/ai.md#ai.local.session.next)፣ [toolResult](reference/ai.md#ai.local.session.toolResult)፣ [cancel](reference/ai.md#ai.local.session.cancel)፣ [getTranscript](reference/ai.md#ai.local.session.getTranscript) እና [close](reference/ai.md#ai.local.session.close)፣ ለቶከኖች ደግሞ ከ[ai.local.countTokens](reference/ai.md#ai.local.countTokens) ጋር። [ai.local.getStatus](reference/ai.md#ai.local.getStatus) እንዲሁም `contextSize`ን ይሰጣል።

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

ለአንድ ጥያቄ፣ [ai.local.generate](reference/ai.md#ai.local.generate) ቀላል ነው።

## አንድ ነገር ሲበላሽ

- **`is_available()` `(False, reason)` ይመልሳል።** `APPLE_INTELLIGENCE_NOT_ENABLED`፡ በSettings › Apple Intelligence & Siri ውስጥ Apple Intelligenceን ያብሩ። `MODEL_NOT_READY`፡ ሞዴሉ አሁንም እየወረደ ነው፤ መሳሪያውን በWi-Fi እና በኃይል ላይ ያቆዩት፣ እና ቆይተው እንደገና ይሞክሩ። `DEVICE_NOT_ELIGIBLE`፡ ይህ መሳሪያ ሞዴሉን ማስኬድ አይችልም፣ ወይም iOS ከ26 በታች ነው።
- **በሲሙሌተር ውስጥ።** ሲሙሌተሩ ሞዴሉ የለውም። እውነተኛ iPhone ወይም iPad ይጠቀሙ።
- **`token_count` አይሰራም።** iOS 26.4 ወይም ከዚያ በላይ ይፈልጋል። iOSን ያዘምኑ።
- **በ`python3-linux` ውስጥ `ImagePromptError`።** በiOS 27 ላይ ምስሎችን የሚወስደውን ስክሪፕት በ`python3` ያስኪዱ።
- **በMac ላይ `ImportError`።** የCove ቅጂ የሚሰራው በCove ውስጥ ብቻ ነው። በMac ላይ፣ የAppleን ጥቅል ለማግኘት `pip install apple-fm-sdk`ን ያስኪዱ።

ተጨማሪ ስህተቶች በቀላል ቃላት፡ [አንድ ነገር ሲበላሽ](troubleshooting.md)።

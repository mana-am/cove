# កញ្ចប់ Python របស់ Apple (apple_fm_sdk)

`apple_fm_sdk` គឺជាកញ្ចប់ Python ផ្លូវការរបស់ Apple សម្រាប់ម៉ូដែលលើឧបករណ៍របស់ខ្លួន ដែលជាម៉ូដែលនៅពីក្រោយ Apple Intelligence។ នៅលើ Mac អ្នកដំឡើងវាដោយប្រើ `pip install apple-fm-sdk`។ Cove គឺជាកន្លែងតែមួយគត់ដែលវាដំណើរការលើ iPhone និង iPad។ វាត្រូវបានបញ្ចូលមកស្រាប់ ដូច្នេះ `import apple_fm_sdk` ដំណើរការដោយមិនបាច់ដំឡើងអ្វីឡើយ ហើយស្គ្រីបដែលអ្នកបានសរសេរនៅលើ Mac នឹងដំណើរការក្នុង Cove ដូចដើម។

វាប្រើម៉ូដែលដូចគ្នានឹង [`cove.ai.local`](reference/ai.md#ai.local.generate)។ សម្រាប់សំណួរខ្លីមួយ `cove.ai.local.generate` ខ្លីជាង ហើយវាដំណើរការក្នុង Python, Node និង terminal។ ប្រើ `apple_fm_sdk` សម្រាប់ការសន្ទនា ចម្លើយដែលបង្ហាញឡើងពេលកំពុងសរសេរ ឧបករណ៍ដែលម៉ូដែលអាចហៅបាន ចម្លើយដែលមានប្រភេទទិន្នន័យ និងកូដដែលអ្នកចែករំលែកជាមួយ Mac។

## អ្វីដែលអ្នកត្រូវការ

- iOS 26 ឬថ្មីជាងនេះ នៅលើ iPhone ឬ iPad ដែលគាំទ្រ Apple Intelligence។
- បានបើក Apple Intelligence ក្នុង Settings › Apple Intelligence & Siri ហើយម៉ូដែលត្រូវបានទាញយករួចរាល់។ ការទាញយកចាប់ផ្តើមនៅពេលអ្នកបើកវា។
- ឧបករណ៍ពិត។ កម្មវិធីត្រាប់តាម (simulator) មិនមានម៉ូដែលនេះទេ។
- `token_count` ត្រូវការ iOS 26.4 ឬថ្មីជាងនេះ។

មិនមានការស្នើសុំការអនុញ្ញាតណាមួយឡើយ។ អ្វីៗទាំងអស់ដំណើរការនៅលើឧបករណ៍ ដោយគ្មានអ៊ីនធឺណិត និងឥតគិតថ្លៃ។

Cove មាន Python ពីរ ហើយទាំងពីរសុទ្ធតែមានកញ្ចប់នេះ។ កូដរបស់អ្នកគឺដូចគ្នានៅក្នុងទាំងពីរ៖

- `python3` ក្នុង terminal និងប៊ូតុង Run របស់កម្មវិធីកែសម្រួល ប្រើ Cove Python (CPython 3.14 នៅខាងក្នុងកម្មវិធី)។ វាមានកញ្ចប់ផ្ទាល់របស់ Apple ដោយមិនមានការកែប្រែ។
- `python3-linux` គឺជា Python របស់ Debian នៅក្នុង Linux របស់ Cove។ វាមានច្បាប់ចម្លងកញ្ចប់របស់ Cove ដែលមានឈ្មោះ អាគុយម៉ង់ លទ្ធផល និងកំហុសដូចគ្នា។ មានចំណុចខុសគ្នាបន្តិចបន្តួច៖ សូមមើល [ភាពខុសគ្នាពី Mac](#differences-from-the-mac)។

## សំណួរ និងចម្លើយ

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

`respond`, `stream_response` និង `call` របស់ឧបករណ៍ គឺជា `async` ដូចនៅក្នុងកញ្ចប់របស់ Apple ដែរ។ ដំណើរការពួកវាដោយប្រើ `asyncio.run`។

ដើម្បីប្តូររបៀបដែលម៉ូដែលសរសេរ សូមបញ្ជូនជម្រើស៖

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` ជ្រើសរើសករណីប្រើប្រាស់ (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) ឬរបាំងការពារដែលធូររលុងជាងមុន (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`)។ ផ្តល់ម៉ូដែលទៅឱ្យសម័យ (session) ដោយប្រើ `fm.LanguageModelSession(model=model)`។

## បង្ហាញចម្លើយពេលវាកំពុងសរសេរ

`stream_response` ផ្តល់ចម្លើយខណៈពេលដែលម៉ូដែលកំពុងសរសេរវា។ តម្លៃនីមួយៗគឺជាចម្លើយទាំងមូលរហូតមកដល់ពេលនេះ មិនមែនត្រឹមតែផ្នែកថ្មីនោះទេ៖

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

ការស្ទ្រីមផ្តល់តែអត្ថបទប៉ុណ្ណោះ។ ចុច Ctrl+C ដើម្បីបញ្ឈប់៖ ម៉ូដែលក៏ឈប់នៅក្នុងកម្មវិធីផងដែរ។

## ចម្លើយដែលមានប្រភេទទិន្នន័យជាមួយ @generable

ពិពណ៌នាចម្លើយជា class ហើយម៉ូដែលនឹងបំពេញវា។ `fm.guide` ប្រាប់ថាតើ field នីមួយៗជាអ្វី និងកំណត់ដែនកំណត់តម្លៃរបស់វា៖

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` ក៏ទទួលយក `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` និង `regex` ផងដែរ។ ដោយគ្មាន class សូមបញ្ជូន `schema=` (ជា `fm.GenerationSchema`) ឬ `json_schema=` (ជា dict)។ បន្ទាប់មកអ្នកទទួលបាន `fm.GeneratedContent` មួយ; អាន field ដោយប្រើ `content.value(str, for_property="name")`។

## ឧបករណ៍ដែលម៉ូដែលអាចហៅបាន

ឧបករណ៍គឺជាអនុគមន៍មួយនៅក្នុងស្គ្រីបរបស់អ្នក ដែលម៉ូដែលហៅនៅពេលវាឆ្លើយ សម្រាប់រឿងដែលវាមិនអាចដឹងបាន៖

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

ប្រសិនបើ `call` បង្កើតករណីលើកលែង (exception) ម៉ូដែលនឹងទទួលបាន "Tool error: " និងសារនោះ ហើយបន្តទៅមុខទៀត។

## ការសន្ទនា

សម័យមួយចងចាំអ្វីដែលត្រូវបាននិយាយ ដូច្នេះសំណួរបន្ទាប់អាចបន្តពីសំណួរចុងក្រោយបាន៖

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

សម័យមួយឆ្លើយសំណើមួយក្នុងពេលតែមួយ។ សំណើទីពីររង់ចាំរហូតដល់សំណើទីមួយរួចរាល់។ ប្រើសម័យមួយសម្រាប់ការសន្ទនានីមួយៗ។

## រក្សាទុកការសន្ទនា ហើយបន្តវានៅពេលក្រោយ

`session.transcript` រក្សាទុកការសន្ទនាទាំងមូល។ រក្សាទុកវាជា JSON ហើយចាប់ផ្តើមសម័យថ្មីពីវានៅពេលក្រោយ៖

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

ប្រតិចារិក (transcript) ដែលបានរក្សាទុកនៅលើ Mac ក៏ដំណើរការដែរ ហើយផ្ទុយមកវិញដូចគ្នា។

## ឧទាហរណ៍ទាំងមូល

Cove ភ្ជាប់មកជាមួយឧទាហរណ៍នេះជាស្គ្រីបដែលអ្នកអាចដំណើរការបាន៖ ជ្រើសរើស **File › Open Examples** បើកថត `cove-sdk` ហើយបន្ទាប់មក `apple_foundation_models.py`។ វាសួរសំណួរ ស្ទ្រីមចម្លើយ បង្កើតចម្លើយដែលមានប្រភេទទិន្នន័យ ហៅឧបករណ៍ និងរក្សាទុកការសន្ទនា។ សូមមើល [ឧទាហរណ៍](examples.md)។

## ភាពខុសគ្នាពី Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| ការដំឡើង | បញ្ចូលមកស្រាប់ | បញ្ចូលមកស្រាប់។ `pip install apple-fm-sdk` ប្រាប់ថាវាត្រូវបានដំឡើងរួចហើយ | `pip install apple-fm-sdk` ដែលបង្កើតបណ្ណាល័យ Swift របស់ Apple |
| រូបភាព (`fm.ImageAttachment`) | ដំណើរការលើ iOS 27 | បង្កើត `fm.ImagePromptError` (ក៏ជា `NotImplementedError` ដែរ) ដែលប្រាប់ឱ្យប្រើ `python3` | ដំណើរការលើ macOS 27 |
| `model.variant` | លើ iOS 27 | តែងតែជា `None` | ដូចក្នុងឯកសាររបស់ Apple |
| `token_count` | iOS 26.4 ឬថ្មីជាងនេះ | iOS 26.4 ឬថ្មីជាងនេះ | ដូចក្នុងឯកសាររបស់ Apple |
| អ្វីៗផ្សេងទៀតទាំងអស់ | ដំណើរការ | ដំណើរការ | ដំណើរការ |

"អ្វីៗផ្សេងទៀតទាំងអស់" មានន័យថា៖ `SystemLanguageModel` ជាមួយ `is_available`, `context_size` និង `token_count`; `LanguageModelSession` ជាមួយ `respond` (អត្ថបទ, `generating=`, `schema=`, `json_schema=`, `options=`) និង `stream_response`; ប្រតិចារិក; ឧបករណ៍; `@fm.generable` និង `fm.guide`; និងថ្នាក់កំហុសទាំងអស់។ អ្វីដែល Cove មិនអាចធ្វើបាន នឹងបង្កើតកំហុសដែលប្រាប់ដូច្នេះ។ វាមិនដែលធ្វើពុតជាដំណើរការឡើយ។

នៅក្នុង `python3-linux` កម្មវិធីនឹងបិទសម័យដែលគ្មាននរណាប្រើរយៈពេល 10 នាទី ហើយអាចបើកសម័យបានច្រើនបំផុត 16 ក្នុងពេលតែមួយ។ ការនាំចូលច្បាប់ចម្លងរបស់ Cove នៅខាងក្រៅ Cove នឹងបង្កើត `ImportError` ហើយប្រាប់ឱ្យ `pip install apple-fm-sdk` នៅលើ Mac។

## កំហុស

កំហុសគឺជារបស់ Apple នៅក្នុង Python ទាំងពីរ។ ពួកវាទាំងអស់គឺជា `fm.FoundationModelsError`; កំហុសខណៈពេលដែលម៉ូដែលឆ្លើយក៏ជា `fm.GenerationError` ផងដែរ៖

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

កំហុសផ្សេងទៀត៖ `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` និង `fm.InvalidGenerationSchemaError`។

សម័យមួយផ្ទុកថូខឹន (token) ចំនួន `model.context_size`។ `await model.token_count(prompt)` ប្រាប់ថាតើ prompt មួយប្រើប៉ុន្មាន។ វាក៏រាប់ `instructions=`, schema, បញ្ជីឧបករណ៍ ឬប្រតិចារិកផងដែរ។

## ពី Node និង terminal

`apple_fm_sdk` គឺសម្រាប់តែ Python ប៉ុណ្ណោះ។ Node និង `cove call` ទទួលបានមុខងារដូចគ្នាពីវិធីសាស្ត្រសម័យដែលច្បាប់ចម្លងរបស់ Cove ត្រូវបានបង្កើតឡើងនៅលើ៖ [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) និង [close](reference/ai.md#ai.local.session.close) ជាមួយ [ai.local.countTokens](reference/ai.md#ai.local.countTokens) សម្រាប់ថូខឹន។ [ai.local.getStatus](reference/ai.md#ai.local.getStatus) ក៏ផ្តល់ `contextSize` ផងដែរ។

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

សម្រាប់សំណួរមួយ [ai.local.generate](reference/ai.md#ai.local.generate) គឺសាមញ្ញជាង។

## នៅពេលមានបញ្ហាកើតឡើង

- **`is_available()` ត្រឡប់ `(False, reason)`។** `APPLE_INTELLIGENCE_NOT_ENABLED`៖ បើក Apple Intelligence ក្នុង Settings › Apple Intelligence & Siri។ `MODEL_NOT_READY`៖ ម៉ូដែលកំពុងទាញយកនៅឡើយ; រក្សាឧបករណ៍ឱ្យភ្ជាប់ Wi-Fi និងថាមពល ហើយព្យាយាមម្តងទៀតនៅពេលក្រោយ។ `DEVICE_NOT_ELIGIBLE`៖ ឧបករណ៍នេះមិនអាចដំណើរការម៉ូដែលបានទេ ឬ iOS ចាស់ជាងជំនាន់ 26។
- **នៅក្នុងកម្មវិធីត្រាប់តាម។** កម្មវិធីត្រាប់តាមមិនមានម៉ូដែលទេ។ ប្រើ iPhone ឬ iPad ពិត។
- **`token_count` បរាជ័យ។** វាត្រូវការ iOS 26.4 ឬថ្មីជាងនេះ។ ធ្វើបច្ចុប្បន្នភាព iOS។
- **`ImagePromptError` ក្នុង `python3-linux`។** ដំណើរការស្គ្រីបដោយប្រើ `python3` ដែលទទួលយករូបភាពនៅលើ iOS 27។
- **`ImportError` នៅលើ Mac។** ច្បាប់ចម្លងរបស់ Cove ដំណើរការតែក្នុង Cove ប៉ុណ្ណោះ។ នៅលើ Mac សូមដំណើរការ `pip install apple-fm-sdk` ដើម្បីទទួលបានកញ្ចប់របស់ Apple។

កំហុសបន្ថែមជាពាក្យសាមញ្ញ៖ [នៅពេលមានបញ្ហាកើតឡើង](troubleshooting.md)។

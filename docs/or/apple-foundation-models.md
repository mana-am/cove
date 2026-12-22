# Apple ର Python ପ୍ୟାକେଜ୍ (apple_fm_sdk)

`apple_fm_sdk` ହେଉଛି Apple ର ଅନ୍-ଡିଭାଇସ୍ ମଡେଲ୍, ଅର୍ଥାତ୍ Apple Intelligence ପଛରେ ଥିବା ମଡେଲ୍ ପାଇଁ ଏହାର ଅଫିସିଆଲ୍ Python ପ୍ୟାକେଜ୍। Mac ରେ ଆପଣ ଏହାକୁ `pip install apple-fm-sdk` ଦ୍ୱାରା ଇନଷ୍ଟଲ୍ କରନ୍ତି। iPhone ଓ iPad ରେ ଏହା କେବଳ Cove ରେ ଚାଲେ। ଏହା ବିଲ୍ଟ-ଇନ୍ ଅଛି, ତେଣୁ କିଛି ବି ଇନଷ୍ଟଲ୍ ନକରି `import apple_fm_sdk` କାମ କରେ, ଏବଂ ଆପଣ Mac ରେ ଲେଖିଥିବା ସ୍କ୍ରିପ୍ଟ Cove ରେ ବିନା କୌଣସି ପରିବର୍ତ୍ତନରେ ଚାଲେ।

ଏହା [`cove.ai.local`](reference/ai.md#ai.local.generate) ପରି ସମାନ ମଡେଲ୍ ବ୍ୟବହାର କରେ। ଗୋଟିଏ ଛୋଟ ପ୍ରଶ୍ନ ପାଇଁ `cove.ai.local.generate` ଅଧିକ ଛୋଟ, ଏବଂ ଏହା Python, Node ଓ ଟର୍ମିନାଲରେ କାମ କରେ। କଥାବାର୍ତ୍ତା, ଲେଖା ହେବା ସମୟରେ ଦେଖାଯାଉଥିବା ଉତ୍ତର, ମଡେଲ୍ କଲ୍ କରିପାରୁଥିବା ଟୁଲ୍ସ, ଟାଇପ୍ କରାଯାଇଥିବା ଉତ୍ତର, ଏବଂ Mac ସହ ସେୟାର୍ କରୁଥିବା କୋଡ୍ ପାଇଁ `apple_fm_sdk` ବ୍ୟବହାର କରନ୍ତୁ।

## ଆପଣଙ୍କୁ କ'ଣ ଦରକାର

- Apple Intelligence କୁ ସପୋର୍ଟ କରୁଥିବା iPhone କିମ୍ବା iPad ରେ iOS 26 କିମ୍ବା ତା'ଠାରୁ ପରବର୍ତ୍ତୀ ଭର୍ସନ୍।
- Settings › Apple Intelligence & Siri ରେ Apple Intelligence ଅନ୍ ଥିବା, ଏବଂ ମଡେଲ୍ ଡାଉନଲୋଡ୍ ହୋଇଥିବା ଦରକାର। ଆପଣ ଏହାକୁ ଅନ୍ କରିବା ମାତ୍ରେ ଡାଉନଲୋଡ୍ ଆରମ୍ଭ ହୁଏ।
- ଗୋଟିଏ ପ୍ରକୃତ ଡିଭାଇସ୍। ସିମୁଲେଟରରେ ମଡେଲ୍ ନଥାଏ।
- `token_count` ପାଇଁ iOS 26.4 କିମ୍ବା ତା'ଠାରୁ ପରବର୍ତ୍ତୀ ଭର୍ସନ୍ ଦରକାର।

କୌଣସି ଅନୁମତି ମଗାଯାଏ ନାହିଁ। ସବୁକିଛି ଡିଭାଇସ୍‌ରେ, ଅଫଲାଇନ୍ ଏବଂ ମାଗଣାରେ ଚାଲେ।

Cove ରେ ଦୁଇଟି Python ଅଛି, ଏବଂ ଉଭୟରେ ଏହି ପ୍ୟାକେଜ୍ ଅଛି। ଉଭୟରେ ଆପଣଙ୍କ କୋଡ୍ ସମାନ:

- ଟର୍ମିନାଲରେ `python3`, ଏବଂ ଏଡିଟରର Run ବଟନ୍, Cove Python (ଆପ୍ ଭିତରେ CPython 3.14) ବ୍ୟବହାର କରେ। ଏଥିରେ Apple ର ନିଜସ୍ୱ ପ୍ୟାକେଜ୍ ବିନା କୌଣସି ପରିବର୍ତ୍ତନରେ ଅଛି।
- `python3-linux` ହେଉଛି Cove ର Linux ରେ Debian ର Python। ଏଥିରେ ସମାନ ନାମ, ଆର୍ଗୁମେଣ୍ଟ, ରେଜଲ୍ଟ ଏବଂ ଏରର୍ ସହ ପ୍ୟାକେଜ୍‌ର Cove କପି ଅଛି। କିଛି ଜିନିଷ ଅଲଗା ଅଟେ: [Mac ଠାରୁ ପାର୍ଥକ୍ୟ](#differences-from-the-mac) ଦେଖନ୍ତୁ।

## ଗୋଟିଏ ପ୍ରଶ୍ନ ଏବଂ ଗୋଟିଏ ଉତ୍ତର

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

Apple ର ପ୍ୟାକେଜ୍ ପରି, `respond`, `stream_response` ଏବଂ ଟୁଲ୍‌ର `call` ହେଉଛି `async`। ସେଗୁଡ଼ିକୁ `asyncio.run` ସହ ଚଲାନ୍ତୁ।

ମଡେଲ୍ କିପରି ଲେଖିବ ତାହା ବଦଳାଇବା ପାଇଁ ଅପ୍ସନ୍ ପାସ୍ କରନ୍ତୁ:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` ଏକ ବ୍ୟବହାର କେସ୍ (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) କିମ୍ବା କୋହଳ ଗାର୍ଡରେଲ୍ (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) ବାଛେ। `fm.LanguageModelSession(model=model)` ସହ ସେସନ୍‌କୁ ମଡେଲ୍ ଦିଅନ୍ତୁ।

## ଲେଖା ହେବା ସମୟରେ ଉତ୍ତର ଦେଖାନ୍ତୁ

ମଡେଲ୍ ଲେଖିବା ସମୟରେ `stream_response` ଉତ୍ତର ଦିଏ। ପ୍ରତ୍ୟେକ ମୂଲ୍ୟ କେବଳ ନୂଆ ଅଂଶ ନୁହେଁ, ବରଂ ଏପର୍ଯ୍ୟନ୍ତ ଥିବା ସମ୍ପୂର୍ଣ୍ଣ ଉତ୍ତର ଅଟେ:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

ଷ୍ଟ୍ରିମିଂ କେବଳ ଟେକ୍ସଟ୍ ଦିଏ। ବନ୍ଦ କରିବା ପାଇଁ Ctrl+C ଦବାନ୍ତୁ: ଆପ୍‌ରେ ମଧ୍ୟ ମଡେଲ୍ ବନ୍ଦ ହୋଇଯାଏ।

## @generable ସହ ଟାଇପ୍ କରାଯାଇଥିବା ଉତ୍ତର

ଉତ୍ତରକୁ ଏକ କ୍ଲାସ୍ ଭାବରେ ବର୍ଣ୍ଣନା କରନ୍ତୁ, ଏବଂ ମଡେଲ୍ ଏହାକୁ ପୂରଣ କରେ। ପ୍ରତ୍ୟେକ ଫିଲ୍ଡ କ'ଣ ଏବଂ ଏହାର ମୂଲ୍ୟକୁ ସୀମିତ କରିବାକୁ `fm.guide` କୁହେ:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` ରେ `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` ଏବଂ `regex` ମଧ୍ୟ ନିଆଯାଏ। କ୍ଲାସ୍ ବିନା, `schema=` (ଏକ `fm.GenerationSchema`) କିମ୍ବା `json_schema=` (ଏକ dict) ପାସ୍ କରନ୍ତୁ। ତା'ପରେ ଆପଣ ଏକ `fm.GeneratedContent` ପାଇବେ; `content.value(str, for_property="name")` ସହ ଏକ ଫିଲ୍ଡ ପଢ଼ନ୍ତୁ।

## ମଡେଲ୍ କଲ୍ କରିପାରୁଥିବା ଟୁଲ୍ସ

ଟୁଲ୍ ହେଉଛି ଆପଣଙ୍କ ସ୍କ୍ରିପ୍ଟରେ ଥିବା ଏକ ଫଙ୍କସନ୍ ଯାହାକୁ ମଡେଲ୍ ଉତ୍ତର ଦେବା ସମୟରେ କଲ୍ କରେ, ସେହି ଜିନିଷଗୁଡ଼ିକ ପାଇଁ ଯାହା ଏହା ଜାଣିପାରିବ ନାହିଁ:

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

ଯଦି `call` ଏକ ଏକ୍ସେପ୍ସନ୍ ସୃଷ୍ଟି କରେ, ତେବେ ମଡେଲ୍ "Tool error: " ଏବଂ ମେସେଜ୍ ପାଏ, ଏବଂ ଆଗକୁ ବଢ଼େ।

## ଗୋଟିଏ କଥାବାର୍ତ୍ତା

ଏକ ସେସନ୍ କ'ଣ କୁହାଯାଇଥିଲା ତାହା ମନେ ରଖେ, ତେଣୁ ପରବର୍ତ୍ତୀ ପ୍ରଶ୍ନ ପୂର୍ବ ପ୍ରଶ୍ନ ଉପରେ ଆଧାରିତ ହୋଇପାରେ:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

ଏକ ସେସନ୍ ଏକ ସମୟରେ ଗୋଟିଏ ଅନୁରୋଧର ଉତ୍ତର ଦିଏ। ପ୍ରଥମଟି ଶେଷ ନହେବା ପର୍ଯ୍ୟନ୍ତ ଦ୍ୱିତୀୟ ଅନୁରୋଧ ଅପେକ୍ଷା କରେ। ପ୍ରତି କଥାବାର୍ତ୍ତା ପାଇଁ ଗୋଟିଏ ସେସନ୍ ବ୍ୟବହାର କରନ୍ତୁ।

## କଥାବାର୍ତ୍ତାକୁ ସେଭ୍ କରନ୍ତୁ ଏବଂ ପରେ ଜାରି ରଖନ୍ତୁ

`session.transcript` ସମ୍ପୂର୍ଣ୍ଣ କଥାବାର୍ତ୍ତାକୁ ଧରି ରଖେ। ଏହାକୁ JSON ଭାବରେ ସେଭ୍ କରନ୍ତୁ, ଏବଂ ପରେ ସେଥିରୁ ଏକ ନୂଆ ସେସନ୍ ଆରମ୍ଭ କରନ୍ତୁ:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac ରେ ସେଭ୍ ହୋଇଥିବା ଟ୍ରାନ୍ସକ୍ରିପ୍ଟ ମଧ୍ୟ କାମ କରେ, ଏବଂ ଏହାର ଓଲଟା ମଧ୍ୟ କାମ କରେ।

## ସମ୍ପୂର୍ଣ୍ଣ ଉଦାହରଣ

Cove ଏହାକୁ ଏକ ସ୍କ୍ରିପ୍ଟ ଭାବରେ ଦେଇଥାଏ ଯାହାକୁ ଆପଣ ଚଲାଇପାରିବେ: **File › Open Examples** ବାଛନ୍ତୁ, `cove-sdk` ଫୋଲ୍ଡର ଏବଂ ତା'ପରେ `apple_foundation_models.py` ଖୋଲନ୍ତୁ। ଏହା ଏକ ପ୍ରଶ୍ନ ପଚାରେ, ଉତ୍ତର ଷ୍ଟ୍ରିମ୍ କରେ, ଟାଇପ୍ କରାଯାଇଥିବା ଉତ୍ତର ତିଆରି କରେ, ଏକ ଟୁଲ୍ କଲ୍ କରେ ଏବଂ କଥାବାର୍ତ୍ତାକୁ ସେଭ୍ କରେ। [ଉଦାହରଣ](examples.md) ଦେଖନ୍ତୁ।

## Mac ଠାରୁ ପାର୍ଥକ୍ୟ

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| ଇନଷ୍ଟଲ୍ | ବିଲ୍ଟ-ଇନ୍ | ବିଲ୍ଟ-ଇନ୍। `pip install apple-fm-sdk` କୁହେ ଯେ ଏହା ପୂର୍ବରୁ ଇନଷ୍ଟଲ୍ ଅଛି | `pip install apple-fm-sdk`, ଯାହା Apple ର Swift ଲାଇବ୍ରେରୀ ବିଲ୍ଡ କରେ |
| ଛବି (`fm.ImageAttachment`) | iOS 27 ରେ କାମ କରେ | `fm.ImagePromptError` (ଏକ `NotImplementedError` ମଧ୍ୟ) ଦିଏ ଯାହା `python3` ବ୍ୟବହାର କରିବାକୁ କୁହେ | macOS 27 ରେ କାମ କରେ |
| `model.variant` | iOS 27 ରେ | ସବୁବେଳେ `None` | Apple ର ଡକ୍ସ ଅନୁଯାୟୀ |
| `token_count` | iOS 26.4 କିମ୍ବା ପରବର୍ତ୍ତୀ | iOS 26.4 କିମ୍ବା ପରବର୍ତ୍ତୀ | Apple ର ଡକ୍ସ ଅନୁଯାୟୀ |
| ଅନ୍ୟ ସବୁକିଛି | କାମ କରେ | କାମ କରେ | କାମ କରେ |

"ଅନ୍ୟ ସବୁକିଛି" ର ଅର୍ଥ: `is_available`, `context_size` ଏବଂ `token_count` ସହ `SystemLanguageModel`; `respond` (ଟେକ୍ସଟ୍, `generating=`, `schema=`, `json_schema=`, `options=`) ଏବଂ `stream_response` ସହ `LanguageModelSession`; ଟ୍ରାନ୍ସକ୍ରିପ୍ଟ; ଟୁଲ୍ସ; `@fm.generable` ଏବଂ `fm.guide`; ଏବଂ ପ୍ରତ୍ୟେକ ଏରର୍ କ୍ଲାସ୍। ଯାହା Cove କରିପାରିବ ନାହିଁ ତାହା ଏକ ଏରର୍ ଦିଏ ଯାହା ସେକଥା କୁହେ। ଏହା କେବେବି କାମ କରିବାର ଛଳନା କରେ ନାହିଁ।

`python3-linux` ରେ, ଆପ୍ ଏପରି ଏକ ସେସନ୍‌କୁ ବନ୍ଦ କରିଦିଏ ଯାହାକୁ କେହି 10 ମିନିଟ୍ ଧରି ବ୍ୟବହାର କରିନାହାଁନ୍ତି, ଏବଂ ଏକ ସମୟରେ ସର୍ବାଧିକ 16ଟି ସେସନ୍ ଖୋଲା ରହିପାରେ। Cove ବାହାରେ Cove ର କପି ଇମ୍ପୋର୍ଟ କଲେ `ImportError` ଆସେ ଏବଂ Mac ରେ `pip install apple-fm-sdk` କରିବାକୁ କୁହେ।

## ଏରର୍

ଉଭୟ Python ରେ ଏରର୍‌ଗୁଡ଼ିକ Apple ର ଅଟେ। ସେଗୁଡ଼ିକ ମଧ୍ୟରୁ ସମସ୍ତେ `fm.FoundationModelsError` ଅଟନ୍ତି; ମଡେଲ୍ ଉତ୍ତର ଦେବା ସମୟରେ ହେଉଥିବା ଏରର୍‌ଗୁଡ଼ିକ `fm.GenerationError` ମଧ୍ୟ ଅଟନ୍ତି:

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

ଅନ୍ୟଗୁଡ଼ିକ: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` ଏବଂ `fm.InvalidGenerationSchemaError`।

ଏକ ସେସନ୍ `model.context_size` ଟୋକେନ୍ ଧରି ରଖେ। `await model.token_count(prompt)` କୁହେ ଯେ ଏକ ପ୍ରମ୍ପ୍ଟ କେତୋଟି ଟୋକେନ୍ ନିଏ। ଏହା `instructions=`, ଏକ ସ୍କିମା, ଟୁଲ୍ସର ଏକ ତାଲିକା କିମ୍ବା ଏକ ଟ୍ରାନ୍ସକ୍ରିପ୍ଟ ମଧ୍ୟ ଗଣନା କରେ।

## Node ଏବଂ ଟର୍ମିନାଲରୁ

`apple_fm_sdk` କେବଳ Python ପାଇଁ। Node ଏବଂ `cove call` ସେହି ସେସନ୍ ମେଥଡ୍‌ଗୁଡ଼ିକରୁ ସମାନ ଫିଚର୍ ପାଆନ୍ତି ଯାହା ଉପରେ Cove ର କପି ନିର୍ମିତ: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) ଏବଂ [close](reference/ai.md#ai.local.session.close), ଟୋକେନ୍ ପାଇଁ [ai.local.countTokens](reference/ai.md#ai.local.countTokens) ସହ। [ai.local.getStatus](reference/ai.md#ai.local.getStatus) ମଧ୍ୟ `contextSize` ଦିଏ।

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

ଗୋଟିଏ ପ୍ରଶ୍ନ ପାଇଁ [ai.local.generate](reference/ai.md#ai.local.generate) ଅଧିକ ସରଳ।

## ଯେତେବେଳେ କିଛି ଭୁଲ୍ ହୁଏ

- **`is_available()` `(False, reason)` ଫେରାଏ।** `APPLE_INTELLIGENCE_NOT_ENABLED`: Settings › Apple Intelligence & Siri ରେ Apple Intelligence ଅନ୍ କରନ୍ତୁ। `MODEL_NOT_READY`: ମଡେଲ୍ ଏବେ ବି ଡାଉନଲୋଡ୍ ହେଉଛି; ଡିଭାଇସ୍‌କୁ Wi-Fi ଏବଂ ପାୱାରରେ ରଖନ୍ତୁ, ଏବଂ ପରେ ପୁଣି ଚେଷ୍ଟା କରନ୍ତୁ। `DEVICE_NOT_ELIGIBLE`: ଏହି ଡିଭାଇସ୍ ମଡେଲ୍ ଚଲାଇପାରିବ ନାହିଁ, କିମ୍ବା iOS 26 ଠାରୁ ପୁରୁଣା।
- **ସିମୁଲେଟରରେ।** ସିମୁଲେଟରରେ ମଡେଲ୍ ନଥାଏ। ଏକ ପ୍ରକୃତ iPhone କିମ୍ବା iPad ବ୍ୟବହାର କରନ୍ତୁ।
- **`token_count` ବିଫଳ ହୁଏ।** ଏଥିପାଇଁ iOS 26.4 କିମ୍ବା ପରବର୍ତ୍ତୀ ଭର୍ସନ୍ ଦରକାର। iOS ଅପଡେଟ୍ କରନ୍ତୁ।
- **`python3-linux` ରେ `ImagePromptError`।** `python3` ସହ ସ୍କ୍ରିପ୍ଟ ଚଲାନ୍ତୁ, ଯାହା iOS 27 ରେ ଛବି ନିଏ।
- **Mac ରେ `ImportError`।** Cove ର କପି କେବଳ Cove ରେ କାମ କରେ। Mac ରେ, Apple ର ପ୍ୟାକେଜ୍ ପାଇବା ପାଇଁ `pip install apple-fm-sdk` ଚଲାନ୍ତୁ।

ସରଳ ଶବ୍ଦରେ ଅଧିକ ଏରର୍: [ଯେତେବେଳେ କିଛି ଭୁଲ୍ ହୁଏ](troubleshooting.md)।

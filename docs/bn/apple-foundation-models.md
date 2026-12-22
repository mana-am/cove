# Apple-এর Python প্যাকেজ (apple_fm_sdk)

`apple_fm_sdk` হলো Apple-এর অন-ডিভাইস মডেলের জন্য তাদের অফিসিয়াল Python প্যাকেজ—যে মডেলটি Apple Intelligence-এর পেছনে কাজ করে। Mac-এ এটি `pip install apple-fm-sdk` দিয়ে ইনস্টল করতে হয়। iPhone ও iPad-এ এটি কেবল Cove-এই চলে। এটি আগে থেকেই যুক্ত থাকে, তাই কিছু ইনস্টল না করেই `import apple_fm_sdk` কাজ করে, আর Mac-এ লেখা আপনার স্ক্রিপ্ট কোনো পরিবর্তন ছাড়াই Cove-এ চলে।

এটি [`cove.ai.local`](reference/ai.md#ai.local.generate)-এর মতোই একই মডেল ব্যবহার করে। একটি ঝটপট প্রশ্নের জন্য `cove.ai.local.generate` আরও সংক্ষিপ্ত, এবং এটি Python, Node ও টার্মিনালে কাজ করে। কথোপকথন, লেখা হওয়ার সাথে সাথে উত্তর দেখানো, মডেল কল করতে পারে এমন টুল, টাইপ করা উত্তর এবং Mac-এর সাথে শেয়ার করা কোডের জন্য `apple_fm_sdk` ব্যবহার করুন।

## যা যা প্রয়োজন

- iOS 26 বা তার পরবর্তী সংস্করণ, এমন একটি iPhone বা iPad-এ যা Apple Intelligence সমর্থন করে।
- Settings › Apple Intelligence & Siri-তে গিয়ে Apple Intelligence চালু করা এবং মডেলটি ডাউনলোড করা। চালু করলেই ডাউনলোড শুরু হয়।
- একটি আসল ডিভাইস। সিমুলেটরে মডেলটি থাকে না।
- `token_count`-এর জন্য iOS 26.4 বা তার পরবর্তী সংস্করণ প্রয়োজন।

কোনো অনুমতির প্রয়োজন হয় না। সবকিছু ডিভাইসেই, অফলাইনে ও বিনামূল্যে চলে।

Cove-এ দুটি Python রয়েছে, এবং দুটোতেই প্যাকেজটি আছে। দুটোতেই আপনার কোড একই থাকে:

- টার্মিনালে `python3` এবং এডিটরের Run বাটন Cove Python (অ্যাপের ভেতরের CPython 3.14) ব্যবহার করে। এতে Apple-এর নিজস্ব প্যাকেজটি অপরিবর্তিত অবস্থায় থাকে।
- `python3-linux` হলো Cove-এর Linux-এ থাকা Debian-এর Python। এতে প্যাকেজটির Cove-এর কপি থাকে, যার নাম, আর্গুমেন্ট, ফলাফল ও এরর সবই একই। কিছু বিষয় ভিন্ন: [Mac থেকে পার্থক্য](#differences-from-the-mac) দেখুন।

## একটি প্রশ্ন ও একটি উত্তর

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

Apple-এর প্যাকেজের মতোই `respond`, `stream_response` এবং টুলের `call` হলো `async`। এগুলো `asyncio.run` দিয়ে চালান।

মডেল কীভাবে লিখবে তা পরিবর্তন করতে অপশন পাস করুন:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` একটি ইউজ কেস (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) বা তুলনামূলক শিথিল গার্ডরেল (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) বেছে নেয়। `fm.LanguageModelSession(model=model)` দিয়ে মডেলটি সেশনে দিন।

## লেখা হওয়ার সাথে সাথে উত্তর দেখান

মডেল যখন উত্তর লিখতে থাকে, `stream_response` তখনই উত্তরটি দেয়। প্রতিটি ভ্যালু হলো এখন পর্যন্ত তৈরি হওয়া পুরো উত্তরটি, শুধু নতুন অংশটুকু নয়:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

স্ট্রিমিং শুধু টেক্সট দেয়। থামাতে Ctrl+C চাপুন: অ্যাপের ভেতরেও মডেল থেমে যাবে।

## @generable দিয়ে টাইপ করা উত্তর

একটি ক্লাস হিসেবে উত্তরটি বর্ণনা করুন, আর মডেল সেটি পূরণ করে দেবে। `fm.guide` প্রতিটি ফিল্ড কী তা বলে দেয় এবং এর মান সীমাবদ্ধ করে:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide`-এ `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` এবং `regex`-ও দেওয়া যায়। ক্লাস ছাড়া `schema=` (একটি `fm.GenerationSchema`) বা `json_schema=` (একটি dict) পাস করুন। তখন আপনি একটি `fm.GeneratedContent` পাবেন; `content.value(str, for_property="name")` দিয়ে কোনো ফিল্ড পড়ুন।

## মডেল কল করতে পারে এমন টুল

টুল হলো আপনার স্ক্রিপ্টের একটি ফাংশন, যা উত্তর দেওয়ার সময় এমন সব তথ্যের জন্য মডেল কল করে যা তার জানা সম্ভব নয়:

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

যদি `call` কোনো এক্সসেপশন তোলে, মডেল "Tool error: " ও মেসেজটি পায় এবং কাজ চালিয়ে যায়।

## একটি কথোপকথন

সেশন আগের কথা মনে রাখে, তাই পরের প্রশ্নটি আগের প্রশ্নের সূত্র ধরে করা যায়:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

একটি সেশন একবারে একটি অনুরোধের উত্তর দেয়। প্রথমটি শেষ না হওয়া পর্যন্ত দ্বিতীয় অনুরোধটি অপেক্ষা করে। প্রতিটি কথোপকথনের জন্য আলাদা সেশন ব্যবহার করুন।

## কথোপকথন সেভ করে পরে চালিয়ে যান

`session.transcript`-এ পুরো কথোপকথন থাকে। এটি JSON হিসেবে সেভ করুন এবং পরে তা থেকে নতুন সেশন শুরু করুন:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac-এ সেভ করা ট্রান্সক্রিপ্টও কাজ করে, এবং এর উল্টোটাও।

## সম্পূর্ণ উদাহরণ

Cove-এর সাথে এটি একটি চালানোর মতো স্ক্রিপ্ট হিসেবেই আসে: **File › Open Examples** বেছে নিন, `cove-sdk` ফোল্ডারটি খুলুন এবং তারপর `apple_foundation_models.py` খুলুন। এটি একটি প্রশ্ন করে, উত্তর স্ট্রিম করে, একটি টাইপ করা উত্তর তৈরি করে, একটি টুল কল করে এবং কথোপকথনটি সেভ করে। [উদাহরণ](examples.md) দেখুন।

## Mac থেকে পার্থক্য

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| ইনস্টল | বিল্ট-ইন | বিল্ট-ইন। `pip install apple-fm-sdk` দিলে বলে এটি আগে থেকেই ইনস্টল করা আছে | `pip install apple-fm-sdk`, যা Apple-এর Swift লাইব্রেরি বিল্ড করে |
| ছবি (`fm.ImageAttachment`) | iOS 27-এ কাজ করে | `fm.ImagePromptError` (যা একটি `NotImplementedError`-ও) তোলে এবং `python3` ব্যবহার করতে বলে | macOS 27-এ কাজ করে |
| `model.variant` | iOS 27-এ | সবসময় `None` | Apple-এর ডকুমেন্টেশন অনুযায়ী |
| `token_count` | iOS 26.4 বা তার পরবর্তী | iOS 26.4 বা তার পরবর্তী | Apple-এর ডকুমেন্টেশন অনুযায়ী |
| বাকি সবকিছু | কাজ করে | কাজ করে | কাজ করে |

"বাকি সবকিছু" বলতে বোঝায়: `is_available`, `context_size` ও `token_count` সহ `SystemLanguageModel`; `respond` (টেক্সট, `generating=`, `schema=`, `json_schema=`, `options=`) ও `stream_response` সহ `LanguageModelSession`; ট্রান্সক্রিপ্ট; টুল; `@fm.generable` ও `fm.guide`; এবং প্রতিটি এরর ক্লাস। Cove যা করতে পারে না, তা করলে একটি এরর দেখিয়ে তা জানিয়ে দেয়। এটি কখনোই কাজ করার ভান করে না।

`python3-linux`-এ কেউ কোনো সেশন ১০ মিনিট ব্যবহার না করলে অ্যাপ সেটি বন্ধ করে দেয়, এবং একসাথে সর্বোচ্চ ১৬টি সেশন খোলা রাখা যায়। Cove-এর বাইরে Cove-এর কপি ইমপোর্ট করলে `ImportError` দেখায় এবং Mac-এ `pip install apple-fm-sdk` চালাতে বলে।

## এররসমূহ

দুটো Python-এই এররগুলো Apple-এর। সবগুলোই `fm.FoundationModelsError`; মডেল উত্তর দেওয়ার সময় হওয়া এররগুলো `fm.GenerationError`-ও বটে:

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

অন্যান্য এররগুলো হলো: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` এবং `fm.InvalidGenerationSchemaError`।

একটি সেশন `model.context_size` সংখ্যক টোকেন ধারণ করে। `await model.token_count(prompt)` বলে দেয় একটি প্রম্পটে কতগুলো টোকেন লাগে। এটি `instructions=`, একটি স্কিমা, টুলের তালিকা বা ট্রান্সক্রিপ্টও গণনা করে।

## Node ও টার্মিনাল থেকে

`apple_fm_sdk` শুধু Python-এর জন্য। Node ও `cove call` একই সুবিধাগুলো পায় সেই সেশন মেথডগুলো থেকে, যার ওপর ভিত্তি করে Cove-এর কপি তৈরি করা হয়েছে: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) এবং [close](reference/ai.md#ai.local.session.close), সাথে টোকেনের জন্য [ai.local.countTokens](reference/ai.md#ai.local.countTokens)। [ai.local.getStatus](reference/ai.md#ai.local.getStatus)-ও `contextSize` দেয়।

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

একটি প্রশ্নের জন্য [ai.local.generate](reference/ai.md#ai.local.generate) আরও সহজ।

## কোনো সমস্যা হলে

- **`is_available()` `(False, reason)` রিটার্ন করে।** `APPLE_INTELLIGENCE_NOT_ENABLED`: Settings › Apple Intelligence & Siri-তে গিয়ে Apple Intelligence চালু করুন। `MODEL_NOT_READY`: মডেলটি এখনো ডাউনলোড হচ্ছে; ডিভাইসটি Wi-Fi ও পাওয়ারে যুক্ত রাখুন এবং পরে আবার চেষ্টা করুন। `DEVICE_NOT_ELIGIBLE`: এই ডিভাইসটি মডেল চালাতে পারে না, অথবা iOS-এর সংস্করণ 26-এর পুরনো।
- **সিমুলেটরে।** সিমুলেটরে মডেলটি থাকে না। একটি আসল iPhone বা iPad ব্যবহার করুন।
- **`token_count` কাজ করছে না।** এর জন্য iOS 26.4 বা তার পরবর্তী সংস্করণ প্রয়োজন। iOS আপডেট করুন।
- **`python3-linux`-এ `ImagePromptError`।** `python3` দিয়ে স্ক্রিপ্টটি চালান, যা iOS 27-এ ছবি গ্রহণ করে।
- **Mac-এ `ImportError`।** Cove-এর কপিটি কেবল Cove-এই কাজ করে। Mac-এ Apple-এর প্যাকেজ পেতে `pip install apple-fm-sdk` চালান।

সহজ ভাষায় আরও এরর সম্পর্কে জানতে: [কোনো সমস্যা হলে](troubleshooting.md)।

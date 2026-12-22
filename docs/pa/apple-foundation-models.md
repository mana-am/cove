# Apple ਦਾ Python ਪੈਕੇਜ (apple_fm_sdk)

`apple_fm_sdk` Apple ਦੇ ਆਨ-ਡਿਵਾਈਸ ਮਾਡਲ, ਜੋ Apple Intelligence ਦੇ ਪਿੱਛੇ ਵਾਲਾ ਮਾਡਲ ਹੈ, ਲਈ ਅਧਿਕਾਰਤ Python ਪੈਕੇਜ ਹੈ। Mac 'ਤੇ ਤੁਸੀਂ ਇਸਨੂੰ `pip install apple-fm-sdk` ਨਾਲ ਇੰਸਟਾਲ ਕਰਦੇ ਹੋ। Cove ਹੀ ਇਕਲੌਤੀ ਥਾਂ ਹੈ ਜਿੱਥੇ ਇਹ iPhone ਅਤੇ iPad 'ਤੇ ਚੱਲਦਾ ਹੈ। ਇਹ ਪਹਿਲਾਂ ਤੋਂ ਸ਼ਾਮਲ ਹੈ, ਇਸ ਲਈ `import apple_fm_sdk` ਬਿਨਾਂ ਕੁਝ ਇੰਸਟਾਲ ਕੀਤੇ ਕੰਮ ਕਰਦਾ ਹੈ, ਅਤੇ Mac 'ਤੇ ਲਿਖੀ ਤੁਹਾਡੀ ਸਕ੍ਰਿਪਟ Cove ਵਿੱਚ ਬਿਨਾਂ ਕਿਸੇ ਬਦਲਾਅ ਦੇ ਚੱਲਦੀ ਹੈ।

ਇਹ [`cove.ai.local`](reference/ai.md#ai.local.generate) ਵਾਲੇ ਹੀ ਮਾਡਲ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ। ਇੱਕ ਤੁਰੰਤ ਸਵਾਲ ਲਈ, `cove.ai.local.generate` ਛੋਟਾ ਹੈ, ਅਤੇ ਇਹ Python, Node ਅਤੇ ਟਰਮੀਨਲ ਵਿੱਚ ਕੰਮ ਕਰਦਾ ਹੈ। ਗੱਲਬਾਤ, ਲਿਖੇ ਜਾਣ ਦੇ ਨਾਲ-ਨਾਲ ਦਿਸਣ ਵਾਲੇ ਜਵਾਬਾਂ, ਮਾਡਲ ਵੱਲੋਂ ਕਾਲ ਕੀਤੇ ਜਾ ਸਕਣ ਵਾਲੇ ਟੂਲਾਂ, ਟਾਈਪ ਕੀਤੇ ਜਵਾਬਾਂ, ਅਤੇ Mac ਨਾਲ ਸਾਂਝੇ ਕੀਤੇ ਕੋਡ ਲਈ `apple_fm_sdk` ਦੀ ਵਰਤੋਂ ਕਰੋ।

## ਤੁਹਾਨੂੰ ਕੀ ਚਾਹੀਦਾ ਹੈ

- iOS 26 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਵਾਲਾ ਵਰਜ਼ਨ, ਅਜਿਹੇ iPhone ਜਾਂ iPad 'ਤੇ ਜੋ Apple Intelligence ਨੂੰ ਸਪੋਰਟ ਕਰਦਾ ਹੋਵੇ।
- Settings › Apple Intelligence & Siri ਵਿੱਚ Apple Intelligence ਚਾਲੂ ਹੋਵੇ, ਅਤੇ ਮਾਡਲ ਡਾਊਨਲੋਡ ਹੋਇਆ ਹੋਵੇ। ਜਦੋਂ ਤੁਸੀਂ ਇਸਨੂੰ ਚਾਲੂ ਕਰਦੇ ਹੋ ਤਾਂ ਡਾਊਨਲੋਡ ਸ਼ੁਰੂ ਹੋ ਜਾਂਦਾ ਹੈ।
- ਇੱਕ ਅਸਲੀ ਡਿਵਾਈਸ। ਸਿਮੂਲੇਟਰ ਵਿੱਚ ਮਾਡਲ ਨਹੀਂ ਹੁੰਦਾ।
- `token_count` ਲਈ iOS 26.4 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਵਾਲਾ ਵਰਜ਼ਨ ਚਾਹੀਦਾ ਹੈ।

ਕੋਈ ਇਜਾਜ਼ਤ ਨਹੀਂ ਮੰਗੀ ਜਾਂਦੀ। ਸਭ ਕੁਝ ਡਿਵਾਈਸ 'ਤੇ, ਆਫ਼ਲਾਈਨ ਅਤੇ ਮੁਫ਼ਤ ਚੱਲਦਾ ਹੈ।

Cove ਵਿੱਚ ਦੋ Python ਹਨ, ਅਤੇ ਦੋਵਾਂ ਵਿੱਚ ਇਹ ਪੈਕੇਜ ਹੈ। ਦੋਵਾਂ ਵਿੱਚ ਤੁਹਾਡਾ ਕੋਡ ਇੱਕੋ ਜਿਹਾ ਰਹਿੰਦਾ ਹੈ:

- ਟਰਮੀਨਲ ਵਿੱਚ `python3`, ਅਤੇ ਐਡੀਟਰ ਦਾ Run ਬਟਨ, Cove Python (ਐਪ ਦੇ ਅੰਦਰ CPython 3.14) ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਨ। ਇਸ ਵਿੱਚ Apple ਦਾ ਆਪਣਾ ਪੈਕੇਜ ਬਿਨਾਂ ਕਿਸੇ ਬਦਲਾਅ ਦੇ ਹੈ।
- `python3-linux` Cove ਦੇ Linux ਵਿੱਚ Debian ਦਾ Python ਹੈ। ਇਸ ਵਿੱਚ ਪੈਕੇਜ ਦੀ Cove ਵਾਲੀ ਕਾਪੀ ਹੈ, ਜਿਸਦੇ ਨਾਮ, ਆਰਗੂਮੈਂਟ, ਨਤੀਜੇ ਅਤੇ ਗਲਤੀਆਂ ਉਹੀ ਹਨ। ਕੁਝ ਚੀਜ਼ਾਂ ਵੱਖਰੀਆਂ ਹਨ: [Mac ਤੋਂ ਅੰਤਰ](#differences-from-the-mac) ਦੇਖੋ।

## ਇੱਕ ਸਵਾਲ ਅਤੇ ਇੱਕ ਜਵਾਬ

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

`respond`, `stream_response` ਅਤੇ ਟੂਲ ਦਾ `call` `async` ਹਨ, ਜਿਵੇਂ ਕਿ Apple ਦੇ ਪੈਕੇਜ ਵਿੱਚ ਹਨ। ਇਹਨਾਂ ਨੂੰ `asyncio.run` ਨਾਲ ਚਲਾਓ।

ਮਾਡਲ ਦੇ ਲਿਖਣ ਦਾ ਤਰੀਕਾ ਬਦਲਣ ਲਈ, ਵਿਕਲਪ ਪਾਸ ਕਰੋ:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` ਵਰਤੋਂ ਦਾ ਮਾਮਲਾ (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) ਜਾਂ ਢਿੱਲੇ ਗਾਰਡਰੇਲ (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) ਚੁਣਦਾ ਹੈ। ਸੈਸ਼ਨ ਨੂੰ `fm.LanguageModelSession(model=model)` ਨਾਲ ਮਾਡਲ ਦਿਓ।

## ਜਵਾਬ ਨੂੰ ਲਿਖੇ ਜਾਣ ਦੇ ਨਾਲ ਹੀ ਦਿਖਾਓ

`stream_response` ਮਾਡਲ ਦੇ ਲਿਖਣ ਦੌਰਾਨ ਹੀ ਜਵਾਬ ਦਿੰਦਾ ਹੈ। ਹਰੇਕ ਮੁੱਲ ਹੁਣ ਤੱਕ ਦਾ ਪੂਰਾ ਜਵਾਬ ਹੁੰਦਾ ਹੈ, ਸਿਰਫ਼ ਨਵਾਂ ਹਿੱਸਾ ਨਹੀਂ:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

ਸਟ੍ਰੀਮਿੰਗ ਸਿਰਫ਼ ਟੈਕਸਟ ਦਿੰਦੀ ਹੈ। ਰੋਕਣ ਲਈ Ctrl+C ਦਬਾਓ: ਮਾਡਲ ਐਪ ਵਿੱਚ ਵੀ ਰੁਕ ਜਾਂਦਾ ਹੈ।

## @generable ਨਾਲ ਟਾਈਪ ਕੀਤੇ ਜਵਾਬ

ਜਵਾਬ ਨੂੰ ਇੱਕ ਕਲਾਸ ਵਜੋਂ ਦਰਸਾਓ, ਅਤੇ ਮਾਡਲ ਇਸਨੂੰ ਭਰ ਦਿੰਦਾ ਹੈ। `fm.guide` ਦੱਸਦਾ ਹੈ ਕਿ ਹਰੇਕ ਫ਼ੀਲਡ ਕੀ ਹੈ ਅਤੇ ਇਸਦੇ ਮੁੱਲਾਂ ਨੂੰ ਸੀਮਤ ਕਰਦਾ ਹੈ:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` ਅਤੇ `regex` ਵੀ ਲੈਂਦਾ ਹੈ। ਕਲਾਸ ਤੋਂ ਬਿਨਾਂ, `schema=` (ਇੱਕ `fm.GenerationSchema`) ਜਾਂ `json_schema=` (ਇੱਕ dict) ਪਾਸ ਕਰੋ। ਫਿਰ ਤੁਹਾਨੂੰ `fm.GeneratedContent` ਮਿਲਦਾ ਹੈ; `content.value(str, for_property="name")` ਨਾਲ ਫ਼ੀਲਡ ਪੜ੍ਹੋ।

## ਟੂਲ ਜੋ ਮਾਡਲ ਕਾਲ ਕਰ ਸਕਦਾ ਹੈ

ਟੂਲ ਤੁਹਾਡੀ ਸਕ੍ਰਿਪਟ ਵਿੱਚ ਇੱਕ ਫੰਕਸ਼ਨ ਹੁੰਦਾ ਹੈ ਜਿਸਨੂੰ ਮਾਡਲ ਜਵਾਬ ਦਿੰਦੇ ਸਮੇਂ ਕਾਲ ਕਰਦਾ ਹੈ, ਉਹਨਾਂ ਚੀਜ਼ਾਂ ਲਈ ਜੋ ਉਹ ਨਹੀਂ ਜਾਣ ਸਕਦਾ:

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

ਜੇਕਰ `call` ਕੋਈ ਅਪਵਾਦ (exception) ਪੈਦਾ ਕਰਦਾ ਹੈ, ਤਾਂ ਮਾਡਲ ਨੂੰ "Tool error: " ਅਤੇ ਸੁਨੇਹਾ ਮਿਲਦਾ ਹੈ, ਅਤੇ ਉਹ ਅੱਗੇ ਵਧਦਾ ਹੈ।

## ਇੱਕ ਗੱਲਬਾਤ

ਇੱਕ ਸੈਸ਼ਨ ਯਾਦ ਰੱਖਦਾ ਹੈ ਕਿ ਕੀ ਕਿਹਾ ਗਿਆ ਸੀ, ਇਸ ਲਈ ਅਗਲਾ ਸਵਾਲ ਪਿਛਲੇ ਸਵਾਲ 'ਤੇ ਆਧਾਰਿਤ ਹੋ ਸਕਦਾ ਹੈ:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

ਇੱਕ ਸੈਸ਼ਨ ਇੱਕ ਸਮੇਂ ਵਿੱਚ ਇੱਕ ਬੇਨਤੀ ਦਾ ਜਵਾਬ ਦਿੰਦਾ ਹੈ। ਦੂਜੀ ਬੇਨਤੀ ਪਹਿਲੀ ਦੇ ਪੂਰਾ ਹੋਣ ਤੱਕ ਉਡੀਕ ਕਰਦੀ ਹੈ। ਹਰੇਕ ਗੱਲਬਾਤ ਲਈ ਇੱਕ ਸੈਸ਼ਨ ਦੀ ਵਰਤੋਂ ਕਰੋ।

## ਗੱਲਬਾਤ ਨੂੰ ਸੁਰੱਖਿਅਤ ਕਰੋ ਅਤੇ ਬਾਅਦ ਵਿੱਚ ਜਾਰੀ ਰੱਖੋ

`session.transcript` ਵਿੱਚ ਪੂਰੀ ਗੱਲਬਾਤ ਹੁੰਦੀ ਹੈ। ਇਸਨੂੰ JSON ਵਜੋਂ ਸੁਰੱਖਿਅਤ ਕਰੋ, ਅਤੇ ਬਾਅਦ ਵਿੱਚ ਇਸ ਤੋਂ ਨਵਾਂ ਸੈਸ਼ਨ ਸ਼ੁਰੂ ਕਰੋ:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac 'ਤੇ ਸੁਰੱਖਿਅਤ ਕੀਤੀ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਵੀ ਕੰਮ ਕਰਦੀ ਹੈ, ਅਤੇ ਇਸਦੇ ਉਲਟ ਵੀ।

## ਪੂਰੀ ਉਦਾਹਰਨ

Cove ਇਸਦੇ ਨਾਲ ਇੱਕ ਸਕ੍ਰਿਪਟ ਦੇ ਰੂਪ ਵਿੱਚ ਆਉਂਦਾ ਹੈ ਜਿਸਨੂੰ ਤੁਸੀਂ ਚਲਾ ਸਕਦੇ ਹੋ: **File › Open Examples** ਚੁਣੋ, `cove-sdk` ਫ਼ੋਲਡਰ ਖੋਲ੍ਹੋ ਅਤੇ ਫਿਰ `apple_foundation_models.py` ਖੋਲ੍ਹੋ। ਇਹ ਇੱਕ ਸਵਾਲ ਪੁੱਛਦਾ ਹੈ, ਜਵਾਬ ਸਟ੍ਰੀਮ ਕਰਦਾ ਹੈ, ਟਾਈਪ ਕੀਤਾ ਜਵਾਬ ਬਣਾਉਂਦਾ ਹੈ, ਇੱਕ ਟੂਲ ਕਾਲ ਕਰਦਾ ਹੈ ਅਤੇ ਗੱਲਬਾਤ ਨੂੰ ਸੁਰੱਖਿਅਤ ਕਰਦਾ ਹੈ। [ਉਦਾਹਰਨਾਂ](examples.md) ਦੇਖੋ।

## Mac ਤੋਂ ਅੰਤਰ

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| ਇੰਸਟਾਲ | ਪਹਿਲਾਂ ਤੋਂ ਸ਼ਾਮਲ | ਪਹਿਲਾਂ ਤੋਂ ਸ਼ਾਮਲ। `pip install apple-fm-sdk` ਕਹਿੰਦਾ ਹੈ ਕਿ ਇਹ ਪਹਿਲਾਂ ਹੀ ਇੰਸਟਾਲ ਹੈ | `pip install apple-fm-sdk`, ਜੋ Apple ਦੀ Swift ਲਾਇਬ੍ਰੇਰੀ ਬਣਾਉਂਦਾ ਹੈ |
| ਤਸਵੀਰਾਂ (`fm.ImageAttachment`) | iOS 27 'ਤੇ ਕੰਮ ਕਰਦੀਆਂ ਹਨ | `fm.ImagePromptError` (ਇੱਕ `NotImplementedError` ਵੀ) ਪੈਦਾ ਕਰਦਾ ਹੈ ਜੋ `python3` ਵਰਤਣ ਲਈ ਕਹਿੰਦਾ ਹੈ | macOS 27 'ਤੇ ਕੰਮ ਕਰਦੀਆਂ ਹਨ |
| `model.variant` | iOS 27 'ਤੇ | ਹਮੇਸ਼ਾ `None` | Apple ਦੇ ਦਸਤਾਵੇਜ਼ਾਂ ਅਨੁਸਾਰ |
| `token_count` | iOS 26.4 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ | iOS 26.4 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ | Apple ਦੇ ਦਸਤਾਵੇਜ਼ਾਂ ਅਨੁਸਾਰ |
| ਬਾਕੀ ਸਭ ਕੁਝ | ਕੰਮ ਕਰਦਾ ਹੈ | ਕੰਮ ਕਰਦਾ ਹੈ | ਕੰਮ ਕਰਦਾ ਹੈ |

"ਬਾਕੀ ਸਭ ਕੁਝ" ਦਾ ਮਤਲਬ ਹੈ: `is_available`, `context_size` ਅਤੇ `token_count` ਦੇ ਨਾਲ `SystemLanguageModel`; `respond` (ਟੈਕਸਟ, `generating=`, `schema=`, `json_schema=`, `options=`) ਅਤੇ `stream_response` ਦੇ ਨਾਲ `LanguageModelSession`; ਟ੍ਰਾਂਸਕ੍ਰਿਪਟਾਂ; ਟੂਲ; `@fm.generable` ਅਤੇ `fm.guide`; ਅਤੇ ਹਰ ਗਲਤੀ ਕਲਾਸ। ਜੋ ਕੁਝ Cove ਨਹੀਂ ਕਰ ਸਕਦਾ ਉਹ ਅਜਿਹੀ ਗਲਤੀ ਪੈਦਾ ਕਰਦਾ ਹੈ ਜੋ ਅਜਿਹਾ ਦੱਸਦੀ ਹੈ। ਇਹ ਕਦੇ ਵੀ ਕੰਮ ਕਰਨ ਦਾ ਦਿਖਾਵਾ ਨਹੀਂ ਕਰਦਾ।

`python3-linux` ਵਿੱਚ, ਐਪ ਅਜਿਹੇ ਸੈਸ਼ਨ ਨੂੰ ਬੰਦ ਕਰ ਦਿੰਦੀ ਹੈ ਜਿਸਨੂੰ ਕਿਸੇ ਨੇ 10 ਮਿੰਟਾਂ ਤੋਂ ਨਾ ਵਰਤਿਆ ਹੋਵੇ, ਅਤੇ ਇੱਕ ਸਮੇਂ ਵਿੱਚ ਵੱਧ ਤੋਂ ਵੱਧ 16 ਸੈਸ਼ਨ ਖੁੱਲ੍ਹੇ ਰਹਿੰਦੇ ਹਨ। Cove ਤੋਂ ਬਾਹਰ Cove ਦੀ ਕਾਪੀ ਇੰਪੋਰਟ ਕਰਨ 'ਤੇ `ImportError` ਆਉਂਦਾ ਹੈ ਅਤੇ Mac 'ਤੇ `pip install apple-fm-sdk` ਕਰਨ ਲਈ ਕਿਹਾ ਜਾਂਦਾ ਹੈ।

## ਗਲਤੀਆਂ

ਦੋਵਾਂ Pythons ਵਿੱਚ ਗਲਤੀਆਂ Apple ਦੀਆਂ ਹਨ। ਇਹ ਸਾਰੀਆਂ `fm.FoundationModelsError` ਹਨ; ਮਾਡਲ ਦੇ ਜਵਾਬ ਦਿੰਦੇ ਸਮੇਂ ਆਉਣ ਵਾਲੀਆਂ ਗਲਤੀਆਂ `fm.GenerationError` ਵੀ ਹੁੰਦੀਆਂ ਹਨ:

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

ਬਾਕੀ: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` ਅਤੇ `fm.InvalidGenerationSchemaError`।

ਇੱਕ ਸੈਸ਼ਨ `model.context_size` ਟੋਕਨ ਰੱਖਦਾ ਹੈ। `await model.token_count(prompt)` ਦੱਸਦਾ ਹੈ ਕਿ ਇੱਕ ਪ੍ਰੋਂਪਟ ਕਿੰਨੇ ਟੋਕਨ ਲੈਂਦਾ ਹੈ। ਇਹ `instructions=`, ਇੱਕ ਸਕੀਮਾ, ਟੂਲਾਂ ਦੀ ਸੂਚੀ ਜਾਂ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਦੀ ਗਿਣਤੀ ਵੀ ਕਰਦਾ ਹੈ।

## Node ਅਤੇ ਟਰਮੀਨਲ ਤੋਂ

`apple_fm_sdk` ਸਿਰਫ਼ Python ਲਈ ਹੈ। Node ਅਤੇ `cove call` ਨੂੰ ਉਹੀ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਉਹਨਾਂ ਸੈਸ਼ਨ ਵਿਧੀਆਂ ਤੋਂ ਮਿਲਦੀਆਂ ਹਨ ਜਿਨ੍ਹਾਂ 'ਤੇ Cove ਦੀ ਕਾਪੀ ਬਣੀ ਹੈ: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) ਅਤੇ [close](reference/ai.md#ai.local.session.close), ਟੋਕਨਾਂ ਲਈ [ai.local.countTokens](reference/ai.md#ai.local.countTokens) ਦੇ ਨਾਲ। [ai.local.getStatus](reference/ai.md#ai.local.getStatus) `contextSize` ਵੀ ਦਿੰਦਾ ਹੈ।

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

ਇੱਕ ਸਵਾਲ ਲਈ, [ai.local.generate](reference/ai.md#ai.local.generate) ਵਧੇਰੇ ਸਰਲ ਹੈ।

## ਜਦੋਂ ਕੁਝ ਗਲਤ ਹੋ ਜਾਵੇ

- **`is_available()` `(False, reason)` ਵਾਪਸ ਕਰਦਾ ਹੈ।** `APPLE_INTELLIGENCE_NOT_ENABLED`: Settings › Apple Intelligence & Siri ਵਿੱਚ Apple Intelligence ਚਾਲੂ ਕਰੋ। `MODEL_NOT_READY`: ਮਾਡਲ ਅਜੇ ਵੀ ਡਾਊਨਲੋਡ ਹੋ ਰਿਹਾ ਹੈ; ਡਿਵਾਈਸ ਨੂੰ Wi-Fi ਅਤੇ ਪਾਵਰ 'ਤੇ ਰੱਖੋ, ਅਤੇ ਬਾਅਦ ਵਿੱਚ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ। `DEVICE_NOT_ELIGIBLE`: ਇਹ ਡਿਵਾਈਸ ਮਾਡਲ ਨੂੰ ਨਹੀਂ ਚਲਾ ਸਕਦੀ, ਜਾਂ iOS 26 ਤੋਂ ਪੁਰਾਣਾ ਹੈ।
- **ਸਿਮੂਲੇਟਰ ਵਿੱਚ।** ਸਿਮੂਲੇਟਰ ਵਿੱਚ ਮਾਡਲ ਨਹੀਂ ਹੁੰਦਾ। ਅਸਲੀ iPhone ਜਾਂ iPad ਦੀ ਵਰਤੋਂ ਕਰੋ।
- **`token_count` ਅਸਫਲ ਹੁੰਦਾ ਹੈ।** ਇਸਨੂੰ iOS 26.4 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਵਾਲੇ ਵਰਜ਼ਨ ਦੀ ਲੋੜ ਹੈ। iOS ਅੱਪਡੇਟ ਕਰੋ।
- **`python3-linux` ਵਿੱਚ `ImagePromptError`।** ਸਕ੍ਰਿਪਟ ਨੂੰ `python3` ਨਾਲ ਚਲਾਓ, ਜੋ iOS 27 'ਤੇ ਤਸਵੀਰਾਂ ਲੈਂਦਾ ਹੈ।
- **Mac 'ਤੇ `ImportError`।** Cove ਦੀ ਕਾਪੀ ਸਿਰਫ਼ Cove ਵਿੱਚ ਹੀ ਕੰਮ ਕਰਦੀ ਹੈ। Mac 'ਤੇ, Apple ਦਾ ਪੈਕੇਜ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ `pip install apple-fm-sdk` ਚਲਾਓ।

ਸਰਲ ਸ਼ਬਦਾਂ ਵਿੱਚ ਹੋਰ ਗਲਤੀਆਂ: [ਜਦੋਂ ਕੁਝ ਗਲਤ ਹੋ ਜਾਵੇ](troubleshooting.md)।

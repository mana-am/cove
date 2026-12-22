# Apple ನ Python ಪ್ಯಾಕೇಜ್ (apple_fm_sdk)

`apple_fm_sdk` ಎಂಬುದು Apple Intelligence ನ ಹಿಂದಿರುವ Apple ನ ಆನ್-ಡಿವೈಸ್ ಮಾಡೆಲ್‌ಗಾಗಿ ಇರುವ ಅಧಿಕೃತ Python ಪ್ಯಾಕೇಜ್ ಆಗಿದೆ. Mac ನಲ್ಲಿ ನೀವು ಇದನ್ನು `pip install apple-fm-sdk` ಮೂಲಕ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡುತ್ತೀರಿ. iPhone ಮತ್ತು iPad ನಲ್ಲಿ ಇದು ರನ್ ಆಗುವ ಏಕೈಕ ಸ್ಥಳ Cove ಆಗಿದೆ. ಇದು ಬಿಲ್ಟ್-ಇನ್ ಆಗಿದೆ, ಆದ್ದರಿಂದ ಏನನ್ನೂ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡದೆಯೇ `import apple_fm_sdk` ಕೆಲಸ ಮಾಡುತ್ತದೆ ಮತ್ತು ನೀವು Mac ನಲ್ಲಿ ಬರೆದ ಸ್ಕ್ರಿಪ್ಟ್ Cove ನಲ್ಲಿ ಬದಲಾವಣೆಯಿಲ್ಲದೆ ರನ್ ಆಗುತ್ತದೆ.

ಇದು [`cove.ai.local`](reference/ai.md#ai.local.generate) ಬಳಸುವ ಅದೇ ಮಾಡೆಲ್ ಅನ್ನು ಬಳಸುತ್ತದೆ. ಒಂದು ತ್ವರಿತ ಪ್ರಶ್ನೆಗೆ, `cove.ai.local.generate` ಚಿಕ್ಕದಾಗಿದೆ ಮತ್ತು ಇದು Python, Node ಹಾಗೂ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಕೆಲಸ ಮಾಡುತ್ತದೆ. ಸಂಭಾಷಣೆಗಳು, ಬರೆಯುತ್ತಿರುವಾಗಲೇ ಕಾಣಿಸುವ ಉತ್ತರಗಳು, ಮಾಡೆಲ್ ಕಾಲ್ ಮಾಡಬಹುದಾದ ಟೂಲ್‌ಗಳು, ಟೈಪ್ ಮಾಡಿದ ಉತ್ತರಗಳು ಮತ್ತು Mac ನೊಂದಿಗೆ ನೀವು ಹಂಚಿಕೊಳ್ಳುವ ಕೋಡ್‌ಗಾಗಿ `apple_fm_sdk` ಬಳಸಿ.

## ನಿಮಗೆ ಏನು ಬೇಕು

- Apple Intelligence ಅನ್ನು ಬೆಂಬಲಿಸುವ iPhone ಅಥವಾ iPad ನಲ್ಲಿ iOS 26 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ.
- Settings › Apple Intelligence & Siri ನಲ್ಲಿ Apple Intelligence ಆನ್ ಆಗಿರಬೇಕು ಮತ್ತು ಮಾಡೆಲ್ ಡೌನ್‌ಲೋಡ್ ಆಗಿರಬೇಕು. ನೀವು ಅದನ್ನು ಆನ್ ಮಾಡಿದಾಗ ಡೌನ್‌ಲೋಡ್ ಪ್ರಾರಂಭವಾಗುತ್ತದೆ.
- ನಿಜವಾದ ಸಾಧನ. ಸಿಮ್ಯುಲೇಟರ್‌ನಲ್ಲಿ ಮಾಡೆಲ್ ಇರುವುದಿಲ್ಲ.
- `token_count` ಗೆ iOS 26.4 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ ಅಗತ್ಯವಿದೆ.

ಯಾವುದೇ ಅನುಮತಿಯನ್ನು ಕೇಳಲಾಗುವುದಿಲ್ಲ. ಎಲ್ಲವೂ ಸಾಧನದಲ್ಲಿ, ಆಫ್‌ಲೈನ್‌ನಲ್ಲಿ ಮತ್ತು ಉಚಿತವಾಗಿ ರನ್ ಆಗುತ್ತದೆ.

Cove ನಲ್ಲಿ ಎರಡು Python ಗಳಿವೆ, ಮತ್ತು ಎರಡರಲ್ಲೂ ಪ್ಯಾಕೇಜ್ ಇದೆ. ನಿಮ್ಮ ಕೋಡ್ ಎರಡರಲ್ಲೂ ಒಂದೇ ಆಗಿರುತ್ತದೆ:

- ಟರ್ಮಿನಲ್‌ನಲ್ಲಿರುವ `python3` ಮತ್ತು ಎಡಿಟರ್‌ನ Run ಬಟನ್, Cove Python (ಆ್ಯಪ್‌ನ ಒಳಗಿರುವ CPython 3.14) ಅನ್ನು ಬಳಸುತ್ತವೆ. ಇದರಲ್ಲಿ Apple ನ ಸ್ವಂತ ಪ್ಯಾಕೇಜ್ ಬದಲಾವಣೆಯಿಲ್ಲದೆ ಇರುತ್ತದೆ.
- `python3-linux` ಎಂಬುದು Cove ನ Linux ನಲ್ಲಿರುವ Debian ನ Python ಆಗಿದೆ. ಇದರಲ್ಲಿ ಅದೇ ಹೆಸರುಗಳು, ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು, ಫಲಿತಾಂಶಗಳು ಮತ್ತು ದೋಷಗಳನ್ನು ಹೊಂದಿರುವ Cove ನ ಪ್ಯಾಕೇಜ್‌ನ ಪ್ರತಿಯಿದೆ. ಕೆಲವು ವಿಷಯಗಳು ಭಿನ್ನವಾಗಿರುತ್ತವೆ: [Mac ನಿಂದ ವ್ಯತ್ಯಾಸಗಳು](#differences-from-the-mac) ನೋಡಿ.

## ಒಂದು ಪ್ರಶ್ನೆ ಮತ್ತು ಒಂದು ಉತ್ತರ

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

Apple ನ ಪ್ಯಾಕೇಜ್‌ನಲ್ಲಿರುವಂತೆ `respond`, `stream_response` ಮತ್ತು ಟೂಲ್‌ನ `call` `async` ಆಗಿವೆ. ಅವುಗಳನ್ನು `asyncio.run` ನೊಂದಿಗೆ ರನ್ ಮಾಡಿ.

ಮಾಡೆಲ್ ಹೇಗೆ ಬರೆಯುತ್ತದೆ ಎಂಬುದನ್ನು ಬದಲಾಯಿಸಲು, ಆಯ್ಕೆಗಳನ್ನು ಪಾಸ್ ಮಾಡಿ:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` ಒಂದು ಬಳಕೆಯ ಸಂದರ್ಭವನ್ನು (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) ಅಥವಾ ಸಡಿಲವಾದ ಗಾರ್ಡ್‌ರೇಲ್‌ಗಳನ್ನು (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) ಆಯ್ಕೆ ಮಾಡುತ್ತದೆ. `fm.LanguageModelSession(model=model)` ನೊಂದಿಗೆ ಸೆಷನ್‌ಗೆ ಮಾಡೆಲ್ ಅನ್ನು ನೀಡಿ.

## ಉತ್ತರವನ್ನು ಬರೆಯುತ್ತಿರುವಾಗಲೇ ತೋರಿಸಿ

ಮಾಡೆಲ್ ಬರೆಯುತ್ತಿರುವಾಗಲೇ `stream_response` ಉತ್ತರವನ್ನು ನೀಡುತ್ತದೆ. ಪ್ರತಿಯೊಂದು ಮೌಲ್ಯವು ಕೇವಲ ಹೊಸ ಭಾಗವಲ್ಲದೆ ಇಲ್ಲಿಯವರೆಗಿನ ಸಂಪೂರ್ಣ ಉತ್ತರವಾಗಿರುತ್ತದೆ:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

ಸ್ಟ್ರೀಮಿಂಗ್ ಪಠ್ಯವನ್ನು ಮಾತ್ರ ನೀಡುತ್ತದೆ. ನಿಲ್ಲಿಸಲು Ctrl+C ಒತ್ತಿರಿ: ಆ್ಯಪ್‌ನಲ್ಲಿಯೂ ಮಾಡೆಲ್ ನಿಲ್ಲುತ್ತದೆ.

## @generable ನೊಂದಿಗೆ ಟೈಪ್ ಮಾಡಿದ ಉತ್ತರಗಳು

ಉತ್ತರವನ್ನು ಒಂದು ಕ್ಲಾಸ್ ಆಗಿ ವಿವರಿಸಿ, ಮತ್ತು ಮಾಡೆಲ್ ಅದನ್ನು ಭರ್ತಿ ಮಾಡುತ್ತದೆ. ಪ್ರತಿಯೊಂದು ಫೀಲ್ಡ್ ಏನು ಎಂಬುದನ್ನು `fm.guide` ಹೇಳುತ್ತದೆ ಮತ್ತು ಅದರ ಮೌಲ್ಯಗಳನ್ನು ಮಿತಿಗೊಳಿಸುತ್ತದೆ:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` ಮತ್ತು `regex` ಅನ್ನು ಸಹ ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ. ಕ್ಲಾಸ್ ಇಲ್ಲದೆ, `schema=` (`fm.GenerationSchema`) ಅಥವಾ `json_schema=` (ಒಂದು dict) ಪಾಸ್ ಮಾಡಿ. ಆಗ ನಿಮಗೆ `fm.GeneratedContent` ಸಿಗುತ್ತದೆ; `content.value(str, for_property="name")` ನೊಂದಿಗೆ ಫೀಲ್ಡ್ ಅನ್ನು ಓದಿ.

## ಮಾಡೆಲ್ ಕಾಲ್ ಮಾಡಬಹುದಾದ ಟೂಲ್‌ಗಳು

ಟೂಲ್ ಎಂಬುದು ನಿಮ್ಮ ಸ್ಕ್ರಿಪ್ಟ್‌ನಲ್ಲಿರುವ ಒಂದು ಫಂಕ್ಷನ್ ಆಗಿದ್ದು, ಮಾಡೆಲ್ ಉತ್ತರಿಸುವಾಗ ತನಗೆ ತಿಳಿಯದ ವಿಷಯಗಳಿಗಾಗಿ ಅದನ್ನು ಕಾಲ್ ಮಾಡುತ್ತದೆ:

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

`call` ಎಕ್ಸೆಪ್ಶನ್ ಅನ್ನು ರೈಸ್ ಮಾಡಿದರೆ, ಮಾಡೆಲ್ "Tool error: " ಮತ್ತು ಸಂದೇಶವನ್ನು ಪಡೆಯುತ್ತದೆ ಹಾಗೂ ಮುಂದುವರಿಯುತ್ತದೆ.

## ಒಂದು ಸಂಭಾಷಣೆ

ಒಂದು ಸೆಷನ್ ಏನು ಹೇಳಲಾಗಿದೆ ಎಂಬುದನ್ನು ನೆನಪಿಟ್ಟುಕೊಳ್ಳುತ್ತದೆ, ಆದ್ದರಿಂದ ಮುಂದಿನ ಪ್ರಶ್ನೆಯು ಕೊನೆಯದರ ಮೇಲೆ ನಿರ್ಮಿಸಬಹುದು:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

ಒಂದು ಸೆಷನ್ ಒಂದು ಸಮಯದಲ್ಲಿ ಒಂದು ವಿನಂತಿಗೆ ಉತ್ತರಿಸುತ್ತದೆ. ಮೊದಲನೆಯದು ಮುಗಿಯುವವರೆಗೆ ಎರಡನೇ ವಿನಂತಿ ಕಾಯುತ್ತದೆ. ಪ್ರತಿ ಸಂಭಾಷಣೆಗೆ ಒಂದು ಸೆಷನ್ ಬಳಸಿ.

## ಸಂಭಾಷಣೆಯನ್ನು ಸೇವ್ ಮಾಡಿ ಮತ್ತು ನಂತರ ಮುಂದುವರಿಸಿ

`session.transcript` ಸಂಪೂರ್ಣ ಸಂಭಾಷಣೆಯನ್ನು ಹೊಂದಿರುತ್ತದೆ. ಅದನ್ನು JSON ಆಗಿ ಸೇವ್ ಮಾಡಿ, ಮತ್ತು ನಂತರ ಅದರಿಂದ ಹೊಸ ಸೆಷನ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac ನಲ್ಲಿ ಸೇವ್ ಮಾಡಿದ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಕೂಡ ಕೆಲಸ ಮಾಡುತ್ತದೆ, ಮತ್ತು ಪ್ರತಿಯಾಗಿ ಕೂಡ.

## ಸಂಪೂರ್ಣ ಉದಾಹರಣೆ

ನೀವು ರನ್ ಮಾಡಬಹುದಾದ ಸ್ಕ್ರಿಪ್ಟ್ ಆಗಿ Cove ಇದರೊಂದಿಗೆ ಬರುತ್ತದೆ: **File › Open Examples** ಆಯ್ಕೆಮಾಡಿ, `cove-sdk` ಫೋಲ್ಡರ್ ಮತ್ತು ನಂತರ `apple_foundation_models.py` ತೆರೆಯಿರಿ. ಇದು ಪ್ರಶ್ನೆಯನ್ನು ಕೇಳುತ್ತದೆ, ಉತ್ತರವನ್ನು ಸ್ಟ್ರೀಮ್ ಮಾಡುತ್ತದೆ, ಟೈಪ್ ಮಾಡಿದ ಉತ್ತರವನ್ನು ಮಾಡುತ್ತದೆ, ಟೂಲ್ ಅನ್ನು ಕಾಲ್ ಮಾಡುತ್ತದೆ ಮತ್ತು ಸಂಭಾಷಣೆಯನ್ನು ಸೇವ್ ಮಾಡುತ್ತದೆ. [ಉದಾಹರಣೆಗಳು](examples.md) ನೋಡಿ.

## Mac ನಿಂದ ವ್ಯತ್ಯಾಸಗಳು

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| ಇನ್‌ಸ್ಟಾಲ್ | ಬಿಲ್ಟ್-ಇನ್ | ಬಿಲ್ಟ್-ಇನ್. `pip install apple-fm-sdk` ಈಗಾಗಲೇ ಇನ್‌ಸ್ಟಾಲ್ ಆಗಿದೆ ಎಂದು ಹೇಳುತ್ತದೆ | `pip install apple-fm-sdk`, ಇದು Apple ನ Swift ಲೈಬ್ರರಿಯನ್ನು ನಿರ್ಮಿಸುತ್ತದೆ |
| ಚಿತ್ರಗಳು (`fm.ImageAttachment`) | iOS 27 ನಲ್ಲಿ ಕೆಲಸ ಮಾಡುತ್ತವೆ | `python3` ಬಳಸಲು ಹೇಳುವ `fm.ImagePromptError` (ಹಾಗೂ `NotImplementedError`) ಅನ್ನು ರೈಸ್ ಮಾಡುತ್ತವೆ | macOS 27 ನಲ್ಲಿ ಕೆಲಸ ಮಾಡುತ್ತವೆ |
| `model.variant` | iOS 27 ನಲ್ಲಿ | ಯಾವಾಗಲೂ `None` | Apple ನ ದಾಖಲೆಗಳಲ್ಲಿರುವಂತೆ |
| `token_count` | iOS 26.4 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ | iOS 26.4 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ | Apple ನ ದಾಖಲೆಗಳಲ್ಲಿರುವಂತೆ |
| ಉಳಿದೆಲ್ಲವೂ | ಕೆಲಸ ಮಾಡುತ್ತದೆ | ಕೆಲಸ ಮಾಡುತ್ತದೆ | ಕೆಲಸ ಮಾಡುತ್ತದೆ |

"ಉಳಿದೆಲ್ಲವೂ" ಎಂದರೆ: `is_available`, `context_size` ಮತ್ತು `token_count` ನೊಂದಿಗೆ `SystemLanguageModel`; `respond` (ಪಠ್ಯ, `generating=`, `schema=`, `json_schema=`, `options=`) ಮತ್ತು `stream_response` ನೊಂದಿಗೆ `LanguageModelSession`; ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ಗಳು; ಟೂಲ್‌ಗಳು; `@fm.generable` ಮತ್ತು `fm.guide`; ಮತ್ತು ಪ್ರತಿಯೊಂದು ದೋಷ ಕ್ಲಾಸ್. Cove ಮಾಡಲು ಸಾಧ್ಯವಾಗದ ಏನಾದರೂ ಇದ್ದರೆ ಹಾಗೆ ಹೇಳುವ ದೋಷವನ್ನು ರೈಸ್ ಮಾಡುತ್ತದೆ. ಅದು ಎಂದಿಗೂ ಕೆಲಸ ಮಾಡುವಂತೆ ನಟಿಸುವುದಿಲ್ಲ.

`python3-linux` ನಲ್ಲಿ, 10 ನಿಮಿಷಗಳ ಕಾಲ ಯಾರೂ ಬಳಸದ ಸೆಷನ್ ಅನ್ನು ಆ್ಯಪ್ ಮುಚ್ಚುತ್ತದೆ ಮತ್ತು ಒಂದು ಸಮಯದಲ್ಲಿ ಗರಿಷ್ಠ 16 ಸೆಷನ್‌ಗಳು ತೆರೆದಿರುತ್ತವೆ. Cove ನ ಹೊರಗೆ Cove ನ ಪ್ರತಿಯನ್ನು ಇಂಪೋರ್ಟ್ ಮಾಡುವುದರಿಂದ `ImportError` ರೈಸ್ ಆಗುತ್ತದೆ ಮತ್ತು Mac ನಲ್ಲಿ `pip install apple-fm-sdk` ಮಾಡಲು ಹೇಳುತ್ತದೆ.

## ದೋಷಗಳು

ಎರಡೂ Python ಗಳಲ್ಲಿ ದೋಷಗಳು Apple ನವೇ ಆಗಿವೆ. ಅವೆಲ್ಲವೂ `fm.FoundationModelsError` ಆಗಿವೆ; ಮಾಡೆಲ್ ಉತ್ತರಿಸುವಾಗ ಬರುವ ದೋಷಗಳು `fm.GenerationError` ಸಹ ಆಗಿವೆ:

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

ಇತರವುಗಳು: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` ಮತ್ತು `fm.InvalidGenerationSchemaError`.

ಒಂದು ಸೆಷನ್ `model.context_size` ಟೋಕನ್‌ಗಳನ್ನು ಹೊಂದಿರುತ್ತದೆ. ಒಂದು ಪ್ರಾಂಪ್ಟ್ ಎಷ್ಟು ಟೋಕನ್‌ಗಳನ್ನು ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ ಎಂಬುದನ್ನು `await model.token_count(prompt)` ಹೇಳುತ್ತದೆ. ಇದು `instructions=`, ಸ್ಕೀಮಾ, ಟೂಲ್‌ಗಳ ಪಟ್ಟಿ ಅಥವಾ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಅನ್ನು ಸಹ ಎಣಿಸುತ್ತದೆ.

## Node ಮತ್ತು ಟರ್ಮಿನಲ್‌ನಿಂದ

`apple_fm_sdk` ಕೇವಲ Python ಗೆ ಮಾತ್ರ. Node ಮತ್ತು `cove call` Cove ನ ಪ್ರತಿಯು ನಿರ್ಮಿಸಲಾದ ಸೆಷನ್ ವಿಧಾನಗಳಿಂದ ಅದೇ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಪಡೆಯುತ್ತವೆ: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) ಮತ್ತು [close](reference/ai.md#ai.local.session.close), ಜೊತೆಗೆ ಟೋಕನ್‌ಗಳಿಗಾಗಿ [ai.local.countTokens](reference/ai.md#ai.local.countTokens). [ai.local.getStatus](reference/ai.md#ai.local.getStatus) ಸಹ `contextSize` ಅನ್ನು ನೀಡುತ್ತದೆ.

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

ಒಂದು ಪ್ರಶ್ನೆಗೆ, [ai.local.generate](reference/ai.md#ai.local.generate) ಸರಳವಾಗಿದೆ.

## ಏನಾದರೂ ತಪ್ಪಾದಾಗ

- **`is_available()` `(False, reason)` ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ.** `APPLE_INTELLIGENCE_NOT_ENABLED`: Settings › Apple Intelligence & Siri ನಲ್ಲಿ Apple Intelligence ಆನ್ ಮಾಡಿ. `MODEL_NOT_READY`: ಮಾಡೆಲ್ ಇನ್ನೂ ಡೌನ್‌ಲೋಡ್ ಆಗುತ್ತಿದೆ; ಸಾಧನವನ್ನು Wi-Fi ಮತ್ತು ಪವರ್‌ನಲ್ಲಿ ಇರಿಸಿ, ಮತ್ತು ನಂತರ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ. `DEVICE_NOT_ELIGIBLE`: ಈ ಸಾಧನವು ಮಾಡೆಲ್ ಅನ್ನು ರನ್ ಮಾಡಲು ಸಾಧ್ಯವಿಲ್ಲ, ಅಥವಾ iOS 26 ಕ್ಕಿಂತ ಹಳೆಯದಾಗಿದೆ.
- **ಸಿಮ್ಯುಲೇಟರ್‌ನಲ್ಲಿ.** ಸಿಮ್ಯುಲೇಟರ್‌ನಲ್ಲಿ ಮಾಡೆಲ್ ಇರುವುದಿಲ್ಲ. ನಿಜವಾದ iPhone ಅಥವಾ iPad ಬಳಸಿ.
- **`token_count` ವಿಫಲವಾಗುತ್ತದೆ.** ಇದಕ್ಕೆ iOS 26.4 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ ಅಗತ್ಯವಿದೆ. iOS ಅನ್ನು ಅಪ್‌ಡೇಟ್ ಮಾಡಿ.
- **`python3-linux` ನಲ್ಲಿ `ImagePromptError`.** iOS 27 ನಲ್ಲಿ ಚಿತ್ರಗಳನ್ನು ತೆಗೆದುಕೊಳ್ಳುವ `python3` ನೊಂದಿಗೆ ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು ರನ್ ಮಾಡಿ.
- **Mac ನಲ್ಲಿ `ImportError`.** Cove ನ ಪ್ರತಿಯು Cove ನಲ್ಲಿ ಮಾತ್ರ ಕೆಲಸ ಮಾಡುತ್ತದೆ. Mac ನಲ್ಲಿ, Apple ನ ಪ್ಯಾಕೇಜ್ ಪಡೆಯಲು `pip install apple-fm-sdk` ರನ್ ಮಾಡಿ.

ಸರಳ ಪದಗಳಲ್ಲಿ ಹೆಚ್ಚಿನ ದೋಷಗಳು: [ಏನಾದರೂ ತಪ್ಪಾದಾಗ](troubleshooting.md).

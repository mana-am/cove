# Apple's Python package (apple_fm_sdk)

`apple_fm_sdk` is Apple's official Python package for its on-device model, the model behind Apple Intelligence. On a Mac you install it with `pip install apple-fm-sdk`. Cove is the only place it runs on iPhone and iPad. It is built in, so `import apple_fm_sdk` works with nothing to install, and a script you wrote on a Mac runs in Cove unchanged.

It uses the same model as [`cove.ai.local`](reference/ai.md#ai.local.generate). For one quick question, `cove.ai.local.generate` is shorter, and it works in Python, Node and the terminal. Use `apple_fm_sdk` for conversations, answers that appear as they are written, tools the model can call, typed answers, and code you share with a Mac.

## What you need

- iOS 26 or later, on an iPhone or iPad that supports Apple Intelligence.
- Apple Intelligence turned on in Settings › Apple Intelligence & Siri, and the model downloaded. The download starts when you turn it on.
- A real device. The simulator does not have the model.
- `token_count` needs iOS 26.4 or later.

No permission is asked. Everything runs on the device, offline and free.

Cove has two Pythons, and both have the package. Your code is the same in both:

- `python3` in the terminal, and the editor's Run button, use Cove Python (CPython 3.14 inside the app). It has Apple's own package, unchanged.
- `python3-linux` is Debian's Python in Cove's Linux. It has Cove's copy of the package, with the same names, arguments, results and errors. A few things differ: see [Differences from the Mac](#differences-from-the-mac).

## A question and an answer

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

`respond`, `stream_response` and a tool's `call` are `async`, as in Apple's package. Run them with `asyncio.run`.

To change how the model writes, pass options:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` picks a use case (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) or looser guardrails (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Give the model to the session with `fm.LanguageModelSession(model=model)`.

## Show the answer as it is written

`stream_response` gives the answer while the model writes it. Each value is the whole answer so far, not only the new part:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Streaming gives text only. Press Ctrl+C to stop: the model stops in the app too.

## Typed answers with @generable

Describe the answer as a class, and the model fills it in. `fm.guide` says what each field is and limits its values:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` also takes `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` and `regex`. Without a class, pass `schema=` (a `fm.GenerationSchema`) or `json_schema=` (a dict). You then get a `fm.GeneratedContent`; read a field with `content.value(str, for_property="name")`.

## Tools the model can call

A tool is a function in your script that the model calls while it answers, for things it cannot know:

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

If `call` raises an exception, the model gets "Tool error: " and the message, and goes on.

## A conversation

A session remembers what was said, so the next question can build on the last one:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

A session answers one request at a time. A second request waits until the first one is done. Use a session per conversation.

## Save a conversation and continue it later

`session.transcript` holds the whole conversation. Save it as JSON, and start a new session from it later:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

A transcript saved on a Mac works too, and the other way around.

## The whole example

Cove comes with this as a script you can run: choose **File › Open Examples**, open the `cove-sdk` folder and then `apple_foundation_models.py`. It asks a question, streams an answer, makes a typed answer, calls a tool and saves the conversation. See [Examples](examples.md).

## Differences from the Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Install | Built in | Built in. `pip install apple-fm-sdk` says it is already installed | `pip install apple-fm-sdk`, which builds Apple's Swift library |
| Images (`fm.ImageAttachment`) | Work on iOS 27 | Raise `fm.ImagePromptError` (also a `NotImplementedError`) that says to use `python3` | Work on macOS 27 |
| `model.variant` | On iOS 27 | Always `None` | As in Apple's docs |
| `token_count` | iOS 26.4 or later | iOS 26.4 or later | As in Apple's docs |
| Everything else | Works | Works | Works |

"Everything else" means: `SystemLanguageModel` with `is_available`, `context_size` and `token_count`; `LanguageModelSession` with `respond` (text, `generating=`, `schema=`, `json_schema=`, `options=`) and `stream_response`; transcripts; tools; `@fm.generable` and `fm.guide`; and every error class. Something Cove cannot do raises an error that says so. It never pretends to work.

In `python3-linux`, the app closes a session nobody has used for 10 minutes, and at most 16 sessions are open at a time. Importing Cove's copy outside Cove raises `ImportError` and says to `pip install apple-fm-sdk` on a Mac.

## Errors

The errors are Apple's, in both Pythons. All of them are `fm.FoundationModelsError`; errors while the model answers are also `fm.GenerationError`:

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

The others: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` and `fm.InvalidGenerationSchemaError`.

A session holds `model.context_size` tokens. `await model.token_count(prompt)` says how many a prompt takes. It also counts `instructions=`, a schema, a list of tools or a transcript.

## From Node and the terminal

`apple_fm_sdk` is Python only. Node and `cove call` get the same features from the session methods that Cove's copy is built on: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) and [close](reference/ai.md#ai.local.session.close), with [ai.local.countTokens](reference/ai.md#ai.local.countTokens) for tokens. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) also gives `contextSize`.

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

For one question, [ai.local.generate](reference/ai.md#ai.local.generate) is simpler.

## When something goes wrong

- **`is_available()` returns `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: turn on Apple Intelligence in Settings › Apple Intelligence & Siri. `MODEL_NOT_READY`: the model is still downloading; keep the device on Wi-Fi and power, and try again later. `DEVICE_NOT_ELIGIBLE`: this device cannot run the model, or iOS is older than 26.
- **In the simulator.** The simulator does not have the model. Use a real iPhone or iPad.
- **`token_count` fails.** It needs iOS 26.4 or later. Update iOS.
- **`ImagePromptError` in `python3-linux`.** Run the script with `python3`, which takes images on iOS 27.
- **`ImportError` on a Mac.** Cove's copy works only in Cove. On a Mac, run `pip install apple-fm-sdk` to get Apple's package.

More errors in plain words: [When something goes wrong](troubleshooting.md).

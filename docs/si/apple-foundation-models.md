# Apple හි Python පැකේජය (apple_fm_sdk)

`apple_fm_sdk` යනු Apple Intelligence පිටුපස ඇති Apple හි on-device මාදිලිය සඳහා වන නිල Python පැකේජයයි. Mac එකකදී ඔබ එය `pip install apple-fm-sdk` මගින් ස්ථාපනය කරයි. iPhone සහ iPad හි එය ක්‍රියාත්මක වන එකම ස්ථානය Cove වේ. එය තුළටම ඇතුළත් කර ඇති බැවින් කිසිවක් ස්ථාපනය නොකර `import apple_fm_sdk` ක්‍රියා කරයි, එමෙන්ම ඔබ Mac එකක ලියූ ස්ක්‍රිප්ට් එකක් වෙනස් කිරීමකින් තොරව Cove හි ක්‍රියාත්මක වේ.

එය [`cove.ai.local`](reference/ai.md#ai.local.generate) හි ඇති මාදිලියම භාවිතා කරයි. ඉක්මන් ප්‍රශ්නයක් සඳහා `cove.ai.local.generate` කෙටි වන අතර එය Python, Node සහ ටර්මිනලයේ ක්‍රියා කරයි. සංවාද, ලියන විටම පෙනෙන පිළිතුරු, මාදිලියට කැඳවිය හැකි මෙවලම්, typed පිළිතුරු සහ Mac එකක් සමඟ බෙදාගන්නා කේත සඳහා `apple_fm_sdk` භාවිතා කරන්න.

## ඔබට අවශ්‍ය දේ

- Apple Intelligence සඳහා සහය දක්වන iPhone හෝ iPad එකක iOS 26 හෝ ඊට පසු අනුවාදයක්.
- Settings › Apple Intelligence & Siri හි Apple Intelligence ක්‍රියාත්මක කර, මාදිලිය බාගත කර තිබීම. ඔබ එය ක්‍රියාත්මක කළ විට බාගත වීම ආරම්භ වේ.
- සැබෑ උපාංගයක්. සිමියුලේටරයේ මාදිලිය නොමැත.
- `token_count` සඳහා iOS 26.4 හෝ ඊට පසු අනුවාදයක් අවශ්‍ය වේ.

කිසිදු අවසරයක් ඉල්ලන්නේ නැත. සියල්ල උපාංගය තුළ, නොබැඳිව සහ නොමිලේ ක්‍රියාත්මක වේ.

Cove හි Python දෙකක් ඇති අතර දෙකෙහිම පැකේජය ඇත. දෙකෙහිම ඔබේ කේතය එක හා සමානයි:

- ටර්මිනලයේ ඇති `python3` සහ සංස්කාරකයේ Run බොත්තම Cove Python (යෙදුම තුළ ඇති CPython 3.14) භාවිතා කරයි. එහි Apple හිම පැකේජය වෙනස් නොකර ඇත.
- `python3-linux` යනු Cove හි Linux තුළ ඇති Debian හි Python වේ. එහි එකම නම්, arguments, ප්‍රතිඵල සහ දෝෂ සහිතව පැකේජයේ Cove පිටපත ඇත. කරුණු කිහිපයක් වෙනස් වේ: [Mac වෙතින් වෙනස්කම්](#differences-from-the-mac) බලන්න.

## ප්‍රශ්නයක් සහ පිළිතුරක්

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

Apple හි පැකේජයේ මෙන් `respond`, `stream_response` සහ මෙවලමක `call` යනු `async` වේ. ඒවා `asyncio.run` සමඟ ක්‍රියාත්මක කරන්න.

මාදිලිය ලියන ආකාරය වෙනස් කිරීමට, options ලබා දෙන්න:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` මගින් භාවිත අවස්ථාවක් (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) හෝ ලිහිල් guardrails (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) තෝරා ගනී. `fm.LanguageModelSession(model=model)` සමඟ මාදිලිය session එකට ලබා දෙන්න.

## පිළිතුර ලියන විටම පෙන්වන්න

මාදිලිය ලියන අතරතුරම `stream_response` පිළිතුර ලබා දෙයි. සෑම අගයක්ම නව කොටස පමණක් නොව, මේ දක්වා ඇති සම්පූර්ණ පිළිතුරයි:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Streaming මගින් පෙළ පමණක් ලබා දෙයි. නැවැත්වීමට Ctrl+C ඔබන්න: යෙදුම තුළද මාදිලිය නතර වේ.

## @generable සමඟ Typed පිළිතුරු

පිළිතුර class එකක් ලෙස විස්තර කරන්න, එවිට මාදිලිය එය පුරවයි. `fm.guide` මගින් එක් එක් ක්ෂේත්‍රය කුමක්ද යන්න පවසන අතර එහි අගයන් සීමා කරයි:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` සඳහා `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` සහ `regex` ද ලබා ගත හැකිය. class එකක් නොමැතිව, `schema=` (`fm.GenerationSchema` එකක්) හෝ `json_schema=` (dict එකක්) ලබා දෙන්න. එවිට ඔබට `fm.GeneratedContent` එකක් ලැබේ; `content.value(str, for_property="name")` සමඟ ක්ෂේත්‍රයක් කියවන්න.

## මාදිලියට කැඳවිය හැකි මෙවලම්

මෙවලමක් යනු මාදිලියට දැනගත නොහැකි දේවල් සඳහා, එය පිළිතුරු දෙන අතරතුර කැඳවන ඔබේ ස්ක්‍රිප්ට් එකේ ඇති ශ්‍රිතයකි:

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

`call` මගින් exception එකක් ඇති කළහොත්, මාදිලියට "Tool error: " සහ පණිවිඩය ලැබී ඉදිරියට යයි.

## සංවාදයක්

session එකක් පැවසූ දේ මතක තබා ගන්නා බැවින්, ඊළඟ ප්‍රශ්නයට පෙර ප්‍රශ්නය මත ගොඩනැගිය හැකිය:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

session එකක් වරකට එක් ඉල්ලීමකට පිළිතුරු දෙයි. පළමු ඉල්ලීම අවසන් වන තුරු දෙවන ඉල්ලීම රැඳී සිටී. සංවාදයකට එක් session එකක් භාවිතා කරන්න.

## සංවාදයක් සුරැක පසුව ඉදිරියට ගෙන යන්න

`session.transcript` මුළු සංවාදයම රඳවා ගනී. එය JSON ලෙස සුරකින්න, සහ පසුව එයින් නව session එකක් ආරම්භ කරන්න:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac එකක සුරකින ලද transcript එකක් ද ක්‍රියා කරන අතර, අනෙක් අතටද එසේමය.

## සම්පූර්ණ උදාහරණය

ඔබට ක්‍රියාත්මක කළ හැකි ස්ක්‍රිප්ට් එකක් ලෙස Cove මෙය සමඟ පැමිණේ: **File › Open Examples** තෝරා, `cove-sdk` ෆෝල්ඩරය විවෘත කර ඉන්පසු `apple_foundation_models.py` විවෘත කරන්න. එය ප්‍රශ්නයක් අසයි, පිළිතුරක් stream කරයි, typed පිළිතුරක් සාදයි, මෙවලමක් කැඳවයි සහ සංවාදය සුරකියි. [උදාහරණ](examples.md) බලන්න.

## Mac වෙතින් වෙනස්කම්

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| ස්ථාපනය | තුළටම ඇතුළත් | තුළටම ඇතුළත්. `pip install apple-fm-sdk` එය දැනටමත් ස්ථාපනය කර ඇති බව පවසයි | `pip install apple-fm-sdk`, එය Apple හි Swift පුස්තකාලය ගොඩනඟයි |
| රූප (`fm.ImageAttachment`) | iOS 27 හි ක්‍රියා කරයි | `python3` භාවිතා කරන ලෙස පවසන `fm.ImagePromptError` (`NotImplementedError` එකක් ද වේ) ඇති කරයි | macOS 27 හි ක්‍රියා කරයි |
| `model.variant` | iOS 27 හි | සැමවිටම `None` | Apple හි ලේඛනවල පරිදි |
| `token_count` | iOS 26.4 හෝ ඊට පසු | iOS 26.4 හෝ ඊට පසු | Apple හි ලේඛනවල පරිදි |
| අනෙක් සියල්ල | ක්‍රියා කරයි | ක්‍රියා කරයි | ක්‍රියා කරයි |

"අනෙක් සියල්ල" යන්නෙන් අදහස් වන්නේ: `is_available`, `context_size` සහ `token_count` සමඟ `SystemLanguageModel`; `respond` (පෙළ, `generating=`, `schema=`, `json_schema=`, `options=`) සහ `stream_response` සමඟ `LanguageModelSession`; transcripts; මෙවලම්; `@fm.generable` සහ `fm.guide`; සහ සෑම දෝෂ class එකක්ම වේ. Cove හට කළ නොහැකි දෙයක් එසේ පවසන දෝෂයක් ඇති කරයි. එය කිසි විටෙකත් ක්‍රියා කරන බව මවා පාන්නේ නැත.

`python3-linux` හි, කිසිවෙකු මිනිත්තු 10 ක් භාවිතා නොකළ session එකක් යෙදුම වසා දමන අතර, වරකට උපරිම වශයෙන් session 16 ක් විවෘතව පවතී. Cove හි පිටපත Cove වලින් පිටත import කිරීමෙන් `ImportError` ඇති වන අතර Mac එකක `pip install apple-fm-sdk` කරන ලෙස පවසයි.

## දෝෂ

Python දෙකෙහිම දෝෂ Apple හි ඒවා වේ. ඒ සියල්ල `fm.FoundationModelsError` වේ; මාදිලිය පිළිතුරු දෙන විට ඇතිවන දෝෂ `fm.GenerationError` ද වේ:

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

අනෙක් ඒවා: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` සහ `fm.InvalidGenerationSchemaError`.

session එකක් `model.context_size` tokens රඳවා ගනී. `await model.token_count(prompt)` මගින් prompt එකකට කොපමණ ප්‍රමාණයක් ගතවේද යන්න පවසයි. එය `instructions=`, schema එකක්, මෙවලම් ලැයිස්තුවක් හෝ transcript එකක් ද ගණන් කරයි.

## Node සහ ටර්මිනලයෙන්

`apple_fm_sdk` යනු Python පමණි. Node සහ `cove call` හට Cove හි පිටපත ගොඩනඟා ඇති session ක්‍රමවලින් එම විශේෂාංගම ලැබේ: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) සහ [close](reference/ai.md#ai.local.session.close), tokens සඳහා [ai.local.countTokens](reference/ai.md#ai.local.countTokens) සමඟ. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) මගින් `contextSize` ද ලබා දෙයි.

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

එක් ප්‍රශ්නයක් සඳහා [ai.local.generate](reference/ai.md#ai.local.generate) වඩාත් සරලයි.

## යමක් වැරදුණු විට

- **`is_available()` මගින් `(False, reason)` ලබා දෙයි.** `APPLE_INTELLIGENCE_NOT_ENABLED`: Settings › Apple Intelligence & Siri හි Apple Intelligence ක්‍රියාත්මක කරන්න. `MODEL_NOT_READY`: මාදිලිය තවමත් බාගත වෙමින් පවතී; උපාංගය Wi-Fi සහ විදුලියට සම්බන්ධ කර තබා, පසුව නැවත උත්සාහ කරන්න. `DEVICE_NOT_ELIGIBLE`: මෙම උපාංගයට මාදිලිය ක්‍රියාත්මක කළ නොහැක, නැතහොත් iOS 26 ට වඩා පැරණිය.
- **සිමියුලේටරයේ.** සිමියුලේටරයේ මාදිලිය නොමැත. සැබෑ iPhone හෝ iPad එකක් භාවිතා කරන්න.
- **`token_count` අසාර්ථක වේ.** ඒ සඳහා iOS 26.4 හෝ ඊට පසු අනුවාදයක් අවශ්‍ය වේ. iOS යාවත්කාලීන කරන්න.
- **`python3-linux` හි `ImagePromptError`.** iOS 27 හි රූප ලබා ගන්නා `python3` සමඟ ස්ක්‍රිප්ට් එක ක්‍රියාත්මක කරන්න.
- **Mac එකක `ImportError`.** Cove හි පිටපත ක්‍රියා කරන්නේ Cove තුළ පමණි. Mac එකක, Apple හි පැකේජය ලබා ගැනීමට `pip install apple-fm-sdk` ක්‍රියාත්මක කරන්න.

සරල වචනවලින් තවත් දෝෂ: [යමක් වැරදුණු විට](troubleshooting.md).

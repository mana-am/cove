# Apple-ന്റെ Python പാക്കേജ് (apple_fm_sdk)

Apple Intelligence-ന് പിന്നിലുള്ള ഓൺ-ഡിവൈസ് മോഡലിനായുള്ള Apple-ന്റെ ഔദ്യോഗിക Python പാക്കേജാണ് `apple_fm_sdk`. Mac-ൽ നിങ്ങൾ ഇത് `pip install apple-fm-sdk` വഴി ഇൻസ്റ്റാൾ ചെയ്യുന്നു. iPhone-ലും iPad-ലും ഇത് പ്രവർത്തിക്കുന്നത് Cove-ൽ മാത്രമാണ്. ഇത് ബിൽറ്റ്-ഇൻ ആയതിനാൽ ഒന്നും ഇൻസ്റ്റാൾ ചെയ്യാതെ തന്നെ `import apple_fm_sdk` പ്രവർത്തിക്കും, കൂടാതെ Mac-ൽ നിങ്ങൾ എഴുതിയ ഒരു സ്ക്രിപ്റ്റ് മാറ്റമില്ലാതെ Cove-ലും പ്രവർത്തിക്കും.

ഇത് [`cove.ai.local`](reference/ai.md#ai.local.generate) ഉപയോഗിക്കുന്ന അതേ മോഡൽ തന്നെയാണ് ഉപയോഗിക്കുന്നത്. ഒരു ചെറിയ ചോദ്യത്തിന് `cove.ai.local.generate` ആണ് കൂടുതൽ ലളിതം, അത് Python, Node, ടെർമിനൽ എന്നിവയിലെല്ലാം പ്രവർത്തിക്കും. സംഭാഷണങ്ങൾ, എഴുതുന്നതിനനുസരിച്ച് തെളിയുന്ന ഉത്തരങ്ങൾ, മോഡലിന് വിളിക്കാവുന്ന ടൂളുകൾ, ടൈപ്പ് ചെയ്ത ഉത്തരങ്ങൾ, Mac-മായി പങ്കിടുന്ന കോഡ് എന്നിവയ്ക്കായി `apple_fm_sdk` ഉപയോഗിക്കുക.

## നിങ്ങൾക്ക് ആവശ്യമുള്ളവ

- Apple Intelligence പിന്തുണയ്ക്കുന്ന ഒരു iPhone-ലോ iPad-ലോ iOS 26 അല്ലെങ്കിൽ അതിന് ശേഷമുള്ള പതിപ്പ്.
- ക്രമീകരണങ്ങൾ › Apple Intelligence & Siri എന്നതിൽ Apple Intelligence ഓൺ ചെയ്തിരിക്കണം, മോഡൽ ഡൗൺലോഡ് ചെയ്തിരിക്കണം. ഓൺ ചെയ്യുമ്പോൾ തന്നെ ഡൗൺലോഡ് ആരംഭിക്കും.
- ഒരു യഥാർത്ഥ ഉപകരണം. സിമുലേറ്ററിൽ ഈ മോഡൽ ഇല്ല.
- `token_count` ഉപയോഗിക്കാൻ iOS 26.4 അല്ലെങ്കിൽ അതിന് ശേഷമുള്ള പതിപ്പ് ആവശ്യമാണ്.

ഒരു അനുമതിയും ചോദിക്കില്ല. എല്ലാം ഉപകരണത്തിൽ തന്നെയാണ് പ്രവർത്തിക്കുന്നത്, ഓഫ്‌ലൈനും സൗജന്യവുമാണ്.

Cove-ൽ രണ്ട് Python-ഉകൾ ഉണ്ട്, രണ്ടിലും ഈ പാക്കേജ് ലഭ്യമാണ്. രണ്ടിലും നിങ്ങളുടെ കോഡ് ഒന്നുതന്നെയാണ്:

- ടെർമിനലിലെ `python3`-ഉം എഡിറ്ററിലെ Run ബട്ടണും Cove Python (ആപ്പിനുള്ളിലെ CPython 3.14) ഉപയോഗിക്കുന്നു. ഇതിൽ Apple-ന്റെ സ്വന്തം പാക്കേജ് മാറ്റമില്ലാതെ ഉണ്ട്.
- `python3-linux` എന്നത് Cove-ന്റെ Linux-ലുള്ള Debian-ന്റെ Python ആണ്. ഇതിൽ അതേ പേരുകൾ, ആർഗ്യുമെന്റുകൾ, ഫലങ്ങൾ, പിശകുകൾ എന്നിവയുള്ള Cove-ന്റെ പാക്കേജ് പതിപ്പാണുള്ളത്. ചില കാര്യങ്ങളിൽ വ്യത്യാസമുണ്ട്: [Mac-ൽ നിന്നുള്ള വ്യത്യാസങ്ങൾ](#differences-from-the-mac) കാണുക.

## ഒരു ചോദ്യവും ഉത്തരവും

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

Apple-ന്റെ പാക്കേജിലെ പോലെ തന്നെ `respond`, `stream_response`, ഒരു ടൂളിന്റെ `call` എന്നിവ `async` ആണ്. അവ `asyncio.run` ഉപയോഗിച്ച് പ്രവർത്തിപ്പിക്കുക.

മോഡൽ എഴുതുന്ന രീതി മാറ്റാൻ ഓപ്ഷനുകൾ നൽകുക:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` ഒരു ഉപയോഗരീതി (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) അല്ലെങ്കിൽ അയഞ്ഞ നിയന്ത്രണങ്ങൾ (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) തിരഞ്ഞെടുക്കുന്നു. `fm.LanguageModelSession(model=model)` ഉപയോഗിച്ച് സെഷന് മോഡൽ നൽകുക.

## ഉത്തരം എഴുതുന്നതിനനുസരിച്ച് കാണിക്കുക

മോഡൽ എഴുതുമ്പോൾ തന്നെ `stream_response` ഉത്തരം നൽകുന്നു. ഓരോ മൂല്യവും പുതിയ ഭാഗം മാത്രമല്ല, ഇതുവരെയുള്ള മുഴുവൻ ഉത്തരവുമാണ്:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

സ്ട്രീമിംഗ് ടെക്സ്റ്റ് മാത്രമേ നൽകുന്നുള്ളൂ. നിർത്താൻ Ctrl+C അമർത്തുക: ആപ്പിലും മോഡൽ നിൽക്കും.

## @generable ഉപയോഗിച്ചുള്ള ടൈപ്പ് ചെയ്ത ഉത്തരങ്ങൾ

ഉത്തരം ഒരു ക്ലാസ് ആയി വിവരിക്കുക, മോഡൽ അത് പൂരിപ്പിക്കും. ഓരോ ഫീൽഡും എന്താണെന്നും അതിന്റെ മൂല്യങ്ങളുടെ പരിധിയും `fm.guide` വ്യക്തമാക്കുന്നു:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` എന്നത് `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum`, `regex` എന്നിവയും സ്വീകരിക്കുന്നു. ഒരു ക്ലാസ് ഇല്ലാതെ, `schema=` (ഒരു `fm.GenerationSchema`) അല്ലെങ്കിൽ `json_schema=` (ഒരു dict) നൽകുക. അപ്പോൾ നിങ്ങൾക്ക് ഒരു `fm.GeneratedContent` ലഭിക്കും; `content.value(str, for_property="name")` ഉപയോഗിച്ച് ഒരു ഫീൽഡ് വായിക്കുക.

## മോഡലിന് വിളിക്കാവുന്ന ടൂളുകൾ

മോഡലിന് അറിയാൻ കഴിയാത്ത കാര്യങ്ങൾക്കായി, ഉത്തരം നൽകുന്നതിനിടയിൽ അത് വിളിക്കുന്ന നിങ്ങളുടെ സ്ക്രിപ്റ്റിലെ ഒരു ഫംഗ്ഷനാണ് ടൂൾ:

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

`call` ഒരു എക്സെപ്ഷൻ ഉയർത്തുകയാണെങ്കിൽ, മോഡലിന് "Tool error: " ഉം സന്ദേശവും ലഭിക്കുകയും അത് തുടരുകയും ചെയ്യുന്നു.

## ഒരു സംഭാഷണം

ഒരു സെഷൻ പറഞ്ഞ കാര്യങ്ങൾ ഓർത്തിരിക്കും, അതിനാൽ അടുത്ത ചോദ്യത്തിന് മുൻപത്തേതിനെ അടിസ്ഥാനമാക്കി തുടരാനാകും:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

ഒരു സെഷൻ ഒരു സമയം ഒരു അഭ്യർത്ഥനയ്ക്ക് മാത്രമേ ഉത്തരം നൽകൂ. രണ്ടാമത്തെ അഭ്യർത്ഥന ആദ്യത്തേത് തീരുന്നത് വരെ കാത്തിരിക്കും. ഓരോ സംഭാഷണത്തിനും ഓരോ സെഷൻ ഉപയോഗിക്കുക.

## ഒരു സംഭാഷണം സേവ് ചെയ്ത് പിന്നീട് തുടരുക

`session.transcript` മുഴുവൻ സംഭാഷണവും സൂക്ഷിക്കുന്നു. ഇത് JSON ആയി സേവ് ചെയ്ത് പിന്നീട് അതിൽ നിന്ന് ഒരു പുതിയ സെഷൻ ആരംഭിക്കുക:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac-ൽ സേവ് ചെയ്ത ട്രാൻസ്ക്രിപ്റ്റും ഇവിടെ പ്രവർത്തിക്കും, തിരിച്ചും പ്രവർത്തിക്കും.

## മുഴുവൻ ഉദാഹരണം

നിങ്ങൾക്ക് പ്രവർത്തിപ്പിക്കാവുന്ന ഒരു സ്ക്രിപ്റ്റായി ഇത് Cove-ൽ തന്നെയുണ്ട്: **File › Open Examples** തിരഞ്ഞെടുക്കുക, `cove-sdk` ഫോൾഡറും തുടർന്ന് `apple_foundation_models.py`-ഉം തുറക്കുക. ഇത് ഒരു ചോദ്യം ചോദിക്കുന്നു, ഉത്തരം സ്ട്രീം ചെയ്യുന്നു, ഒരു ടൈപ്പ് ചെയ്ത ഉത്തരം നിർമ്മിക്കുന്നു, ഒരു ടൂൾ വിളിക്കുന്നു, സംഭാഷണം സേവ് ചെയ്യുന്നു. [ഉദാഹരണങ്ങൾ](examples.md) കാണുക.

## Mac-ൽ നിന്നുള്ള വ്യത്യാസങ്ങൾ

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| ഇൻസ്റ്റാൾ | ബിൽറ്റ്-ഇൻ | ബിൽറ്റ്-ഇൻ. `pip install apple-fm-sdk` എന്നത് ഇതിനകം ഇൻസ്റ്റാൾ ചെയ്തിട്ടുണ്ടെന്ന് പറയുന്നു | Apple-ന്റെ Swift ലൈബ്രറി നിർമ്മിക്കുന്ന `pip install apple-fm-sdk` |
| ചിത്രങ്ങൾ (`fm.ImageAttachment`) | iOS 27-ൽ പ്രവർത്തിക്കുന്നു | `python3` ഉപയോഗിക്കാൻ പറയുന്ന `fm.ImagePromptError` (ഒരു `NotImplementedError` കൂടിയാണ്) ഉയർത്തുന്നു | macOS 27-ൽ പ്രവർത്തിക്കുന്നു |
| `model.variant` | iOS 27-ൽ | എപ്പോഴും `None` | Apple-ന്റെ ഡോക്യുമെന്റേഷനിലെ പോലെ |
| `token_count` | iOS 26.4 അല്ലെങ്കിൽ അതിന് ശേഷമുള്ളത് | iOS 26.4 അല്ലെങ്കിൽ അതിന് ശേഷമുള്ളത് | Apple-ന്റെ ഡോക്യുമെന്റേഷനിലെ പോലെ |
| ബാക്കിയെല്ലാം | പ്രവർത്തിക്കുന്നു | പ്രവർത്തിക്കുന്നു | പ്രവർത്തിക്കുന്നു |

"ബാക്കിയെല്ലാം" എന്നതുകൊണ്ട് അർത്ഥമാക്കുന്നത്: `is_available`, `context_size`, `token_count` എന്നിവയോടുകൂടിയ `SystemLanguageModel`; `respond` (ടെക്സ്റ്റ്, `generating=`, `schema=`, `json_schema=`, `options=`), `stream_response` എന്നിവയോടുകൂടിയ `LanguageModelSession`; ട്രാൻസ്ക്രിപ്റ്റുകൾ; ടൂളുകൾ; `@fm.generable`, `fm.guide`; കൂടാതെ എല്ലാ എറർ ക്ലാസുകളും. Cove-ന് ചെയ്യാൻ കഴിയാത്ത കാര്യങ്ങൾ അത് വ്യക്തമാക്കുന്ന ഒരു പിശക് ഉയർത്തുന്നു. പ്രവർത്തിക്കുന്നതായി ഒരിക്കലും നടിക്കില്ല.

`python3-linux`-ൽ, ആരും 10 മിനിറ്റ് ഉപയോഗിക്കാത്ത ഒരു സെഷൻ ആപ്പ് ക്ലോസ് ചെയ്യുന്നു, കൂടാതെ ഒരു സമയം പരമാവധി 16 സെഷനുകൾ മാത്രമേ തുറന്നിരിക്കൂ. Cove-ന് പുറത്ത് Cove-ന്റെ പകർപ്പ് ഇംപോർട്ട് ചെയ്യുന്നത് `ImportError` ഉയർത്തുകയും Mac-ൽ `pip install apple-fm-sdk` ചെയ്യാൻ പറയുകയും ചെയ്യുന്നു.

## പിശകുകൾ

രണ്ട് Python-കളിലും പിശകുകൾ Apple-ന്റേത് തന്നെയാണ്. അവയെല്ലാം `fm.FoundationModelsError` ആണ്; മോഡൽ ഉത്തരം നൽകുമ്പോൾ ഉണ്ടാകുന്ന പിശകുകൾ `fm.GenerationError` കൂടിയാണ്:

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

മറ്റുള്ളവ: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError`, `fm.InvalidGenerationSchemaError`.

ഒരു സെഷനിൽ `model.context_size` ടോക്കണുകൾ ഉൾക്കൊള്ളുന്നു. ഒരു പ്രോംപ്റ്റിന് എത്ര ടോക്കണുകൾ ആവശ്യമാണെന്ന് `await model.token_count(prompt)` പറയുന്നു. ഇത് `instructions=`, ഒരു സ്കീമ, ടൂളുകളുടെ ഒരു ലിസ്റ്റ് അല്ലെങ്കിൽ ഒരു ട്രാൻസ്ക്രിപ്റ്റ് എന്നിവയും കണക്കാക്കുന്നു.

## Node-ൽ നിന്നും ടെർമിനലിൽ നിന്നും

`apple_fm_sdk` Python-ൽ മാത്രമാണുള്ളത്. Cove-ന്റെ പകർപ്പ് നിർമ്മിച്ചിരിക്കുന്ന അതേ സെഷൻ രീതികളിൽ നിന്ന് Node-നും `cove call`-നും സമാന സവിശേഷതകൾ ലഭിക്കുന്നു: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript), [close](reference/ai.md#ai.local.session.close), കൂടാതെ ടോക്കണുകൾക്കായി [ai.local.countTokens](reference/ai.md#ai.local.countTokens). [ai.local.getStatus](reference/ai.md#ai.local.getStatus) എന്നത് `contextSize`-ഉം നൽകുന്നു.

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

ഒരു ചോദ്യത്തിന്, [ai.local.generate](reference/ai.md#ai.local.generate) ആണ് കൂടുതൽ ലളിതം.

## എന്തെങ്കിലും തകരാർ സംഭവിക്കുമ്പോൾ

- **`is_available()` എന്നത് `(False, reason)` നൽകുന്നു.** `APPLE_INTELLIGENCE_NOT_ENABLED`: ക്രമീകരണങ്ങൾ › Apple Intelligence & Siri എന്നതിൽ Apple Intelligence ഓൺ ചെയ്യുക. `MODEL_NOT_READY`: മോഡൽ ഇപ്പോഴും ഡൗൺലോഡ് ആവുകയാണ്; ഉപകരണം Wi-Fi-ലും പവറിലും കണക്റ്റ് ചെയ്ത് അല്പം കഴിഞ്ഞ് വീണ്ടും ശ്രമിക്കുക. `DEVICE_NOT_ELIGIBLE`: ഈ ഉപകരണത്തിൽ മോഡൽ പ്രവർത്തിപ്പിക്കാൻ കഴിയില്ല, അല്ലെങ്കിൽ iOS പതിപ്പ് 26-നേക്കാൾ പഴയതാണ്.
- **സിമുലേറ്ററിൽ.** സിമുലേറ്ററിൽ മോഡൽ ഇല്ല. ഒരു യഥാർത്ഥ iPhone അല്ലെങ്കിൽ iPad ഉപയോഗിക്കുക.
- **`token_count` പരാജയപ്പെടുന്നു.** ഇതിന് iOS 26.4 അല്ലെങ്കിൽ അതിന് ശേഷമുള്ള പതിപ്പ് ആവശ്യമാണ്. iOS അപ്‌ഡേറ്റ് ചെയ്യുക.
- **`python3-linux`-ൽ `ImagePromptError`.** iOS 27-ൽ ചിത്രങ്ങൾ സ്വീകരിക്കുന്ന `python3` ഉപയോഗിച്ച് സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുക.
- **Mac-ൽ `ImportError`.** Cove-ന്റെ പകർപ്പ് Cove-ൽ മാത്രമേ പ്രവർത്തിക്കൂ. Mac-ൽ Apple-ന്റെ പാക്കേജ് ലഭിക്കാൻ `pip install apple-fm-sdk` പ്രവർത്തിപ്പിക്കുക.

കൂടുതൽ പിശകുകൾ ലളിതമായ ഭാഷയിൽ: [എന്തെങ്കിലും തകരാർ സംഭവിക്കുമ്പോൾ](troubleshooting.md).

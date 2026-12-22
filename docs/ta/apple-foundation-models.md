# Apple-இன் Python தொகுப்பு (apple_fm_sdk)

`apple_fm_sdk` என்பது Apple Intelligence-க்குப் பின்னால் உள்ள Apple-இன் சாதன மாடலுக்கான அதிகாரப்பூர்வ Python தொகுப்பாகும். Mac-இல் இதை `pip install apple-fm-sdk` மூலம் நிறுவுவீர்கள். iPhone மற்றும் iPad-இல் இது இயங்கும் ஒரே இடம் Cove ஆகும். இது உள்ளமைக்கப்பட்டிருப்பதால், எதையும் நிறுவாமலேயே `import apple_fm_sdk` வேலை செய்யும், மேலும் நீங்கள் Mac-இல் எழுதிய ஸ்கிரிப்ட் Cove-இல் மாற்றமின்றி இயங்கும்.

இது [`cove.ai.local`](reference/ai.md#ai.local.generate) பயன்படுத்தும் அதே மாடலைப் பயன்படுத்துகிறது. ஒரு விரைவான கேள்விக்கு, `cove.ai.local.generate` சுருக்கமானது, மேலும் இது Python, Node மற்றும் டெர்மினலில் வேலை செய்கிறது. உரையாடல்கள், எழுதப்படும்போதே தோன்றும் பதில்கள், மாடல் அழைக்கக்கூடிய கருவிகள், வகைப்படுத்தப்பட்ட பதில்கள் மற்றும் Mac உடன் பகிரும் குறியீடுகளுக்கு `apple_fm_sdk`-ஐப் பயன்படுத்தவும்.

## உங்களுக்குத் தேவையானவை

- Apple Intelligence-ஐ ஆதரிக்கும் iPhone அல்லது iPad-இல் iOS 26 அல்லது அதற்குப் பிந்தைய பதிப்பு.
- Settings › Apple Intelligence & Siri என்பதில் Apple Intelligence இயக்கப்பட்டு, மாடல் பதிவிறக்கப்பட்டிருக்க வேண்டும். நீங்கள் அதை இயக்கும்போது பதிவிறக்கம் தொடங்கும்.
- ஒரு உண்மையான சாதனம். சிமுலேட்டரில் மாடல் இல்லை.
- `token_count`-க்கு iOS 26.4 அல்லது அதற்குப் பிந்தைய பதிப்பு தேவை.

எந்த அனுமதியும் கேட்கப்படாது. எல்லாம் சாதனத்திலேயே, ஆஃப்லைனிலும் இலவசமாகவும் இயங்கும்.

Cove-இல் இரண்டு Python-கள் உள்ளன, இரண்டிலுமே இந்தத் தொகுப்பு உள்ளது. இரண்டிலும் உங்கள் குறியீடு ஒன்றே:

- டெர்மினலில் உள்ள `python3` மற்றும் எடிட்டரின் Run பொத்தான் ஆகியவை Cove Python-ஐ (செயலிக்குள் உள்ள CPython 3.14) பயன்படுத்துகின்றன. இதில் Apple-இன் சொந்தத் தொகுப்பு மாற்றமின்றி உள்ளது.
- `python3-linux` என்பது Cove-இன் Linux-இல் உள்ள Debian-இன் Python ஆகும். இதில் அதே பெயர்கள், ஆர்கியுமென்ட்கள், முடிவுகள் மற்றும் பிழைகளுடன் கூடிய Cove-இன் தொகுப்பு நகல் உள்ளது. சில விஷயங்கள் வேறுபடுகின்றன: [Mac-இலிருந்து வேறுபாடுகள்](#differences-from-the-mac) என்பதைப் பார்க்கவும்.

## ஒரு கேள்வியும் பதிலும்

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

Apple-இன் தொகுப்பில் உள்ளதைப் போலவே, `respond`, `stream_response` மற்றும் ஒரு கருவியின் `call` ஆகியவை `async` ஆகும். அவற்றை `asyncio.run` மூலம் இயக்கவும்.

மாடல் எழுதும் விதத்தை மாற்ற, விருப்பங்களை (options) அனுப்பவும்:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` என்பது ஒரு பயன்பாட்டு வகையை (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) அல்லது தளர்த்தப்பட்ட பாதுகாப்பு வரம்புகளை (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) தேர்ந்தெடுக்கிறது. `fm.LanguageModelSession(model=model)` மூலம் மாடலை அமர்வுக்கு (session) வழங்கவும்.

## பதில் எழுதப்படும்போதே அதைக் காண்பித்தல்

மாடல் பதிலை எழுதும்போதே `stream_response` அதைத் தருகிறது. ஒவ்வொரு மதிப்பும் புதிய பகுதி மட்டுமல்லாமல், அதுவரையிலான முழுப் பதிலாகும்:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

ஸ்ட்ரீமிங் உரையை மட்டுமே தரும். நிறுத்த Ctrl+C-ஐ அழுத்தவும்: செயலியிலும் மாடல் நின்றுவிடும்.

## @generable உடன் வகைப்படுத்தப்பட்ட பதில்கள்

பதிலை ஒரு class-ஆக விவரிக்கவும், மாடல் அதை நிரப்பும். ஒவ்வொரு புலமும் என்ன என்பதையும் அதன் மதிப்புகளின் வரம்புகளையும் `fm.guide` கூறுகிறது:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` ஆனது `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` மற்றும் `regex` ஆகியவற்றையும் ஏற்கிறது. class இல்லாமல், `schema=` (ஒரு `fm.GenerationSchema`) அல்லது `json_schema=` (ஒரு dict) அனுப்பவும். அப்போது உங்களுக்கு ஒரு `fm.GeneratedContent` கிடைக்கும்; `content.value(str, for_property="name")` மூலம் ஒரு புலத்தைப் படிக்கவும்.

## மாடல் அழைக்கக்கூடிய கருவிகள்

கருவி என்பது உங்கள் ஸ்கிரிப்ட்டில் உள்ள ஒரு செயல்பாடாகும்; மாடலுக்குத் தெரியாத விஷயங்களுக்காக, அது பதிலளிக்கும்போது இதை அழைக்கும்:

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

`call` ஒரு விதிவிலக்கை (exception) எழுப்பினால், மாடலுக்கு "Tool error: " மற்றும் அந்தச் செய்தி கிடைக்கும், மேலும் அது தொடர்ந்து செயல்படும்.

## ஒரு உரையாடல்

ஒரு அமர்வு பேசப்பட்டவற்றை நினைவில் வைத்திருக்கும், எனவே அடுத்த கேள்வி முந்தையதைத் தொடர்ந்து வரலாம்:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

ஒரு அமர்வு ஒரு நேரத்தில் ஒரு கோரிக்கைக்கு மட்டுமே பதிலளிக்கும். முதல் கோரிக்கை முடியும் வரை இரண்டாவது கோரிக்கை காத்திருக்கும். ஒரு உரையாடலுக்கு ஒரு அமர்வைப் பயன்படுத்தவும்.

## உரையாடலைச் சேமித்துப் பின்னர் தொடருதல்

`session.transcript` முழு உரையாடலையும் வைத்திருக்கும். அதை JSON-ஆகச் சேமித்து, பின்னர் அதிலிருந்து ஒரு புதிய அமர்வைத் தொடங்கவும்:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac-இல் சேமிக்கப்பட்ட transcript-உம் வேலை செய்யும், அதன் மறுபுறமும் வேலை செய்யும்.

## முழு எடுத்துக்காட்டு

Cove இதை நீங்கள் இயக்கக்கூடிய ஒரு ஸ்கிரிப்ட்டாக வழங்குகிறது: **File › Open Examples** என்பதைத் தேர்ந்தெடுத்து, `cove-sdk` கோப்புறையையும் பின்னர் `apple_foundation_models.py` கோப்பையும் திறக்கவும். இது ஒரு கேள்வியைக் கேட்கிறது, பதிலை ஸ்ட்ரீம் செய்கிறது, வகைப்படுத்தப்பட்ட பதிலை உருவாக்குகிறது, ஒரு கருவியை அழைக்கிறது மற்றும் உரையாடலைச் சேமிக்கிறது. [எடுத்துக்காட்டுகள்](examples.md) என்பதைப் பார்க்கவும்.

## Mac-இலிருந்து வேறுபாடுகள்

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| நிறுவல் | உள்ளமைக்கப்பட்டது | உள்ளமைக்கப்பட்டது. `pip install apple-fm-sdk` ஏற்கனவே நிறுவப்பட்டதாகக் கூறும் | `pip install apple-fm-sdk`, இது Apple-இன் Swift நூலகத்தை உருவாக்கும் |
| படங்கள் (`fm.ImageAttachment`) | iOS 27-இல் வேலை செய்யும் | `python3`-ஐப் பயன்படுத்தக் கூறும் `fm.ImagePromptError` (மற்றும் `NotImplementedError`) எழுப்பும் | macOS 27-இல் வேலை செய்யும் |
| `model.variant` | iOS 27-இல் | எப்போதும் `None` | Apple-இன் ஆவணங்களில் உள்ளபடி |
| `token_count` | iOS 26.4 அல்லது அதற்குப் பிந்தையது | iOS 26.4 அல்லது அதற்குப் பிந்தையது | Apple-இன் ஆவணங்களில் உள்ளபடி |
| மற்ற அனைத்தும் | வேலை செய்யும் | வேலை செய்யும் | வேலை செய்யும் |

"மற்ற அனைத்தும்" என்பது: `is_available`, `context_size` மற்றும் `token_count` உடன் கூடிய `SystemLanguageModel`; `respond` (உரை, `generating=`, `schema=`, `json_schema=`, `options=`) மற்றும் `stream_response` உடன் கூடிய `LanguageModelSession`; transcript-கள்; கருவிகள்; `@fm.generable` மற்றும் `fm.guide`; மற்றும் அனைத்துப் பிழை class-களும். Cove-ஆல் செய்ய முடியாத ஒன்று, அவ்வாறு கூறும் பிழையை எழுப்பும். அது வேலை செய்வது போல் ஒருபோதும் நடிக்காது.

`python3-linux`-இல், 10 நிமிடங்களுக்கு யாரும் பயன்படுத்தாத ஒரு அமர்வைச் செயலி மூடிவிடும், மேலும் ஒரு நேரத்தில் அதிகபட்சம் 16 அமர்வுகள் மட்டுமே திறந்திருக்க முடியும். Cove-க்கு வெளியே Cove-இன் நகலை இறக்குமதி (import) செய்தால் `ImportError` ஏற்பட்டு, Mac-இல் `pip install apple-fm-sdk` செய்யக் கூறும்.

## பிழைகள்

இரண்டு Python-களிலுமே பிழைகள் Apple-இனுடையவை. அவை அனைத்தும் `fm.FoundationModelsError` ஆகும்; மாடல் பதிலளிக்கும்போது ஏற்படும் பிழைகள் `fm.GenerationError`-உம் ஆகும்:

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

மற்றவை: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` மற்றும் `fm.InvalidGenerationSchemaError`.

ஒரு அமர்வு `model.context_size` டோக்கன்களை வைத்திருக்கும். ஒரு prompt எத்தனை டோக்கன்களை எடுத்துக்கொள்கிறது என்பதை `await model.token_count(prompt)` கூறும். இது `instructions=`, ஒரு schema, கருவிகளின் பட்டியல் அல்லது ஒரு transcript ஆகியவற்றையும் கணக்கிடும்.

## Node மற்றும் டெர்மினலிலிருந்து

`apple_fm_sdk` என்பது Python-க்கு மட்டுமே. Node மற்றும் `cove call` ஆகியவை Cove-இன் நகல் உருவாக்கப்பட்டுள்ள அமர்வு முறைகளிலிருந்து அதே அம்சங்களைப் பெறுகின்றன: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) மற்றும் [close](reference/ai.md#ai.local.session.close), டோக்கன்களுக்கு [ai.local.countTokens](reference/ai.md#ai.local.countTokens) உடன். [ai.local.getStatus](reference/ai.md#ai.local.getStatus) ஆனது `contextSize`-ஐயும் தருகிறது.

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

ஒரு கேள்விக்கு, [ai.local.generate](reference/ai.md#ai.local.generate) எளிமையானது.

## ஏதேனும் தவறு நடந்தால்

- **`is_available()` என்பது `(False, reason)`-ஐத் திருப்பினால்.** `APPLE_INTELLIGENCE_NOT_ENABLED`: Settings › Apple Intelligence & Siri என்பதில் Apple Intelligence-ஐ இயக்கவும். `MODEL_NOT_READY`: மாடல் இன்னும் பதிவிறக்கப்பட்டுக்கொண்டிருக்கிறது; சாதனத்தை Wi-Fi மற்றும் மின்சாரத்தில் வைத்திருந்து, பின்னர் மீண்டும் முயற்சிக்கவும். `DEVICE_NOT_ELIGIBLE`: இந்தச் சாதனத்தால் மாடலை இயக்க முடியாது, அல்லது iOS பதிப்பு 26-ஐ விடப் பழையது.
- **சிமுலேட்டரில்.** சிமுலேட்டரில் மாடல் இல்லை. உண்மையான iPhone அல்லது iPad-ஐப் பயன்படுத்தவும்.
- **`token_count` தோல்வியடைந்தால்.** இதற்கு iOS 26.4 அல்லது அதற்குப் பிந்தைய பதிப்பு தேவை. iOS-ஐப் புதுப்பிக்கவும்.
- **`python3-linux`-இல் `ImagePromptError`.** iOS 27-இல் படங்களை ஏற்கும் `python3` மூலம் ஸ்கிரிப்ட்டை இயக்கவும்.
- **Mac-இல் `ImportError`.** Cove-இன் நகல் Cove-இல் மட்டுமே வேலை செய்யும். Mac-இல், Apple-இன் தொகுப்பைப் பெற `pip install apple-fm-sdk`-ஐ இயக்கவும்.

எளிய சொற்களில் கூடுதல் பிழைகள்: [ஏதேனும் தவறு நடந்தால்](troubleshooting.md).

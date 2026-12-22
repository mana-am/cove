# Apple Python ప్యాకేజీ (apple_fm_sdk)

`apple_fm_sdk` అనేది Apple తన ఆన్-డివైస్ మోడల్ కోసం అందించే అధికారిక Python ప్యాకేజీ; Apple Intelligence వెనుక ఉన్న మోడల్ ఇదే. Macలో దీన్ని `pip install apple-fm-sdk`తో ఇన్‌స్టాల్ చేస్తారు. iPhone మరియు iPadలో ఇది నడిచే ఏకైక చోటు Cove మాత్రమే. ఇది అంతర్నిర్మితంగా ఉంటుంది, కాబట్టి ఏమీ ఇన్‌స్టాల్ చేయకుండానే `import apple_fm_sdk` పనిచేస్తుంది, అలాగే మీరు Macలో రాసిన స్క్రిప్ట్ Coveలో ఎటువంటి మార్పు లేకుండా నడుస్తుంది.

ఇది [`cove.ai.local`](reference/ai.md#ai.local.generate) ఉపయోగించే మోడల్‌నే ఉపయోగిస్తుంది. ఒక చిన్న ప్రశ్న కోసం `cove.ai.local.generate` మరింత క్లుప్తంగా ఉంటుంది, పైగా ఇది Python, Node మరియు టెర్మినల్‌లో పనిచేస్తుంది. సంభాషణలు, రాస్తున్నప్పుడే కనిపించే సమాధానాలు, మోడల్ కాల్ చేయగల టూల్స్, టైప్ చేసిన సమాధానాలు మరియు Macతో పంచుకునే కోడ్ కోసం `apple_fm_sdk`ని ఉపయోగించండి.

## మీకు ఏమి కావాలి

- Apple Intelligenceకు మద్దతు ఇచ్చే iPhone లేదా iPadలో iOS 26 లేదా ఆ తర్వాతి వెర్షన్.
- సెట్టింగ్స్ › Apple Intelligence & Siriలో Apple Intelligence ఆన్ చేసి ఉండాలి, మరియు మోడల్ డౌన్‌లోడ్ అయి ఉండాలి. మీరు దాన్ని ఆన్ చేసినప్పుడు డౌన్‌లోడ్ ప్రారంభమవుతుంది.
- అసలైన పరికరం. సిమ్యులేటర్‌లో మోడల్ ఉండదు.
- `token_count`కు iOS 26.4 లేదా ఆ తర్వాతి వెర్షన్ అవసరం.

ఎలాంటి అనుమతి అడగదు. అంతా పరికరంలోనే, ఆఫ్‌లైన్‌లో మరియు ఉచితంగా నడుస్తుంది.

Coveలో రెండు Pythonలు ఉన్నాయి, రెండింటిలోనూ ఈ ప్యాకేజీ ఉంది. రెండింటిలోనూ మీ కోడ్ ఒకేలా ఉంటుంది:

- టెర్మినల్‌లోని `python3` మరియు ఎడిటర్‌లోని Run బటన్ Cove Python (యాప్ లోపల ఉన్న CPython 3.14)ను ఉపయోగిస్తాయి. ఇందులో Apple సొంత ప్యాకేజీ ఎటువంటి మార్పు లేకుండా ఉంటుంది.
- `python3-linux` అనేది Cove యొక్క Linuxలోని Debian Python. ఇందులో అదే పేర్లు, ఆర్గ్యుమెంట్లు, ఫలితాలు మరియు లోపాలతో కూడిన Cove ప్యాకేజీ కాపీ ఉంటుంది. కొన్ని విషయాలు భిన్నంగా ఉంటాయి: [Mac నుండి తేడాలు](#differences-from-the-mac) చూడండి.

## ఒక ప్రశ్న మరియు సమాధానం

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

Apple ప్యాకేజీలో లాగే `respond`, `stream_response` మరియు టూల్ యొక్క `call` అన్నీ `async`గా ఉంటాయి. వాటిని `asyncio.run`తో రన్ చేయండి.

మోడల్ ఎలా రాస్తుందో మార్చడానికి, ఆప్షన్లను పంపండి:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` ఒక యూజ్ కేస్ (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) లేదా మరింత సరళమైన గార్డ్‌రెయిల్స్ (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`)ను ఎంచుకుంటుంది. `fm.LanguageModelSession(model=model)`తో సెషన్‌కు మోడల్‌ను ఇవ్వండి.

## రాస్తున్నప్పుడే సమాధానాన్ని చూపండి

మోడల్ రాస్తున్నప్పుడే `stream_response` సమాధానాన్ని ఇస్తుంది. ప్రతి విలువ కేవలం కొత్త భాగం మాత్రమే కాదు, ఇప్పటివరకు ఉన్న పూర్తి సమాధానం:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

స్ట్రీమింగ్ టెక్స్ట్‌ను మాత్రమే ఇస్తుంది. ఆపడానికి Ctrl+C నొక్కండి: యాప్‌లో కూడా మోడల్ ఆగిపోతుంది.

## @generableతో టైప్ చేసిన సమాధానాలు

సమాధానాన్ని ఒక క్లాస్‌గా వివరించండి, మోడల్ దాన్ని పూరిస్తుంది. ప్రతి ఫీల్డ్ ఏమిటో `fm.guide` చెబుతుంది మరియు దాని విలువలను పరిమితం చేస్తుంది:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide`లో `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` మరియు `regex` కూడా ఉంటాయి. క్లాస్ లేకుండా, `schema=` (ఒక `fm.GenerationSchema`) లేదా `json_schema=` (ఒక dict) పంపండి. అప్పుడు మీకు `fm.GeneratedContent` వస్తుంది; `content.value(str, for_property="name")`తో ఫీల్డ్‌ను చదవండి.

## మోడల్ కాల్ చేయగల టూల్స్

టూల్ అనేది మీ స్క్రిప్ట్‌లోని ఒక ఫంక్షన్; మోడల్‌కు తెలియని విషయాల కోసం సమాధానం ఇస్తున్నప్పుడు అది దీన్ని కాల్ చేస్తుంది:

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

`call` ఒక ఎక్సెప్షన్‌ను రైజ్ చేస్తే, మోడల్‌కు "Tool error: " మరియు ఆ సందేశం అందుతాయి, ఆపై అది ముందుకు సాగుతుంది.

## ఒక సంభాషణ

సెషన్ ఏమి మాట్లాడారో గుర్తుంచుకుంటుంది, కాబట్టి తర్వాతి ప్రశ్న మునుపటి దానిపై ఆధారపడి ఉంటుంది:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

సెషన్ ఒకేసారి ఒక అభ్యర్థనకు మాత్రమే సమాధానం ఇస్తుంది. మొదటిది పూర్తయ్యే వరకు రెండవ అభ్యర్థన వేచి ఉంటుంది. ప్రతి సంభాషణకు ఒక సెషన్‌ను ఉపయోగించండి.

## సంభాషణను సేవ్ చేసి తర్వాత కొనసాగించండి

`session.transcript` పూర్తి సంభాషణను కలిగి ఉంటుంది. దాన్ని JSONగా సేవ్ చేసి, తర్వాత దాని నుండి కొత్త సెషన్‌ను ప్రారంభించండి:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Macలో సేవ్ చేసిన ట్రాన్స్‌క్రిప్ట్ కూడా పనిచేస్తుంది, అలాగే ఇక్కడిది అక్కడా పనిచేస్తుంది.

## పూర్తి ఉదాహరణ

Coveలో మీరు రన్ చేయగల స్క్రిప్ట్‌గా ఇది వస్తుంది: **File › Open Examples** ఎంచుకోండి, `cove-sdk` ఫోల్డర్‌ను ఆపై `apple_foundation_models.py`ని తెరవండి. ఇది ఒక ప్రశ్న అడుగుతుంది, సమాధానాన్ని స్ట్రీమ్ చేస్తుంది, టైప్ చేసిన సమాధానాన్ని తయారు చేస్తుంది, టూల్‌ను కాల్ చేస్తుంది మరియు సంభాషణను సేవ్ చేస్తుంది. [ఉదాహరణలు](examples.md) చూడండి.

## Mac నుండి తేడాలు

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| ఇన్‌స్టాల్ | అంతర్నిర్మితం | అంతర్నిర్మితం. `pip install apple-fm-sdk` ఇప్పటికే ఇన్‌స్టాల్ అయిందని చెబుతుంది | `pip install apple-fm-sdk`, ఇది Apple Swift లైబ్రరీని బిల్డ్ చేస్తుంది |
| చిత్రాలు (`fm.ImageAttachment`) | iOS 27లో పనిచేస్తాయి | `python3` ఉపయోగించమని చెప్పే `fm.ImagePromptError` (అలాగే `NotImplementedError`) వస్తుంది | macOS 27లో పనిచేస్తాయి |
| `model.variant` | iOS 27లో | ఎల్లప్పుడూ `None` | Apple డాక్స్‌లో ఉన్నట్లుగా |
| `token_count` | iOS 26.4 లేదా ఆ తర్వాతి వెర్షన్ | iOS 26.4 లేదా ఆ తర్వాతి వెర్షన్ | Apple డాక్స్‌లో ఉన్నట్లుగా |
| మిగతావన్నీ | పనిచేస్తాయి | పనిచేస్తాయి | పనిచేస్తాయి |

"మిగతావన్నీ" అంటే: `is_available`, `context_size` మరియు `token_count`తో `SystemLanguageModel`; `respond` (టెక్స్ట్, `generating=`, `schema=`, `json_schema=`, `options=`) మరియు `stream_response`తో `LanguageModelSession`; ట్రాన్స్‌క్రిప్ట్‌లు; టూల్స్; `@fm.generable` మరియు `fm.guide`; మరియు ప్రతి ఎర్రర్ క్లాస్. Cove చేయలేనిది ఏదైనా ఉంటే, ఆ విషయాన్ని చెప్పే లోపాన్ని ఇస్తుంది. అది ఎప్పుడూ పనిచేస్తున్నట్లు నటించదు.

`python3-linux`లో, 10 నిమిషాల పాటు ఎవరూ ఉపయోగించని సెషన్‌ను యాప్ మూసివేస్తుంది, మరియు ఒకేసారి గరిష్టంగా 16 సెషన్‌లు తెరిచి ఉంటాయి. Cove వెలుపల Cove కాపీని ఇంపోర్ట్ చేస్తే `ImportError` వస్తుంది మరియు Macలో `pip install apple-fm-sdk` చేయమని చెబుతుంది.

## లోపాలు

రెండు Pythonలలోనూ Apple లోపాలే ఉంటాయి. అవన్నీ `fm.FoundationModelsError`; మోడల్ సమాధానం ఇస్తున్నప్పుడు వచ్చే లోపాలు `fm.GenerationError` కూడా అవుతాయి:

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

మిగతావి: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` మరియు `fm.InvalidGenerationSchemaError`.

ఒక సెషన్ `model.context_size` టోకెన్లను ఉంచుతుంది. ఒక ప్రాంప్ట్ ఎన్ని టోకెన్లు తీసుకుంటుందో `await model.token_count(prompt)` చెబుతుంది. ఇది `instructions=`, స్కీమా, టూల్స్ జాబితా లేదా ట్రాన్స్‌క్రిప్ట్‌ను కూడా లెక్కిస్తుంది.

## Node మరియు టెర్మినల్ నుండి

`apple_fm_sdk` కేవలం Pythonకు మాత్రమే పరిమితం. Cove కాపీ ఆధారపడే సెషన్ మెథడ్ల నుండి Node మరియు `cove call` కూడా అవే ఫీచర్లను పొందుతాయి: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) మరియు [close](reference/ai.md#ai.local.session.close), అలాగే టోకెన్ల కోసం [ai.local.countTokens](reference/ai.md#ai.local.countTokens). [ai.local.getStatus](reference/ai.md#ai.local.getStatus) కూడా `contextSize`ను ఇస్తుంది.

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

ఒక ప్రశ్న కోసం [ai.local.generate](reference/ai.md#ai.local.generate) మరింత సులభం.

## ఏదైనా తప్పు జరిగినప్పుడు

- **`is_available()` అనేది `(False, reason)`ను తిరిగి ఇస్తుంది.** `APPLE_INTELLIGENCE_NOT_ENABLED`: సెట్టింగ్స్ › Apple Intelligence & Siriలో Apple Intelligenceను ఆన్ చేయండి. `MODEL_NOT_READY`: మోడల్ ఇంకా డౌన్‌లోడ్ అవుతోంది; పరికరాన్ని Wi-Fi మరియు పవర్‌లో ఉంచి, తర్వాత మళ్లీ ప్రయత్నించండి. `DEVICE_NOT_ELIGIBLE`: ఈ పరికరం మోడల్‌ను రన్ చేయలేదు, లేదా iOS 26 కంటే పాతది.
- **సిమ్యులేటర్‌లో.** సిమ్యులేటర్‌లో మోడల్ ఉండదు. అసలైన iPhone లేదా iPadను ఉపయోగించండి.
- **`token_count` విఫలమవుతుంది.** దీనికి iOS 26.4 లేదా ఆ తర్వాతి వెర్షన్ అవసరం. iOSను అప్‌డేట్ చేయండి.
- **`python3-linux`లో `ImagePromptError`.** iOS 27లో చిత్రాలను తీసుకునే `python3`తో స్క్రిప్ట్‌ను రన్ చేయండి.
- **Macలో `ImportError`.** Cove కాపీ కేవలం Coveలో మాత్రమే పనిచేస్తుంది. Macలో, Apple ప్యాకేజీని పొందడానికి `pip install apple-fm-sdk` రన్ చేయండి.

సాధారణ మాటల్లో మరిన్ని లోపాలు: [ఏదైనా తప్పు జరిగినప్పుడు](troubleshooting.md).

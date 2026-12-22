# Apple को Python प्याकेज (apple_fm_sdk)

`apple_fm_sdk` Apple को अन-डिभाइस मोडेल (Apple Intelligence को पछाडिको मोडेल) का लागि आधिकारिक Python प्याकेज हो। Mac मा तपाईंले यसलाई `pip install apple-fm-sdk` बाट इन्स्टल गर्नुहुन्छ। iPhone र iPad मा यो चल्ने एकमात्र ठाउँ Cove हो। यो भित्रै समावेश छ, त्यसैले केही इन्स्टल नगरी `import apple_fm_sdk` काम गर्छ, र तपाईंले Mac मा लेखेको स्क्रिप्ट Cove मा कुनै परिवर्तन बिना चल्छ।

यसले [`cove.ai.local`](reference/ai.md#ai.local.generate) ले जस्तै मोडेल प्रयोग गर्छ। एउटा छिटो प्रश्नका लागि `cove.ai.local.generate` छोटो छ, र यो Python, Node र टर्मिनलमा चल्छ। कुराकानी, लेखिँदै गर्दा देखिने उत्तर, मोडेलले कल गर्न सक्ने टुलहरू, टाइप गरिएका उत्तर र Mac सँग सेयर गर्ने कोडका लागि `apple_fm_sdk` प्रयोग गर्नुहोस्।

## तपाईंलाई के चाहिन्छ

- Apple Intelligence सपोर्ट गर्ने iPhone वा iPad मा iOS 26 वा सोभन्दा पछिल्लो संस्करण।
- Settings › Apple Intelligence & Siri मा Apple Intelligence अन गरिएको, र मोडेल डाउनलोड भएको। तपाईंले यसलाई अन गर्दा डाउनलोड सुरु हुन्छ।
- वास्तविक डिभाइस। सिमुलेटरमा मोडेल हुँदैन।
- `token_count` का लागि iOS 26.4 वा सोभन्दा पछिल्लो संस्करण चाहिन्छ।

कुनै अनुमति मागिँदैन। सबै कुरा डिभाइसमै, अफलाइन र निःशुल्क चल्छ।

Cove मा दुईवटा Python छन्, र दुवैमा यो प्याकेज छ। दुवैमा तपाईंको कोड एउटै हुन्छ:

- टर्मिनलको `python3` र एडिटरको Run बटनले Cove Python (एप भित्रको CPython 3.14) प्रयोग गर्छ। यसमा Apple को आफ्नै प्याकेज जस्ताको तस्तै छ।
- `python3-linux` Cove को Linux भित्रको Debian को Python हो। यसमा एउटै नाम, आर्गुमेन्ट, नतिजा र त्रुटिहरू भएको प्याकेजको Cove को प्रतिलिपि छ। केही कुरा फरक छन्: [Mac सँगको भिन्नता](#differences-from-the-mac) हेर्नुहोस्।

## एउटा प्रश्न र एउटा उत्तर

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

Apple को प्याकेजमा जस्तै `respond`, `stream_response` र टुलको `call` `async` हुन्छन्। तिनीहरूलाई `asyncio.run` बाट चलाउनुहोस्।

मोडेलले कसरी लेख्छ भन्ने परिवर्तन गर्न विकल्पहरू पास गर्नुहोस्:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` ले प्रयोगको अवस्था (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) वा खुकुलो गार्डरेल (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) छान्छ। `fm.LanguageModelSession(model=model)` बाट सेसनलाई मोडेल दिनुहोस्।

## लेखिँदै गर्दा उत्तर देखाउनुहोस्

`stream_response` ले मोडेलले लेख्दै गर्दा उत्तर दिन्छ। प्रत्येक मान नयाँ भाग मात्र नभई त्यतिबेलासम्मको पूरा उत्तर हुन्छ:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

स्ट्रिमिङले टेक्स्ट मात्र दिन्छ। रोक्न Ctrl+C थिच्नुहोस्: एपमा पनि मोडेल रोकिन्छ।

## @generable सँग टाइप गरिएका उत्तर

उत्तरलाई क्लासको रूपमा वर्णन गर्नुहोस्, र मोडेलले त्यसलाई भर्छ। `fm.guide` ले प्रत्येक फिल्ड के हो र त्यसका मानहरू सीमित गर्छ भनी बताउँछ:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` ले `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` र `regex` पनि लिन्छ। क्लास बिना, `schema=` (एउटा `fm.GenerationSchema`) वा `json_schema=` (एउटा dict) पास गर्नुहोस्। त्यसपछि तपाईंले `fm.GeneratedContent` पाउनुहुन्छ; `content.value(str, for_property="name")` बाट फिल्ड पढ्नुहोस्।

## मोडेलले कल गर्न सक्ने टुलहरू

टुल तपाईंको स्क्रिप्टको एउटा फङ्सन हो जसलाई मोडेलले आफूलाई थाहा नभएका कुराहरूका लागि उत्तर दिँदा कल गर्छ:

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

यदि `call` ले अपवाद (exception) उठाउँछ भने, मोडेलले "Tool error: " र सन्देश पाउँछ, र अगाडि बढ्छ।

## कुराकानी

सेसनले के भनियो भन्ने सम्झन्छ, त्यसैले अर्को प्रश्न अघिल्लो प्रश्नमा आधारित हुन सक्छ:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

सेसनले एक पटकमा एउटा अनुरोधको उत्तर दिन्छ। दोस्रो अनुरोध पहिलो पूरा नभएसम्म पर्खन्छ। प्रति कुराकानी एउटा सेसन प्रयोग गर्नुहोस्।

## कुराकानी सेभ गर्नुहोस् र पछि जारी राख्नुहोस्

`session.transcript` मा पूरा कुराकानी हुन्छ। यसलाई JSON को रूपमा सेभ गर्नुहोस्, र पछि यसबाट नयाँ सेसन सुरु गर्नुहोस्:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac मा सेभ गरिएको ट्रान्सक्रिप्ट पनि चल्छ, र यसको उल्टो पनि।

## पूरा उदाहरण

Cove मा यो तपाईंले चलाउन सक्ने स्क्रिप्टको रूपमा आउँछ: **File › Open Examples** छान्नुहोस्, `cove-sdk` फोल्डर खोल्नुहोस् र त्यसपछि `apple_foundation_models.py` खोल्नुहोस्। यसले प्रश्न सोध्छ, उत्तर स्ट्रिम गर्छ, टाइप गरिएको उत्तर बनाउँछ, टुल कल गर्छ र कुराकानी सेभ गर्छ। [उदाहरणहरू](examples.md) हेर्नुहोस्।

## Mac सँगको भिन्नता

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| इन्स्टल | भित्रै समावेश | भित्रै समावेश। `pip install apple-fm-sdk` ले पहिले नै इन्स्टल छ भन्छ | `pip install apple-fm-sdk`, जसले Apple को Swift लाइब्रेरी बनाउँछ |
| तस्बिरहरू (`fm.ImageAttachment`) | iOS 27 मा चल्छ | `fm.ImagePromptError` (साथै `NotImplementedError`) उठाउँछ जसले `python3` प्रयोग गर्न भन्छ | macOS 27 मा चल्छ |
| `model.variant` | iOS 27 मा | सधैं `None` | Apple को कागजातमा जस्तै |
| `token_count` | iOS 26.4 वा पछिल्लो | iOS 26.4 वा पछिल्लो | Apple को कागजातमा जस्तै |
| अरू सबै | चल्छ | चल्छ | चल्छ |

"अरू सबै" को अर्थ हो: `is_available`, `context_size` र `token_count` सहित `SystemLanguageModel`; `respond` (टेक्स्ट, `generating=`, `schema=`, `json_schema=`, `options=`) र `stream_response` सहित `LanguageModelSession`; ट्रान्सक्रिप्टहरू; टुलहरू; `@fm.generable` र `fm.guide`; र प्रत्येक त्रुटि क्लास। Cove ले गर्न नसक्ने कुराले त्यस्तै बताउने त्रुटि उठाउँछ। यसले कहिल्यै काम गरेको नाटक गर्दैन।

`python3-linux` मा, एपले 10 मिनेटसम्म कसैले प्रयोग नगरेको सेसन बन्द गर्छ, र एक पटकमा बढीमा 16 सेसनहरू खुला रहन्छन्। Cove बाहिर Cove को प्रतिलिपि इम्पोर्ट गर्दा `ImportError` उठ्छ र Mac मा `pip install apple-fm-sdk` गर्न भन्छ।

## त्रुटिहरू

दुवै Python मा त्रुटिहरू Apple कै हुन्। ती सबै `fm.FoundationModelsError` हुन्; मोडेलले उत्तर दिँदा आउने त्रुटिहरू `fm.GenerationError` पनि हुन्:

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

अरू त्रुटिहरू: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` र `fm.InvalidGenerationSchemaError`।

एउटा सेसनमा `model.context_size` टोकनहरू अटाउँछन्। `await model.token_count(prompt)` ले एउटा प्रम्प्टमा कति टोकन लाग्छ भनी बताउँछ। यसले `instructions=`, स्किमा, टुलहरूको सूची वा ट्रान्सक्रिप्ट पनि गणना गर्छ।

## Node र टर्मिनलबाट

`apple_fm_sdk` Python मात्र हो। Node र `cove call` ले Cove को प्रतिलिपि आधारित सेसन विधिहरूबाट उही सुविधाहरू पाउँछन्: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) र [close](reference/ai.md#ai.local.session.close), टोकनहरूका लागि [ai.local.countTokens](reference/ai.md#ai.local.countTokens) सहित। [ai.local.getStatus](reference/ai.md#ai.local.getStatus) ले `contextSize` पनि दिन्छ।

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

एउटा प्रश्नका लागि, [ai.local.generate](reference/ai.md#ai.local.generate) अझ सरल छ।

## केही बिग्रिएमा

- **`is_available()` ले `(False, reason)` फर्काउँछ।** `APPLE_INTELLIGENCE_NOT_ENABLED`: Settings › Apple Intelligence & Siri मा Apple Intelligence अन गर्नुहोस्। `MODEL_NOT_READY`: मोडेल अझै डाउनलोड हुँदैछ; डिभाइसलाई Wi-Fi र पावरमा राख्नुहोस्, र पछि फेरि प्रयास गर्नुहोस्। `DEVICE_NOT_ELIGIBLE`: यो डिभाइसले मोडेल चलाउन सक्दैन, वा iOS 26 भन्दा पुरानो छ।
- **सिमुलेटरमा।** सिमुलेटरमा मोडेल हुँदैन। वास्तविक iPhone वा iPad प्रयोग गर्नुहोस्।
- **`token_count` असफल हुन्छ।** यसका लागि iOS 26.4 वा पछिल्लो संस्करण चाहिन्छ। iOS अपडेट गर्नुहोस्।
- **`python3-linux` मा `ImagePromptError`।** स्क्रिप्टलाई `python3` बाट चलाउनुहोस्, जसले iOS 27 मा तस्बिरहरू लिन्छ।
- **Mac मा `ImportError`।** Cove को प्रतिलिपि Cove मा मात्र चल्छ। Mac मा, Apple को प्याकेज पाउन `pip install apple-fm-sdk` चलाउनुहोस्।

सरल शब्दमा थप त्रुटिहरू: [केही बिग्रिएमा](troubleshooting.md)।

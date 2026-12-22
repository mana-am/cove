# Apple चे Python पॅकेज (apple_fm_sdk)

`apple_fm_sdk` हे Apple च्या ऑन-डिव्हाइस मॉडेलसाठीचे अधिकृत Python पॅकेज आहे, जे Apple Intelligence च्या मागे असलेले मॉडेल आहे. Mac वर तुम्ही ते `pip install apple-fm-sdk` वापरून इन्स्टॉल करता. iPhone आणि iPad वर ते फक्त Cove मध्येच चालते. ते अंगभूत आहे, त्यामुळे काहीही इन्स्टॉल न करता `import apple_fm_sdk` काम करते आणि तुम्ही Mac वर लिहिलेली स्क्रिप्ट Cove मध्ये कोणताही बदल न करता चालते.

हे [`cove.ai.local`](reference/ai.md#ai.local.generate) सारखेच मॉडेल वापरते. एका झटपट प्रश्नासाठी `cove.ai.local.generate` अधिक छोटे आहे आणि ते Python, Node आणि टर्मिनलमध्ये काम करते. संभाषणे, लिहिली जात असतानाच दिसणारी उत्तरे, मॉडेल कॉल करू शकेल अशी टूल्स, टाइप केलेली उत्तरे आणि तुम्ही Mac सोबत शेअर करत असलेल्या कोडसाठी `apple_fm_sdk` वापरा.

## तुम्हाला काय लागेल

- iOS 26 किंवा त्यापुढील आवृत्ती, Apple Intelligence ला सपोर्ट करणाऱ्या iPhone किंवा iPad वर.
- Settings › Apple Intelligence & Siri मध्ये Apple Intelligence चालू केलेले आणि मॉडेल डाउनलोड केलेले. तुम्ही ते चालू करताच डाउनलोड सुरू होते.
- प्रत्यक्ष डिव्हाइस. सिम्युलेटरमध्ये हे मॉडेल नसते.
- `token_count` साठी iOS 26.4 किंवा त्यापुढील आवृत्ती आवश्यक आहे.

कोणतीही परवानगी मागितली जात नाही. सर्व काही डिव्हाइसवर, ऑफलाइन आणि मोफत चालते.

Cove मध्ये दोन Python आहेत आणि दोन्हींमध्ये हे पॅकेज आहे. दोन्हींमध्ये तुमचा कोड सारखाच असतो:

- टर्मिनलमधील `python3` आणि एडिटरचे Run बटण हे Cove Python (ॲपमधील CPython 3.14) वापरतात. त्यात Apple चे स्वतःचे पॅकेज कोणताही बदल न करता उपलब्ध आहे.
- `python3-linux` हे Cove च्या Linux मधील Debian चे Python आहे. त्यात पॅकेजची Cove ची प्रत आहे, ज्यात तीच नावे, आर्ग्युमेंट्स, परिणाम आणि एरर्स आहेत. काही गोष्टी वेगळ्या आहेत: [Mac पेक्षा वेगळेपणा](#differences-from-the-mac) पहा.

## एक प्रश्न आणि एक उत्तर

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

Apple च्या पॅकेजप्रमाणेच `respond`, `stream_response` आणि टूलचा `call` हे `async` आहेत. त्यांना `asyncio.run` ने चालवा.

मॉडेल कसे लिहिते हे बदलण्यासाठी, पर्याय पास करा:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` हे वापर केस (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) किंवा सैल गार्डरेल्स (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) निवडते. `fm.LanguageModelSession(model=model)` सह सेशनला मॉडेल द्या.

## उत्तर लिहिले जात असतानाच दाखवा

`stream_response` मॉडेल लिहीत असतानाच उत्तर देते. प्रत्येक व्हॅल्यू हे केवळ नवीन भाग नसून आतापर्यंतचे संपूर्ण उत्तर असते:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

स्ट्रीमिंग फक्त मजकूर देते. थांबवण्यासाठी Ctrl+C दाबा: ॲपमध्येही मॉडेल थांबते.

## @generable सह टाइप केलेली उत्तरे

उत्तराचे वर्णन क्लास म्हणून करा आणि मॉडेल ते भरते. `fm.guide` प्रत्येक फील्ड काय आहे हे सांगते आणि त्याच्या व्हॅल्यू मर्यादित करते:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` मध्ये `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` आणि `regex` देखील चालतात. क्लासशिवाय, `schema=` (एक `fm.GenerationSchema`) किंवा `json_schema=` (एक dict) पास करा. त्यानंतर तुम्हाला `fm.GeneratedContent` मिळते; `content.value(str, for_property="name")` वापरून फील्ड वाचा.

## मॉडेल कॉल करू शकेल अशी टूल्स

टूल म्हणजे तुमच्या स्क्रिप्टमधील एक फंक्शन, जे मॉडेल उत्तर देताना ज्या गोष्टी त्याला माहीत नसतात त्यासाठी कॉल करते:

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

जर `call` ने एखादे एक्सेप्शन दिले, तर मॉडेलला "Tool error: " आणि मेसेज मिळतो, आणि ते पुढे जाते.

## संभाषण

सेशन काय बोलले गेले हे लक्षात ठेवते, त्यामुळे पुढचा प्रश्न मागील प्रश्नावर आधारित असू शकतो:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

सेशन एका वेळी एकाच विनंतीचे उत्तर देते. पहिली विनंती पूर्ण होईपर्यंत दुसरी विनंती वाट पाहते. प्रत्येक संभाषणासाठी एक सेशन वापरा.

## संभाषण सेव्ह करा आणि नंतर सुरू ठेवा

`session.transcript` मध्ये संपूर्ण संभाषण असते. ते JSON म्हणून सेव्ह करा आणि नंतर त्यातून नवीन सेशन सुरू करा:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac वर सेव्ह केलेला ट्रान्स्क्रिप्टही चालतो आणि याउलटही.

## संपूर्ण उदाहरण

Cove सोबत हे तुम्ही चालवू शकता अशी स्क्रिप्ट म्हणून येते: **File › Open Examples** निवडा, `cove-sdk` फोल्डर उघडा आणि नंतर `apple_foundation_models.py` उघडा. ते प्रश्न विचारते, उत्तर स्ट्रीम करते, टाइप केलेले उत्तर बनवते, टूल कॉल करते आणि संभाषण सेव्ह करते. [उदाहरणे](examples.md) पहा.

## Mac पेक्षा वेगळेपणा

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| इन्स्टॉल | अंगभूत | अंगभूत. `pip install apple-fm-sdk` ते आधीच इन्स्टॉल असल्याचे सांगते | `pip install apple-fm-sdk`, जे Apple ची Swift लायब्ररी बिल्ड करते |
| इमेजेस (`fm.ImageAttachment`) | iOS 27 वर चालतात | `fm.ImagePromptError` (तसेच `NotImplementedError`) देते जे `python3` वापरण्यास सांगते | macOS 27 वर चालतात |
| `model.variant` | iOS 27 वर | नेहमी `None` | Apple च्या डॉक्सप्रमाणे |
| `token_count` | iOS 26.4 किंवा त्यापुढील | iOS 26.4 किंवा त्यापुढील | Apple च्या डॉक्सप्रमाणे |
| बाकी सर्व | चालते | चालते | चालते |

"बाकी सर्व" म्हणजे: `is_available`, `context_size` आणि `token_count` सह `SystemLanguageModel`; `respond` (मजकूर, `generating=`, `schema=`, `json_schema=`, `options=`) आणि `stream_response` सह `LanguageModelSession`; ट्रान्स्क्रिप्ट्स; टूल्स; `@fm.generable` आणि `fm.guide`; आणि प्रत्येक एरर क्लास. Cove जे करू शकत नाही त्यासाठी तसे सांगणारा एरर येतो. ते कधीही काम करत असल्याचे भासवत नाही.

`python3-linux` मध्ये, कोणीही 10 मिनिटे न वापरलेले सेशन ॲप बंद करते आणि एका वेळी जास्तीत जास्त 16 सेशन्स उघडी राहतात. Cove च्या बाहेर Cove ची प्रत इम्पोर्ट केल्यास `ImportError` येतो आणि Mac वर `pip install apple-fm-sdk` करण्यास सांगितले जाते.

## एरर्स

दोन्ही Python मध्ये एरर्स Apple चेच आहेत. ते सर्व `fm.FoundationModelsError` आहेत; मॉडेल उत्तर देत असताना येणारे एरर्स हे `fm.GenerationError` देखील असतात:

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

इतर एरर्स: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` आणि `fm.InvalidGenerationSchemaError`.

एका सेशनमध्ये `model.context_size` टोकन्स मावतात. `await model.token_count(prompt)` प्रॉम्प्टला किती टोकन्स लागतात ते सांगते. ते `instructions=`, स्कीमा, टूल्सची यादी किंवा ट्रान्स्क्रिप्ट देखील मोजते.

## Node आणि टर्मिनलमधून

`apple_fm_sdk` फक्त Python साठी आहे. Node आणि `cove call` ला तीच वैशिष्ट्ये सेशन मेथड्समधून मिळतात ज्यावर Cove ची प्रत बनवलेली आहे: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) आणि [close](reference/ai.md#ai.local.session.close), तसेच टोकन्ससाठी [ai.local.countTokens](reference/ai.md#ai.local.countTokens). [ai.local.getStatus](reference/ai.md#ai.local.getStatus) देखील `contextSize` देते.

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

एका प्रश्नासाठी, [ai.local.generate](reference/ai.md#ai.local.generate) अधिक सोपे आहे.

## काही बिघडल्यास

- **`is_available()` हे `(False, reason)` देते.** `APPLE_INTELLIGENCE_NOT_ENABLED`: Settings › Apple Intelligence & Siri मध्ये Apple Intelligence चालू करा. `MODEL_NOT_READY`: मॉडेल अजून डाउनलोड होत आहे; डिव्हाइस Wi-Fi आणि पॉवरवर ठेवा आणि नंतर पुन्हा प्रयत्न करा. `DEVICE_NOT_ELIGIBLE`: हे डिव्हाइस मॉडेल चालवू शकत नाही, किंवा iOS 26 पेक्षा जुने आहे.
- **सिम्युलेटरमध्ये.** सिम्युलेटरमध्ये मॉडेल नसते. प्रत्यक्ष iPhone किंवा iPad वापरा.
- **`token_count` अयशस्वी होते.** त्यासाठी iOS 26.4 किंवा त्यापुढील आवृत्ती आवश्यक आहे. iOS अपडेट करा.
- **`python3-linux` मध्ये `ImagePromptError`.** स्क्रिप्ट `python3` ने चालवा, जे iOS 27 वर इमेजेस घेते.
- **Mac वर `ImportError`.** Cove ची प्रत फक्त Cove मध्येच चालते. Mac वर Apple चे पॅकेज मिळवण्यासाठी `pip install apple-fm-sdk` चालवा.

साध्या शब्दांत अधिक एरर्स: [काही बिघडल्यास](troubleshooting.md).

# Apple का Python पैकेज (apple_fm_sdk)

`apple_fm_sdk` Apple के ऑन-डिवाइस मॉडल, यानी Apple Intelligence के पीछे काम करने वाले मॉडल, के लिए Apple का आधिकारिक Python पैकेज है। Mac पर आप इसे `pip install apple-fm-sdk` से इंस्टॉल करते हैं। iPhone और iPad पर यह केवल Cove में चलता है। यह पहले से शामिल है, इसलिए `import apple_fm_sdk` बिना कुछ इंस्टॉल किए काम करता है, और Mac पर लिखी गई आपकी स्क्रिप्ट Cove में बिना किसी बदलाव के चलती है।

यह [`cove.ai.local`](reference/ai.md#ai.local.generate) वाले ही मॉडल का उपयोग करता है। एक त्वरित प्रश्न के लिए, `cove.ai.local.generate` छोटा है, और यह Python, Node और टर्मिनल में काम करता है। बातचीत, लिखते समय दिखाई देने वाले उत्तर, मॉडल द्वारा कॉल किए जा सकने वाले टूल्स, टाइप्ड उत्तर और Mac के साथ साझा किए जाने वाले कोड के लिए `apple_fm_sdk` का उपयोग करें।

## आपको क्या चाहिए

- iOS 26 या बाद का संस्करण, ऐसे iPhone या iPad पर जो Apple Intelligence को सपोर्ट करता हो।
- Settings › Apple Intelligence & Siri में Apple Intelligence चालू हो, और मॉडल डाउनलोड हो। चालू करने पर डाउनलोड शुरू हो जाता है।
- एक वास्तविक डिवाइस। सिम्युलेटर में यह मॉडल नहीं होता है।
- `token_count` के लिए iOS 26.4 या बाद का संस्करण आवश्यक है।

कोई अनुमति नहीं मांगी जाती। सब कुछ डिवाइस पर, ऑफ़लाइन और मुफ़्त चलता है।

Cove में दो Python हैं, और दोनों में यह पैकेज है। दोनों में आपका कोड एक जैसा रहता है:

- टर्मिनल में `python3` और एडिटर का Run बटन, Cove Python (ऐप के अंदर CPython 3.14) का उपयोग करते हैं। इसमें Apple का अपना पैकेज बिना किसी बदलाव के है।
- `python3-linux` Cove के Linux में Debian का Python है। इसमें पैकेज की Cove की कॉपी है, जिसमें वही नाम, तर्क, परिणाम और त्रुटियां हैं। कुछ चीज़ें अलग हैं: [Mac से अंतर](#differences-from-the-mac) देखें।

## एक प्रश्न और एक उत्तर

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

Apple के पैकेज की तरह `respond`, `stream_response` और टूल का `call` `async` हैं। इन्हें `asyncio.run` के साथ चलाएं।

मॉडल के लिखने का तरीका बदलने के लिए, विकल्प पास करें:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` एक उपयोग का मामला (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) या कम सख्त गाइडलाइन (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) चुनता है। `fm.LanguageModelSession(model=model)` के साथ सेशन को मॉडल दें।

## लिखते समय उत्तर दिखाएं

`stream_response` मॉडल के लिखते समय ही उत्तर देता है। प्रत्येक मान अब तक का पूरा उत्तर होता है, न कि केवल नया भाग:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

स्ट्रीमिंग केवल टेक्स्ट देती है। रोकने के लिए Ctrl+C दबाएं: ऐप में भी मॉडल रुक जाता है।

## @generable के साथ टाइप्ड उत्तर

उत्तर को एक क्लास के रूप में परिभाषित करें, और मॉडल उसे भर देता है। `fm.guide` बताता है कि प्रत्येक फ़ील्ड क्या है और उसके मानों को सीमित करता है:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` और `regex` भी लेता है। बिना क्लास के, `schema=` (एक `fm.GenerationSchema`) या `json_schema=` (एक dict) पास करें। फिर आपको एक `fm.GeneratedContent` मिलता है; `content.value(str, for_property="name")` से फ़ील्ड पढ़ें।

## मॉडल द्वारा कॉल किए जा सकने वाले टूल्स

टूल आपकी स्क्रिप्ट में एक फ़ंक्शन है जिसे मॉडल उत्तर देते समय उन चीज़ों के लिए कॉल करता है जो वह नहीं जान सकता:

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

यदि `call` कोई अपवाद (exception) उठाता है, तो मॉडल को "Tool error: " और संदेश मिलता है, और वह आगे बढ़ता है।

## एक बातचीत

एक सेशन याद रखता है कि क्या कहा गया था, इसलिए अगला प्रश्न पिछले प्रश्न के आधार पर पूछा जा सकता है:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

एक सेशन एक बार में एक अनुरोध का उत्तर देता है। दूसरा अनुरोध पहले के पूरा होने तक प्रतीक्षा करता है। प्रति बातचीत एक सेशन का उपयोग करें।

## बातचीत सहेजें और बाद में जारी रखें

`session.transcript` में पूरी बातचीत होती है। इसे JSON के रूप में सहेजें, और बाद में इससे एक नया सेशन शुरू करें:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac पर सहेजा गया ट्रांसक्रिप्ट भी काम करता है, और इसका उल्टा भी।

## पूरा उदाहरण

Cove इसके साथ एक ऐसी स्क्रिप्ट देता है जिसे आप चला सकते हैं: **File › Open Examples** चुनें, `cove-sdk` फ़ोल्डर खोलें और फिर `apple_foundation_models.py` खोलें। यह एक प्रश्न पूछता है, उत्तर स्ट्रीम करता है, टाइप्ड उत्तर बनाता है, टूल कॉल करता है और बातचीत सहेजता है। [उदाहरण](examples.md) देखें।

## Mac से अंतर

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| इंस्टॉल | पहले से शामिल | पहले से शामिल। `pip install apple-fm-sdk` बताता है कि यह पहले से इंस्टॉल है | `pip install apple-fm-sdk`, जो Apple की Swift लाइब्रेरी बिल्ड करता है |
| इमेज (`fm.ImageAttachment`) | iOS 27 पर काम करती हैं | `fm.ImagePromptError` (जो एक `NotImplementedError` भी है) देता है जो `python3` का उपयोग करने को कहता है | macOS 27 पर काम करती हैं |
| `model.variant` | iOS 27 पर | हमेशा `None` | Apple के दस्तावेज़ों के अनुसार |
| `token_count` | iOS 26.4 या बाद का संस्करण | iOS 26.4 या बाद का संस्करण | Apple के दस्तावेज़ों के अनुसार |
| बाकी सब कुछ | काम करता है | काम करता है | काम करता है |

"बाकी सब कुछ" का अर्थ है: `is_available`, `context_size` और `token_count` के साथ `SystemLanguageModel`; `respond` (टेक्स्ट, `generating=`, `schema=`, `json_schema=`, `options=`) और `stream_response` के साथ `LanguageModelSession`; ट्रांसक्रिप्ट; टूल्स; `@fm.generable` और `fm.guide`; और प्रत्येक एरर क्लास। जो कुछ Cove नहीं कर सकता, वह ऐसा कहने वाली त्रुटि देता है। यह कभी काम करने का दिखावा नहीं करता।

`python3-linux` में, ऐप ऐसे सेशन को बंद कर देता है जिसका उपयोग 10 मिनट से किसी ने नहीं किया है, और एक समय में अधिकतम 16 सेशन खुले रह सकते हैं। Cove के बाहर Cove की कॉपी इम्पोर्ट करने पर `ImportError` आता है और Mac पर `pip install apple-fm-sdk` करने को कहा जाता है।

## त्रुटियां

दोनों Python में त्रुटियां Apple की ही हैं। ये सभी `fm.FoundationModelsError` हैं; मॉडल के उत्तर देते समय होने वाली त्रुटियां `fm.GenerationError` भी हैं:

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

अन्य त्रुटियां: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` और `fm.InvalidGenerationSchemaError`।

एक सेशन `model.context_size` टोकन रखता है। `await model.token_count(prompt)` बताता है कि एक प्रॉम्प्ट कितने टोकन लेता है। यह `instructions=`, एक स्कीमा, टूल्स की सूची या ट्रांसक्रिप्ट को भी गिनता है।

## Node और टर्मिनल से

`apple_fm_sdk` केवल Python के लिए है। Node और `cove call` को उन्हीं सेशन विधियों से समान सुविधाएं मिलती हैं जिन पर Cove की कॉपी बनी है: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) और [close](reference/ai.md#ai.local.session.close), तथा टोकन के लिए [ai.local.countTokens](reference/ai.md#ai.local.countTokens)। [ai.local.getStatus](reference/ai.md#ai.local.getStatus) `contextSize` भी देता है।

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

एक प्रश्न के लिए, [ai.local.generate](reference/ai.md#ai.local.generate) अधिक सरल है।

## जब कुछ गलत हो जाए

- **`is_available()` `(False, reason)` लौटाता है।** `APPLE_INTELLIGENCE_NOT_ENABLED`: Settings › Apple Intelligence & Siri में Apple Intelligence चालू करें। `MODEL_NOT_READY`: मॉडल अभी भी डाउनलोड हो रहा है; डिवाइस को Wi-Fi और पावर पर रखें, और बाद में फिर से प्रयास करें। `DEVICE_NOT_ELIGIBLE`: यह डिवाइस मॉडल नहीं चला सकता, या iOS 26 से पुराना है।
- **सिम्युलेटर में।** सिम्युलेटर में मॉडल नहीं होता है। वास्तविक iPhone या iPad का उपयोग करें।
- **`token_count` विफल होता है।** इसके लिए iOS 26.4 या बाद का संस्करण आवश्यक है। iOS अपडेट करें।
- **`python3-linux` में `ImagePromptError`।** स्क्रिप्ट को `python3` से चलाएं, जो iOS 27 पर इमेज लेता है।
- **Mac पर `ImportError`।** Cove की कॉपी केवल Cove में काम करती है। Mac पर, Apple का पैकेज पाने के लिए `pip install apple-fm-sdk` चलाएं।

सरल शब्दों में अधिक त्रुटियां: [जब कुछ गलत हो जाए](troubleshooting.md)।

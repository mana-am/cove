# Apple નું Python પેકેજ (apple_fm_sdk)

`apple_fm_sdk` એ Apple ના ઓન-ડિવાઇસ મોડેલ—જે Apple Intelligence પાછળનું મોડેલ છે—માટેનું Apple નું સત્તાવાર Python પેકેજ છે. Mac પર તમે તેને `pip install apple-fm-sdk` વડે ઇન્સ્ટોલ કરો છો. iPhone અને iPad પર તે ફક્ત Cove માં જ ચાલે છે. તે પહેલેથી જ ઇનબિલ્ટ છે, એટલે કંઈ પણ ઇન્સ્ટોલ કર્યા વિના `import apple_fm_sdk` કામ કરે છે, અને તમે Mac પર લખેલી સ્ક્રિપ્ટ Cove માં કોઈ ફેરફાર વિના ચાલે છે.

તે [`cove.ai.local`](reference/ai.md#ai.local.generate) જેવું જ મોડેલ વાપરે છે. એક ઝડપી પ્રશ્ન માટે, `cove.ai.local.generate` વધુ ટૂંકું છે, અને તે Python, Node અને ટર્મિનલમાં કામ કરે છે. વાતચીત, લખાતાની સાથે જ દેખાતા જવાબો, મોડેલ કોલ કરી શકે તેવા ટૂલ્સ, ટાઇપ્ડ જવાબો અને Mac સાથે શેર કરી શકાય તેવા કોડ માટે `apple_fm_sdk` વાપરો.

## તમારે શું જોઈએ

- Apple Intelligence ને સપોર્ટ કરતા iPhone અથવા iPad પર iOS 26 કે તેથી નવું વર્ઝન.
- Settings › Apple Intelligence & Siri માં Apple Intelligence ચાલુ કરેલું હોય અને મોડેલ ડાઉનલોડ થયેલું હોય. તમે તેને ચાલુ કરો એટલે ડાઉનલોડ શરૂ થાય છે.
- અસલી ડિવાઇસ. સિમ્યુલેટરમાં આ મોડેલ હોતું નથી.
- `token_count` માટે iOS 26.4 કે તેથી નવું વર્ઝન જરૂરી છે.

કોઈ પરવાનગી પૂછવામાં આવતી નથી. બધું જ ડિવાઇસ પર, ઓફલાઇન અને મફત ચાલે છે.

Cove માં બે Python છે, અને બંનેમાં આ પેકેજ છે. તમારો કોડ બંનેમાં સરખો જ રહે છે:

- ટર્મિનલમાં `python3` અને એડિટરનું Run બટન Cove Python (એપમાં રહેલું CPython 3.14) વાપરે છે. તેમાં Apple નું પોતાનું પેકેજ કોઈ ફેરફાર વિના છે.
- `python3-linux` એ Cove ના Linux માં Debian નું Python છે. તેમાં Cove ની પેકેજની કોપી છે, જેમાં એ જ નામો, આર્ગ્યુમેન્ટ્સ, પરિણામો અને એરર્સ છે. થોડી બાબતો અલગ છે: જુઓ [Mac થી તફાવતો](#differences-from-the-mac).

## એક પ્રશ્ન અને એક જવાબ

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

Apple ના પેકેજની જેમ `respond`, `stream_response` અને ટૂલનું `call` `async` છે. તેમને `asyncio.run` વડે ચલાવો.

મોડેલ કેવી રીતે લખે છે તે બદલવા માટે, વિકલ્પો પાસ કરો:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` ઉપયોગનો પ્રકાર (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) અથવા થોડા હળવા ગાર્ડરેલ્સ (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) પસંદ કરે છે. `fm.LanguageModelSession(model=model)` વડે સેશનને મોડેલ આપો.

## લખાતાની સાથે જ જવાબ બતાવો

`stream_response` મોડેલ લખતું જાય તેમ જવાબ આપે છે. દરેક વેલ્યુ ફક્ત નવો ભાગ નહીં, પણ અત્યાર સુધીનો આખો જવાબ હોય છે:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

સ્ટ્રીમિંગ ફક્ત ટેક્સ્ટ આપે છે. રોકવા માટે Ctrl+C દબાવો: એપમાં પણ મોડેલ અટકી જાય છે.

## @generable સાથે ટાઇપ્ડ જવાબો

જવાબને એક ક્લાસ તરીકે વર્ણવો, અને મોડેલ તેમાં વિગતો ભરી દેશે. `fm.guide` જણાવે છે કે દરેક ફીલ્ડ શું છે અને તેની વેલ્યુની મર્યાદા નક્કી કરે છે:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` માં `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` અને `regex` પણ લઈ શકાય છે. ક્લાસ વિના, `schema=` (`fm.GenerationSchema`) અથવા `json_schema=` (એક dict) પાસ કરો. પછી તમને `fm.GeneratedContent` મળે છે; `content.value(str, for_property="name")` વડે ફીલ્ડ વાંચો.

## મોડેલ કોલ કરી શકે તેવા ટૂલ્સ

ટૂલ એ તમારી સ્ક્રિપ્ટમાંનું એક ફંક્શન છે જેને મોડેલ જવાબ આપતી વખતે કોલ કરે છે, એવી બાબતો માટે જે તે જાણી શકતું નથી:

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

જો `call` કોઈ એક્સેપ્શન ઊભું કરે, તો મોડેલને "Tool error: " અને તે મેસેજ મળે છે, અને તે આગળ વધે છે.

## એક વાતચીત

સેશન જે કહેવામાં આવ્યું છે તે યાદ રાખે છે, જેથી આગળનો પ્રશ્ન છેલ્લા પ્રશ્નના આધારે પૂછી શકાય:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

સેશન એક સમયે એક જ વિનંતીનો જવાબ આપે છે. પહેલી વિનંતી પૂરી થાય ત્યાં સુધી બીજી વિનંતી રાહ જુએ છે. દરેક વાતચીત માટે એક સેશન વાપરો.

## વાતચીત સેવ કરો અને પછીથી ચાલુ રાખો

`session.transcript` માં આખી વાતચીત સંગ્રહિત હોય છે. તેને JSON તરીકે સેવ કરો, અને પછીથી તેમાંથી નવું સેશન શરૂ કરો:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac પર સેવ કરેલી ટ્રાન્સક્રિપ્ટ પણ કામ કરે છે, અને અહીંની Mac પર પણ કામ કરે છે.

## આખું ઉદાહરણ

Cove માં આ એક ચલાવી શકાય તેવી સ્ક્રિપ્ટ તરીકે આવે છે: **File › Open Examples** પસંદ કરો, `cove-sdk` ફોલ્ડર ખોલો અને પછી `apple_foundation_models.py` ખોલો. તે એક પ્રશ્ન પૂછે છે, જવાબ સ્ટ્રીમ કરે છે, ટાઇપ્ડ જવાબ બનાવે છે, ટૂલ કોલ કરે છે અને વાતચીત સેવ કરે છે. જુઓ [ઉદાહરણો](examples.md).

## Mac થી તફાવતો

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| ઇન્સ્ટોલ | ઇનબિલ્ટ | ઇનબિલ્ટ. `pip install apple-fm-sdk` કહે છે કે તે પહેલેથી જ ઇન્સ્ટોલ છે | `pip install apple-fm-sdk`, જે Apple ની Swift લાઇબ્રેરી બિલ્ડ કરે છે |
| ઇમેજીસ (`fm.ImageAttachment`) | iOS 27 પર કામ કરે છે | `fm.ImagePromptError` (જે `NotImplementedError` પણ છે) આપે છે અને `python3` વાપરવા કહે છે | macOS 27 પર કામ કરે છે |
| `model.variant` | iOS 27 પર | હંમેશા `None` | Apple ના ડોક્સ મુજબ |
| `token_count` | iOS 26.4 કે તેથી નવું | iOS 26.4 કે તેથી નવું | Apple ના ડોક્સ મુજબ |
| બાકી બધું | કામ કરે છે | કામ કરે છે | કામ કરે છે |

"બાકી બધું" નો અર્થ છે: `is_available`, `context_size` અને `token_count` સાથે `SystemLanguageModel`; `respond` (ટેક્સ્ટ, `generating=`, `schema=`, `json_schema=`, `options=`) અને `stream_response` સાથે `LanguageModelSession`; ટ્રાન્સક્રિપ્ટ્સ; ટૂલ્સ; `@fm.generable` અને `fm.guide`; અને દરેક એરર ક્લાસ. જે વસ્તુ Cove ન કરી શકે તે માટે એવી એરર આવે છે જે તેમ સ્પષ્ટ કહે છે. તે ક્યારેય કામ કરવાનો ડોળ કરતું નથી.

`python3-linux` માં, જો કોઈ સેશન 10 મિનિટ સુધી વપરાયું ન હોય તો એપ તેને બંધ કરી દે છે, અને એક સમયે વધુમાં વધુ 16 સેશન ખુલ્લા રહી શકે છે. Cove ની બહાર Cove ની કોપી ઇમ્પોર્ટ કરવાથી `ImportError` આવે છે અને Mac પર `pip install apple-fm-sdk` કરવા કહે છે.

## એરર્સ

બંને Python માં એરર્સ Apple ની જ છે. તે બધી `fm.FoundationModelsError` છે; મોડેલ જવાબ આપતી વખતે આવતી એરર્સ `fm.GenerationError` પણ છે:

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

બાકીની એરર્સ: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` અને `fm.InvalidGenerationSchemaError`.

એક સેશન `model.context_size` ટોકન્સ રાખે છે. `await model.token_count(prompt)` જણાવે છે કે પ્રોમ્પ્ટ કેટલા ટોકન્સ લે છે. તે `instructions=`, સ્કીમા, ટૂલ્સની યાદી અથવા ટ્રાન્સક્રિપ્ટની ગણતરી પણ કરે છે.

## Node અને ટર્મિનલમાંથી

`apple_fm_sdk` ફક્ત Python માટે છે. Node અને `cove call` ને આ જ સુવિધાઓ એ સેશન મેથડ્સમાંથી મળે છે જેના પર Cove ની કોપી બનેલી છે: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) અને [close](reference/ai.md#ai.local.session.close), સાથે ટોકન્સ માટે [ai.local.countTokens](reference/ai.md#ai.local.countTokens). [ai.local.getStatus](reference/ai.md#ai.local.getStatus) `contextSize` પણ આપે છે.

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

એક પ્રશ્ન માટે, [ai.local.generate](reference/ai.md#ai.local.generate) વધુ સરળ છે.

## જ્યારે કંઈક ખોટું થાય

- **`is_available()` `(False, reason)` પરત કરે છે.** `APPLE_INTELLIGENCE_NOT_ENABLED`: Settings › Apple Intelligence & Siri માં Apple Intelligence ચાલુ કરો. `MODEL_NOT_READY`: મોડેલ હજુ ડાઉનલોડ થઈ રહ્યું છે; ડિવાઇસને Wi-Fi અને પાવર પર રાખો, અને પછીથી ફરી પ્રયાસ કરો. `DEVICE_NOT_ELIGIBLE`: આ ડિવાઇસ મોડેલ ચલાવી શકતું નથી, અથવા iOS 26 થી જૂનું છે.
- **સિમ્યુલેટરમાં.** સિમ્યુલેટરમાં મોડેલ હોતું નથી. અસલી iPhone અથવા iPad વાપરો.
- **`token_count` નિષ્ફળ જાય છે.** તેના માટે iOS 26.4 કે તેથી નવું વર્ઝન જરૂરી છે. iOS અપડેટ કરો.
- **`python3-linux` માં `ImagePromptError`.** સ્ક્રિપ્ટને `python3` વડે ચલાવો, જે iOS 27 પર ઇમેજીસ લે છે.
- **Mac પર `ImportError`.** Cove ની કોપી ફક્ત Cove માં જ કામ કરે છે. Mac પર, Apple નું પેકેજ મેળવવા માટે `pip install apple-fm-sdk` ચલાવો.

સરળ શબ્દોમાં વધુ એરર્સ: [જ્યારે કંઈક ખોટું થાય](troubleshooting.md).

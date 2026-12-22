# Apple-ի Python փաթեթը (apple_fm_sdk)

`apple_fm_sdk`-ը Apple-ի պաշտոնական Python փաթեթն է սարքի վրա աշխատող մոդելի համար, որը ընկած է Apple Intelligence-ի հիմքում։ Mac-ում այն տեղադրում եք `pip install apple-fm-sdk` հրամանով։ Cove-ը միակ տեղն է, որտեղ այն աշխատում է iPhone-ում և iPad-ում։ Այն ներկառուցված է, ուստի `import apple_fm_sdk`-ը աշխատում է առանց որևէ բան տեղադրելու, իսկ Mac-ում գրած սկրիպտը Cove-ում աշխատում է անփոփոխ։

Այն օգտագործում է նույն մոդելը, ինչ [`cove.ai.local`](reference/ai.md#ai.local.generate)-ը։ Մեկ արագ հարցի համար `cove.ai.local.generate`-ը ավելի կարճ է և աշխատում է Python-ում, Node-ում և տերմինալում։ Օգտագործեք `apple_fm_sdk`-ը զրույցների, գրվելուն զուգահեռ հայտնվող պատասխանների, մոդելի կողմից կանչվող գործիքների, տիպավորված պատասխանների և Mac-ի հետ կիսվող կոդի համար։

## Ինչ է անհրաժեշտ

- iOS 26 կամ ավելի նոր տարբերակ՝ Apple Intelligence-ն աջակցող iPhone-ի կամ iPad-ի վրա։
- Apple Intelligence-ը միացված է Կարգավորումներ › Apple Intelligence և Siri բաժնում, և մոդելը ներբեռնված է։ Ներբեռնումը սկսվում է այն միացնելիս։
- Իրական սարք։ Սիմուլյատորը մոդելը չունի։
- `token_count`-ի համար անհրաժեշտ է iOS 26.4 կամ ավելի նոր տարբերակ։

Ոչ մի թույլտվություն չի հարցվում։ Ամեն ինչ աշխատում է սարքի վրա՝ անցանց և անվճար։

Cove-ն ունի երկու Python, և երկուսն էլ ունեն փաթեթը։ Ձեր կոդը նույնն է երկուսում էլ.

- `python3`-ը տերմինալում և խմբագրիչի Գործարկել կոճակը օգտագործում են Cove Python-ը (CPython 3.14՝ հավելվածի ներսում)։ Այն ունի Apple-ի սեփական փաթեթը՝ անփոփոխ։
- `python3-linux`-ը Debian-ի Python-ն է Cove-ի Linux-ում։ Այն ունի փաթեթի Cove-ի պատճենը՝ նույն անուններով, արգումենտներով, արդյունքներով և սխալներով։ Մի քանի բան տարբերվում է. տես [Տարբերությունները Mac-ից](#differences-from-the-mac)։

## Հարց և պատասխան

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

`respond`-ը, `stream_response`-ը և գործիքի `call`-ը `async` են, ինչպես Apple-ի փաթեթում։ Գործարկեք դրանք `asyncio.run`-ով։

Մոդելի գրելու ոճը փոխելու համար փոխանցեք ընտրանքներ.

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)`-ը ընտրում է կիրառման դեպք (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) կամ ավելի թույլ սահմանափակումներ (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`)։ Փոխանցեք մոդելը սեսիային `fm.LanguageModelSession(model=model)`-ով։

## Ցուցադրել պատասխանը գրվելուն զուգահեռ

`stream_response`-ը տալիս է պատասխանը, մինչ մոդելը գրում է այն։ Յուրաքանչյուր արժեք մինչ այդ պահը գրված ամբողջ պատասխանն է, ոչ թե միայն նոր մասը.

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Հոսքային փոխանցումը տալիս է միայն տեքստ։ Դադարեցնելու համար սեղմեք Ctrl+C. մոդելը կանգ է առնում նաև հավելվածում։

## Տիպավորված պատասխաններ @generable-ով

Նկարագրեք պատասխանը որպես դաս, և մոդելը կլրացնի այն։ `fm.guide`-ը նշում է, թե ինչ է յուրաքանչյուր դաշտը և սահմանափակում է դրա արժեքները.

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide`-ը նաև ընդունում է `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` և `regex`։ Առանց դասի փոխանցեք `schema=` (`fm.GenerationSchema`) կամ `json_schema=` (բառարան)։ Այդ դեպքում կստանաք `fm.GeneratedContent`. դաշտը կարդացեք `content.value(str, for_property="name")`-ով։

## Գործիքներ, որոնք մոդելը կարող է կանչել

Գործիքը ձեր սկրիպտում եղած ֆունկցիա է, որը մոդելը կանչում է պատասխանելիս՝ այն բաների համար, որոնք չի կարող իմանալ.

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

Եթե `call`-ը բացառություն է առաջացնում, մոդելը ստանում է «Tool error: » և հաղորդագրությունը ու շարունակում է։

## Զրույց

Սեսիան հիշում է ասվածը, ուստի հաջորդ հարցը կարող է հենվել նախորդի վրա.

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Սեսիան պատասխանում է մեկ հարցման՝ միաժամանակ։ Երկրորդ հարցումը սպասում է, մինչև առաջինն ավարտվի։ Օգտագործեք մեկ սեսիա՝ մեկ զրույցի համար։

## Պահպանել զրույցը և շարունակել ավելի ուշ

`session.transcript`-ը պահում է ամբողջ զրույցը։ Պահպանեք այն որպես JSON և ավելի ուշ սկսեք նոր սեսիա դրանից.

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac-ում պահպանված սղագրությունը նույնպես աշխատում է, և հակառակը։

## Ամբողջ օրինակը

Cove-ի հետ գալիս է սկրիպտ, որը կարող եք գործարկել. ընտրեք **File › Open Examples**, բացեք `cove-sdk` պանակը և այնուհետև `apple_foundation_models.py`-ը։ Այն հարց է տալիս, հոսքով ցույց է տալիս պատասխանը, ստեղծում է տիպավորված պատասխան, կանչում է գործիք և պահպանում է զրույցը։ Տես [Օրինակներ](examples.md)։

## Տարբերությունները Mac-ից

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Տեղադրում | Ներկառուցված | Ներկառուցված։ `pip install apple-fm-sdk`-ը ասում է, որ արդեն տեղադրված է | `pip install apple-fm-sdk`, որը կառուցում է Apple-ի Swift գրադարանը |
| Նկարներ (`fm.ImageAttachment`) | Աշխատում են iOS 27-ում | Առաջացնում են `fm.ImagePromptError` (նաև `NotImplementedError`), որն ասում է օգտագործել `python3` | Աշխատում են macOS 27-ում |
| `model.variant` | iOS 27-ում | Միշտ `None` | Ինչպես Apple-ի փաստաթղթերում |
| `token_count` | iOS 26.4 կամ ավելի նոր | iOS 26.4 կամ ավելի նոր | Ինչպես Apple-ի փաստաթղթերում |
| Մնացած ամեն ինչ | Աշխատում է | Աշխատում է | Աշխատում է |

«Մնացած ամեն ինչ» նշանակում է. `SystemLanguageModel`-ը՝ `is_available`, `context_size` և `token_count`-ով, `LanguageModelSession`-ը՝ `respond` (տեքստ, `generating=`, `schema=`, `json_schema=`, `options=`) և `stream_response`-ով, սղագրություններ, գործիքներ, `@fm.generable` և `fm.guide`, և բոլոր սխալների դասերը։ Այն, ինչ Cove-ը չի կարող անել, առաջացնում է սխալ, որն ասում է դրա մասին։ Այն երբեք չի ձևացնում, թե աշխատում է։

`python3-linux`-ում հավելվածը փակում է սեսիան, որը ոչ ոք չի օգտագործել 10 րոպե, և միաժամանակ կարող է բաց լինել առավելագույնը 16 սեսիա։ Cove-ի պատճենը Cove-ից դուրս ներմուծելը առաջացնում է `ImportError` և ասում է Mac-ում գործարկել `pip install apple-fm-sdk`։

## Սխալներ

Սխալները Apple-ինն են՝ երկու Python-ներում էլ։ Բոլորը `fm.FoundationModelsError` են, իսկ մոդելի պատասխանելիս առաջացող սխալները նաև `fm.GenerationError` են.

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

Մյուսներն են՝ `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` և `fm.InvalidGenerationSchemaError`։

Սեսիան պահում է `model.context_size` թոքեն։ `await model.token_count(prompt)`-ը ցույց է տալիս, թե քանի թոքեն է զբաղեցնում հարցումը։ Այն հաշվում է նաև `instructions=`-ը, սխեման, գործիքների ցանկը կամ սղագրությունը։

## Node-ից և տերմինալից

`apple_fm_sdk`-ը միայն Python-ի համար է։ Node-ը և `cove call`-ը ստանում են նույն հնարավորությունները սեսիայի մեթոդներից, որոնց վրա կառուցված է Cove-ի պատճենը. [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) և [close](reference/ai.md#ai.local.session.close)՝ թոքենների համար [ai.local.countTokens](reference/ai.md#ai.local.countTokens)-ով։ [ai.local.getStatus](reference/ai.md#ai.local.getStatus)-ը նաև տալիս է `contextSize`։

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

Մեկ հարցի համար [ai.local.generate](reference/ai.md#ai.local.generate)-ն ավելի պարզ է։

## Երբ ինչ-որ բան այն չէ

- **`is_available()`-ը վերադարձնում է `(False, reason)`։** `APPLE_INTELLIGENCE_NOT_ENABLED`. միացրեք Apple Intelligence-ը Կարգավորումներ › Apple Intelligence և Siri բաժնում։ `MODEL_NOT_READY`. մոդելը դեռ ներբեռնվում է. թողեք սարքը միացված Wi-Fi-ին և հոսանքին և փորձեք ավելի ուշ։ `DEVICE_NOT_ELIGIBLE`. այս սարքը չի կարող գործարկել մոդելը, կամ iOS-ը 26-ից հին է։
- **Սիմուլյատորում։** Սիմուլյատորը մոդելը չունի։ Օգտագործեք իրական iPhone կամ iPad։
- **`token_count`-ը չի աշխատում։** Անհրաժեշտ է iOS 26.4 կամ ավելի նոր տարբերակ։ Թարմացրեք iOS-ը։
- **`ImagePromptError` `python3-linux`-ում։** Գործարկեք սկրիպտը `python3`-ով, որն ընդունում է նկարներ iOS 27-ում։
- **`ImportError` Mac-ում։** Cove-ի պատճենն աշխատում է միայն Cove-ում։ Mac-ում գործարկեք `pip install apple-fm-sdk`՝ Apple-ի փաթեթը ստանալու համար։

Ավելի շատ սխալներ պարզ բառերով. [Երբ ինչ-որ բան այն չէ](troubleshooting.md)։

# Apple-ის Python პაკეტი (apple_fm_sdk)

`apple_fm_sdk` არის Apple-ის ოფიციალური Python პაკეტი მისი მოწყობილობაზე გაშვებული მოდელისთვის — იმ მოდელისთვის, რომელიც Apple Intelligence-ს უდევს საფუძვლად. Mac-ზე მას `pip install apple-fm-sdk`-ით აყენებთ. Cove ერთადერთი ადგილია, სადაც ის iPhone-სა და iPad-ზე მუშაობს. პაკეტი ჩაშენებულია, ამიტომ `import apple_fm_sdk` დაყენების გარეშე მუშაობს, ხოლო Mac-ზე დაწერილი სკრიპტი Cove-ში უცვლელად ეშვება.

ის იმავე მოდელს იყენებს, რასაც [`cove.ai.local`](reference/ai.md#ai.local.generate). ერთი სწრაფი კითხვისთვის `cove.ai.local.generate` უფრო მოკლეა და მუშაობს Python-ში, Node-სა და ტერმინალში. გამოიყენეთ `apple_fm_sdk` საუბრებისთვის, პასუხებისთვის, რომლებიც წერის პროცესშივე ჩნდება, ხელსაწყოებისთვის, რომელთა გამოძახებაც მოდელს შეუძლია, ტიპიზებული პასუხებისთვის და იმ კოდისთვის, რომელსაც Mac-თან იზიარებთ.

## რა გჭირდებათ

- iOS 26 ან უფრო ახალი ვერსია iPhone-ზე ან iPad-ზე, რომელსაც Apple Intelligence-ის მხარდაჭერა აქვს.
- ჩართული Apple Intelligence პარამეტრებში: Settings › Apple Intelligence & Siri, და ჩამოტვირთული მოდელი. ჩამოტვირთვა ჩართვისთანავე იწყება.
- რეალური მოწყობილობა. სიმულატორს ეს მოდელი არ აქვს.
- `token_count`-ს სჭირდება iOS 26.4 ან უფრო ახალი ვერსია.

არანაირი ნებართვა არ მოითხოვება. ყველაფერი მოწყობილობაზე მუშაობს, ოფლაინ და უფასოდ.

Cove-ს ორი Python აქვს და ორივეშია ეს პაკეტი. თქვენი კოდი ორივეში ერთნაირია:

- `python3` ტერმინალში და რედაქტორის Run ღილაკი იყენებს Cove Python-ს (CPython 3.14 აპის შიგნით). მასში Apple-ის საკუთარი პაკეტია, უცვლელი სახით.
- `python3-linux` არის Debian-ის Python Cove-ის Linux-ში. მასში პაკეტის Cove-ის ასლია, იგივე სახელებით, არგუმენტებით, შედეგებითა და შეცდომებით. რამდენიმე დეტალი განსხვავდება: იხილეთ [განსხვავებები Mac-ისგან](#differences-from-the-mac).

## კითხვა და პასუხი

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

`respond`, `stream_response` და ხელსაწყოს `call` არის `async`, ისევე როგორც Apple-ის პაკეტში. გაუშვით ისინი `asyncio.run`-ით.

მოდელის წერის სტილის შესაცვლელად გადაეცით პარამეტრები:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` ირჩევს გამოყენების სცენარს (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) ან უფრო რბილ შეზღუდვებს (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). გადაეცით მოდელი სესიას `fm.LanguageModelSession(model=model)`-ით.

## აჩვენეთ პასუხი წერის პროცესში

`stream_response` პასუხს მაშინვე გაძლევთ, სანამ მოდელი წერს. თითოეული მნიშვნელობა არის მთლიანი პასუხი ამ მომენტამდე და არა მხოლოდ ახალი ნაწილი:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

სტრიმინგი მხოლოდ ტექსტს გაძლევთ. შესაჩერებლად დააჭირეთ Ctrl+C-ს: მოდელი აპშიც გაჩერდება.

## ტიპიზებული პასუხები @generable-ით

აღწერეთ პასუხი კლასის სახით და მოდელი მას შეავსებს. `fm.guide` განსაზღვრავს, რა არის თითოეული ველი და ზღუდავს მის მნიშვნელობებს:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` ასევე იღებს `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` და `regex` პარამეტრებს. კლასის გარეშე გადაეცით `schema=` (`fm.GenerationSchema`) ან `json_schema=` (dict). ამ შემთხვევაში მიიღებთ `fm.GeneratedContent`-ს; ველი წაიკითხეთ `content.value(str, for_property="name")`-ით.

## ხელსაწყოები, რომელთა გამოძახებაც მოდელს შეუძლია

ხელსაწყო არის ფუნქცია თქვენს სკრიპტში, რომელსაც მოდელი პასუხის გაცემისას იძახებს იმ ინფორმაციისთვის, რაც თვითონ არ იცის:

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

თუ `call` გამონაკლისს გამოიწვევს, მოდელი მიიღებს "Tool error: "-ს და შეტყობინებას, შემდეგ კი მუშაობას გააგრძელებს.

## საუბარი

სესია იმახსოვრებს ნათქვამს, ამიტომ შემდეგი კითხვა წინა პასუხს შეიძლება დაეყრდნოს:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

სესია ერთდროულად ერთ მოთხოვნას პასუხობს. მეორე მოთხოვნა იცდის, სანამ პირველი არ დასრულდება. გამოიყენეთ თითო სესია თითო საუბრისთვის.

## საუბრის შენახვა და მოგვიანებით გაგრძელება

`session.transcript` ინახავს მთელ საუბარს. შეინახეთ ის JSON-ის სახით და მოგვიანებით მისგან ახალი სესია დაიწყეთ:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac-ზე შენახული ტრანსკრიპტიც მუშაობს და პირიქითაც.

## სრული მაგალითი

Cove-ს ეს სკრიპტი გამზადებული მოჰყვება: აირჩიეთ **File › Open Examples**, გახსენით `cove-sdk` საქაღალდე და შემდეგ `apple_foundation_models.py`. ის სვამს კითხვას, სტრიმავს პასუხს, ქმნის ტიპიზებულ პასუხს, იძახებს ხელსაწყოს და ინახავს საუბარს. იხილეთ [მაგალითები](examples.md).

## განსხვავებები Mac-ისგან

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| დაყენება | ჩაშენებული | ჩაშენებული. `pip install apple-fm-sdk` ამბობს, რომ უკვე დაყენებულია | `pip install apple-fm-sdk`, რომელიც აწყობს Apple-ის Swift ბიბლიოთეკას |
| სურათები (`fm.ImageAttachment`) | მუშაობს iOS 27-ზე | იწვევს `fm.ImagePromptError`-ს (ასევე `NotImplementedError`-ს), რომელიც გირჩევთ `python3`-ის გამოყენებას | მუშაობს macOS 27-ზე |
| `model.variant` | iOS 27-ზე | ყოველთვის `None` | როგორც Apple-ის დოკუმენტაციაშია |
| `token_count` | iOS 26.4 ან უფრო ახალი | iOS 26.4 ან უფრო ახალი | როგორც Apple-ის დოკუმენტაციაშია |
| ყველაფერი დანარჩენი | მუშაობს | მუშაობს | მუშაობს |

„ყველაფერი დანარჩენი“ ნიშნავს: `SystemLanguageModel` (`is_available`, `context_size` და `token_count`); `LanguageModelSession` (`respond` — ტექსტი, `generating=`, `schema=`, `json_schema=`, `options=` — და `stream_response`); ტრანსკრიპტები; ხელსაწყოები; `@fm.generable` და `fm.guide`; და ყველა შეცდომის კლასი. ის, რასაც Cove ვერ აკეთებს, იწვევს შეცდომას, რომელიც ამას პირდაპირ ამბობს. ის არასდროს იტყუება, თითქოს მუშაობს.

`python3-linux`-ში აპი ხურავს სესიას, რომელსაც 10 წუთის განმავლობაში არავინ იყენებს, და ერთდროულად მაქსიმუმ 16 სესია შეიძლება იყოს გახსნილი. Cove-ის ასლის იმპორტი Cove-ის გარეთ იწვევს `ImportError`-ს და გეუბნებათ, რომ Mac-ზე `pip install apple-fm-sdk` გაუშვათ.

## შეცდომები

შეცდომები Apple-ისაა ორივე Python-ში. ყველა მათგანი არის `fm.FoundationModelsError`; მოდელის პასუხის გაცემისას მომხდარი შეცდომები ასევე არის `fm.GenerationError`:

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

დანარჩენი შეცდომებია: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` და `fm.InvalidGenerationSchemaError`.

სესია იტევს `model.context_size` ტოკენს. `await model.token_count(prompt)` გიჩვენებთ, რამდენ ტოკენს იკავებს პრომპტი. ის ასევე ითვლის `instructions=`-ს, სქემას, ხელსაწყოების სიას ან ტრანსკრიპტს.

## Node-დან და ტერმინალიდან

`apple_fm_sdk` მხოლოდ Python-ისთვისაა. Node და `cove call` იმავე ფუნქციებს იღებენ სესიის მეთოდებიდან, რომლებზეც Cove-ის ასლია აგებული: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) და [close](reference/ai.md#ai.local.session.close), ხოლო ტოკენებისთვის — [ai.local.countTokens](reference/ai.md#ai.local.countTokens). [ai.local.getStatus](reference/ai.md#ai.local.getStatus) ასევე გაძლევთ `contextSize`-ს.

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

ერთი კითხვისთვის [ai.local.generate](reference/ai.md#ai.local.generate) უფრო მარტივია.

## როცა რაღაც არ მუშაობს

- **`is_available()` აბრუნებს `(False, reason)`-ს.** `APPLE_INTELLIGENCE_NOT_ENABLED`: ჩართეთ Apple Intelligence პარამეტრებში (Settings › Apple Intelligence & Siri). `MODEL_NOT_READY`: მოდელი ჯერ კიდევ იტვირთება; შეაერთეთ მოწყობილობა Wi-Fi-სა და კვებაზე და სცადეთ მოგვიანებით. `DEVICE_NOT_ELIGIBLE`: ამ მოწყობილობას მოდელის გაშვება არ შეუძლია, ან iOS 26-ზე ძველია.
- **სიმულატორში.** სიმულატორს მოდელი არ აქვს. გამოიყენეთ რეალური iPhone ან iPad.
- **`token_count` ვერ მუშაობს.** მას სჭირდება iOS 26.4 ან უფრო ახალი ვერსია. განაახლეთ iOS.
- **`ImagePromptError` `python3-linux`-ში.** გაუშვით სკრიპტი `python3`-ით, რომელიც iOS 27-ზე სურათებს იღებს.
- **`ImportError` Mac-ზე.** Cove-ის ასლი მხოლოდ Cove-ში მუშაობს. Mac-ზე Apple-ის პაკეტის დასაყენებლად გაუშვით `pip install apple-fm-sdk`.

მეტი შეცდომა მარტივი ენით: [როცა რაღაც არ მუშაობს](troubleshooting.md).

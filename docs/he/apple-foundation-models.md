# חבילת ה-Python של Apple (`apple_fm_sdk`)

`apple_fm_sdk` היא חבילת ה-Python הרשמית של Apple למודל שעל המכשיר, המודל שמאחורי Apple Intelligence. ב-Mac מתקינים אותה עם `pip install apple-fm-sdk`. Cove היא המקום היחיד שבו היא רצה ב-iPhone וב-iPad. היא מובנית בפנים, כך ש-`import apple_fm_sdk` עובד בלי להתקין כלום, וסקריפט שכתבתם ב-Mac רץ ב-Cove בלי שינויים.

היא משתמשת באותו מודל כמו [`cove.ai.local`](reference/ai.md#ai.local.generate). לשאלה מהירה אחת, `cove.ai.local.generate` קצר יותר, והוא עובד ב-Python, ב-Node ובטרמינל. השתמשו ב-`apple_fm_sdk` לשיחות, לתשובות שמופיעות תוך כדי כתיבה, לכלים שהמודל יכול להפעיל, לתשובות מוקלדות (typed) ולקוד שאתם משתפים עם Mac.

## מה צריך

- iOS 26 ומעלה, ב-iPhone או ב-iPad שתומכים ב-Apple Intelligence.
- Apple Intelligence מופעל בהגדרות › Apple Intelligence ו-Siri, והמודל הורד. ההורדה מתחילה כשמפעילים אותו.
- מכשיר אמיתי. לסימולטור אין את המודל.
- `token_count` דורש iOS 26.4 ומעלה.

לא תתבקש שום הרשאה. הכול רץ על המכשיר, אופליין ובחינם.

ל-Cove יש שתי סביבות Python, ובשתיהן החבילה קיימת. הקוד שלכם זהה בשתיהן:

- `python3` בטרמינל, וכפתור ה-Run בעורך, משתמשים ב-Cove Python (CPython 3.14 בתוך האפליקציה). יש בו את החבילה של Apple עצמה, ללא שינוי.
- `python3-linux` היא ה-Python של Debian ב-Linux של Cove. יש בה את העותק של Cove לחבילה, עם אותם שמות, ארגומנטים, תוצאות ושגיאות. כמה דברים שונים: ראו [הבדלים מה-Mac](#differences-from-the-mac).

## שאלה ותשובה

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

`respond`, `stream_response` ו-`call` של כלי הם `async`, כמו בחבילה של Apple. הריצו אותם עם `asyncio.run`.

כדי לשנות את אופן הכתיבה של המודל, העבירו אפשרויות:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` בוחר תרחיש שימוש (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) או גבולות בטיחות גמישים יותר (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). העבירו את המודל לסשן עם `fm.LanguageModelSession(model=model)`.

## הצגת התשובה תוך כדי כתיבה

`stream_response` מחזיר את התשובה בזמן שהמודל כותב אותה. כל ערך הוא התשובה המלאה עד כה, לא רק החלק החדש:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

הזרמה מחזירה טקסט בלבד. לחצו Ctrl+C כדי לעצור: המודל עוצר גם באפליקציה.

## תשובות מוקלדות עם @generable

תארו את התשובה כמחלקה (class), והמודל ממלא אותה. `fm.guide` מגדיר מה כל שדה מייצג ומגביל את ערכיו:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` מקבל גם `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` ו-`regex`. בלי מחלקה, העבירו `schema=` (`fm.GenerationSchema`) או `json_schema=` (dict). תקבלו `fm.GeneratedContent`; קראו שדה עם `content.value(str, for_property="name")`.

## כלים שהמודל יכול להפעיל

כלי הוא פונקציה בסקריפט שלכם שהמודל קורא לה בזמן שהוא עונה, עבור דברים שהוא לא יכול לדעת:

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

אם `call` זורק חריגה (exception), המודל מקבל "Tool error: " ואת ההודעה, וממשיך הלאה.

## שיחה

סשן זוכר מה נאמר, כך שהשאלה הבאה יכולה להתבסס על הקודמת:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

סשן עונה על בקשה אחת בכל פעם. בקשה שנייה מחכה עד שהראשונה תסתיים. השתמשו בסשן נפרד לכל שיחה.

## שמירת שיחה והמשכה מאוחר יותר

`session.transcript` מחזיק את כל השיחה. שמרו אותו כ-JSON, והתחילו ממנו סשן חדש מאוחר יותר:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

תמליל (transcript) שנשמר ב-Mac עובד גם הוא, ולהפך.

## הדוגמה המלאה

Cove מגיע עם הדוגמה הזו כסקריפט שאפשר להריץ: בחרו **File › Open Examples**, פתחו את תיקיית `cove-sdk` ואז את `apple_foundation_models.py`. הוא שואל שאלה, מזרים תשובה, יוצר תשובה מוקלדת, מפעיל כלי ושומר את השיחה. ראו [דוגמאות](examples.md).

## הבדלים מה-Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| התקנה | מובנה | מובנה. `pip install apple-fm-sdk` אומר שכבר מותקן | `pip install apple-fm-sdk`, שבונה את ספריית ה-Swift של Apple |
| תמונות (`fm.ImageAttachment`) | עובד ב-iOS 27 | זורק `fm.ImagePromptError` (גם `NotImplementedError`) שאומר להשתמש ב-`python3` | עובד ב-macOS 27 |
| `model.variant` | ב-iOS 27 | תמיד `None` | כמו בתיעוד של Apple |
| `token_count` | iOS 26.4 ומעלה | iOS 26.4 ומעלה | כמו בתיעוד של Apple |
| כל השאר | עובד | עובד | עובד |

"כל השאר" כולל: `SystemLanguageModel` עם `is_available`, `context_size` ו-`token_count`; `LanguageModelSession` עם `respond` (טקסט, `generating=`, `schema=`, `json_schema=`, `options=`) ו-`stream_response`; תמלילים; כלים; `@fm.generable` ו-`fm.guide`; וכל מחלקות השגיאה. משהו ש-Cove לא יכול לעשות זורק שגיאה שמציינת זאת. הוא אף פעם לא מעמיד פנים שזה עובד.

ב-`python3-linux`, האפליקציה סוגרת סשן שאף אחד לא השתמש בו במשך 10 דקות, ויש לכל היותר 16 סשנים פתוחים בו-זמנית. ייבוא של העותק של Cove מחוץ ל-Cove זורק `ImportError` ואומר להריץ `pip install apple-fm-sdk` ב-Mac.

## שגיאות

השגיאות הן של Apple, בשתי סביבות ה-Python. כולן מסוג `fm.FoundationModelsError`; שגיאות בזמן שהמודל עונה הן גם `fm.GenerationError`:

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

האחרות: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` ו-`fm.InvalidGenerationSchemaError`.

סשן מחזיק `model.context_size` טוקנים. `await model.token_count(prompt)` אומר כמה טוקנים לוקח פרומפט. הוא סופר גם `instructions=`, סכמה, רשימת כלים או תמליל.

## מ-Node ומהטרמינל

`apple_fm_sdk` מיועד ל-Python בלבד. Node ו-`cove call` מקבלים את אותן יכולות משיטות הסשן שעליהן בנוי העותק של Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) ו-[close](reference/ai.md#ai.local.session.close), עם [ai.local.countTokens](reference/ai.md#ai.local.countTokens) לספירת טוקנים. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) מחזיר גם `contextSize`.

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

לשאלה אחת, [ai.local.generate](reference/ai.md#ai.local.generate) פשוט יותר.

## כשמשהו משתבש

- **`is_available()` מחזיר `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: הפעילו את Apple Intelligence בהגדרות › Apple Intelligence ו-Siri. `MODEL_NOT_READY`: המודל עדיין יורד; השאירו את המכשיר מחובר ל-Wi-Fi ולחשמל ונסו שוב מאוחר יותר. `DEVICE_NOT_ELIGIBLE`: המכשיר הזה לא יכול להריץ את המודל, או שגרסת ה-iOS ישנה מ-26.
- **בסימולטור.** לסימולטור אין את המודל. השתמשו ב-iPhone או ב-iPad אמיתיים.
- **`token_count` נכשל.** הוא דורש iOS 26.4 ומעלה. עדכנו את iOS.
- **`ImagePromptError` ב-`python3-linux`.** הריצו את הסקריפט עם `python3`, שמקבל תמונות ב-iOS 27.
- **`ImportError` ב-Mac.** העותק של Cove עובד רק בתוך Cove. ב-Mac, הריצו `pip install apple-fm-sdk` כדי לקבל את החבילה של Apple.

עוד שגיאות במילים פשוטות: [כשמשהו משתבש](troubleshooting.md).

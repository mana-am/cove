# Az Apple Python-csomagja (apple_fm_sdk)

Az `apple_fm_sdk` az Apple hivatalos Python-csomagja a készüléken futó modelljéhez, amely az Apple Intelligence alapját adja. Macen a `pip install apple-fm-sdk` paranccsal telepíthető. iPhone-on és iPaden a Cove az egyetlen hely, ahol fut. Be van építve, így az `import apple_fm_sdk` telepítés nélkül működik, a Macen írt szkript pedig változtatás nélkül fut a Cove-ban.

Ugyanazt a modellt használja, mint a [`cove.ai.local`](reference/ai.md#ai.local.generate). Egy gyors kérdéshez a `cove.ai.local.generate` rövidebb, és működik Pythonban, Node-ban és a terminálban is. Az `apple_fm_sdk` csomagot beszélgetésekhez, írás közben megjelenő válaszokhoz, a modell által hívható eszközökhöz, típusos válaszokhoz és Mac-kel megosztott kódhoz használd.

## Mire van szükséged

- iOS 26 vagy újabb, Apple Intelligence-t támogató iPhone-on vagy iPaden.
- Bekapcsolt Apple Intelligence a Beállítások › Apple Intelligence és Siri menüpontban, valamint letöltött modell. A letöltés a bekapcsoláskor indul el.
- Valódi készülék. A szimulátorban nincs benne a modell.
- A `token_count` használatához iOS 26.4 vagy újabb szükséges.

Nem kér engedélyt. Minden a készüléken fut, offline és ingyen.

A Cove-ban két Python van, és mindkettőben megvan a csomag. A kódod mindkettőben ugyanaz:

- A terminálban lévő `python3` és a szerkesztő Futtatás gombja a Cove Python-t (az appban lévő CPython 3.14-et) használja. Ebben az Apple saját csomagja található, változatlanul.
- A `python3-linux` a Debian Pythonja a Cove Linuxában. Ebben a csomag Cove-os másolata van, ugyanazokkal a nevekkel, argumentumokkal, eredményekkel és hibákkal. Néhány dolog eltér: lásd: [Eltérések a Machez képest](#differences-from-the-mac).

## Egy kérdés és egy válasz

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

A `respond`, a `stream_response` és egy eszköz `call` metódusa `async`, ahogy az Apple csomagjában is. Futtasd őket az `asyncio.run` segítségével.

Ha módosítani szeretnéd, hogyan ír a modell, adj át opciókat:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

Az `fm.SystemLanguageModel(use_case=..., guardrails=...)` használati esetet (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) vagy lazább korlátokat (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) választ. Add át a modellt a munkamenetnek az `fm.LanguageModelSession(model=model)` hívással.

## A válasz megjelenítése írás közben

A `stream_response` írás közben adja vissza a választ. Minden érték az addigi teljes válasz, nem csak az új rész:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

A streamelés csak szöveget ad. A leállításhoz nyomd meg a Ctrl+C billentyűkombinációt: a modell az appban is leáll.

## Típusos válaszok a @generable segítségével

Írd le a választ osztályként, és a modell kitölti. Az `fm.guide` megadja, mi az egyes mezők szerepe, és korlátozza az értékeiket:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

Az `fm.guide` elfogadja még az `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` és `regex` paramétereket is. Osztály nélkül adj át `schema=` (egy `fm.GenerationSchema`) vagy `json_schema=` (egy dict) paramétert. Ekkor egy `fm.GeneratedContent` objektumot kapsz; egy mezőt a `content.value(str, for_property="name")` hívással olvashatsz ki.

## A modell által hívható eszközök

Az eszköz egy függvény a szkriptedben, amelyet a modell válaszadás közben hív meg olyan dolgokhoz, amelyeket nem tudhat:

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

Ha a `call` kivételt dob, a modell megkapja a „Tool error: ” szöveget és az üzenetet, majd folytatja.

## Beszélgetés

A munkamenet megjegyzi az elhangzottakat, így a következő kérdés építhet az előzőre:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Egy munkamenet egyszerre egy kérést válaszol meg. A második kérés megvárja, amíg az első befejeződik. Használj külön munkamenetet minden beszélgetéshez.

## Beszélgetés mentése és folytatása később

A `session.transcript` tárolja a teljes beszélgetést. Mentsd el JSON-ként, és indíts belőle új munkamenetet később:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

A Macen mentett átirat is működik, és fordítva is.

## A teljes példa

A Cove tartalmazza ezt futtatható szkriptként: válaszd a **Fájl › Példák megnyitása** menüpontot, nyisd meg a `cove-sdk` mappát, majd az `apple_foundation_models.py` fájlt. Kérdést tesz fel, streameli a választ, típusos választ készít, meghív egy eszközt, és elmenti a beszélgetést. Lásd: [Példák](examples.md).

## Eltérések a Machez képest

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Telepítés | Beépített | Beépített. A `pip install apple-fm-sdk` azt írja, hogy már telepítve van | `pip install apple-fm-sdk`, amely lefordítja az Apple Swift-könyvtárát |
| Képek (`fm.ImageAttachment`) | Működik iOS 27-en | `fm.ImagePromptError` hibát dob (egyben `NotImplementedError`), amely a `python3` használatát kéri | Működik macOS 27-en |
| `model.variant` | iOS 27-en | Mindig `None` | Ahogy az Apple dokumentációjában |
| `token_count` | iOS 26.4 vagy újabb | iOS 26.4 vagy újabb | Ahogy az Apple dokumentációjában |
| Minden más | Működik | Működik | Működik |

A „Minden más” jelentése: `SystemLanguageModel` az `is_available`, `context_size` és `token_count` metódusokkal; `LanguageModelSession` a `respond` (szöveg, `generating=`, `schema=`, `json_schema=`, `options=`) és `stream_response` metódusokkal; átiratok; eszközök; `@fm.generable` és `fm.guide`; valamint minden hiba osztály. Amit a Cove nem tud megtenni, az egy ezt jelző hibát dob. Soha nem tesz úgy, mintha működne.

A `python3-linux` környezetben az app bezárja a 10 perce nem használt munkamenetet, és egyszerre legfeljebb 16 munkamenet lehet nyitva. A Cove másolatának importálása a Cove-on kívül `ImportError` hibát dob, és azt kéri, hogy Macen futtasd a `pip install apple-fm-sdk` parancsot.

## Hibák

A hibák az Apple hibái, mindkét Pythonban. Mindegyik `fm.FoundationModelsError`; a modell válaszadása közben fellépő hibák egyben `fm.GenerationError` típusúak is:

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

A többi hiba: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` és `fm.InvalidGenerationSchemaError`.

Egy munkamenet `model.context_size` tokent tárol. Az `await model.token_count(prompt)` megmondja, hány tokent foglal egy prompt. Számolja az `instructions=`, a séma, az eszközlista vagy az átirat tokenjeit is.

## Node-ból és a terminálból

Az `apple_fm_sdk` csak Pythonhoz érhető el. A Node és a `cove call` ugyanazokat a funkciókat kapja meg azokból a munkamenet-metódusokból, amelyekre a Cove másolata épül: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) és [close](reference/ai.md#ai.local.session.close), a tokenekhez pedig az [ai.local.countTokens](reference/ai.md#ai.local.countTokens). Az [ai.local.getStatus](reference/ai.md#ai.local.getStatus) a `contextSize` értékét is megadja.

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

Egyetlen kérdéshez az [ai.local.generate](reference/ai.md#ai.local.generate) egyszerűbb.

## Ha valami nem működik

- **Az `is_available()` `(False, reason)` értéket ad vissza.** `APPLE_INTELLIGENCE_NOT_ENABLED`: kapcsold be az Apple Intelligence-t a Beállítások › Apple Intelligence és Siri menüpontban. `MODEL_NOT_READY`: a modell még töltődik le; tartsd a készüléket Wi-Fi-n és töltőn, majd próbáld meg később újra. `DEVICE_NOT_ELIGIBLE`: ez a készülék nem tudja futtatni a modellt, vagy az iOS régebbi a 26-os verziónál.
- **A szimulátorban.** A szimulátorban nincs benne a modell. Használj valódi iPhone-t vagy iPadet.
- **A `token_count` sikertelen.** iOS 26.4 vagy újabb szükséges hozzá. Frissítsd az iOS-t.
- **`ImagePromptError` a `python3-linux` környezetben.** Futtasd a szkriptet a `python3` paranccsal, amely iOS 27-en kezeli a képeket.
- **`ImportError` Macen.** A Cove másolata csak a Cove-ban működik. Macen futtasd a `pip install apple-fm-sdk` parancsot az Apple csomagjának telepítéséhez.

További hibák érthetően: [Ha valami nem működik](troubleshooting.md).

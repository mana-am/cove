# Apple Python paketas (apple_fm_sdk)

`apple_fm_sdk` yra oficialus Apple Python paketas, skirtas įrenginyje veikiančiam modeliui, kuriuo paremtas Apple Intelligence. Mac kompiuteryje jį įdiegiate su `pip install apple-fm-sdk`. Cove yra vienintelė vieta, kur jis veikia iPhone ir iPad įrenginiuose. Jis jau integruotas, todėl `import apple_fm_sdk` veikia nieko nediegiant, o Mac kompiuteryje parašytas scenarijus Cove programoje veikia be jokių pakeitimų.

Jis naudoja tą patį modelį kaip [`cove.ai.local`](reference/ai.md#ai.local.generate). Vienam greitam klausimui `cove.ai.local.generate` yra trumpesnis ir veikia Python, Node bei terminale. Naudokite `apple_fm_sdk` pokalbiams, atsakymams, kurie rodomi rašymo metu, modelio iškviečiamiems įrankiams, tipizuotiems atsakymams ir kodui, kuriuo dalijatės su Mac.

## Ko jums reikia

- iOS 26 ar naujesnės versijos iPhone arba iPad įrenginyje, palaikančiame Apple Intelligence.
- Įjungto Apple Intelligence skiltyje Nustatymai › Apple Intelligence ir Siri bei atsisiųsto modelio. Atsisiuntimas prasideda jį įjungus.
- Tikro įrenginio. Simuliatoriuje modelio nėra.
- `token_count` reikalinga iOS 26.4 ar naujesnė versija.

Jokio leidimo neprašoma. Viskas veikia įrenginyje, neprisijungus prie interneto ir nemokamai.

Cove turi dvi Python versijas, ir abiejose yra šis paketas. Jūsų kodas abiejose yra toks pat:

- `python3` terminale ir redaktoriaus mygtukas Run naudoja Cove Python (CPython 3.14 programos viduje). Jame yra nepakeistas Apple paketas.
- `python3-linux` yra Debian Python versija Cove Linux aplinkoje. Joje yra Cove paketo kopija su tais pačiais pavadinimais, argumentais, rezultatais ir klaidomis. Keli dalykai skiriasi: žr. [Skirtumai nuo Mac](#differences-from-the-mac).

## Klausimas ir atsakymas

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

`respond`, `stream_response` ir įrankio `call` yra `async`, kaip ir Apple pakete. Paleiskite juos su `asyncio.run`.

Norėdami pakeisti, kaip modelis rašo, perduokite parinktis:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` parenka naudojimo atvejį (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) arba laisvesnius apribojimus (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Perduokite modelį sesijai su `fm.LanguageModelSession(model=model)`.

## Rodyti atsakymą rašymo metu

`stream_response` grąžina atsakymą, kol modelis jį rašo. Kiekviena reikšmė yra visas iki tol parašytas atsakymas, o ne tik naujoji dalis:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Srautinis perdavimas grąžina tik tekstą. Paspauskite Ctrl+C, kad sustabdytumėte: modelis sustoja ir programoje.

## Tipizuoti atsakymai su @generable

Aprašykite atsakymą kaip klasę, ir modelis ją užpildys. `fm.guide` nurodo, ką reiškia kiekvienas laukas, ir apriboja jo reikšmes:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` taip pat priima `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` ir `regex`. Be klasės perduokite `schema=` (`fm.GenerationSchema`) arba `json_schema=` (žodyną). Tuomet gausite `fm.GeneratedContent`; lauką nuskaitykite su `content.value(str, for_property="name")`.

## Įrankiai, kuriuos modelis gali iškviesti

Įrankis yra jūsų scenarijaus funkcija, kurią modelis iškviečia atsakydamas, kai jam reikia dalykų, kurių negali žinoti:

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

Jei `call` iškelia išimtį, modelis gauna „Tool error: “ ir pranešimą bei tęsia darbą.

## Pokalbis

Sesija prisimena, kas buvo pasakyta, todėl kitas klausimas gali remtis ankstesniu:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Sesija vienu metu atsako į vieną užklausą. Antroji užklausa laukia, kol pirmoji bus baigta. Vienam pokalbiui naudokite vieną sesiją.

## Išsaugoti pokalbį ir tęsti jį vėliau

`session.transcript` saugo visą pokalbį. Išsaugokite jį kaip JSON ir vėliau pradėkite naują sesiją iš jo:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac kompiuteryje išsaugota stenograma taip pat veikia, ir atvirkščiai.

## Visas pavyzdys

Cove pateikia tai kaip scenarijų, kurį galite paleisti: pasirinkite **File › Open Examples**, atidarykite aplanką `cove-sdk` ir tada `apple_foundation_models.py`. Jis užduoda klausimą, srautiniu būdu pateikia atsakymą, sukuria tipizuotą atsakymą, iškviečia įrankį ir išsaugo pokalbį. Žr. [Pavyzdžiai](examples.md).

## Skirtumai nuo Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Diegimas | Integruota | Integruota. `pip install apple-fm-sdk` praneša, kad jau įdiegta | `pip install apple-fm-sdk`, kuris sukompiliuoja Apple Swift biblioteką |
| Vaizdai (`fm.ImageAttachment`) | Veikia iOS 27 | Iškelia `fm.ImagePromptError` (taip pat `NotImplementedError`), nurodančią naudoti `python3` | Veikia macOS 27 |
| `model.variant` | iOS 27 | Visada `None` | Kaip Apple dokumentacijoje |
| `token_count` | iOS 26.4 ar naujesnė | iOS 26.4 ar naujesnė | Kaip Apple dokumentacijoje |
| Visa kita | Veikia | Veikia | Veikia |

„Visa kita“ reiškia: `SystemLanguageModel` su `is_available`, `context_size` ir `token_count`; `LanguageModelSession` su `respond` (tekstas, `generating=`, `schema=`, `json_schema=`, `options=`) ir `stream_response`; stenogramas; įrankius; `@fm.generable` ir `fm.guide`; ir visas klaidų klases. Jei Cove ko nors negali atlikti, iškeliama tai nurodanti klaida. Ji niekada neapsimeta, kad veikia.

Naudojant `python3-linux`, programa uždaro sesiją, kurios niekas nenaudojo 10 minučių, o vienu metu gali būti atidaryta ne daugiau kaip 16 sesijų. Importavus Cove kopiją už Cove ribų, iškeliama `ImportError` ir nurodoma Mac kompiuteryje paleisti `pip install apple-fm-sdk`.

## Klaidos

Klaidos yra Apple, abiejose Python versijose. Visos jos yra `fm.FoundationModelsError`; klaidos modeliui atsakant taip pat yra `fm.GenerationError`:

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

Kitos klaidos: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` ir `fm.InvalidGenerationSchemaError`.

Sesijoje telpa `model.context_size` atpažinimo ženklų. `await model.token_count(prompt)` nurodo, kiek jų užima užklausa. Ji taip pat skaičiuoja `instructions=`, schemą, įrankių sąrašą arba stenogramą.

## Iš Node ir terminalo

`apple_fm_sdk` skirtas tik Python. Node ir `cove call` tas pačias funkcijas gauna iš sesijos metodų, kuriais paremta Cove kopija: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) ir [close](reference/ai.md#ai.local.session.close), o atpažinimo ženklams – [ai.local.countTokens](reference/ai.md#ai.local.countTokens). [ai.local.getStatus](reference/ai.md#ai.local.getStatus) taip pat pateikia `contextSize`.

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

Vienam klausimui paprasčiau naudoti [ai.local.generate](reference/ai.md#ai.local.generate).

## Kai kas nors nepavyksta

- **`is_available()` grąžina `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: įjunkite Apple Intelligence skiltyje Nustatymai › Apple Intelligence ir Siri. `MODEL_NOT_READY`: modelis vis dar atsisiunčiamas; palikite įrenginį prijungtą prie Wi-Fi ir maitinimo bei bandykite vėliau. `DEVICE_NOT_ELIGIBLE`: šis įrenginys negali paleisti modelio arba iOS versija senesnė nei 26.
- **Simuliatoriuje.** Simuliatoriuje modelio nėra. Naudokite tikrą iPhone arba iPad.
- **`token_count` nepavyksta.** Reikalinga iOS 26.4 ar naujesnė versija. Atnaujinkite iOS.
- **`ImagePromptError` naudojant `python3-linux`.** Paleiskite scenarijų su `python3`, kuris priima vaizdus iOS 27.
- **`ImportError` Mac kompiuteryje.** Cove kopija veikia tik Cove programoje. Mac kompiuteryje paleiskite `pip install apple-fm-sdk`, kad gautumėte Apple paketą.

Daugiau klaidų paprastais žodžiais: [Kai kas nors nepavyksta](troubleshooting.md).

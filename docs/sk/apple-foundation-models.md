# Balík Pythonu od Apple (apple_fm_sdk)

`apple_fm_sdk` je oficiálny balík Pythonu od Apple pre jeho lokálny model v zariadení, ktorý poháňa Apple Intelligence. Na Macu ho nainštalujete pomocou `pip install apple-fm-sdk`. Cove je jediné miesto, kde beží na iPhone a iPade. Je vstavaný priamo v aplikácii, takže `import apple_fm_sdk` funguje bez akejkoľvek inštalácie a skript napísaný na Macu spustíte v Cove bez zmien.

Používa rovnaký model ako [`cove.ai.local`](reference/ai.md#ai.local.generate). Na jednu rýchlu otázku je `cove.ai.local.generate` kratší a funguje v Pythone, Node aj v termináli. `apple_fm_sdk` použite na konverzácie, odpovede zobrazované počas písania, nástroje, ktoré môže model volať, typované odpovede a kód, ktorý zdieľate s Macom.

## Čo potrebujete

- iOS 26 alebo novší na iPhone alebo iPade s podporou Apple Intelligence.
- Zapnutú funkciu Apple Intelligence v časti Nastavenia › Apple Intelligence a Siri a stiahnutý model. Sťahovanie sa spustí po zapnutí.
- Skutočné zariadenie. Simulátor model neobsahuje.
- `token_count` vyžaduje iOS 26.4 alebo novší.

Nevyžadujú sa žiadne povolenia. Všetko beží priamo v zariadení, offline a zadarmo.

Cove má dva Pythony a balík obsahujú oba. Váš kód je v oboch rovnaký:

- `python3` v termináli a tlačidlo Spustiť v editore používajú Cove Python (CPython 3.14 priamo v aplikácii). Obsahuje vlastný balík od Apple bez zmien.
- `python3-linux` je Python z Debianu v Linuxe v Cove. Obsahuje kópiu balíka od Cove s rovnakými názvami, argumentmi, výsledkami aj chybami. Niekoľko vecí sa líši: pozrite si [Rozdiely oproti Macu](#differences-from-the-mac).

## Otázka a odpoveď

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

`respond`, `stream_response` a `call` nástroja sú `async`, rovnako ako v balíku od Apple. Spúšťajte ich pomocou `asyncio.run`.

Ak chcete zmeniť spôsob, akým model píše, odovzdajte možnosti:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` vyberie prípad použitia (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) alebo voľnejšie obmedzenia (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Model odovzdajte relácii cez `fm.LanguageModelSession(model=model)`.

## Zobrazenie odpovede počas písania

`stream_response` vracia odpoveď priebežne, ako ju model píše. Každá hodnota je celá doterajšia odpoveď, nielen nová časť:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Streamovanie vracia iba text. Stlačením Ctrl+C ho zastavíte: model sa zastaví aj v aplikácii.

## Typované odpovede s @generable

Opíšte odpoveď ako triedu a model ju vyplní. `fm.guide` určuje, čo jednotlivé polia predstavujú, a obmedzuje ich hodnoty:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` prijíma aj `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` a `regex`. Bez triedy odovzdajte `schema=` (objekt `fm.GenerationSchema`) alebo `json_schema=` (slovník). Získate `fm.GeneratedContent`; pole prečítate pomocou `content.value(str, for_property="name")`.

## Nástroje, ktoré môže model volať

Nástroj je funkcia vo vašom skripte, ktorú model zavolá počas odpovedania, keď potrebuje niečo, čo nemôže vedieť:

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

Ak `call` vyvolá výnimku, model dostane "Tool error: " so správou a pokračuje ďalej.

## Konverzácia

Relácia si pamätá, čo bolo povedané, takže ďalšia otázka môže nadväzovať na predchádzajúcu:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Relácia spracováva naraz len jednu požiadavku. Druhá požiadavka počká, kým sa prvá dokončí. Pre každú konverzáciu použite samostatnú reláciu.

## Uloženie konverzácie a neskoršie pokračovanie

`session.transcript` uchováva celú konverzáciu. Uložte ju ako JSON a neskôr z nej spustite novú reláciu:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Prepis uložený na Macu funguje tiež a platí to aj naopak.

## Celý príklad

Cove obsahuje tento príklad ako spustiteľný skript: vyberte **Súbor › Otvoriť príklady**, otvorte priečinok `cove-sdk` a potom `apple_foundation_models.py`. Položí otázku, streamuje odpoveď, vytvorí typovanú odpoveď, zavolá nástroj a uloží konverzáciu. Pozrite si [Príklady](examples.md).

## Rozdiely oproti Macu

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Inštalácia | Vstavaný | Vstavaný. `pip install apple-fm-sdk` oznámi, že už je nainštalovaný | `pip install apple-fm-sdk`, ktorý zostaví Swift knižnicu od Apple |
| Obrázky (`fm.ImageAttachment`) | Fungujú na iOS 27 | Vyvolajú `fm.ImagePromptError` (tiež `NotImplementedError`) s odporúčaním použiť `python3` | Fungujú na macOS 27 |
| `model.variant` | Na iOS 27 | Vždy `None` | Podľa dokumentácie Apple |
| `token_count` | iOS 26.4 alebo novší | iOS 26.4 alebo novší | Podľa dokumentácie Apple |
| Všetko ostatné | Funguje | Funguje | Funguje |

„Všetko ostatné“ znamená: `SystemLanguageModel` s `is_available`, `context_size` a `token_count`; `LanguageModelSession` s `respond` (text, `generating=`, `schema=`, `json_schema=`, `options=`) a `stream_response`; prepisy; nástroje; `@fm.generable` a `fm.guide`; a všetky triedy chýb. Čokoľvek, čo Cove nedokáže, vyvolá chybu, ktorá to jasne oznámi. Nikdy nepredstiera, že to funguje.

V `python3-linux` aplikácia zatvorí reláciu, ktorú nikto nepoužil 10 minút, a naraz môže byť otvorených najviac 16 relácií. Importovanie kópie z Cove mimo Cove vyvolá `ImportError` a odporučí na Macu spustiť `pip install apple-fm-sdk`.

## Chyby

Chyby sú rovnaké ako od Apple v oboch Pythonoch. Všetky dedia z `fm.FoundationModelsError`; chyby počas odpovedania modelu sú zároveň `fm.GenerationError`:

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

Ostatné chyby: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` a `fm.InvalidGenerationSchemaError`.

Relácia pojme `model.context_size` tokenov. `await model.token_count(prompt)` povie, koľko tokenov zaberie výzva. Počíta aj `instructions=`, schému, zoznam nástrojov alebo prepis.

## Z Node a terminálu

`apple_fm_sdk` je iba pre Python. Node a `cove call` získavajú rovnaké funkcie z metód relácie, na ktorých je postavená kópia v Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) a [close](reference/ai.md#ai.local.session.close), pričom na počítanie tokenov slúži [ai.local.countTokens](reference/ai.md#ai.local.countTokens). [ai.local.getStatus](reference/ai.md#ai.local.getStatus) vracia aj `contextSize`.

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

Na jednu otázku je jednoduchšie použiť [ai.local.generate](reference/ai.md#ai.local.generate).

## Keď sa niečo pokazí

- **`is_available()` vráti `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: zapnite Apple Intelligence v časti Nastavenia › Apple Intelligence a Siri. `MODEL_NOT_READY`: model sa ešte sťahuje; nechajte zariadenie pripojené k Wi-Fi a napájaniu a skúste to znova neskôr. `DEVICE_NOT_ELIGIBLE`: toto zariadenie nedokáže model spustiť alebo má iOS starší ako 26.
- **V simulátore.** Simulátor model neobsahuje. Použite skutočný iPhone alebo iPad.
- **`token_count` zlyhá.** Vyžaduje iOS 26.4 alebo novší. Aktualizujte iOS.
- **`ImagePromptError` v `python3-linux`.** Spustite skript pomocou `python3`, ktorý na iOS 27 podporuje obrázky.
- **`ImportError` na Macu.** Kópia z Cove funguje iba v Cove. Na Macu spustite `pip install apple-fm-sdk`, čím získate balík od Apple.

Ďalšie chyby vysvetlené jednoducho: [Keď sa niečo pokazí](troubleshooting.md).

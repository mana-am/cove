# Balíček Apple pro Python (apple_fm_sdk)

`apple_fm_sdk` je oficiální balíček Apple pro Python určený pro jeho lokální model, který pohání Apple Intelligence. Na Macu jej nainstalujete pomocí `pip install apple-fm-sdk`. Cove je jediné místo, kde běží na iPhonu a iPadu. Je vestavěný, takže `import apple_fm_sdk` funguje bez jakékoli instalace a skript napsaný na Macu poběží v Cove beze změn.

Používá stejný model jako [`cove.ai.local`](reference/ai.md#ai.local.generate). Pro jeden rychlý dotaz je kratší `cove.ai.local.generate`, který navíc funguje v Pythonu, Node i v terminálu. Balíček `apple_fm_sdk` použijte pro konverzace, odpovědi vypisované průběžně během generování, nástroje, které může model volat, typované odpovědi a kód, který sdílíte s Macem.

## Co potřebujete

- iOS 26 nebo novější na iPhonu nebo iPadu s podporou Apple Intelligence.
- Zapnutou funkci Apple Intelligence v Nastavení › Apple Intelligence a Siri a stažený model. Stahování začne po zapnutí funkce.
- Skutečné zařízení. Simulátor model neobsahuje.
- `token_count` vyžaduje iOS 26.4 nebo novější.

Nevyžaduje se žádné oprávnění. Vše běží na zařízení, offline a zdarma.

Cove obsahuje dva Pythony a oba tento balíček mají. Váš kód je v obou stejný:

- `python3` v terminálu a tlačítko Spustit v editoru používají Cove Python (CPython 3.14 uvnitř aplikace). Obsahuje vlastní nezměněný balíček od Apple.
- `python3-linux` je Python z Debianu v Linuxu uvnitř Cove. Obsahuje kopii balíčku od Cove se stejnými názvy, argumenty, výsledky i chybami. Několik věcí se liší: viz [Rozdíly oproti Macu](#differences-from-the-mac).

## Otázka a odpověď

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

`respond`, `stream_response` a metoda `call` u nástroje jsou `async`, stejně jako v balíčku od Apple. Spouštějte je pomocí `asyncio.run`.

Chcete-li změnit způsob, jakým model píše, předejte volby:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` vybere případ použití (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) nebo volnější ochranná pravidla (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Model předejte relaci pomocí `fm.LanguageModelSession(model=model)`.

## Zobrazení odpovědi během psaní

`stream_response` vrací odpověď průběžně, jak ji model píše. Každá hodnota představuje celou dosavadní odpověď, nikoli pouze novou část:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Streamování vrací pouze text. Stisknutím Ctrl+C generování zastavíte: model se zastaví i v aplikaci.

## Typované odpovědi pomocí @generable

Popište odpověď jako třídu a model ji vyplní. `fm.guide` určuje, co jednotlivá pole znamenají, a omezuje jejich hodnoty:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` přijímá také `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` a `regex`. Bez třídy předejte `schema=` (objekt `fm.GenerationSchema`) nebo `json_schema=` (slovník). Získáte tak `fm.GeneratedContent`; pole přečtete pomocí `content.value(str, for_property="name")`.

## Nástroje, které může model volat

Nástroj je funkce ve vašem skriptu, kterou model zavolá během odpovídání pro věci, které nemůže vědět:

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

Pokud `call` vyvolá výjimku, model obdrží „Tool error: “ a zprávu, a pokračuje dál.

## Konverzace

Relace si pamatuje, co bylo řečeno, takže další otázka může navázat na tu předchozí:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Relace odpovídá vždy na jeden požadavek. Druhý požadavek čeká, dokud není první dokončen. Pro každou konverzaci použijte samostatnou relaci.

## Uložení konverzace a pozdější pokračování

`session.transcript` obsahuje celou konverzaci. Uložte ji jako JSON a později z ní spusťte novou relaci:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Přepis uložený na Macu funguje také, a naopak.

## Celý příklad

Cove obsahuje tento příklad jako spustitelný skript: zvolte **File › Open Examples**, otevřete složku `cove-sdk` a poté `apple_foundation_models.py`. Položí otázku, streamuje odpověď, vytvoří typovanou odpověď, zavolá nástroj a uloží konverzaci. Viz [Příklady](examples.md).

## Rozdíly oproti Macu

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Instalace | Vestavěný | Vestavěný. `pip install apple-fm-sdk` hlásí, že je již nainstalován | `pip install apple-fm-sdk`, který sestaví Swift knihovnu od Apple |
| Obrázky (`fm.ImageAttachment`) | Fungují na iOS 27 | Vyvolají `fm.ImagePromptError` (také `NotImplementedError`) s pokynem použít `python3` | Fungují na macOS 27 |
| `model.variant` | Na iOS 27 | Vždy `None` | Jako v dokumentaci Apple |
| `token_count` | iOS 26.4 nebo novější | iOS 26.4 nebo novější | Jako v dokumentaci Apple |
| Vše ostatní | Funguje | Funguje | Funguje |

„Vše ostatní“ znamená: `SystemLanguageModel` s `is_available`, `context_size` a `token_count`; `LanguageModelSession` s `respond` (text, `generating=`, `schema=`, `json_schema=`, `options=`) a `stream_response`; přepisy; nástroje; `@fm.generable` a `fm.guide`; a každou třídu chyb. Něco, co Cove neumí, vyvolá chybu, která to přímo oznámí. Nikdy nepředstírá, že to funguje.

V `python3-linux` aplikace zavře relaci, kterou nikdo nepoužil 10 minut, a současně může být otevřeno nejvýše 16 relací. Import kopie z Cove mimo Cove vyvolá `ImportError` s pokynem spustit na Macu `pip install apple-fm-sdk`.

## Chyby

Chyby jsou stejné jako od Apple, v obou Pythonech. Všechny jsou typu `fm.FoundationModelsError`; chyby při odpovídání modelu jsou také typu `fm.GenerationError`:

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

Další chyby: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` a `fm.InvalidGenerationSchemaError`.

Relace pojme `model.context_size` tokenů. `await model.token_count(prompt)` řekne, kolik jich zabere výzva. Počítá také `instructions=`, schéma, seznam nástrojů nebo přepis.

## Z Node a terminálu

`apple_fm_sdk` je pouze pro Python. Node a `cove call` získají stejné funkce z metod relace, na kterých je kopie v Cove postavena: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) a [close](reference/ai.md#ai.local.session.close), s [ai.local.countTokens](reference/ai.md#ai.local.countTokens) pro tokeny. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) také vrací `contextSize`.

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

Pro jednu otázku je jednodušší [ai.local.generate](reference/ai.md#ai.local.generate).

## Když se něco pokazí

- **`is_available()` vrací `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: zapněte Apple Intelligence v Nastavení › Apple Intelligence a Siri. `MODEL_NOT_READY`: model se stále stahuje; nechte zařízení připojené k Wi-Fi a napájení a zkuste to později. `DEVICE_NOT_ELIGIBLE`: toto zařízení nemůže model spustit nebo je iOS starší než 26.
- **V simulátoru.** Simulátor model neobsahuje. Použijte skutečný iPhone nebo iPad.
- **`token_count` selhává.** Vyžaduje iOS 26.4 nebo novější. Aktualizujte iOS.
- **`ImagePromptError` v `python3-linux`.** Spusťte skript pomocí `python3`, který na iOS 27 přijímá obrázky.
- **`ImportError` na Macu.** Kopie z Cove funguje pouze v Cove. Na Macu spusťte `pip install apple-fm-sdk`, abyste získali balíček od Apple.

Další chyby srozumitelně: [Když se něco pokazí](troubleshooting.md).

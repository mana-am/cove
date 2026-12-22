# Pakiet Python firmy Apple (apple_fm_sdk)

`apple_fm_sdk` to oficjalny pakiet Python firmy Apple dla modelu na urządzeniu, który napędza Apple Intelligence. Na Macu instaluje się go poleceniem `pip install apple-fm-sdk`. Cove to jedyne miejsce, w którym działa na iPhone i iPad. Jest wbudowany, więc `import apple_fm_sdk` działa bez żadnej instalacji, a skrypt napisany na Macu uruchamia się w Cove bez zmian.

Korzysta z tego samego modelu co [`cove.ai.local`](reference/ai.md#ai.local.generate). Do jednego szybkiego pytania krótsze jest `cove.ai.local.generate`, które działa w Python, Node i terminalu. Użyj `apple_fm_sdk` do rozmów, odpowiedzi pojawiających się na bieżąco, narzędzi wywoływanych przez model, odpowiedzi typowanych oraz kodu współdzielonego z Makiem.

## Czego potrzebujesz

- iOS 26 lub nowszy na iPhone lub iPad obsługującym Apple Intelligence.
- Włączona funkcja Apple Intelligence w Ustawienia › Apple Intelligence i Siri oraz pobrany model. Pobieranie rozpoczyna się po włączeniu tej funkcji.
- Prawdziwe urządzenie. Symulator nie zawiera modelu.
- `token_count` wymaga iOS 26.4 lub nowszego.

Nie jest wymagane żadne uprawnienie. Wszystko działa na urządzeniu, offline i bezpłatnie.

Cove ma dwa środowiska Python i oba zawierają ten pakiet. Twój kod jest taki sam w obu:

- `python3` w terminalu oraz przycisk Uruchom w edytorze używają Cove Python (CPython 3.14 wewnątrz aplikacji). Zawiera on oryginalny pakiet Apple bez zmian.
- `python3-linux` to Python z Debian w środowisku Linux aplikacji Cove. Zawiera kopię pakietu przygotowaną przez Cove o tych samych nazwach, argumentach, wynikach i błędach. Kilka rzeczy się różni: zobacz [Różnice względem Maca](#differences-from-the-mac).

## Pytanie i odpowiedź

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

`respond`, `stream_response` oraz metoda `call` narzędzia są `async`, tak jak w pakiecie Apple. Uruchamiaj je za pomocą `asyncio.run`.

Aby zmienić sposób, w jaki model pisze, przekaż opcje:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` wybiera przypadek użycia (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) lub łagodniejsze ograniczenia (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Przekaż model do sesji za pomocą `fm.LanguageModelSession(model=model)`.

## Wyświetlanie odpowiedzi na bieżąco

`stream_response` zwraca odpowiedź w trakcie jej pisania przez model. Każda wartość to cała dotychczasowa odpowiedź, a nie tylko nowy fragment:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Strumieniowanie zwraca wyłącznie tekst. Naciśnij Ctrl+C, aby przerwać: model zatrzyma się również w aplikacji.

## Odpowiedzi typowane z @generable

Opisz odpowiedź jako klasę, a model ją uzupełni. `fm.guide` określa, czym jest każde pole i ogranicza jego wartości:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` przyjmuje również `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` oraz `regex`. Bez klasy przekaż `schema=` (obiekt `fm.GenerationSchema`) lub `json_schema=` (słownik). Otrzymasz wtedy `fm.GeneratedContent`; odczytaj pole za pomocą `content.value(str, for_property="name")`.

## Narzędzia wywoływane przez model

Narzędzie to funkcja w Twoim skrypcie, którą model wywołuje podczas odpowiadania, gdy potrzebuje informacji, których nie może znać:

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

Jeśli `call` zgłosi wyjątek, model otrzyma komunikat "Tool error: " wraz z treścią błędu i będzie kontynuował.

## Rozmowa

Sesja zapamiętuje wcześniejsze wypowiedzi, dzięki czemu kolejne pytanie może nawiązywać do poprzedniego:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Sesja odpowiada na jedno żądanie naraz. Drugie żądanie czeka na zakończenie pierwszego. Używaj osobnej sesji dla każdej rozmowy.

## Zapisywanie rozmowy i wznawianie jej później

`session.transcript` przechowuje całą rozmowę. Zapisz ją jako JSON, a później utwórz z niej nową sesję:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Transkrypcja zapisana na Macu również działa i odwrotnie.

## Pełny przykład

Cove zawiera ten kod jako gotowy do uruchomienia skrypt: wybierz **Plik › Otwórz przykłady**, otwórz folder `cove-sdk`, a następnie `apple_foundation_models.py`. Zadaje pytanie, strumieniuje odpowiedź, tworzy odpowiedź typowaną, wywołuje narzędzie i zapisuje rozmowę. Zobacz [Przykłady](examples.md).

## Różnice względem Maca

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Instalacja | Wbudowany | Wbudowany. `pip install apple-fm-sdk` informuje, że jest już zainstalowany | `pip install apple-fm-sdk`, co buduje bibliotekę Swift firmy Apple |
| Obrazy (`fm.ImageAttachment`) | Działają w iOS 27 | Zgłaszają `fm.ImagePromptError` (także `NotImplementedError`) z informacją, aby użyć `python3` | Działają w macOS 27 |
| `model.variant` | W iOS 27 | Zawsze `None` | Zgodnie z dokumentacją Apple |
| `token_count` | iOS 26.4 lub nowszy | iOS 26.4 lub nowszy | Zgodnie z dokumentacją Apple |
| Wszystko inne | Działa | Działa | Działa |

„Wszystko inne” oznacza: `SystemLanguageModel` z `is_available`, `context_size` i `token_count`; `LanguageModelSession` z `respond` (tekst, `generating=`, `schema=`, `json_schema=`, `options=`) oraz `stream_response`; transkrypcje; narzędzia; `@fm.generable` i `fm.guide`; oraz każdą klasę błędów. Funkcje, których Cove nie obsługuje, zgłaszają odpowiedni błąd. Nigdy nie udaje, że coś działa.

W `python3-linux` aplikacja zamyka sesję nieużywaną przez 10 minut, a jednocześnie otwartych może być maksymalnie 16 sesji. Importowanie kopii z Cove poza Cove zgłasza `ImportError` i informuje, aby na Macu uruchomić `pip install apple-fm-sdk`.

## Błędy

Błędy są takie same jak w pakiecie Apple w obu środowiskach Python. Wszystkie dziedziczą po `fm.FoundationModelsError`; błędy występujące podczas generowania odpowiedzi to również `fm.GenerationError`:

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

Pozostałe to: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` oraz `fm.InvalidGenerationSchemaError`.

Sesja mieści `model.context_size` tokenów. `await model.token_count(prompt)` zwraca liczbę tokenów zajmowanych przez prompt. Zlicza również `instructions=`, schemat, listę narzędzi lub transkrypcję.

## Z Node i terminala

`apple_fm_sdk` jest dostępny tylko w Python. Node i `cove call` uzyskują te same funkcje z metod sesji, na których oparta jest kopia w Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) oraz [close](reference/ai.md#ai.local.session.close), z [ai.local.countTokens](reference/ai.md#ai.local.countTokens) do zliczania tokenów. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) zwraca także `contextSize`.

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

Do jednego pytania prostsze jest [ai.local.generate](reference/ai.md#ai.local.generate).

## Gdy coś pójdzie nie tak

- **`is_available()` zwraca `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: włącz Apple Intelligence w Ustawienia › Apple Intelligence i Siri. `MODEL_NOT_READY`: model nadal się pobiera; zostaw urządzenie podłączone do Wi-Fi i zasilania i spróbuj ponownie później. `DEVICE_NOT_ELIGIBLE`: to urządzenie nie obsługuje modelu lub wersja iOS jest starsza niż 26.
- **W symulatorze.** Symulator nie ma modelu. Użyj prawdziwego iPhone lub iPad.
- **`token_count` kończy się błędem.** Wymaga iOS 26.4 lub nowszego. Zaktualizuj iOS.
- **`ImagePromptError` w `python3-linux`.** Uruchom skrypt za pomocą `python3`, który obsługuje obrazy w iOS 27.
- **`ImportError` na Macu.** Kopia z Cove działa tylko w Cove. Na Macu uruchom `pip install apple-fm-sdk`, aby zainstalować pakiet Apple.

Więcej błędów opisanych prostym językiem: [Gdy coś pójdzie nie tak](troubleshooting.md).

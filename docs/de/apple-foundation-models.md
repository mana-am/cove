# Apples Python-Paket (apple_fm_sdk)

`apple_fm_sdk` ist Apples offizielles Python-Paket für sein On-Device-Modell – das Modell hinter Apple Intelligence. Auf dem Mac installierst du es mit `pip install apple-fm-sdk`. Cove ist der einzige Ort, an dem es auf dem iPhone und iPad läuft. Es ist bereits eingebaut, sodass `import apple_fm_sdk` ohne Installation funktioniert und ein auf dem Mac geschriebenes Skript unverändert in Cove läuft.

Es verwendet dasselbe Modell wie [`cove.ai.local`](reference/ai.md#ai.local.generate). Für eine einzelne schnelle Frage ist `cove.ai.local.generate` kürzer und funktioniert in Python, Node und im Terminal. Nutze `apple_fm_sdk` für Gespräche, Antworten, die schon beim Schreiben erscheinen, Tools, die das Modell aufrufen kann, typisierte Antworten und Code, den du mit einem Mac teilst.

## Was du brauchst

- iOS 26 oder neuer auf einem iPhone oder iPad, das Apple Intelligence unterstützt.
- Apple Intelligence in Einstellungen › Apple Intelligence & Siri aktiviert und das Modell heruntergeladen. Der Download startet, sobald du es aktivierst.
- Ein echtes Gerät. Der Simulator hat das Modell nicht.
- `token_count` erfordert iOS 26.4 oder neuer.

Es wird keine Berechtigung abgefragt. Alles läuft direkt auf dem Gerät, offline und kostenlos.

Cove hat zwei Python-Umgebungen, und beide enthalten das Paket. Dein Code ist in beiden identisch:

- `python3` im Terminal und die Ausführen-Schaltfläche des Editors verwenden Cove Python (CPython 3.14 in der App). Es enthält Apples eigenes Paket unverändert.
- `python3-linux` ist das Python von Debian im Linux von Cove. Es enthält Coves Kopie des Pakets mit denselben Namen, Argumenten, Ergebnissen und Fehlern. Ein paar Dinge unterscheiden sich: siehe [Unterschiede zum Mac](#differences-from-the-mac).

## Eine Frage und eine Antwort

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

`respond`, `stream_response` und das `call` eines Tools sind `async`, genau wie in Apples Paket. Führe sie mit `asyncio.run` aus.

Um zu steuern, wie das Modell schreibt, übergib Optionen:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` wählt einen Anwendungsfall (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) oder lockerere Leitplanken (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Übergib das Modell mit `fm.LanguageModelSession(model=model)` an die Sitzung.

## Die Antwort schon beim Schreiben anzeigen

`stream_response` liefert die Antwort, während das Modell sie schreibt. Jeder Wert ist die gesamte bisherige Antwort, nicht nur der neue Teil:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Streaming liefert nur Text. Drücke Ctrl+C zum Stoppen: Das Modell stoppt dann auch in der App.

## Typisierte Antworten mit @generable

Beschreibe die Antwort als Klasse, und das Modell füllt sie aus. `fm.guide` gibt an, wofür jedes Feld steht, und schränkt seine Werte ein:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` akzeptiert außerdem `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` und `regex`. Ohne Klasse übergibst du `schema=` (ein `fm.GenerationSchema`) oder `json_schema=` (ein Dict). Du erhältst dann ein `fm.GeneratedContent`; ein Feld liest du mit `content.value(str, for_property="name")` aus.

## Tools, die das Modell aufrufen kann

Ein Tool ist eine Funktion in deinem Skript, die das Modell während der Antwort aufruft, um Dinge zu erfahren, die es nicht wissen kann:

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

Wenn `call` eine Exception auslöst, erhält das Modell "Tool error: " samt Fehlermeldung und macht weiter.

## Ein Gespräch

Eine Sitzung merkt sich, was gesagt wurde, sodass die nächste Frage auf der vorherigen aufbauen kann:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Eine Sitzung beantwortet jeweils eine Anfrage nach der anderen. Eine zweite Anfrage wartet, bis die erste fertig ist. Verwende pro Gespräch eine eigene Sitzung.

## Ein Gespräch speichern und später fortsetzen

`session.transcript` enthält das gesamte Gespräch. Speichere es als JSON und starte später eine neue Sitzung daraus:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Ein auf dem Mac gespeichertes Transkript funktioniert ebenfalls – und umgekehrt.

## Das vollständige Beispiel

Cove bringt dies als ausführbares Skript mit: Wähle **Ablage › Beispiele öffnen**, öffne den Ordner `cove-sdk` und dann `apple_foundation_models.py`. Es stellt eine Frage, streamt eine Antwort, erstellt eine typisierte Antwort, ruft ein Tool auf und speichert das Gespräch. Siehe [Beispiele](examples.md).

## Unterschiede zum Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Installation | Eingebaut | Eingebaut. `pip install apple-fm-sdk` meldet, dass es bereits installiert ist | `pip install apple-fm-sdk`, wodurch Apples Swift-Bibliothek gebaut wird |
| Bilder (`fm.ImageAttachment`) | Funktionieren ab iOS 27 | Löst `fm.ImagePromptError` (auch ein `NotImplementedError`) aus, mit dem Hinweis, `python3` zu verwenden | Funktionieren ab macOS 27 |
| `model.variant` | Ab iOS 27 | Immer `None` | Wie in Apples Dokumentation |
| `token_count` | iOS 26.4 oder neuer | iOS 26.4 oder neuer | Wie in Apples Dokumentation |
| Alles andere | Funktioniert | Funktioniert | Funktioniert |

„Alles andere“ bedeutet: `SystemLanguageModel` mit `is_available`, `context_size` und `token_count`; `LanguageModelSession` mit `respond` (Text, `generating=`, `schema=`, `json_schema=`, `options=`) und `stream_response`; Transkripte; Tools; `@fm.generable` und `fm.guide`; sowie jede Fehlerklasse. Alles, was Cove nicht kann, löst einen entsprechenden Fehler aus. Es tut niemals so, als würde es funktionieren.

In `python3-linux` schließt die App eine Sitzung, die 10 Minuten lang niemand genutzt hat, und es sind höchstens 16 Sitzungen gleichzeitig offen. Der Import von Coves Kopie außerhalb von Cove löst einen `ImportError` aus und weist darauf hin, auf einem Mac `pip install apple-fm-sdk` auszuführen.

## Fehler

Die Fehler sind in beiden Python-Umgebungen die von Apple. Alle sind `fm.FoundationModelsError`; Fehler während der Antwort des Modells sind zusätzlich `fm.GenerationError`:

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

Die weiteren Fehler: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` und `fm.InvalidGenerationSchemaError`.

Eine Sitzung fasst `model.context_size` Tokens. `await model.token_count(prompt)` gibt an, wie viele ein Prompt benötigt. Es zählt auch `instructions=`, ein Schema, eine Liste von Tools oder ein Transkript mit.

## Aus Node und dem Terminal

`apple_fm_sdk` gibt es nur für Python. Node und `cove call` erhalten dieselben Funktionen über die Sitzungsmethoden, auf denen Coves Kopie aufbaut: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) und [close](reference/ai.md#ai.local.session.close), sowie [ai.local.countTokens](reference/ai.md#ai.local.countTokens) für Tokens. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) liefert außerdem `contextSize`.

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

Für eine einzelne Frage ist [ai.local.generate](reference/ai.md#ai.local.generate) einfacher.

## Wenn etwas schiefläuft

- **`is_available()` gibt `(False, reason)` zurück.** `APPLE_INTELLIGENCE_NOT_ENABLED`: Aktiviere Apple Intelligence in Einstellungen › Apple Intelligence & Siri. `MODEL_NOT_READY`: Das Modell wird noch heruntergeladen; lass das Gerät am WLAN und am Strom und versuche es später erneut. `DEVICE_NOT_ELIGIBLE`: Dieses Gerät kann das Modell nicht ausführen oder iOS ist älter als 26.
- **Im Simulator.** Der Simulator hat das Modell nicht. Verwende ein echtes iPhone oder iPad.
- **`token_count` schlägt fehl.** Es erfordert iOS 26.4 oder neuer. Aktualisiere iOS.
- **`ImagePromptError` in `python3-linux`.** Führe das Skript mit `python3` aus, das ab iOS 27 Bilder akzeptiert.
- **`ImportError` auf einem Mac.** Coves Kopie funktioniert nur in Cove. Führe auf einem Mac `pip install apple-fm-sdk` aus, um Apples Paket zu erhalten.

Weitere Fehler in einfachen Worten: [Wenn etwas schiefläuft](troubleshooting.md).

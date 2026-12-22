# Il pacchetto Python di Apple (apple_fm_sdk)

`apple_fm_sdk` è il pacchetto Python ufficiale di Apple per il suo modello sul dispositivo, quello alla base di Apple Intelligence. Su Mac si installa con `pip install apple-fm-sdk`. Cove è l'unico posto in cui gira su iPhone e iPad. È integrato, quindi `import apple_fm_sdk` funziona senza installare nulla e uno script scritto su Mac gira in Cove senza modifiche.

Usa lo stesso modello di [`cove.ai.local`](reference/ai.md#ai.local.generate). Per una domanda rapida, `cove.ai.local.generate` è più breve e funziona in Python, Node e nel terminale. Usa `apple_fm_sdk` per conversazioni, risposte che compaiono man mano che vengono scritte, strumenti che il modello può chiamare, risposte tipizzate e codice condiviso con un Mac.

## Cosa ti serve

- iOS 26 o successivo, su un iPhone o iPad che supporta Apple Intelligence.
- Apple Intelligence attivata in Impostazioni › Apple Intelligence e Siri, e il modello scaricato. Il download parte quando la attivi.
- Un dispositivo reale. Il simulatore non ha il modello.
- `token_count` richiede iOS 26.4 o successivo.

Non viene chiesta alcuna autorizzazione. Tutto gira sul dispositivo, offline e gratis.

Cove ha due Python, ed entrambi includono il pacchetto. Il tuo codice è lo stesso in entrambi:

- `python3` nel terminale, e il pulsante Esegui dell'editor, usano Cove Python (CPython 3.14 dentro l'app). Ha il pacchetto originale di Apple, invariato.
- `python3-linux` è il Python di Debian nel Linux di Cove. Ha la copia di Cove del pacchetto, con gli stessi nomi, argomenti, risultati ed errori. Qualche dettaglio cambia: vedi [Differenze rispetto al Mac](#differences-from-the-mac).

## Una domanda e una risposta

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

`respond`, `stream_response` e il metodo `call` di uno strumento sono `async`, come nel pacchetto Apple. Eseguili con `asyncio.run`.

Per cambiare il modo in cui il modello scrive, passa delle opzioni:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` sceglie un caso d'uso (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) o filtri più permissivi (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Passa il modello alla sessione con `fm.LanguageModelSession(model=model)`.

## Mostra la risposta mentre viene scritta

`stream_response` restituisce la risposta mentre il modello la scrive. Ogni valore è l'intera risposta fino a quel momento, non solo la parte nuova:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Lo streaming restituisce solo testo. Premi Ctrl+C per fermarlo: il modello si ferma anche nell'app.

## Risposte tipizzate con @generable

Descrivi la risposta come una classe e il modello la compila. `fm.guide` indica cos'è ogni campo e ne limita i valori:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` accetta anche `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` e `regex`. Senza una classe, passa `schema=` (un `fm.GenerationSchema`) o `json_schema=` (un dizionario). Otterrai un `fm.GeneratedContent`; leggi un campo con `content.value(str, for_property="name")`.

## Strumenti che il modello può chiamare

Uno strumento è una funzione nel tuo script che il modello chiama mentre risponde, per cose che non può sapere:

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

Se `call` solleva un'eccezione, il modello riceve "Tool error: " seguito dal messaggio e prosegue.

## Una conversazione

Una sessione ricorda ciò che è stato detto, così la domanda successiva può basarsi sulla precedente:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Una sessione risponde a una richiesta alla volta. Una seconda richiesta attende che la prima sia terminata. Usa una sessione per ogni conversazione.

## Salvare una conversazione e riprenderla più tardi

`session.transcript` contiene l'intera conversazione. Salvala come JSON e avvia una nuova sessione da lì in seguito:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Funziona anche una trascrizione salvata su Mac, e viceversa.

## L'esempio completo

Cove include tutto questo come script pronto da eseguire: scegli **File › Open Examples**, apri la cartella `cove-sdk` e poi `apple_foundation_models.py`. Fa una domanda, mostra una risposta in streaming, crea una risposta tipizzata, chiama uno strumento e salva la conversazione. Vedi [Esempi](examples.md).

## Differenze rispetto al Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Installazione | Integrato | Integrato. `pip install apple-fm-sdk` dice che è già installato | `pip install apple-fm-sdk`, che compila la libreria Swift di Apple |
| Immagini (`fm.ImageAttachment`) | Funzionano su iOS 27 | Sollevano `fm.ImagePromptError` (anche `NotImplementedError`) che dice di usare `python3` | Funzionano su macOS 27 |
| `model.variant` | Su iOS 27 | Sempre `None` | Come nella documentazione Apple |
| `token_count` | iOS 26.4 o successivo | iOS 26.4 o successivo | Come nella documentazione Apple |
| Tutto il resto | Funziona | Funziona | Funziona |

"Tutto il resto" significa: `SystemLanguageModel` con `is_available`, `context_size` e `token_count`; `LanguageModelSession` con `respond` (testo, `generating=`, `schema=`, `json_schema=`, `options=`) e `stream_response`; trascrizioni; strumenti; `@fm.generable` e `fm.guide`; e ogni classe di errore. Ciò che Cove non può fare solleva un errore che lo dichiara. Non finge mai di funzionare.

In `python3-linux`, l'app chiude una sessione inutilizzata per 10 minuti, e al massimo 16 sessioni restano aperte contemporaneamente. Importare la copia di Cove fuori da Cove solleva `ImportError` e indica di eseguire `pip install apple-fm-sdk` su Mac.

## Errori

Gli errori sono quelli di Apple, in entrambi i Python. Tutti derivano da `fm.FoundationModelsError`; gli errori durante la risposta del modello sono anche `fm.GenerationError`:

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

Gli altri: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` e `fm.InvalidGenerationSchemaError`.

Una sessione contiene `model.context_size` token. `await model.token_count(prompt)` indica quanti ne richiede un prompt. Conta anche `instructions=`, uno schema, una lista di strumenti o una trascrizione.

## Da Node e dal terminale

`apple_fm_sdk` è solo per Python. Node e `cove call` ottengono le stesse funzioni dai metodi di sessione su cui si basa la copia di Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) e [close](reference/ai.md#ai.local.session.close), con [ai.local.countTokens](reference/ai.md#ai.local.countTokens) per i token. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) fornisce anche `contextSize`.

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

Per una sola domanda, [ai.local.generate](reference/ai.md#ai.local.generate) è più semplice.

## Quando qualcosa non va

- **`is_available()` restituisce `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: attiva Apple Intelligence in Impostazioni › Apple Intelligence e Siri. `MODEL_NOT_READY`: il modello è ancora in download; tieni il dispositivo collegato al Wi-Fi e all'alimentazione, e riprova più tardi. `DEVICE_NOT_ELIGIBLE`: questo dispositivo non può eseguire il modello, oppure iOS è precedente alla versione 26.
- **Nel simulatore.** Il simulatore non ha il modello. Usa un iPhone o iPad reale.
- **`token_count` non funziona.** Richiede iOS 26.4 o successivo. Aggiorna iOS.
- **`ImagePromptError` in `python3-linux`.** Esegui lo script con `python3`, che supporta le immagini su iOS 27.
- **`ImportError` su Mac.** La copia di Cove funziona solo in Cove. Su Mac, esegui `pip install apple-fm-sdk` per ottenere il pacchetto di Apple.

Altri errori spiegati in parole semplici: [Quando qualcosa non va](troubleshooting.md).

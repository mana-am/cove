# Το πακέτο Python της Apple (apple_fm_sdk)

Το `apple_fm_sdk` είναι το επίσημο πακέτο Python της Apple για το μοντέλο της συσκευής, το μοντέλο πίσω από το Apple Intelligence. Σε Mac το εγκαθιστάτε με `pip install apple-fm-sdk`. Το Cove είναι το μόνο μέρος όπου τρέχει σε iPhone και iPad. Είναι ενσωματωμένο, οπότε το `import apple_fm_sdk` λειτουργεί χωρίς καμία εγκατάσταση, και ένα σενάριο που γράψατε σε Mac τρέχει στο Cove χωρίς αλλαγές.

Χρησιμοποιεί το ίδιο μοντέλο με το [`cove.ai.local`](reference/ai.md#ai.local.generate). Για μια γρήγορη ερώτηση, το `cove.ai.local.generate` είναι πιο σύντομο και λειτουργεί σε Python, Node και στο τερματικό. Χρησιμοποιήστε το `apple_fm_sdk` για συνομιλίες, απαντήσεις που εμφανίζονται καθώς γράφονται, εργαλεία που μπορεί να καλέσει το μοντέλο, τυποποιημένες απαντήσεις και κώδικα που μοιράζεστε με Mac.

## Τι χρειάζεστε

- iOS 26 ή νεότερο, σε iPhone ή iPad που υποστηρίζει το Apple Intelligence.
- Ενεργοποιημένο το Apple Intelligence στις Ρυθμίσεις › Apple Intelligence και Siri, και κατεβασμένο το μοντέλο. Η λήψη ξεκινά όταν το ενεργοποιήσετε.
- Πραγματική συσκευή. Ο προσομοιωτής δεν διαθέτει το μοντέλο.
- Το `token_count` απαιτεί iOS 26.4 ή νεότερο.

Δεν ζητείται καμία άδεια. Όλα τρέχουν στη συσκευή, εκτός σύνδεσης και δωρεάν.

Το Cove διαθέτει δύο εκδόσεις Python και οι δύο περιέχουν το πακέτο. Ο κώδικάς σας είναι ίδιος και στις δύο:

- Η `python3` στο τερματικό, καθώς και το κουμπί Εκτέλεση του επεξεργαστή, χρησιμοποιούν τη Cove Python (CPython 3.14 μέσα στην εφαρμογή). Διαθέτει το ίδιο το πακέτο της Apple, χωρίς αλλαγές.
- Η `python3-linux` είναι η Python του Debian στο Linux του Cove. Διαθέτει το αντίγραφο του πακέτου από το Cove, με τα ίδια ονόματα, ορίσματα, αποτελέσματα και σφάλματα. Λίγα πράγματα διαφέρουν: δείτε [Διαφορές από το Mac](#differences-from-the-mac).

## Μια ερώτηση και μια απάντηση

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

Τα `respond`, `stream_response` και το `call` ενός εργαλείου είναι `async`, όπως και στο πακέτο της Apple. Εκτελέστε τα με `asyncio.run`.

Για να αλλάξετε τον τρόπο που γράφει το μοντέλο, περάστε επιλογές:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

Το `fm.SystemLanguageModel(use_case=..., guardrails=...)` επιλέγει μια περίπτωση χρήσης (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) ή πιο χαλαρά όρια ασφαλείας (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Δώστε το μοντέλο στη συνεδρία με `fm.LanguageModelSession(model=model)`.

## Εμφάνιση της απάντησης καθώς γράφεται

Το `stream_response` δίνει την απάντηση όσο το μοντέλο τη γράφει. Κάθε τιμή είναι ολόκληρη η απάντηση μέχρι εκείνη τη στιγμή, όχι μόνο το νέο τμήμα:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Η ροή δίνει μόνο κείμενο. Πατήστε Ctrl+C για διακοπή: το μοντέλο σταματά και στην εφαρμογή.

## Τυποποιημένες απαντήσεις με @generable

Περιγράψτε την απάντηση ως κλάση και το μοντέλο τη συμπληρώνει. Το `fm.guide` ορίζει τι είναι κάθε πεδίο και περιορίζει τις τιμές του:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

Το `fm.guide` δέχεται επίσης `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` και `regex`. Χωρίς κλάση, περάστε `schema=` (ένα `fm.GenerationSchema`) ή `json_schema=` (ένα dict). Τότε λαμβάνετε ένα `fm.GeneratedContent`· διαβάστε ένα πεδίο με `content.value(str, for_property="name")`.

## Εργαλεία που μπορεί να καλέσει το μοντέλο

Ένα εργαλείο είναι μια συνάρτηση στο σενάριό σας που καλεί το μοντέλο όσο απαντά, για πράγματα που δεν μπορεί να γνωρίζει:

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

Αν το `call` εγείρει εξαίρεση, το μοντέλο λαμβάνει "Tool error: " και το μήνυμα, και συνεχίζει.

## Μια συνομιλία

Μια συνεδρία θυμάται όσα ειπώθηκαν, ώστε η επόμενη ερώτηση να βασίζεται στην προηγούμενη:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Μια συνεδρία απαντά σε ένα αίτημα τη φορά. Ένα δεύτερο αίτημα περιμένει μέχρι να ολοκληρωθεί το πρώτο. Χρησιμοποιήστε μία συνεδρία ανά συνομιλία.

## Αποθήκευση συνομιλίας και συνέχιση αργότερα

Το `session.transcript` περιέχει ολόκληρη τη συνομιλία. Αποθηκεύστε το ως JSON και ξεκινήστε μια νέα συνεδρία από αυτό αργότερα:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Ένα transcript που αποθηκεύτηκε σε Mac λειτουργεί επίσης, και αντίστροφα.

## Ολόκληρο το παράδειγμα

Το Cove περιλαμβάνει το παραπάνω ως έτοιμο σενάριο για εκτέλεση: επιλέξτε **Αρχείο › Άνοιγμα παραδειγμάτων**, ανοίξτε τον φάκελο `cove-sdk` και έπειτα το `apple_foundation_models.py`. Κάνει μια ερώτηση, μεταδίδει την απάντηση σε ροή, δημιουργεί μια τυποποιημένη απάντηση, καλεί ένα εργαλείο και αποθηκεύει τη συνομιλία. Δείτε [Παραδείγματα](examples.md).

## Διαφορές από το Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Εγκατάσταση | Ενσωματωμένο | Ενσωματωμένο. Το `pip install apple-fm-sdk` αναφέρει ότι είναι ήδη εγκατεστημένο | `pip install apple-fm-sdk`, που χτίζει τη βιβλιοθήκη Swift της Apple |
| Εικόνες (`fm.ImageAttachment`) | Λειτουργούν σε iOS 27 | Εγείρουν `fm.ImagePromptError` (επίσης `NotImplementedError`) που προτρέπει στη χρήση της `python3` | Λειτουργούν σε macOS 27 |
| `model.variant` | Σε iOS 27 | Πάντα `None` | Όπως στην τεκμηρίωση της Apple |
| `token_count` | iOS 26.4 ή νεότερο | iOS 26.4 ή νεότερο | Όπως στην τεκμηρίωση της Apple |
| Όλα τα υπόλοιπα | Λειτουργούν | Λειτουργούν | Λειτουργούν |

«Όλα τα υπόλοιπα» σημαίνει: `SystemLanguageModel` με `is_available`, `context_size` και `token_count`· `LanguageModelSession` με `respond` (κείμενο, `generating=`, `schema=`, `json_schema=`, `options=`) και `stream_response`· transcripts· εργαλεία· `@fm.generable` και `fm.guide`· και κάθε κλάση σφάλματος. Ό,τι δεν μπορεί να κάνει το Cove εγείρει ένα σφάλμα που το δηλώνει. Δεν προσποιείται ποτέ ότι λειτουργεί.

Στην `python3-linux`, η εφαρμογή κλείνει μια συνεδρία που δεν έχει χρησιμοποιηθεί για 10 λεπτά και το πολύ 16 συνεδρίες μπορούν να είναι ανοιχτές ταυτόχρονα. Η εισαγωγή του αντιγράφου του Cove εκτός του Cove εγείρει `ImportError` και προτρέπει να εκτελέσετε `pip install apple-fm-sdk` σε Mac.

## Σφάλματα

Τα σφάλματα είναι της Apple, και στις δύο εκδόσεις Python. Όλα είναι `fm.FoundationModelsError`· τα σφάλματα κατά την απάντηση του μοντέλου είναι επίσης `fm.GenerationError`:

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

Τα υπόλοιπα: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` και `fm.InvalidGenerationSchemaError`.

Μια συνεδρία χωράει `model.context_size` tokens. Το `await model.token_count(prompt)` δείχνει πόσα καταλαμβάνει ένα prompt. Μετράει επίσης `instructions=`, ένα schema, μια λίστα εργαλείων ή ένα transcript.

## Από Node και το τερματικό

Το `apple_fm_sdk` είναι μόνο για Python. Το Node και το `cove call` λαμβάνουν τις ίδιες δυνατότητες από τις μεθόδους συνεδρίας πάνω στις οποίες βασίζεται το αντίγραφο του Cove: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) και [close](reference/ai.md#ai.local.session.close), με το [ai.local.countTokens](reference/ai.md#ai.local.countTokens) για tokens. Το [ai.local.getStatus](reference/ai.md#ai.local.getStatus) δίνει επίσης το `contextSize`.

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

Για μία μόνο ερώτηση, το [ai.local.generate](reference/ai.md#ai.local.generate) είναι πιο απλό.

## Όταν κάτι πάει στραβά

- **Το `is_available()` επιστρέφει `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: ενεργοποιήστε το Apple Intelligence στις Ρυθμίσεις › Apple Intelligence και Siri. `MODEL_NOT_READY`: το μοντέλο κατεβαίνει ακόμα· κρατήστε τη συσκευή συνδεδεμένη σε Wi-Fi και ρεύμα και δοκιμάστε ξανά αργότερα. `DEVICE_NOT_ELIGIBLE`: αυτή η συσκευή δεν μπορεί να τρέξει το μοντέλο ή το iOS είναι παλαιότερο από το 26.
- **Στον προσομοιωτή.** Ο προσομοιωτής δεν διαθέτει το μοντέλο. Χρησιμοποιήστε πραγματικό iPhone ή iPad.
- **Το `token_count` αποτυγχάνει.** Απαιτεί iOS 26.4 ή νεότερο. Ενημερώστε το iOS.
- **`ImagePromptError` στην `python3-linux`.** Εκτελέστε το σενάριο με `python3`, η οποία δέχεται εικόνες σε iOS 27.
- **`ImportError` σε Mac.** Το αντίγραφο του Cove λειτουργεί μόνο στο Cove. Σε Mac, εκτελέστε `pip install apple-fm-sdk` για να αποκτήσετε το πακέτο της Apple.

Περισσότερα σφάλματα με απλά λόγια: [Όταν κάτι πάει στραβά](troubleshooting.md).

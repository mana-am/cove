# Σύνοψη κειμένου από το πρόχειρο με το μοντέλο της συσκευής

Η `ai.local.generate` απαντά σε μια προτροπή με το μοντέλο της Apple στη συσκευή. Έτσι ένα σενάριο μπορεί να διαβάσει όσα αντέγραψες, να τα συνοψίσει και να βάλει τη σύνοψη στο πρόχειρο, απευθείας στη συσκευή και χωρίς σύνδεση.

## Τι θα φτιάξεις

Αντέγραψε ένα άρθρο ή ένα μεγάλο μήνυμα και εκτέλεσε το σενάριο. Θα ανοίξει ένα παράθυρο με σύνοψη τριών προτάσεων. Άγγιξε «Αντιγραφή» για να αντικαταστήσεις το περιεχόμενο του προχείρου με τη σύνοψη.

## Τι χρειάζεσαι

- iOS ή iPadOS 26 ή νεότερη έκδοση και συσκευή που υποστηρίζει Apple Intelligence, με το Apple Intelligence ενεργοποιημένο στις Ρυθμίσεις.
- Το Cove ανοιχτό στην οθόνη για την ανάγνωση του προχείρου και την εμφάνιση του παραθύρου.
- Η εκτέλεση γίνεται χωρίς σύνδεση ή κλειδί API. Όλα τα δεδομένα μένουν στη συσκευή.

Το μοντέλο είναι μικρό. Τα καταφέρνει καλά με συνόψεις, αναδιατύπωση και εξαγωγή λεπτομερειών. Η αξιοπιστία του είναι περιορισμένη όταν χρειάζεται να βασιστεί σε δικές του γνώσεις.

## Έλεγχος διαθεσιμότητας του μοντέλου

```python
import cove

print(cove.ai.local.get_status())
```

Το `available` είναι true όταν μπορείς να χρησιμοποιήσεις το μοντέλο. Διαφορετικά, το `reason` δίνει την αιτία, `os` (έκδοση συστήματος παλαιότερη της 26) ή `device`. Το `detail` προσθέτει πληροφορίες, όπως `appleIntelligenceNotEnabled` ή `modelNotReady` (η λήψη συνεχίζεται). Το `message` είναι μια πρόταση που μπορείς να εμφανίσεις στον χρήστη.

<a id="in-python"></a>

## Το σενάριο σε Python

Αποθήκευσέ το ως `Scripts/summarize.py`.

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- Οι `cove.paste()` και `cove.copy()` είναι σύντομες μορφές των `cove.data.clipboard.read()` και `cove.data.clipboard.write()`.
- Η `ui.alert` επιστρέφει τον δείκτη του κουμπιού που άγγιξες, οπότε το 0 αντιστοιχεί στην «Αντιγραφή». Επιστρέφει `None` αν κλείσεις το παράθυρο χωρίς να επιλέξεις κουμπί.
- Το σενάριο κρατά τους πρώτους 12.000 χαρακτήρες. Το μοντέλο διαβάζει περιορισμένο όγκο κειμένου κάθε φορά και η κλήση αποτυγχάνει με πολύ μεγάλα κείμενα.

<a id="in-node"></a>

## Το σενάριο σε Node

Αποθήκευσέ το ως `Scripts/summarize.mjs`.

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## Εκτέλεση

Αντέγραψε λίγο κείμενο, πήγαινε στο Cove και άγγιξε «Εκτέλεση» ή πληκτρολόγησε την παρακάτω εντολή στο τερματικό.

```sh
python3 Scripts/summarize.py
```

Το σύστημα μπορεί να σε ρωτήσει αν επιτρέπεις στο Cove να επικολλήσει κείμενο από άλλη εφαρμογή. Άγγιξε «Να επιτρέπεται η επικόλληση».

## Δομημένες απαντήσεις

Η `ai.local.generate_object` (Node: `ai.local.generateObject`) επιστρέφει δομημένα δεδομένα σύμφωνα με ένα JSON Schema. Για παράδειγμα, μπορεί να εξαγάγει τις εκκρεμείς ενέργειες από ένα μήνυμα.

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

Η απάντηση έχει πάντα αυτή τη δομή. Το `description` κάθε ιδιότητας καθοδηγεί το μοντέλο.

## Τι μπορεί να πάει στραβά

- `capability-unavailable` — Το μοντέλο δεν είναι διαθέσιμο εδώ. Η `ai.local.getStatus()` εξηγεί γιατί.
- `needs-foreground` — Το πρόχειρο και τα παράθυρα ειδοποίησης χρειάζονται το Cove στην οθόνη. Για εκτέλεση από κουμπί widget ή συντόμευση στο παρασκήνιο, πέρασε το κείμενο ως είσοδο της συντόμευσης και στείλε τη σύνοψη ως γνωστοποίηση.
- `invalid-input` — Η προτροπή και η απάντηση ξεπερνούν το όριο του μοντέλου ή το κείμενο είναι σε γλώσσα που δεν υποστηρίζει. Το `status["languages"]` παραθέτει τις υποστηριζόμενες γλώσσες.

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## Επόμενα βήματα

- Στον φάκελο `cove-sdk` των παραδειγμάτων του Cove υπάρχουν το `web_summary.mjs`, που συνοψίζει μια ιστοσελίδα ή εξηγεί γιατί το μοντέλο δεν είναι διαθέσιμο, και το `clipboard.mjs`, που καθαρίζει το αντιγραμμένο κείμενο.
- Μετάφρασε τη σύνοψη εκτός σύνδεσης με την [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Άκουσε τη σύνοψη με την `cove.speak(text=summary)`.
- Συνόψισε ιστοσελίδες με τον οδηγό [Αποθήκευση ιστοσελίδας σε Markdown](save-web-page.md).

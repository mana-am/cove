# Αντιγραφή κειμένου από φωτογραφία

Με την `media.photoPicker.pickSingle` διαλέγεις φωτογραφία και με την `media.scan.text` αναγνωρίζεις το κείμενό της απευθείας στη συσκευή. Ένα σενάριο δέκα γραμμών αρκεί για να αντιγράψεις κείμενο από μια φωτογραφία σελίδας, πινακίδας ή απόδειξης.

## Τι θα φτιάξεις

Εκτέλεσε το σενάριο και διάλεξε μια φωτογραφία. Το κείμενό της εμφανίζεται και αντιγράφεται στο πρόχειρο.

## Τι χρειάζεσαι

- Το Cove ανοιχτό στην οθόνη του iPhone ή του iPad, ώστε να εμφανιστεί το παράθυρο επιλογής φωτογραφίας.
- Η επιλογή φωτογραφίας δεν απαιτεί άδεια, καθώς το σύστημα κοινοποιεί μόνο τη φωτογραφία που διαλέγεις. Η αναγνώριση γίνεται στη συσκευή χωρίς σύνδεση στο διαδίκτυο.

<a id="in-python"></a>

## Το σενάριο σε Python

Αποθήκευσέ το ως `Scripts/photo_text.py`.

```python
import sys

import cove

photo = cove.media.photo_picker.pick_single(type="image")
if photo is None:
    sys.exit("No photo picked.")

result = cove.media.scan.text(path=photo["path"])
if not result["text"]:
    sys.exit("No text found in the photo.")

print(result["text"])
cove.copy(text=result["text"])
cove.ui.toast(text=f"Copied {len(result['lines'])} lines", style="success")
```

- Η `pick_single` αντιγράφει τη φωτογραφία στο `~/Cove SDK/Photos` και επιστρέφει `{path, type, width, height, ...}`. Αν ακυρώσεις, επιστρέφει `None`.
- Η `scan.text` επιστρέφει `{text, lines}`. Κάθε γραμμή έχει `text`, `confidence` (από 0 έως 1) και `box`, που δίνει τη θέση της ως κλάσματα των διαστάσεων της εικόνας με αφετηρία την πάνω αριστερή γωνία.
- Οι φωτογραφίες είναι συχνά σε μορφή HEIC. Η `scan.text` διαβάζει HEIC, JPEG και PNG.

<a id="in-node"></a>

## Το σενάριο σε Node

Αποθήκευσέ το ως `Scripts/photo-text.mjs`.

```js
import { data, media, ui } from 'cove';

const photo = await media.photoPicker.pickSingle({ type: 'image' });
if (!photo) {
  console.error('No photo picked.');
  process.exit(1);
}

const result = await media.scan.text({ path: photo.path });
if (!result.text) {
  console.error('No text found in the photo.');
  process.exit(1);
}

console.log(result.text);
await data.clipboard.write({ text: result.text });
await ui.toast({ text: `Copied ${result.lines.length} lines`, style: 'success' });
```

## Εκτέλεση

Άγγιξε «Εκτέλεση» στο πρόγραμμα επεξεργασίας του σεναρίου ή πληκτρολόγησε την παρακάτω εντολή στο τερματικό.

```sh
python3 Scripts/photo_text.py
```

Αν η εικόνα βρίσκεται ήδη στον φάκελο του Cove, μπορείς να τη χρησιμοποιήσεις από το τερματικό.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Οι διαδρομές είναι απόλυτες ή σχετικές με τον φάκελο του Cove («Στο iPhone μου» › Cove στην εφαρμογή Αρχεία).

## Καλύτερα αποτελέσματα

- Αν ξέρεις τις γλώσσες, δώσ' τες με σειρά προτίμησης, π.χ. `languages=["en-US", "zh-Hans"]`. Από προεπιλογή εντοπίζονται αυτόματα.
- Το `level="fast"` είναι πιο γρήγορο για μεγάλα, ευανάγνωστα γράμματα. Η προεπιλογή `accurate` είναι καλύτερη για μικρά γράμματα.
- Κράτησε μόνο τις γραμμές που αναγνώρισε το μοντέλο με αρκετή βεβαιότητα, με `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Άλλοι τρόποι να πάρεις την εικόνα

- Για πολλές φωτογραφίες μαζί, η `cove.media.photo_picker.pick(limit=0)` επιστρέφει λίστα (το 0 σημαίνει χωρίς όριο).
- Για νέα φωτογραφία, η `cove.media.camera.take_photo()` ζητά πρόσβαση στην κάμερα την πρώτη φορά.
- Για σάρωση εγγράφου, η `cove.media.scan.document()` ανοίγει τον σαρωτή εγγράφων του συστήματος, ισιώνει κάθε σελίδα και επιστρέφει τις διαδρομές των εικόνων με τη σειρά. Πέρασε καθεμία στην `scan.text`.
- Για το πιο πρόσφατο στιγμιότυπο οθόνης, η `cove.media.photo_library.get_latest(limit=1)` επιστρέφει τις πιο πρόσφατες φωτογραφίες και στιγμιότυπα χωρίς παράθυρο επιλογής. Χρειάζεται πρόσβαση σε ολόκληρη τη βιβλιοθήκη φωτογραφιών, οπότε το σύστημα ζητά άδεια την πρώτη φορά.
- Για κωδικούς QR και γραμμωτούς κώδικες, η `cove.media.scan.barcode_in_image(path=...)` τους διαβάζει από μια εικόνα.

## Τι μπορεί να πάει στραβά

- `needs-foreground` — Το παράθυρο επιλογής χρειάζεται το Cove στην οθόνη. Από συντόμευση στο παρασκήνιο, δώσε ένα αρχείο και κάλεσε μόνο την `scan.text`, που λειτουργεί χωρίς παράθυρο.
- `invalid-input` — Η διαδρομή δεν δείχνει σε αρχείο. Οι διαδρομές είναι απόλυτες ή σχετικές με τον φάκελο του Cove.
- `permission-denied` — Εμφανίζεται μόνο για την κάμερα, τον σαρωτή εγγράφων ή την `photo_library.get_latest` όταν η πρόσβαση έχει απενεργοποιηθεί. Ενεργοποίησέ τη στις Ρυθμίσεις › Εφαρμογές › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Επόμενα βήματα

- Το `photo_text.py` στον φάκελο `cove-sdk` των παραδειγμάτων του Cove είναι έτοιμο για εκτέλεση. Στον ίδιο φάκελο το `camera_and_photos.py` τραβά φωτογραφία, αποθηκεύει μια εικόνα στις Φωτογραφίες και βρίσκει το πιο πρόσφατο στιγμιότυπο οθόνης.
- Συνόψισε ή μετάφρασε το κείμενο με τους οδηγούς [Σύνοψη κειμένου από το πρόχειρο](summarize-clipboard.md) και [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Αποθήκευσε το αποτέλεσμα ως υπόμνηση με την [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Βρες όλες τις μεθόδους σάρωσης στην [Τεκμηρίωση του media](../reference/media.md#media.scan.text).

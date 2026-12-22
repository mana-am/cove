# Ξεκινώντας

Το πρώτο σας σενάριο Cove SDK χρειάζεται λίγα μόνο λεπτά: στέλνει μια ειδοποίηση και λέει «γεια» δυνατά. Χρειάζεστε μόνο το Cove και τίποτα άλλο: η μονάδα `cove` (το τμήμα του Cove με το οποίο επικοινωνούν τα σενάριά σας) είναι ενσωματωμένη, οπότε δεν χρειάζεται να εγκαταστήσετε τίποτα.

## Python

Δημιουργήστε ένα αρχείο με όνομα `hello.py` σε οποιονδήποτε φάκελο έχετε ανοιχτό στο Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Πατήστε ▶ (Εκτέλεση) επάνω δεξιά στον επεξεργαστή ή πληκτρολογήστε `python3 hello.py` στο τερματικό του Cove. Την πρώτη φορά, το iOS ρωτά αν επιτρέπεται στο Cove να στέλνει ειδοποιήσεις: πατήστε Να επιτρέπεται. Στη συνέχεια εμφανίζεται η ειδοποίηση και η συσκευή σας λέει «Hello from Cove».

Στην Python κάθε κλήση περιμένει μέχρι να ολοκληρωθεί και επιστρέφει το αποτέλεσμα. Τα ονόματα χρησιμοποιούν κάτω παύλες και κάθε παράμετρος (μια τιμή που δίνετε στην κλήση) έχει όνομα: `title="..."`.

### Cove Python και Linux Python

Το Cove περιλαμβάνει δύο περιβάλλοντα Python και η μονάδα `cove` λειτουργεί και στα δύο:

- **Cove Python (`python3`, `pip`, το κουμπί ▶ Εκτέλεση, σημειωματάρια και Συντομεύσεις)**: Python 3.14 που εκτελείται εγγενώς μέσα στην εφαρμογή. Ξεκινά σε χιλιοστά του δευτερολέπτου, λειτουργεί εκτός σύνδεσης με NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` και `apple_fm_sdk` ήδη ενσωματωμένα, και σας επιτρέπει να εγκαθιστάτε πακέτα καθαρής Python με `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` ή `COVE_PYTHON_DISABLE=1`)**: η πλήρης Linux Python μέσα στο περιβάλλον τερματικού του Cove. Χρησιμοποιήστε την όταν ένα πακέτο χρειάζεται εγγενή μεταγλώττιση C/Rust ή βιβλιοθήκες συστήματος Linux, ή όταν εργάζεστε με αρχεία εκτός των φακέλων του Cove.

## JavaScript και TypeScript

Δημιουργήστε ένα αρχείο με όνομα `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Πατήστε ▶ (Εκτέλεση) ή πληκτρολογήστε `node hello.mjs` στο τερματικό. Στο Node κάθε κλήση επιστρέφει ένα Promise: ο τρόπος της JavaScript να λέει «η απάντηση έρχεται λίγο αργότερα». Γράψτε `await` μπροστά από την κλήση για να την περιμένετε. Οι παράμετροι είναι ένα αντικείμενο, `{ title: '...' }`. Η κατάληξη `.mjs` σάς επιτρέπει να χρησιμοποιείτε `await` στο ανώτερο επίπεδο του αρχείου. Σε ένα αρχείο `.js`, χρησιμοποιήστε `const { notify } = require('cove')` μέσα σε μια συνάρτηση `async`. Προτιμάτε TypeScript; Ονομάστε το αρχείο `hello.ts`: το Cove το εκτελεί όπως είναι και ο επεξεργαστής γνωρίζει τους τύπους κάθε μεθόδου.

## Το τερματικό

Οποιοδήποτε πρόγραμμα στο τερματικό του Cove μπορεί να χρησιμοποιήσει το SDK με `cove call`, οπότε λειτουργεί και από Bash, PHP, Ruby και προγράμματα Linux:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

Το `cove call` δέχεται το πλήρες όνομα της μεθόδου και τις παραμέτρους της ως JSON (δεδομένα γραμμένα ως κείμενο, όπως `{"text":"Hi"}`) και εκτυπώνει το αποτέλεσμα ως JSON. Όταν δεν υπάρχει αποτέλεσμα (`null`, για παράδειγμα μετά από Ακύρωση), δεν εκτυπώνει τίποτα. Το `cove methods` παραθέτει κάθε μέθοδο και αν μπορεί να χρησιμοποιηθεί αυτή τη στιγμή.

## Κάντε μια ερώτηση

Τα παράθυρα διαλόγου λειτουργούν με τον ίδιο τρόπο. Αυτό το σενάριο ζητά το όνομά σας και σας χαιρετά:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

Όταν πατάτε Ακύρωση, η κλήση επιστρέφει `None` στην Python και `null` στο Node. Αυτό δεν είναι σφάλμα.

## Όταν κάτι πάει στραβά

Μια κλήση που δεν λειτουργεί προκαλεί ένα σφάλμα με έναν κωδικό που εξηγεί τον λόγο:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

Οι πιο συνηθισμένοι κωδικοί: `permission-denied` (αρνηθήκατε μια άδεια· αλλάξτε την από Ρυθμίσεις › Εφαρμογές › Cove) και `needs-foreground` (η μέθοδος εμφανίζει κάτι στην οθόνη, οπότε το Cove πρέπει να είναι ανοιχτό). Κάθε κωδικός, με απλά λόγια και με το τι πρέπει να κάνετε: [Όταν κάτι πάει στραβά](troubleshooting.md).

## Έτοιμα προς εκτέλεση παραδείγματα

Το Cove περιλαμβάνει σύντομα παραδείγματα σεναρίων για κάθε μέρος του SDK. Επιλέξτε **Αρχείο › Άνοιγμα παραδειγμάτων** στο Cove (ή αγγίξτε παρατεταμένα το εικονίδιο του Cove και επιλέξτε **Παραδείγματα και μαθήματα**), ανοίξτε τον φάκελο `cove-sdk`, ανοίξτε ένα αρχείο και πατήστε ▶. Το [Παραδείγματα](examples.md) τα παραθέτει όλα, με το τι κάνει το καθένα και την άδεια που μπορεί να ζητήσει.

- `hello_device.py`: τα παραπάνω σενάρια σε ένα αρχείο: πληροφορίες συσκευής, ένα άγγιγμα που μπορείτε να νιώσετε, μια πρόταση δυνατά.
- `dialogs.py`: πεδία κειμένου, λίστες, ημερομηνίες, ειδοποιήσεις και πλαίσια.
- `notifications.py`: μια ειδοποίηση με κουμπιά που εκτελεί ξανά το σενάριο όταν την πατάτε.
- `device_status.sh`: το ίδιο από bash, με `cove call` και `jq`.

Κάθε παράδειγμα διαχειρίζεται μια λειτουργία που δεν διαθέτει η συσκευή (ένας προσομοιωτής δεν έχει κάμερα) με ένα σύντομο μήνυμα, ώστε να μπορείτε να τα εκτελέσετε όλα.

## Επόμενα βήματα

- Φτιάξτε ένα widget οθόνης Αφετηρίας: [Widget νερού](guides/water-widget.md).
- Λάβετε τα σημερινά συμβάντα κάθε πρωί: [Πρωινή ατζέντα](guides/morning-agenda.md).
- Εκτελέστε ένα σενάριο από τις Συντομεύσεις ή το Siri: [Συντομεύσεις](guides/shortcuts.md).
- Μιλήστε με το μοντέλο στη συσκευή της Apple με το δικό της πακέτο Python της Apple, τον ίδιο κώδικα όπως σε Mac: [Το πακέτο Python της Apple (apple_fm_sdk)](apple-foundation-models.md).
- Αφήστε έναν βοηθό AI να γράψει σενάρια για εσάς: εκτελέστε **Cove SDK: Add Instructions for AI to This Project** από την παλέτα εντολών ή δείτε [Χρήση με βοηθούς AI](ai-assistants.md).
- Ανοίξτε αυτή την τεκμηρίωση από το Cove: εκτελέστε **Cove SDK: Open Documentation** από την παλέτα εντολών ή το μενού Βοήθεια. Την ανοίγει στον ιστότοπο στη γλώσσα σας, ή το αγγλικό αντίγραφο που είναι ενσωματωμένο στο Cove όταν είστε εκτός σύνδεσης.
- Δείτε κάθε μέθοδο: [Αναφορά](reference/index.md).

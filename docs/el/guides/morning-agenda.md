# Η μέρα σου σε μία πρωινή γνωστοποίηση

Ένα σενάριο περίπου 20 γραμμών διαβάζει τα σημερινά γεγονότα από την εφαρμογή Ημερολόγιο και τα στέλνει σε μία γνωστοποίηση. Ένας αυτοματισμός στις Συντομεύσεις το εκτελεί κάθε πρωί χωρίς να ανοίγει το Cove.

## Τι θα φτιάξεις

Στις 7:00 εμφανίζεται η γνωστοποίηση «3 γεγονότα σήμερα», με μία γραμμή ανά γεγονός («09:30 Σύσκεψη ομάδας», «13:00 Φαγητό με τον Σαμ»). Αν δεν έχεις προγραμματίσει κάτι για σήμερα, θα το γράφει.

## Τι χρειάζεσαι

- Cove σε iPhone ή iPad, με τον φάκελο του Cove στην εφαρμογή Αρχεία («Στο iPhone μου» › Cove).
- Πρόσβαση στα ημερολόγιά σου και άδεια εμφάνισης γνωστοποιήσεων. Το Cove ζητά και τις δύο άδειες την πρώτη φορά. Εκτέλεσε λοιπόν το σενάριο μία φορά στο Cove πριν το αυτοματοποιήσεις.
- Την εφαρμογή Συντομεύσεις για την καθημερινή εκτέλεση.

<a id="in-python"></a>

## Το σενάριο σε Python

Αποθήκευσέ το ως `Scripts/agenda.py` στον φάκελο του Cove.

```python
from datetime import date, datetime, timedelta

import cove

today = date.today()
events = cove.pim.calendar.get_events(
    start_date=today.isoformat(),
    end_date=(today + timedelta(days=1)).isoformat(),
)

lines = []
for event in events:
    if event["allDay"]:
        lines.append(f"All day  {event['title']}")
    else:
        start = datetime.fromisoformat(event["startDate"]).astimezone()
        lines.append(f"{start:%H:%M}  {event['title']}")

if lines:
    title = f"{len(lines)} event{'s' if len(lines) > 1 else ''} today"
    body = "\n".join(lines)
else:
    title, body = "Nothing planned today", "Enjoy the free day."

cove.notify(title=title, body=body, id="morning-agenda")
print(title)
print(body)
```

Η `get_events` επιστρέφει όλα τα γεγονότα ανάμεσα στις δύο ημερομηνίες, σε χρονολογική σειρά. Τα επαναλαμβανόμενα γεγονότα εμφανίζονται μία φορά για κάθε ημέρα που πραγματοποιούνται. Οι ημερομηνίες επιστρέφονται ως κείμενο ISO 8601 και η `astimezone()` τις μετατρέπει στην τοπική σου ώρα.

Χάρη στο `id`, η νέα γνωστοποίηση αντικαθιστά τη χθεσινή, ώστε στο Κέντρο γνωστοποιήσεων να μένει μόνο μία.

<a id="in-node"></a>

## Το σενάριο σε Node

Αποθήκευσέ το ως `Scripts/agenda.mjs`.

```js
import { pim, extension } from 'cove';

const today = new Date();
const day = (d) => d.toLocaleDateString('en-CA'); // YYYY-MM-DD, local time
const tomorrow = new Date(today.getTime() + 24 * 60 * 60 * 1000);

const events = await pim.calendar.getEvents({ startDate: day(today), endDate: day(tomorrow) });

const lines = events.map((e) => {
  if (e.allDay) return `All day  ${e.title}`;
  const time = new Date(e.startDate).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  return `${time}  ${e.title}`;
});

const title = lines.length ? `${lines.length} event${lines.length > 1 ? 's' : ''} today` : 'Nothing planned today';
const body = lines.length ? lines.join('\n') : 'Enjoy the free day.';

await extension.notification.send({ title, body, id: 'morning-agenda' });
console.log(title);
console.log(body);
```

## Εκτέλεσέ το μία φορά στο Cove

Άνοιξε το αρχείο και άγγιξε «Εκτέλεση» ή πληκτρολόγησε την παρακάτω εντολή στο τερματικό.

```sh
python3 Scripts/agenda.py
```

Το Cove ζητά πρόσβαση στα ημερολόγιά σου και έπειτα άδεια εμφάνισης γνωστοποιήσεων. Άγγιξε «Να επιτρέπεται» και τις δύο φορές. Η γνωστοποίηση εμφανίζεται αμέσως, ακόμα κι αν το Cove είναι ανοιχτό.

Μπορείς επίσης να δοκιμάσεις τα επιμέρους βήματα στο τερματικό.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Την πρώτη φορά που ένα πρόγραμμα του τερματικού διαβάζει το ημερολόγιό σου, το Cove ζητά μία φορά άδεια πρόσβασης για τα προγράμματα του τερματικού.

## Εκτέλεση κάθε πρωί

1. Άνοιξε την εφαρμογή Συντομεύσεις και άγγιξε «Αυτοματισμός».
2. Άγγιξε το κουμπί συν, επίλεξε «Ώρα της ημέρας», όρισε 7:00 και «Καθημερινά» και επίλεξε «Άμεση εκτέλεση».
3. Πρόσθεσε την ενέργεια **Εκτέλεση σεναρίου Python** του Cove. Στο πεδίο «Σενάριο» βάλε `Scripts/agenda.py`.
4. Για την έκδοση Node, πρόσθεσε την ενέργεια **Εκτέλεση εντολής κελύφους** με την εντολή `node Scripts/agenda.mjs`.

Η ενέργεια εκτελεί το σενάριο χωρίς να ανοίγει το Cove και επιστρέφει ό,τι εμφάνισε το σενάριο. Οι κλήσεις ημερολογίου και γνωστοποιήσεων λειτουργούν χωρίς παράθυρο. Για τους διαλόγους απαιτείται παράθυρο. Δες τις [Έννοιες](../concepts.md).

## Τι μπορεί να πάει στραβά

- `permission-denied` — Η πρόσβαση στο ημερολόγιο ή οι γνωστοποιήσεις έχουν απενεργοποιηθεί. Ενεργοποίησέ τες στις Ρυθμίσεις › Εφαρμογές › Cove.
- `needs-foreground` — Εκκρεμεί η απάντηση στο αίτημα άδειας. Εκτέλεσε το σενάριο μία φορά στο Cove.
- Αν δεν εμφανίζεται η γνωστοποίηση, έλεγξε τις λειτουργίες Συγκέντρωσης και τις Ρυθμίσεις › Γνωστοποιήσεις › Cove.

Μπορείς να χειριστείς τα σφάλματα μέσα στο σενάριο.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Επόμενα βήματα

- Δοκίμασε τα έτοιμα παραδείγματα στον φάκελο `cove-sdk` του Cove. Το `calendar_today.mjs` διαβάζει τα σημερινά γεγονότα και το `notifications.py` εμφανίζει μια γνωστοποίηση με κουμπιά που εκτελούν σενάριο.
- Πρόσθεσε τις σημερινές υπομνήσεις με την [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) και το `due_before`.
- Πρόσθεσε τον καιρό με την [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (δες [Τοποθεσία και καιρός](location-weather.md)).
- Μπορείς επίσης να προγραμματίσεις τη γνωστοποίηση από το Cove. Η `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` επαναλαμβάνει ένα σταθερό κείμενο. Ο παραπάνω αυτοματισμός συνθέτει νέο κείμενο κάθε μέρα.

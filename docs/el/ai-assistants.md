# Χρήση με βοηθούς AI

Οι βοηθοί AI, όπως τα ChatGPT, Claude, Codex, Cursor και GitHub Copilot, μπορούν να γράφουν σενάρια Cove για εσάς, μόλις γνωρίσουν το Cove SDK. Το Cove δημοσιεύει όσα χρειάζονται: ένα skill, μια σύντομη σημείωση για το έργο σας και ολόκληρη την τεκμηρίωση σε ένα αρχείο.

## Ο πιο γρήγορος τρόπος: ένας σύνδεσμος

Σε έναν βοηθό συνομιλίας, ξεκινήστε το αίτημά σας με τον σύνδεσμο προς ολόκληρη την τεκμηρίωση:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Εάν ο βοηθός δεν μπορεί να ανοίξει συνδέσμους, κατεβάστε το αρχείο και επισυνάψτε το στη συνομιλία.

## Στο Cove: μία εντολή

Ανοίξτε το έργο σας στο Cove και εκτελέστε **Cove SDK: Add Instructions for AI to This Project** από το μενού Βοήθεια ή την Παλέτα εντολών (τη λίστα με δυνατότητα αναζήτησης όλων των εντολών του Cove· ⇧⌘P στο πληκτρολόγιο). Προσθέτει μια ενότητα Cove SDK στο `AGENTS.md` του έργου και το skill `cove-sdk` στα `.agents/skills/` και `.claude/skills/` (ως αντίγραφα, όχι συνδέσμους).

Τα αρχεία ταξιδεύουν μαζί με το έργο μέσω iCloud Drive ή Git, ώστε το εργαλείο AI στον υπολογιστή σας να τα βρίσκει και τα σενάρια που γράφει να εκτελούνται στο Cove.

Το Cove AI, η ενσωματωμένη συνομιλία του Cove με το δικό σας κλειδί API, γνωρίζει ήδη το SDK και μπορεί να αναζητά ακριβείς παραμέτρους μεθόδων και παραδείγματα κατά παραγγελία. Δεν χρειάζεται καμία ρύθμιση.

Το Cove περιλαμβάνει επίσης μια έκδοση ανοιχτού κώδικα του πράκτορα **Cline** με δικό σας κλειδί API στην πλαϊνή μπάρα. Εκτελέστε την παραπάνω εντολή στο έργο σας, ώστε και το Cline να διαβάζει το `AGENTS.md` και το skill `cove-sdk`.

## Χειροκίνητα: το skill

Ένα skill είναι ένας φάκελος οδηγιών που διαβάζει ένα εργαλείο AI όταν το απαιτεί μια εργασία. Το skill του Cove SDK περιέχει έναν σύντομο οδηγό (`SKILL.md`), μια λίστα με κάθε μέθοδο (`INDEX.md`) και την πλήρη αναφορά (`references/`).

1. Κατεβάστε το [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) και αποσυμπιέστε το. Θα λάβετε έναν φάκελο με όνομα `cove-sdk`.
2. Τοποθετήστε αυτόν τον φάκελο εκεί όπου το εργαλείο σας αναζητά skills. Claude Code: `.claude/skills/cove-sdk` στο έργο σας ή `~/.claude/skills/cove-sdk` για κάθε έργο. Codex: `.agents/skills/cove-sdk` στο έργο σας ή `~/.agents/skills/cove-sdk`.
3. Ζητήστε ό,τι θέλετε, όπως «ένα σενάριο Cove που διαβάζει το κείμενο σε μια φωτογραφία». Το εργαλείο ανοίγει το skill από μόνο του όταν η εργασία αφορά το Cove.

Το Cursor, το GitHub Copilot και άλλα εργαλεία που δεν διαβάζουν skills χρησιμοποιούν την παρακάτω σημείωση.

## Οποιοδήποτε εργαλείο: η σημείωση AGENTS.md

Πολλά εργαλεία AI διαβάζουν ένα αρχείο με όνομα `AGENTS.md` στην κορυφή του έργου σας. Αντιγράψτε [τη σημείωση του Cove SDK](https://coveide.app/docs/skill/AGENTS.md) σε αυτό. Είναι σύντομη: οι κανόνες για Python, Node και το τερματικό, σφάλματα, δικαιώματα, αρχεία και πού θα βρείτε κάθε μέθοδο.

Το ίδιο κείμενο λειτουργεί στα `CLAUDE.md` (Claude Code) και `.github/copilot-instructions.md` (GitHub Copilot).

## Συμβουλές για καλά αποτελέσματα

- Πείτε πού εκτελείται το σενάριο: «ένα σενάριο για το Cove στο iPhone», σε Python, Node ή στο τερματικό.
- Ζητήστε του να χειρίζεται την Ακύρωση (`None` στην Python, `null` στο Node) και σφάλματα που μπορείτε να διορθώσετε, όπως `permission-denied`.
- Εκτελέστε το νέο σενάριο μία φορά στο Cove με την εφαρμογή ανοιχτή, ώστε το iOS να μπορεί να ζητήσει δικαιώματα.
- Εάν ένα όνομα δεν υπάρχει, το σενάριο σταματά με σφάλμα. Ζητήστε από τον βοηθό να ελέγξει το όνομα στο `INDEX.md`.

## Κάθε αρχείο

| Αρχείο | Τι είναι |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Μια λίστα με τις ιστοσελίδες και την τεκμηρίωση του Cove, για εργαλεία AI. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Μια λίστα μόνο με τις σελίδες τεκμηρίωσης. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Ολόκληρη η τεκμηρίωση σε ένα αρχείο Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Το skill, ως φάκελος προς αποσυμπίεση. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Ο οδηγός του skill, με [INDEX.md](https://coveide.app/docs/skill/INDEX.md) και `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Η σημείωση για το `AGENTS.md` ενός έργου. |

Κάθε σελίδα αυτής της τεκμηρίωσης είναι επίσης απλό Markdown, στη διεύθυνσή της με `.md` στη θέση της τελευταίας καθέτου, όπως [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Η αρχική σελίδα είναι η [docs/index.md](https://coveide.app/docs/index.md).

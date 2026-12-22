# Ένα widget με κουμπί για τα ποτήρια νερού

Ένα σκριπτ ορίζει τη διάταξη του widget με το `extension.widget.set`. Το widget τη δείχνει στην οθόνη Αφετηρίας και το κουμπί εκτελεί ένα δεύτερο σκριπτ, που προσθέτει ένα ποτήρι και ενημερώνει το widget χωρίς να ανοίξει το Cove.

## Τι θα φτιάξετε

Ένα μικρό widget με μια σταγόνα, την ένδειξη «5 από 8 ποτήρια», μια γραμμή προόδου και ένα κουμπί «+1 ποτήρι». Κάθε πάτημα προσθέτει ένα ποτήρι. Η μέτρηση αρχίζει από την αρχή κάθε μέρα.

## Τι χρειάζεστε

- Το Cove σε iPhone ή iPad. Τα widget δεν χρειάζονται άδειες.
- Τρία μικρά αρχεία στον υποφάκελο `water` του φακέλου του Cove (Στο iPhone μου › Cove › water).

## Πώς λειτουργούν τα widget με σκριπτ

- Το σκριπτ στέλνει μια διάταξη με στοίβες, κείμενο, σύμβολα, μια γραμμή προόδου και κουμπιά. Το Cove την αποθηκεύει και το widget «Cove Script» την εμφανίζει.
- Το widget κρατά την τελευταία διάταξη ώσπου κάποιο σκριπτ να καλέσει ξανά το `set`. Η εμφάνιση της διάταξης από μόνη της δεν εκτελεί το σκριπτ.
- Κάθε κουμπί ορίζει ένα σκριπτ. Όταν το πατήσετε, το σκριπτ εκτελείται στο παρασκήνιο και το widget εμφανίζεται ξανά με τη νέα διάταξη.
- Τα σκριπτ που εκτελούνται από κουμπί δεν εμφανίζουν στοιχεία στην οθόνη. Οι διάλογοι, τα εργαλεία επιλογής και άλλες μέθοδοι που απαιτούν ανοιχτό Cove επιστρέφουν `needs-foreground`.

<a id="in-python"></a>

## Τα σκριπτ σε Python

Το `water/water.py` κρατά τη μέτρηση και εμφανίζει το widget.

```python
import json
from datetime import date
from pathlib import Path

import cove

GOAL = 8
STATE = Path(__file__).with_name("count.json")


def load():
    try:
        state = json.loads(STATE.read_text())
    except (FileNotFoundError, ValueError):
        state = {}
    if state.get("day") != date.today().isoformat():
        state = {"day": date.today().isoformat(), "glasses": 0}
    return state


def save(state):
    STATE.write_text(json.dumps(state))


def show(state):
    glasses = state["glasses"]
    cove.extension.widget.set(
        id="water",
        spec={
            "background": "#E8F4FF",
            "content": {"type": "vstack", "alignment": "leading", "spacing": 6, "children": [
                {"type": "symbol", "name": "drop.fill", "size": 24, "color": "blue"},
                {"type": "text", "text": f"{glasses} of {GOAL} glasses", "size": 18, "weight": "bold"},
                {"type": "progress", "value": min(glasses, GOAL), "total": GOAL, "color": "blue"},
                {"type": "button", "script": "water/add.py", "title": "+1 glass"},
            ]},
        },
        refresh={"script": "water/show.py", "minutes": 60},
    )
```

Το κουμπί εκτελεί το `water/add.py`.

```python
import water

state = water.load()
state["glasses"] += 1
water.save(state)
water.show(state)
```

Το `water/show.py` εμφανίζει το widget χωρίς να προσθέσει ποτήρι. Εκτελέστε το μία φορά για να δημιουργήσετε το widget. Το παραπάνω `refresh` το εκτελεί και περίπου κάθε ώρα, ώστε κάθε νέα μέρα να ξεκινά από το μηδέν.

```python
import water

water.show(water.load())
```

<a id="in-node"></a>

## Τα σκριπτ σε Node

`water/water.mjs`:

```js
import { readFileSync, writeFileSync } from 'node:fs';
import { extension } from 'cove';

const GOAL = 8;
const STATE = new URL('./count.json', import.meta.url);
const today = () => new Date().toLocaleDateString('en-CA'); // YYYY-MM-DD, local time

export function load() {
  let state = {};
  try { state = JSON.parse(readFileSync(STATE, 'utf8')); } catch {}
  return state.day === today() ? state : { day: today(), glasses: 0 };
}

export function save(state) {
  writeFileSync(STATE, JSON.stringify(state));
}

export async function show(state) {
  await extension.widget.set({
    id: 'water',
    spec: {
      background: '#E8F4FF',
      content: { type: 'vstack', alignment: 'leading', spacing: 6, children: [
        { type: 'symbol', name: 'drop.fill', size: 24, color: 'blue' },
        { type: 'text', text: `${state.glasses} of ${GOAL} glasses`, size: 18, weight: 'bold' },
        { type: 'progress', value: Math.min(state.glasses, GOAL), total: GOAL, color: 'blue' },
        { type: 'button', script: 'water/add.mjs', title: '+1 glass' },
      ] },
    },
    refresh: { script: 'water/show.mjs', minutes: 60 },
  });
}
```

`water/add.mjs`:

```js
import { load, save, show } from './water.mjs';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.mjs`:

```js
import { load, show } from './water.mjs';

await show(load());
```

<a id="in-tsx"></a>

## Τα σκριπτ σε TypeScript με JSX

Σε ένα αρχείο `.tsx` μπορείτε να γράψετε τη διάταξη σε JSX. Τα `VStack`, `Symbol`, `Text`, `Progress`, `Button` και τα υπόλοιπα στοιχεία προέρχονται από το `cove`. Το καθένα δημιουργεί τον ίδιο κόμβο όπως παραπάνω. Για παράδειγμα, το `<Text size={18}>Hi</Text>` αντιστοιχεί στο `{ type: 'text', text: 'Hi', size: 18 }`. Το πρόγραμμα επεξεργασίας συμπληρώνει τις ιδιότητες των στοιχείων και επισημαίνει τα λάθη.

`water/water.tsx`:

```tsx
/** @jsxImportSource cove */
import { readFileSync, writeFileSync } from 'node:fs';
import { extension, VStack, Symbol, Text, Progress, Button } from 'cove';

const GOAL = 8;
const STATE = new URL('./count.json', import.meta.url);
const today = () => new Date().toLocaleDateString('en-CA'); // YYYY-MM-DD, local time

export type State = { day: string; glasses: number };

export function load(): State {
  let state: Partial<State> = {};
  try { state = JSON.parse(readFileSync(STATE, 'utf8')); } catch {}
  return state.day === today() ? (state as State) : { day: today(), glasses: 0 };
}

export function save(state: State) {
  writeFileSync(STATE, JSON.stringify(state));
}

export async function show(state: State) {
  await extension.widget.set({
    id: 'water',
    spec: {
      background: '#E8F4FF',
      content: (
        <VStack alignment="leading" spacing={6}>
          <Symbol name="drop.fill" size={24} color="blue" />
          <Text size={18} weight="bold">{state.glasses} of {GOAL} glasses</Text>
          <Progress value={Math.min(state.glasses, GOAL)} total={GOAL} color="blue" />
          <Button script="water/add.ts">+1 glass</Button>
        </VStack>
      ),
    },
    refresh: { script: 'water/show.ts', minutes: 60 },
  });
}
```

`water/add.ts`:

```ts
import { load, save, show } from './water.tsx';

const state = load();
state.glasses += 1;
save(state);
await show(state);
```

`water/show.ts`:

```ts
import { load, show } from './water.tsx';

await show(load());
```

Πώς λειτουργεί εδώ το JSX

- Η πρώτη γραμμή, `/** @jsxImportSource cove */`, ενημερώνει το TypeScript και το πρόγραμμα επεξεργασίας ότι το JSX του αρχείου δημιουργεί διατάξεις widget. Χωρίς αυτήν, το Cove εκτελεί κανονικά ένα αρχείο `.tsx` που εισάγει το `cove` και δεν αναφέρει το React, αλλά το πρόγραμμα επεξεργασίας εμφανίζει σφάλματα. Για να ισχύει η ρύθμιση σε ολόκληρο τον φάκελο, προσθέστε το `{"compilerOptions": {"jsx": "react-jsx", "jsxImportSource": "cove"}}` στο `tsconfig.json` του.
- Το κείμενο μέσα στο `<Text>` είναι αυτό που εμφανίζεται. Το κείμενο μέσα στο `<Button>` ή στο `<Link>` είναι ο τίτλος του, ενώ τα υπόλοιπα θυγατρικά στοιχεία καθορίζουν την εμφάνιση.
- Το κείμενο μέσα σε στοίβα γίνεται κόμβος κειμένου. Οι τιμές `null`, `false` και `undefined` παραλείπονται, οπότε λειτουργεί και το `{done && <Text>Done</Text>}`. Οι λίστες που επιστρέφει το `map` ενσωματώνονται χωρίς επιπλέον επίπεδο.
- Τα δικά σας στοιχεία είναι συναρτήσεις που επιστρέφουν έναν κόμβο, όπως η `function Drop() { return <Symbol name="drop.fill" />; }`.
- Μπορείτε να συνδυάζετε JSX και αντικείμενα. Ένα θυγατρικό στοιχείο μπορεί να είναι το `{ type: 'divider' }`. Σε αρχείο `.mjs` χωρίς JSX, καλέστε τα στοιχεία ως συναρτήσεις, όπως `Text({ children: 'Hi' })`.
- Ο κόμβος `date` ονομάζεται `DateText`, ώστε να μπορείτε να συνεχίσετε να χρησιμοποιείτε το `Date` της JavaScript. Το `Symbol` καλύπτει το ομώνυμο `Symbol` της JavaScript στο συγκεκριμένο αρχείο. Αν χρειάζεστε και τα δύο, εισαγάγετε το στοιχείο με άλλο όνομα, όπως `import { Symbol as Icon } from 'cove'`.

## Προσθήκη στην οθόνη Αφετηρίας

1. Εκτελέστε μία φορά το `water/show.py` (ή το `water/show.mjs`, `water/show.ts`) στο Cove. Πατήστε Run ή πληκτρολογήστε `python3 water/show.py` στο τερματικό από τον φάκελο του Cove.
2. Αγγίξτε παρατεταμένα την οθόνη Αφετηρίας, πατήστε «Επεξεργασία» και μετά «Προσθήκη widget». Βρείτε το Cove και επιλέξτε **Cove Script**. Επιλέξτε το μικρό μέγεθος και προσθέστε το widget.
3. Αγγίξτε παρατεταμένα το νέο widget και πατήστε «Επεξεργασία widget». Επιλέξτε **water**.
4. Πατήστε «+1 glass». Ο αριθμός αυξάνεται ύστερα από λίγο.

Οι διαδρομές των σκριπτ σε μια διάταξη (`script` του κουμπιού, `refresh`) μπορούν να είναι σχετικές με τον φάκελο του Cove ή απόλυτες.

## Βασικά στοιχεία της διάταξης

Ένας κόμβος έχει τη μορφή `{"type": ..., ...}`. Οι στοίβες έχουν και `children`. Οι τύποι είναι `vstack`, `hstack`, `zstack`, `text`, `symbol` (όνομα συμβόλου SF), `image` (διαδρομή αρχείου που το Cove αντιγράφει και μικραίνει), `spacer`, `divider`, `date` (ζωντανή αντίστροφη μέτρηση ή σχετικός χρόνος), `gauge`, `progress`, `button` και `link`. Κάθε κόμβος δέχεται `padding`, `frame`, `background`, `cornerRadius`, `opacity` και `foreground`. Ορίστε χρώματα με `#RRGGBB` ή με ονόματα όπως `blue`, `secondary` ή `accent`. Μια λίστα χρωμάτων δημιουργεί διαβάθμιση.

Στο JSX, οι τύποι είναι στοιχεία με τις ίδιες ιδιότητες: `VStack`, `HStack`, `ZStack`, `Text`, `Symbol`, `Image`, `Spacer`, `Divider`, `DateText` (για το `date`), `Gauge`, `Progress`, `Button` και `Link`.

Για διαφορετικά μεγέθη, ορίστε το `families` με τιμές όπως `{"systemSmall": node, "systemMedium": node, "accessoryRectangular": node, ...}`. Τα μεγέθη χωρίς δικό τους κόμβο χρησιμοποιούν το `content`. Η πλήρης λίστα βρίσκεται στο [extension.widget.set](../reference/extension.md#extension.widget.set).

## Όρια

- Κάθε widget μπορεί να έχει έως 500 κόμβους, βάθος 24 επιπέδων, διάταξη 256 KB και 10 εικόνες. Οι μεγαλύτερες διατάξεις επιστρέφουν `invalid-input`.
- Το σκριπτ ανανέωσης εκτελείται περίπου κάθε `minutes` λεπτά (τουλάχιστον 15). Το iOS αποφασίζει πότε θα εκτελεστεί, συχνά αργότερα.
- Το widget αλλάζει μόνο όταν κάποιο σκριπτ καλέσει το `set`. Για ρολόγια και αντίστροφες μετρήσεις, χρησιμοποιήστε κόμβο `date`, που ενημερώνεται αυτόματα.
- Τα σκριπτ κουμπιών και ανανέωσης εκτελούνται χωρίς παράθυρο. Μπορούν να χρησιμοποιούν γνωστοποιήσεις, αρχεία, ημερολόγια και άλλες λειτουργίες που δεν χρειάζονται διεπαφή. Οι μέθοδοι `ui.*`, τα εργαλεία επιλογής και η απτική ανάδραση δεν είναι διαθέσιμα.

## Αν κάτι πάει στραβά

- Το widget αναφέρει ότι δεν έχει περιεχόμενο. Εκτελέστε μία φορά το `show.py`, επεξεργαστείτε το widget και επιλέξτε ξανά `water`.
- Το πάτημα δεν έχει αποτέλεσμα. Η διαδρομή `script` του κουμπιού πρέπει να δείχνει σε υπάρχον αρχείο, με αφετηρία τον φάκελο του Cove. Δοκιμάστε `python3 water/add.py` στο τερματικό για να δείτε τυχόν σφάλματα.
- Το `invalid-input` εμφανίζεται αν το αναγνωριστικό περιέχει χαρακτήρες πέρα από γράμματα, ψηφία, `.`, `_` και `-` ή αν η διάταξη υπερβαίνει κάποιο από τα παραπάνω όρια. Το μήνυμα περιγράφει την αιτία.

## Επόμενα βήματα

- Εκδόσεις σε ένα αρχείο. Στον φάκελο `cove-sdk` των παραδειγμάτων του Cove, το `widget_counter.py` είναι ένας μετρητής του οποίου το κουμπί +1 εκτελεί το ίδιο σκριπτ. Το `water_widget.tsx` περιέχει αυτό το widget σε ένα αρχείο TSX και το `countdown.mjs` εμφανίζει μια Ζωντανή δραστηριότητα.
- Δείτε τη λίστα των widget και αφαιρέστε τα με τα [extension.widget.list](../reference/extension.md#extension.widget.list) και [extension.widget.remove](../reference/extension.md#extension.widget.remove).
- Βάλτε μια καθημερινή γνωστοποίηση για να θυμάστε να πίνετε νερό. Δείτε τη [Μέρα σας σε μία πρωινή γνωστοποίηση](morning-agenda.md).
- Για περισσότερα σχετικά με την εκτέλεση χωρίς παράθυρο, δείτε τις [Βασικές έννοιες](../concepts.md).

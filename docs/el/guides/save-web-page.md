# Αποθήκευση ιστοσελίδας ως Markdown

Η `web.evaluate` φορτώνει μια σελίδα στο παρασκήνιο και εκτελεί τη JavaScript σας μέσα σε αυτή· ένα μικρό σενάριο εκεί μετατρέπει το άρθρο σε Markdown και το σενάριο Python ή Node το αποθηκεύει ως αρχείο.

## Τι θα φτιάξετε

Η εντολή `save_page.py https://example.com/post` γράφει το `Clippings/<page title>.md` στον φάκελο του Cove: τον τίτλο, τη διεύθυνση και τις επικεφαλίδες, τις παραγράφους, τις λίστες, τους συνδέσμους και τον κώδικα του άρθρου.

Για να εκτελέσετε ένα σενάριο απευθείας από το μενού επεκτάσεων του Safari ή το φύλλο κοινής χρήσης του iOS χωρίς συντόμευση, δείτε το [Εκτέλεση σεναρίων από το Safari και το φύλλο κοινής χρήσης](safari-and-share.md). Παρακάτω είναι η μέθοδος με συντόμευση όταν θέλετε η `web.evaluate` να ανακτά έναν σύνδεσμο στο παρασκήνιο.

## Τι θα χρειαστείτε

- Το Cove σε iPhone ή iPad και σύνδεση δικτύου.
- Δεν απαιτούνται δικαιώματα.

## Το σενάριο της σελίδας

Η `web.evaluate` εκτελεί JavaScript ως σώμα μιας ασύγχρονης συνάρτησης μέσα στη φορτωμένη σελίδα και επιστρέφει ό,τι επιστρέφει το `return`. Αποθηκεύστε το ως `Scripts/page-to-markdown.js`· το χρησιμοποιούν τόσο το σενάριο Python όσο και το Node.

```js
const root = document.querySelector('article') || document.querySelector('main') || document.body;
const skip = new Set(['SCRIPT', 'STYLE', 'NAV', 'FOOTER', 'HEADER', 'ASIDE', 'NOSCRIPT', 'FORM']);
const tick = String.fromCharCode(96);

function inline(node) {
  let out = '';
  for (const child of node.childNodes) {
    if (child.nodeType === Node.TEXT_NODE) { out += child.textContent.replace(/\s+/g, ' '); continue; }
    if (child.nodeType !== Node.ELEMENT_NODE || skip.has(child.tagName)) continue;
    const text = inline(child);
    if (child.tagName === 'A' && child.href) out += '[' + text.trim() + '](' + child.href + ')';
    else if (child.tagName === 'STRONG' || child.tagName === 'B') out += '**' + text + '**';
    else if (child.tagName === 'EM' || child.tagName === 'I') out += '*' + text + '*';
    else if (child.tagName === 'CODE') out += tick + child.textContent + tick;
    else if (child.tagName === 'BR') out += '\n';
    else out += text;
  }
  return out;
}

function block(node, lines) {
  for (const child of node.children) {
    const tag = child.tagName;
    if (skip.has(tag)) continue;
    if (/^H[1-6]$/.test(tag)) lines.push('#'.repeat(Number(tag[1])) + ' ' + inline(child).trim());
    else if (tag === 'P') lines.push(inline(child).trim());
    else if (tag === 'UL' || tag === 'OL') {
      [...child.children].forEach((li, i) => lines.push((tag === 'OL' ? (i + 1) + '. ' : '- ') + inline(li).trim()));
    } else if (tag === 'PRE') lines.push(tick.repeat(3) + '\n' + child.textContent.trimEnd() + '\n' + tick.repeat(3));
    else if (tag === 'IMG' && child.src) lines.push('![' + (child.alt || '') + '](' + child.src + ')');
    else block(child, lines);
  }
  return lines;
}

return { title: document.title, url: location.href, markdown: block(root, []).filter((l) => l.trim()).join('\n\n') };
```

Είναι σύντομο σκόπιμα. Σελίδες που δημιουργούνται δυναμικά με JavaScript ενδέχεται να χρειάζονται `wait_for` (Python) ή `waitFor` (Node): έναν επιλογέα CSS για τον οποίο θα περιμένει πριν εκτελεστεί το σενάριο.

<a id="in-python"></a>

## Το σενάριο σε Python

Αποθηκεύστε το ως `Scripts/save_page.py`.

```python
import re
import sys
from pathlib import Path

import cove

here = Path(__file__).parent
url = sys.argv[1] if len(sys.argv) > 1 else cove.shortcuts.get_input()
if not url:
    url = cove.ui.prompt(title="Save which page?", fields=[{"placeholder": "https://", "keyboard": "url"}])
if not url:
    sys.exit("No page given.")

page = cove.web.evaluate(url=url.strip(), script=(here / "page-to-markdown.js").read_text(), timeout=60)

name = re.sub(r"[^\w\- ]+", "", page["title"]).strip()[:80] or "page"
folder = here.parent / "Clippings"
folder.mkdir(exist_ok=True)
path = folder / f"{name}.md"
path.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['markdown']}\n")

print(path)
cove.shortcuts.set_output(value=str(path))
```

Η σελίδα προέρχεται, με σειρά προτεραιότητας, από: το πρώτο όρισμα, την είσοδο μιας συντόμευσης ή μια ερώτηση στην οθόνη. Η `ui.prompt` επιστρέφει `None` όταν πατάτε Ακύρωση.

Αν προτιμάτε τα εργαλεία της ίδιας της Python, η `cove.web.get_html(url=...)` επιστρέφει την HTML της σελίδας αφού εκτελεστεί η JavaScript της και η Beautiful Soup (προεγκατεστημένη) μπορεί να την αναλύσει.

<a id="in-node"></a>

## Το σενάριο σε Node

Αποθηκεύστε το ως `Scripts/save-page.mjs`.

```js
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { shortcuts, ui, web } from 'cove';

const here = new URL('./', import.meta.url);
let url = process.argv[2] ?? (await shortcuts.getInput());
if (!url) url = await ui.prompt({ title: 'Save which page?', fields: [{ placeholder: 'https://', keyboard: 'url' }] });
if (!url) {
  console.error('No page given.');
  process.exit(1);
}

const script = readFileSync(new URL('page-to-markdown.js', here), 'utf8');
const page = await web.evaluate({ url: url.trim(), script, timeout: 60 });

const name = page.title.replace(/[^\w\- ]+/g, '').trim().slice(0, 80) || 'page';
const folder = new URL('../Clippings/', here);
mkdirSync(folder, { recursive: true });
const path = new URL(encodeURIComponent(name) + '.md', folder);
writeFileSync(path, `# ${page.title}\n\n<${page.url}>\n\n${page.markdown}\n`);

console.log(decodeURIComponent(path.pathname));
await shortcuts.setOutput({ value: decodeURIComponent(path.pathname) });
```

## Εκτέλεση

Στο τερματικό του Cove, από τον φάκελο του Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Ή ανοίξτε το σενάριο και πατήστε Εκτέλεση: θα σας ζητήσει τη διεύθυνση.

## Από το μενού κοινής χρήσης του Safari

Μια συντόμευση μπορεί να βρίσκεται στο μενού κοινής χρήσης και να παραδίδει τη σελίδα στο σενάριό σας:

1. Στις Συντομεύσεις, φτιάξτε μια νέα συντόμευση. Στις λεπτομέρειές της, ενεργοποιήστε την **Εμφάνιση στο φύλλο κοινής χρήσης** και επιτρέψτε της να λαμβάνει διευθύνσεις URL.
2. Προσθέστε την ενέργεια **Run Shell Command** του Cove. Εντολή: `python3 Scripts/save_page.py`. Είσοδος: Είσοδος συντόμευσης.
3. Προαιρετικά προσθέστε Εμφάνιση αποτελέσματος, για να βλέπετε τη διαδρομή του αποθηκευμένου αρχείου.

Στο Safari, πατήστε Κοινή χρήση και επιλέξτε τη συντόμευση. Η εντολή εκτελείται στον φάκελο του Cove χωρίς να ανοίξει το Cove. Το σενάριο διαβάζει τη διεύθυνση με τη `shortcuts.getInput()` και επιστρέφει τη διαδρομή με τη `shortcuts.set_output()`. Περισσότερα στο [Εκτέλεση σεναρίων από τις Συντομεύσεις](shortcuts.md).

Από το μενού κοινής χρήσης το σενάριο δεν έχει παράθυρο, οπότε η `ui.prompt` θα αποτύγχανε με `needs-foreground`. Εκτελείται μόνο όταν δεν έχει δοθεί διεύθυνση.

## Διατήρηση αντιγράφου αλλού

Όταν το εκτελείτε στο Cove, μπορείτε επίσης να προσφέρετε το αρχείο:

- Η `cove.data.file_export.save(path=str(path))` σάς επιτρέπει να αποθηκεύσετε ένα αντίγραφο οπουδήποτε στην εφαρμογή Αρχεία.
- Η `cove.device.share_sheet.share(paths=[str(path)])` ανοίγει το φύλλο κοινής χρήσης (Σημειώσεις, Mail, AirDrop).

Και οι δύο απαιτούν το Cove ανοιχτό στην οθόνη και επιστρέφουν `None` όταν τις κλείσετε.

## Τι μπορεί να πάει στραβά

- `timeout`: η σελίδα δεν φορτώθηκε εγκαίρως. Αυξήστε το `timeout` (έως 290 δευτερόλεπτα) ή ελέγξτε το δίκτυο.
- `busy`: φορτώνονται ταυτόχρονα περισσότερες από τέσσερις σελίδες `web.*`. Περιμένετε και δοκιμάστε ξανά.
- `invalid-input`: η διεύθυνση δεν είναι σύνδεσμος http ή https.
- Το Markdown είναι κενό ή περιέχει μενού: η σελίδα διατηρεί το κείμενό της εκτός των `article` και `main`. Αλλάξτε την πρώτη γραμμή του σεναρίου της σελίδας στον σωστό επιλογέα CSS.

## Επόμενα βήματα

- Ένα πιο σύντομο παράδειγμα: το `web_summary.mjs` στον φάκελο `cove-sdk` των Παραδειγμάτων του Cove ανακτά τον τίτλο και το κείμενο μιας σελίδας με τη `web.evaluate` και τα συνοψίζει στη συσκευή.
- Λήψη εικόνας μιας σελίδας: [web.screenshot](../reference/web.md#web.screenshot).
- Σύνοψη του αποθηκευμένου κειμένου στη συσκευή: [Σύνοψη του προχείρου](summarize-clipboard.md).

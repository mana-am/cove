# Εκτέλεση σεναρίων από το Safari και την Κοινή χρήση

Το Cove περιλαμβάνει δύο επεκτάσεις iOS: μια **επέκταση Safari** (για σενάρια χρήστη που τροποποιούν ιστοσελίδες και σενάρια Cove που λειτουργούν στην τρέχουσα σελίδα) και μια **επέκταση Κοινής χρήσης** (για αποστολή κειμένου, συνδέσμων, φωτογραφιών και αρχείων από οποιαδήποτε εφαρμογή στα σενάριά σας).

## Πού αποθηκεύονται τα σενάρια

Τοποθετήστε τα σενάριά σας σε δύο φακέλους στην κορυφή του φακέλου του Cove (Στο iPhone/iPad μου › Cove στην εφαρμογή Αρχεία):

- `Safari Scripts`: σενάρια για το Safari (σενάρια σελίδας `*.user.js` και σενάρια Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: σενάρια Cove που εμφανίζονται στο φύλλο κοινής χρήσης του iOS.

Κάθε φορά που βγαίνετε από το Cove, το Cove αντιγράφει τη λίστα σεναρίων και τα αρχεία `*.user.js` στις επεκτάσεις του. Μπορείτε επίσης να συγχρονίσετε το `Safari Scripts` αμέσως και να ελέγξετε τι βλέπει η επέκταση:

```python
import cove
print(cove.extension.safari.get_scripts())
```

```js
import { extension } from 'cove';
console.log(await extension.safari.getScripts());
```

```sh
cove call extension.safari.getScripts
```

## Σενάρια χρήστη Safari (`*.user.js`)

Ένα αρχείο `.user.js` στο `Safari Scripts` εκτελείται απευθείας μέσα στο Safari με τυπικά API προγράμματος περιήγησης.

- **Αυτόματα σε ιστότοπους που ταιριάζουν**: προσθέστε μια κεφαλίδα `// ==UserScript==` με `@match` ή `@include` (συν προαιρετικά `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Κατ' απαίτηση από το μενού**: παραλείψτε τα `@match` και `@include`. Το σενάριο εκτελείται μόνο όταν το επιλέξετε από το μενού επεκτάσεων του Safari, και ό,τι επιστρέψει (`return`) εμφανίζεται στο μενού.
- **Μεταβίβαση στο Cove**: ένα σενάριο σελίδας δεν μπορεί να χρησιμοποιήσει απευθείας τα API της συσκευής, οπότε καλέστε το cove.run('script.py', data) για να ανοίξετε το Cove και να εκτελέσετε ένα σενάριο Cove στο `Safari Scripts` με την τρέχουσα σελίδα και τα επιπλέον `data` σας.

Αποθηκεύστε το παρακάτω ως `Safari Scripts/reading_mode.user.js`:

```js
// ==UserScript==
// @name        Reading mode
// @description Easier-to-read Wikipedia articles
// @match       *://*.wikipedia.org/wiki/*
// @exclude     *://*.wikipedia.org/wiki/Special:*
// @run-at      document-end
// ==/UserScript==

const style = document.createElement('style');
style.textContent = '#mw-content-text { font-size: 1.08em; line-height: 1.7; max-width: 42em; }';
document.head.append(style);

const button = document.createElement('button');
button.textContent = 'Save in Cove';
button.style.cssText = 'position:fixed;right:12px;bottom:16px;z-index:2147483647;padding:8px 12px;border-radius:10px;border:0;background:#0a84ff;color:#fff;font:14px -apple-system,sans-serif';
button.addEventListener('click', () => cove.run('save_from_safari.py', { from: 'reading mode' }));
document.body.append(button);
```

Ενεργοποιήστε την επέκταση μία φορά στις **Ρυθμίσεις › Εφαρμογές › Safari › Επεκτάσεις › Cove** και επιτρέψτε τη στους ιστότοπους που θέλετε.

## Εκτέλεση σεναρίου Cove στην τρέχουσα σελίδα του Safari

Οποιοδήποτε σενάριο `.py`, `.mjs`, `.js`, `.ts` ή `.sh` στο `Safari Scripts` εμφανίζεται στο μενού σελίδας του Safari › **Cove**. Επιλέγοντάς το, αποστέλλονται στο Cove η διεύθυνση URL, ο τίτλος, το επιλεγμένο κείμενο, το απλό κείμενο και το HTML της σελίδας (έως 1 MB το καθένα) και εκτελείται το σενάριο.

Διαβάστε τη σελίδα με το `extension.safari.getInput` και στείλτε μια σύνοψη (συν προαιρετική JavaScript για εκτέλεση πίσω στη σελίδα όταν επιστρέψετε στο Safari) με το `extension.safari.setResult`:

```python
from pathlib import Path
import cove

page = cove.extension.safari.get_input()
if page is None:
    print("Pick this script from Safari's page menu › Cove.")
else:
    out = Path(__file__).resolve().parents[1] / "Web Clips" / "latest.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['text']}\n")
    note = f"Saved {len(page['text'].split())} words to Web Clips/latest.md"
    cove.extension.safari.set_result(value=note, js="alert(result);")
```

```js
import { mkdirSync, writeFileSync } from 'node:fs';
import { extension } from 'cove';

const page = await extension.safari.getInput();
if (!page) {
  console.log("Pick this script from Safari's page menu › Cove.");
} else {
  const dir = new URL('../Web Clips/', import.meta.url);
  mkdirSync(dir, { recursive: true });
  writeFileSync(new URL('latest.md', dir), `# ${page.title}\n\n<${page.url}>\n\n${page.text}\n`);
  const note = `Saved ${page.text.split(/\s+/).length} words to Web Clips/latest.md`;
  await extension.safari.setResult({ value: note, js: 'alert(result);' });
}
```

## Διαχείριση κοινόχρηστων στοιχείων από οποιαδήποτε εφαρμογή (`Share Scripts`)

Τοποθετήστε ένα σενάριο στο `Share Scripts` στην κορυφή του φακέλου του Cove και, στη συνέχεια, βγείτε από το Cove μία φορά ώστε να το αναγνωρίσει η επέκταση κοινής χρήσης.

1. Στις Φωτογραφίες, το Safari, τις Σημειώσεις ή τα Αρχεία, πατήστε **Κοινή χρήση** › **Cove** (κάτω από το **Περισσότερα** την πρώτη φορά) και επιλέξτε το σενάριό σας.
2. Το φύλλο κοινής χρήσης αποθηκεύει τα στοιχεία και σας ζητά να ανοίξετε το Cove (οι επεκτάσεις κοινής χρήσης του iOS δεν μπορούν να αλλάξουν εφαρμογή μόνες τους).
3. Ανοίξτε το Cove: αν έχουν περάσει λιγότερα από 5 λεπτά, το σενάριό σας εκτελείται αμέσως· μεταξύ 5 λεπτών και 24 ωρών, το Cove ρωτάει πρώτα.

Διαβάστε τα κοινόχρηστα στοιχεία με το `extension.share.getInput`. Κάθε στοιχείο έχει `type` (`"text"`, `"url"`, `"image"` ή `"file"`). Οι εικόνες και τα αρχεία αντιγράφονται στο `~/Cove SDK/Shared`:

```python
import cove

items = cove.extension.share.get_input()
if items is None:
    print("Share text, links, photos or files to Cove and pick this script.")
else:
    for item in items:
        if item["type"] == "text":
            print("Text:", item["text"])
        elif item["type"] == "url":
            print("URL:", item["url"])
        else:
            print(item["type"], item["name"], "->", item["path"])
    cove.ui.toast(text=f"Received {len(items)} item(s)", style="success")
```

```js
import { extension, ui } from 'cove';

const items = await extension.share.getInput();
if (!items) {
  console.log('Share text, links, photos or files to Cove and pick this script.');
} else {
  for (const item of items) {
    if (item.type === 'text') console.log('Text:', item.text);
    else if (item.type === 'url') console.log('URL:', item.url);
    else console.log(item.type, item.name, '->', item.path);
  }
  await ui.toast({ text: `Received ${items.length} item(s)`, style: 'success' });
}
```

## Έτοιμα παραδείγματα

Το Cove περιλαμβάνει πλήρη παραδείγματα στο **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: αναδιαμορφώνει τα άρθρα της Wikipedia και προσθέτει ένα κουμπί αποθήκευσης.
- `Safari Scripts/word_count.user.js`: μετράει λέξεις κατ' απαίτηση από το μενού επεκτάσεων του Safari.
- `Safari Scripts/page_to_markdown.py`: αποθηκεύει την τρέχουσα σελίδα του Safari και την επιλογή ως Markdown και εμφανίζει μια ειδοποίηση πίσω στο Safari.
- `Share Scripts/share_inbox.py`: προσθέτει κοινόχρηστο κείμενο, συνδέσμους, φωτογραφίες και αρχεία στο `Share Inbox/Share Inbox.md`.

Αντιγράψτε αυτούς τους δύο φακέλους στην κορυφή του φακέλου του Cove και βγείτε από το Cove μία φορά για να τους δοκιμάσετε. Πλήρεις λεπτομέρειες: [extension.safari](../reference/extension.md#extension.safari.getInput) και [extension.share](../reference/extension.md#extension.share.getInput).

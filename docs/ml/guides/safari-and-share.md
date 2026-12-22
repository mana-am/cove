# Safari-യിലും Share Sheet-ലും നിന്ന് സ്ക്രിപ്റ്റുകൾ പ്രവർത്തിപ്പിക്കുക

Cove-ൽ രണ്ട് iOS എക്സ്റ്റൻഷനുകൾ ഉണ്ട്: ഒരു **Safari എക്സ്റ്റൻഷൻ** (വെബ് പേജുകളിൽ മാറ്റം വരുത്തുന്ന യൂസർ സ്ക്രിപ്റ്റുകൾക്കും നിലവിലെ പേജിൽ പ്രവർത്തിക്കുന്ന Cove സ്ക്രിപ്റ്റുകൾക്കും വേണ്ടി), കൂടാതെ ഒരു **Share എക്സ്റ്റൻഷൻ** (ഏത് ആപ്പിൽ നിന്നും ടെക്സ്റ്റ്, ലിങ്കുകൾ, ഫോട്ടോകൾ, ഫയലുകൾ എന്നിവ നിങ്ങളുടെ സ്ക്രിപ്റ്റുകളിലേക്ക് അയയ്ക്കാൻ).

## സ്ക്രിപ്റ്റുകൾ എവിടെയാണ് സൂക്ഷിക്കുന്നത്

Cove-ന്റെ ഫോൾഡറിന്റെ മുകളിൽ തന്നെയുള്ള രണ്ട് ഫോൾഡറുകളിൽ നിങ്ങളുടെ സ്ക്രിപ്റ്റുകൾ ഇടുക (ഫയലുകൾ ആപ്പിൽ On My iPhone/iPad › Cove):

- `Safari Scripts`: Safari-ക്കുള്ള സ്ക്രിപ്റ്റുകൾ (`*.user.js` പേജ് സ്ക്രിപ്റ്റുകളും `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove സ്ക്രിപ്റ്റുകളും).
- `Share Scripts`: iOS Share Sheet-ൽ ലഭ്യമാകുന്ന Cove സ്ക്രിപ്റ്റുകൾ.

നിങ്ങൾ Cove-ൽ നിന്ന് പുറത്തുകടക്കുമ്പോഴെല്ലാം, സ്ക്രിപ്റ്റ് ലിസ്റ്റും `*.user.js` ഫയലുകളും അതിന്റെ എക്സ്റ്റൻഷനുകളിലേക്ക് Cove പകർത്തുന്നു. നിങ്ങൾക്ക് `Safari Scripts` ഉടനടി സിങ്ക് ചെയ്യാനും എക്സ്റ്റൻഷൻ എന്താണ് കാണുന്നതെന്ന് പരിശോധിക്കാനും കഴിയും:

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

## Safari യൂസർ സ്ക്രിപ്റ്റുകൾ (`*.user.js`)

`Safari Scripts`-ലുള്ള ഒരു `.user.js` ഫയൽ സാധാരണ ബ്രൗസർ API-കൾ ഉപയോഗിച്ച് Safari-ക്കുള്ളിൽ നേരിട്ട് പ്രവർത്തിക്കുന്നു.

- **ചേരുന്ന സൈറ്റുകളിൽ സ്വയമേവ**: `@match` അല്ലെങ്കിൽ `@include` (കൂടെ ഓപ്ഷണലായി `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`) എന്നിവയുള്ള ഒരു `// ==UserScript==` ഹെഡർ ചേർക്കുക.
- **മെനുവിൽ നിന്ന് ആവശ്യാനുസരണം**: `@match`, `@include` എന്നിവ ഒഴിവാക്കുക. Safari-യുടെ എക്സ്റ്റൻഷൻ മെനുവിൽ നിന്ന് നിങ്ങൾ തിരഞ്ഞെടുക്കുമ്പോൾ മാത്രമേ സ്ക്രിപ്റ്റ് പ്രവർത്തിക്കൂ, അത് `return` ചെയ്യുന്നതെന്തും മെനുവിൽ കാണിക്കും.
- **Cove-ലേക്ക് കൈമാറുന്നത്**: ഒരു പേജ് സ്ക്രിപ്റ്റിന് ഉപകരണ API-കൾ നേരിട്ട് ഉപയോഗിക്കാൻ കഴിയില്ല, അതിനാൽ നിലവിലെ പേജും നിങ്ങളുടെ അധിക `data`-യും ഉപയോഗിച്ച് Cove തുറക്കാനും `Safari Scripts`-ൽ ഒരു Cove സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കാനും cove.run('script.py', data) എന്ന് വിളിക്കുക.

ഇത് `Safari Scripts/reading_mode.user.js` ആയി സേവ് ചെയ്യുക:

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

**ക്രമീകരണങ്ങൾ › ആപ്പുകൾ › Safari › എക്സ്റ്റൻഷനുകൾ › Cove** എന്നതിൽ എക്സ്റ്റൻഷൻ ഒരിക്കൽ ഓണാക്കുക, തുടർന്ന് നിങ്ങൾക്ക് ആവശ്യമുള്ള സൈറ്റുകളിൽ ഇത് അനുവദിക്കുക.

## നിലവിലെ Safari പേജിൽ ഒരു Cove സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുക

`Safari Scripts`-ലുള്ള ഏതൊരു `.py`, `.mjs`, `.js`, `.ts` അല്ലെങ്കിൽ `.sh` സ്ക്രിപ്റ്റും Safari-യുടെ പേജ് മെനു › **Cove** എന്നതിൽ ദൃശ്യമാകും. അത് തിരഞ്ഞെടുക്കുമ്പോൾ പേജിന്റെ URL, തലക്കെട്ട്, തിരഞ്ഞെടുത്ത ടെക്സ്റ്റ്, പ്ലെയിൻ ടെക്സ്റ്റ്, HTML (ഓരോന്നും 1 MB വരെ) എന്നിവ Cove-ലേക്ക് അയയ്ക്കുകയും സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുകയും ചെയ്യുന്നു.

`extension.safari.getInput` ഉപയോഗിച്ച് പേജ് വായിക്കുക, കൂടാതെ `extension.safari.setResult` ഉപയോഗിച്ച് ഒരു സംഗ്രഹം (നിങ്ങൾ Safari-യിലേക്ക് മടങ്ങുമ്പോൾ പേജിൽ പ്രവർത്തിപ്പിക്കാനുള്ള ഓപ്ഷണൽ JavaScript സഹിതം) അയയ്ക്കുക:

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

## ഏത് ആപ്പിൽ നിന്നും പങ്കിട്ട ഇനങ്ങൾ കൈകാര്യം ചെയ്യുക (`Share Scripts`)

Cove-ന്റെ ഫോൾഡറിന്റെ മുകളിൽ `Share Scripts`-ൽ ഒരു സ്ക്രിപ്റ്റ് ഇടുക, തുടർന്ന് Share എക്സ്റ്റൻഷൻ അതിനെക്കുറിച്ച് അറിയുന്നതിനായി ഒരിക്കൽ Cove-ൽ നിന്ന് പുറത്തുകടക്കുക.

1. ഫോട്ടോകൾ, Safari, കുറിപ്പുകൾ അല്ലെങ്കിൽ ഫയലുകൾ എന്നിവയിൽ **പങ്കിടുക** › **Cove** (ആദ്യ തവണ **കൂടുതൽ** എന്നതിന് കീഴിൽ) ടാപ്പ് ചെയ്ത് നിങ്ങളുടെ സ്ക്രിപ്റ്റ് തിരഞ്ഞെടുക്കുക.
2. Share Sheet ഇനങ്ങൾ സേവ് ചെയ്യുകയും Cove തുറക്കാൻ പറയുകയും ചെയ്യുന്നു (iOS Share എക്സ്റ്റൻഷനുകൾക്ക് സ്വന്തമായി ആപ്പുകൾ മാറ്റാൻ കഴിയില്ല).
3. Cove തുറക്കുക: 5 മിനിറ്റിൽ താഴെയാണെങ്കിൽ, നിങ്ങളുടെ സ്ക്രിപ്റ്റ് ഉടൻ പ്രവർത്തിക്കും; 5 മിനിറ്റിനും 24 മണിക്കൂറിനും ഇടയിലാണെങ്കിൽ, Cove ആദ്യം ചോദിക്കും.

`extension.share.getInput` ഉപയോഗിച്ച് പങ്കിട്ട ഇനങ്ങൾ വായിക്കുക. ഓരോ ഇനത്തിനും `type` (`"text"`, `"url"`, `"image"` അല്ലെങ്കിൽ `"file"`) ഉണ്ട്. ചിത്രങ്ങളും ഫയലുകളും `~/Cove SDK/Shared`-ലേക്ക് പകർത്തപ്പെടുന്നു:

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

## തയ്യാറായ ഉദാഹരണങ്ങൾ

Cove **Examples › cove-sdk** എന്നതിൽ പൂർണ്ണമായ ഉദാഹരണങ്ങൾ നൽകുന്നു:

- `Safari Scripts/reading_mode.user.js`: Wikipedia ലേഖനങ്ങളുടെ സ്റ്റൈൽ മാറ്റുകയും ഒരു സേവ് ബട്ടൺ ചേർക്കുകയും ചെയ്യുന്നു.
- `Safari Scripts/word_count.user.js`: Safari-യുടെ എക്സ്റ്റൻഷൻ മെനുവിൽ നിന്ന് ആവശ്യാനുസരണം വാക്കുകൾ എണ്ണുന്നു.
- `Safari Scripts/page_to_markdown.py`: നിലവിലെ Safari പേജും തിരഞ്ഞെടുത്ത ഭാഗവും Markdown ആയി സേവ് ചെയ്യുകയും Safari-യിൽ തിരികെ ഒരു ടോസ്റ്റ് കാണിക്കുകയും ചെയ്യുന്നു.
- `Share Scripts/share_inbox.py`: പങ്കിട്ട ടെക്സ്റ്റ്, ലിങ്കുകൾ, ഫോട്ടോകൾ, ഫയലുകൾ എന്നിവ `Share Inbox/Share Inbox.md`-ലേക്ക് ചേർക്കുന്നു.

അവ പരീക്ഷിച്ചുനോക്കാൻ ആ രണ്ട് ഫോൾഡറുകളും Cove-ന്റെ ഫോൾഡറിന്റെ മുകളിലേക്ക് പകർത്തി ഒരിക്കൽ Cove-ൽ നിന്ന് പുറത്തുകടക്കുക. പൂർണ്ണ വിവരങ്ങൾ: [extension.safari](../reference/extension.md#extension.safari.getInput), [extension.share](../reference/extension.md#extension.share.getInput).

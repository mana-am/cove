# Safari અને શેર શીટમાંથી સ્ક્રિપ્ટ ચલાવો

Cove બે iOS એક્સટેન્શન સાથે આવે છે: એક **Safari એક્સટેન્શન** (વેબ પેજ બદલતી યુઝર સ્ક્રિપ્ટ અને હાલના પેજ પર કામ કરતી Cove સ્ક્રિપ્ટ માટે) અને એક **શેર એક્સટેન્શન** (કોઈપણ ઍપમાંથી ટેક્સ્ટ, લિંક, ફોટા અને ફાઇલો તમારી સ્ક્રિપ્ટમાં મોકલવા માટે).

## સ્ક્રિપ્ટ ક્યાં રાખવી

તમારી સ્ક્રિપ્ટ Cove ના ફોલ્ડરની ટોચ પર આવેલા બે ફોલ્ડરમાં મૂકો (ફાઇલ્સ ઍપમાં મારા iPhone/iPad પર › Cove):

- `Safari Scripts`: Safari માટેની સ્ક્રિપ્ટ (`*.user.js` પેજ સ્ક્રિપ્ટ અને `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove સ્ક્રિપ્ટ).
- `Share Scripts`: iOS શેર શીટમાં દેખાતી Cove સ્ક્રિપ્ટ.

જ્યારે પણ તમે Cove માંથી બહાર નીકળો છો, ત્યારે Cove સ્ક્રિપ્ટ લિસ્ટ અને `*.user.js` ફાઇલો તેના એક્સટેન્શનમાં કૉપી કરે છે. તમે `Safari Scripts` ને તરત સિંક પણ કરી શકો છો અને એક્સટેન્શન શું જુએ છે તે તપાસી શકો છો:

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

## Safari યુઝર સ્ક્રિપ્ટ (`*.user.js`)

`Safari Scripts` માં રહેલી `.user.js` ફાઇલ સ્ટાન્ડર્ડ બ્રાઉઝર API સાથે સીધી Safari ની અંદર ચાલે છે.

- **મેળ ખાતી સાઇટ્સ પર ઑટોમેટિક**: `@match` અથવા `@include` (અને વૈકલ્પિક `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`) સાથે `// ==UserScript==` હેડર ઉમેરો.
- **મેનૂમાંથી જરૂર મુજબ**: `@match` અને `@include` છોડી દો. જ્યારે તમે Safari ના એક્સટેન્શન મેનૂમાંથી તેને પસંદ કરો ત્યારે જ સ્ક્રિપ્ટ ચાલશે, અને તે જે `return` કરે તે મેનૂમાં દેખાશે.
- **Cove ને સોંપવું**: પેજ સ્ક્રિપ્ટ સીધા ડિવાઇસ API નો ઉપયોગ કરી શકતી નથી, તેથી Cove ખોલવા અને હાલના પેજ તથા તમારા વધારાના `data` સાથે `Safari Scripts` માં રહેલી Cove સ્ક્રિપ્ટ ચલાવવા માટે cove.run('script.py', data) કૉલ કરો.

આને `Safari Scripts/reading_mode.user.js` તરીકે સેવ કરો:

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

**સેટિંગ્સ › ઍપ્સ › Safari › એક્સટેન્શન › Cove** માં એકવાર એક્સટેન્શન ચાલુ કરો, અને તમે ઇચ્છો તે સાઇટ્સ પર તેને મંજૂરી આપો.

## હાલના Safari પેજ પર Cove સ્ક્રિપ્ટ ચલાવો

`Safari Scripts` માં રહેલી કોઈપણ `.py`, `.mjs`, `.js`, `.ts` અથવા `.sh` સ્ક્રિપ્ટ Safari ના પેજ મેનૂ › **Cove** માં દેખાય છે. તેને પસંદ કરવાથી પેજનું URL, શીર્ષક, પસંદ કરેલ ટેક્સ્ટ, સાદો ટેક્સ્ટ અને HTML (દરેક 1 MB સુધી) Cove માં મોકલાય છે અને સ્ક્રિપ્ટ ચાલે છે.

`extension.safari.getInput` વડે પેજ વાંચો, અને `extension.safari.setResult` વડે સારાંશ (અને જ્યારે તમે Safari પર પાછા જાઓ ત્યારે પેજમાં ચલાવવા માટે વૈકલ્પિક JavaScript) મોકલો:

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

## કોઈપણ ઍપમાંથી શેર કરેલી આઇટમ્સ હેન્ડલ કરો (`Share Scripts`)

Cove ના ફોલ્ડરની ટોચ પર `Share Scripts` માં એક સ્ક્રિપ્ટ મૂકો, પછી એકવાર Cove માંથી બહાર નીકળો જેથી શેર એક્સટેન્શનને તેની જાણ થાય.

1. ફોટો, Safari, નોટ્સ અથવા ફાઇલ્સમાં **શેર કરો** › **Cove** (પહેલી વાર **વધુ** હેઠળ) પર ટૅપ કરો અને તમારી સ્ક્રિપ્ટ પસંદ કરો.
2. શેર શીટ આઇટમ્સ સેવ કરે છે અને Cove ખોલવાનું કહે છે (iOS શેર એક્સટેન્શન જાતે ઍપ બદલી શકતા નથી).
3. Cove ખોલો: જો 5 મિનિટથી ઓછો સમય થયો હોય, તો તમારી સ્ક્રિપ્ટ તરત જ ચાલશે; 5 મિનિટથી 24 કલાકની વચ્ચે, Cove પહેલાં પૂછશે.

`extension.share.getInput` વડે શેર કરેલી આઇટમ્સ વાંચો. દરેક આઇટમમાં `type` (`"text"`, `"url"`, `"image"` અથવા `"file"`) હોય છે. છબીઓ અને ફાઇલો `~/Cove SDK/Shared` માં કૉપી થાય છે:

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

## તૈયાર ઉદાહરણો

Cove **Examples › cove-sdk** માં સંપૂર્ણ ઉદાહરણો આપે છે:

- `Safari Scripts/reading_mode.user.js`: Wikipedia લેખોને નવી સ્ટાઇલ આપે છે અને Save બટન ઉમેરે છે.
- `Safari Scripts/word_count.user.js`: Safari ના એક્સટેન્શન મેનૂમાંથી જરૂર મુજબ શબ્દો ગણે છે.
- `Safari Scripts/page_to_markdown.py`: હાલના Safari પેજ અને પસંદગીને Markdown તરીકે સેવ કરે છે અને Safari માં પાછું ટોસ્ટ બતાવે છે.
- `Share Scripts/share_inbox.py`: શેર કરેલ ટેક્સ્ટ, લિંક, ફોટા અને ફાઇલોને `Share Inbox/Share Inbox.md` માં ઉમેરે છે.

તેમને અજમાવવા માટે તે બે ફોલ્ડરને Cove ના ફોલ્ડરની ટોચ પર કૉપી કરો અને એકવાર Cove માંથી બહાર નીકળો. સંપૂર્ણ વિગતો: [extension.safari](../reference/extension.md#extension.safari.getInput) અને [extension.share](../reference/extension.md#extension.share.getInput).

# Safari మరియు షేర్ షీట్ నుండి స్క్రిప్ట్‌లను రన్ చేయండి

Cove రెండు iOS ఎక్స్‌టెన్షన్‌లను అందిస్తుంది: ఒకటి **Safari ఎక్స్‌టెన్షన్** (వెబ్ పేజీలను మార్చే యూజర్ స్క్రిప్ట్‌లు మరియు ప్రస్తుత పేజీపై పనిచేసే Cove స్క్రిప్ట్‌ల కోసం) మరియు మరొకటి **షేర్ ఎక్స్‌టెన్షన్** (ఏదైనా యాప్ నుండి టెక్స్ట్, లింక్‌లు, ఫోటోలు మరియు ఫైల్‌లను మీ స్క్రిప్ట్‌లకు పంపడానికి).

## స్క్రిప్ట్‌లు ఎక్కడ ఉంటాయి

మీ స్క్రిప్ట్‌లను Cove ఫోల్డర్ పైభాగంలో ఉన్న రెండు ఫోల్డర్‌లలో (Files యాప్‌లో నా iPhone/iPad లో › Cove) ఉంచండి:

- `Safari Scripts`: Safari కోసం స్క్రిప్ట్‌లు (`*.user.js` పేజీ స్క్రిప్ట్‌లు మరియు `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove స్క్రిప్ట్‌లు).
- `Share Scripts`: iOS షేర్ షీట్‌లో కనిపించే Cove స్క్రిప్ట్‌లు.

మీరు Cove నుండి బయటకు వెళ్లిన ప్రతిసారీ, Cove స్క్రిప్ట్ జాబితాను మరియు `*.user.js` ఫైల్‌లను దాని ఎక్స్‌టెన్షన్‌లకు కాపీ చేస్తుంది. మీరు `Safari Scripts` ను వెంటనే సింక్ చేసి, ఎక్స్‌టెన్షన్ ఏమి చూస్తుందో కూడా తనిఖీ చేయవచ్చు:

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

## Safari యూజర్ స్క్రిప్ట్‌లు (`*.user.js`)

`Safari Scripts` లోని `.user.js` ఫైల్ ప్రామాణిక బ్రౌజర్ APIలతో నేరుగా Safari లోపల రన్ అవుతుంది.

- **సరిపోలే సైట్‌లలో ఆటోమేటిక్‌గా**: `@match` లేదా `@include` (అదనంగా ఐచ్ఛిక `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`) తో `// ==UserScript==` హెడర్‌ను జోడించండి.
- **మెను నుండి అవసరమైనప్పుడు**: `@match` మరియు `@include` లను వదిలివేయండి. మీరు Safari ఎక్స్‌టెన్షన్ మెనులో ఎంచుకున్నప్పుడు మాత్రమే స్క్రిప్ట్ రన్ అవుతుంది, మరియు అది `return` చేసేది మెనులో చూపబడుతుంది.
- **Cove కు పంపడం**: పేజీ స్క్రిప్ట్ నేరుగా డివైజ్ APIలను ఉపయోగించలేదు, కాబట్టి Cove ను తెరిచి ప్రస్తుత పేజీ మరియు మీ అదనపు `data` తో `Safari Scripts` లోని Cove స్క్రిప్ట్‌ను రన్ చేయడానికి cove.run('script.py', data) ను కాల్ చేయండి.

దీనిని `Safari Scripts/reading_mode.user.js` గా సేవ్ చేయండి:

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

**సెట్టింగ్‌లు › యాప్‌లు › Safari › ఎక్స్‌టెన్షన్‌లు › Cove** లో ఎక్స్‌టెన్షన్‌ను ఒకసారి ఆన్ చేసి, మీకు కావలసిన సైట్‌లలో అనుమతించండి.

## ప్రస్తుత Safari పేజీపై Cove స్క్రిప్ట్‌ను రన్ చేయండి

`Safari Scripts` లోని ఏదైనా `.py`, `.mjs`, `.js`, `.ts` లేదా `.sh` స్క్రిప్ట్ Safari పేజీ మెను › **Cove** లో కనిపిస్తుంది. దానిని ఎంచుకోవడం ద్వారా పేజీ యొక్క URL, టైటిల్, ఎంచుకున్న టెక్స్ట్, ప్లెయిన్ టెక్స్ట్ మరియు HTML (ఒక్కొక్కటి గరిష్టంగా 1 MB వరకు) Cove కు పంపబడి స్క్రిప్ట్ రన్ అవుతుంది.

`extension.safari.getInput` తో పేజీని చదవండి, మరియు `extension.safari.setResult` తో సారాంశాన్ని (అలాగే మీరు Safari కి తిరిగి వచ్చినప్పుడు పేజీలో రన్ చేయడానికి ఐచ్ఛిక JavaScript ను) పంపండి:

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

## ఏదైనా యాప్ నుండి షేర్ చేసిన అంశాలను హ్యాండిల్ చేయండి (`Share Scripts`)

Cove ఫోల్డర్ పైభాగంలో ఉన్న `Share Scripts` లో ఒక స్క్రిప్ట్‌ను ఉంచి, షేర్ ఎక్స్‌టెన్షన్ దానిని గుర్తించేలా ఒకసారి Cove నుండి బయటకు వెళ్లండి.

1. Photos, Safari, Notes లేదా Files లో, **షేర్** › **Cove** (మొదటిసారి **మరిన్ని** కింద ఉంటుంది) ట్యాప్ చేసి మీ స్క్రిప్ట్‌ను ఎంచుకోండి.
2. షేర్ షీట్ అంశాలను సేవ్ చేసి Cove ను తెరవమని చెబుతుంది (iOS షేర్ ఎక్స్‌టెన్షన్‌లు స్వయంగా యాప్‌లను మార్చలేవు).
3. Cove ను తెరవండి: 5 నిమిషాల లోపు అయితే, మీ స్క్రిప్ట్ వెంటనే రన్ అవుతుంది; 5 నిమిషాల నుండి 24 గంటల మధ్య అయితే, Cove ముందుగా అడుగుతుంది.

`extension.share.getInput` తో షేర్ చేసిన అంశాలను చదవండి. ప్రతి అంశానికి `type` (`"text"`, `"url"`, `"image"` లేదా `"file"`) ఉంటుంది. చిత్రాలు మరియు ఫైల్‌లు `~/Cove SDK/Shared` లోకి కాపీ చేయబడతాయి:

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

## సిద్ధంగా ఉన్న ఉదాహరణలు

Cove **Examples › cove-sdk** లో పూర్తి ఉదాహరణలను అందిస్తుంది:

- `Safari Scripts/reading_mode.user.js`: Wikipedia కథనాలను రీస్టైల్ చేస్తుంది మరియు సేవ్ బటన్‌ను జోడిస్తుంది.
- `Safari Scripts/word_count.user.js`: Safari ఎక్స్‌టెన్షన్ మెను నుండి అవసరమైనప్పుడు పదాలను లెక్కిస్తుంది.
- `Safari Scripts/page_to_markdown.py`: ప్రస్తుత Safari పేజీని మరియు ఎంపికను Markdown గా సేవ్ చేస్తుంది మరియు Safari లో తిరిగి టోస్ట్ చూపుతుంది.
- `Share Scripts/share_inbox.py`: షేర్ చేసిన టెక్స్ట్, లింక్‌లు, ఫోటోలు మరియు ఫైల్‌లను `Share Inbox/Share Inbox.md` లోకి జోడిస్తుంది.

వాటిని ప్రయత్నించడానికి ఆ రెండు ఫోల్డర్‌లను Cove ఫోల్డర్ పైభాగానికి కాపీ చేసి, ఒకసారి Cove నుండి బయటకు వెళ్లండి. పూర్తి వివరాలు: [extension.safari](../reference/extension.md#extension.safari.getInput) మరియు [extension.share](../reference/extension.md#extension.share.getInput).

# వెబ్ పేజీని Markdownగా సేవ్ చేయండి

`web.evaluate` ఒక పేజీని నేపథ్యంలో లోడ్ చేసి, అందులో మీ JavaScriptను రన్ చేస్తుంది; అక్కడి ఒక చిన్న స్క్రిప్ట్ ఆ ఆర్టికల్‌ను Markdownగా మారుస్తుంది, మరియు మీ Python లేదా Node స్క్రిప్ట్ దాన్ని ఒక ఫైల్‌గా సేవ్ చేస్తుంది.

## మీరు ఏమి రూపొందిస్తారు

`save_page.py https://example.com/post` అనేది Cove ఫోల్డర్‌లో `Clippings/<page title>.md`ని రాస్తుంది: శీర్షిక, చిరునామా మరియు ఆర్టికల్‌లోని హెడ్డింగ్‌లు, పేరాలు, జాబితాలు, లింక్‌లు మరియు కోడ్ ఇందులో ఉంటాయి.

షార్ట్‌కట్ లేకుండానే నేరుగా Safari ఎక్స్‌టెన్షన్ మెనూ లేదా iOS షేర్ షీట్ నుండి స్క్రిప్ట్‌ను రన్ చేయడానికి, [Safari మరియు షేర్ షీట్ నుండి స్క్రిప్ట్‌లను రన్ చేయండి](safari-and-share.md) చూడండి. `web.evaluate` నేపథ్యంలో ఒక లింక్‌ను పొందాలనుకున్నప్పుడు ఉపయోగించే షార్ట్‌కట్ పద్ధతి కింద ఇవ్వబడింది.

## మీకు ఏమి కావాలి

- iPhone లేదా iPadలో Cove, మరియు నెట్‌వర్క్.
- అనుమతులు అవసరం లేదు.

## పేజీ స్క్రిప్ట్

`web.evaluate` లోడ్ చేసిన పేజీ లోపల ఒక async ఫంక్షన్ బాడీగా JavaScriptను రన్ చేస్తుంది, మరియు అది `return` చేసే దాన్ని తిరిగి ఇస్తుంది. దీన్ని `Scripts/page-to-markdown.js`గా సేవ్ చేయండి; Python మరియు Node స్క్రిప్ట్‌లు రెండూ దీన్ని ఉపయోగిస్తాయి.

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

ఇది ఉద్దేశపూర్వకంగానే చిన్నదిగా ఉంది. JavaScriptతో తమను తాము నిర్మించుకునే పేజీలకు స్క్రిప్ట్ రన్ అయ్యే ముందు వేచి ఉండటానికి `wait_for` (Python) లేదా `waitFor` (Node) అనే CSS సెలెక్టర్ అవసరం కావచ్చు.

<a id="in-python"></a>

## Pythonలో స్క్రిప్ట్

దీన్ని `Scripts/save_page.py`గా సేవ్ చేయండి.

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

పేజీ ఈ క్రమంలో వస్తుంది: మొదటి ఆర్గ్యుమెంట్, షార్ట్‌కట్ ఇన్‌పుట్, లేదా స్క్రీన్‌పై అడిగే ప్రశ్న. మీరు రద్దు చేయి నొక్కినప్పుడు `ui.prompt` `None`ను తిరిగి ఇస్తుంది.

మీరు Python యొక్క స్వంత టూల్స్‌ను ఇష్టపడితే, `cove.web.get_html(url=...)` దాని JavaScript రన్ అయిన తర్వాత పేజీ యొక్క HTMLను తిరిగి ఇస్తుంది, మరియు Beautiful Soup (ముందే ఇన్‌స్టాల్ చేయబడింది) దాన్ని విభజించగలదు.

<a id="in-node"></a>

## Nodeలో స్క్రిప్ట్

దీన్ని `Scripts/save-page.mjs`గా సేవ్ చేయండి.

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

## దీన్ని రన్ చేయండి

Cove టెర్మినల్‌లో, Cove ఫోల్డర్ నుండి:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

లేదా స్క్రిప్ట్‌ను తెరిచి Run నొక్కండి: అది చిరునామాను అడుగుతుంది.

## Safari షేర్ మెనూ నుండి

ఒక షార్ట్‌కట్ షేర్ మెనూలో ఉండి, పేజీని మీ స్క్రిప్ట్‌కు అందించగలదు:

1. Shortcutsలో, కొత్త షార్ట్‌కట్‌ను రూపొందించండి. దాని వివరాలలో, **Show in Share Sheet**ని ఆన్ చేసి, URLలను స్వీకరించడానికి దాన్ని అనుమతించండి.
2. Cove యొక్క **Run Shell Command** చర్యను జోడించండి. కమాండ్: `python3 Scripts/save_page.py`. ఇన్‌పుట్: Shortcut Input.
3. సేవ్ చేసిన ఫైల్ పాత్‌ను చూడటానికి, ఐచ్ఛికంగా Show Resultను జోడించండి.

Safariలో, Share నొక్కి, షార్ట్‌కట్‌ను ఎంచుకోండి. Cove తెరవకుండానే Cove ఫోల్డర్‌లో కమాండ్ రన్ అవుతుంది. స్క్రిప్ట్ `shortcuts.getInput()`తో చిరునామాను చదువుతుంది మరియు `shortcuts.set_output()`తో పాత్‌ను తిరిగి ఇస్తుంది. మరిన్ని వివరాల కోసం [Shortcuts నుండి స్క్రిప్ట్‌లను రన్ చేయండి](shortcuts.md) చూడండి.

షేర్ మెనూ నుండి స్క్రిప్ట్‌కు విండో ఉండదు, కాబట్టి `ui.prompt` `needs-foreground`తో విఫలమవుతుంది. ఏ చిరునామా రానప్పుడు మాత్రమే ఇది అక్కడికి చేరుకుంటుంది.

## మరెక్కడైనా కాపీని ఉంచండి

మీరు దీన్ని Coveలో రన్ చేసినప్పుడు, ఫైల్‌ను అందించవచ్చు:

- `cove.data.file_export.save(path=str(path))` మిమ్మల్ని Files యాప్‌లో ఎక్కడైనా కాపీని సేవ్ చేయడానికి అనుమతిస్తుంది.
- `cove.device.share_sheet.share(paths=[str(path)])` షేర్ షీట్‌ను (Notes, Mail, AirDrop) తెరుస్తుంది.

రెండింటికీ Cove స్క్రీన్‌పై తెరిచి ఉండాలి మరియు మీరు వాటిని మూసివేసినప్పుడు `None`ను తిరిగి ఇస్తాయి.

## ఏమి తప్పు జరగవచ్చు

- `timeout`: పేజీ సమయానికి లోడ్ కాలేదు. `timeout`ను పెంచండి (290 సెకన్ల వరకు) లేదా నెట్‌వర్క్‌ను తనిఖీ చేయండి.
- `busy`: ఒకేసారి నాలుగు కంటే ఎక్కువ `web.*` పేజీలు లోడ్ అవుతున్నాయి. వేచి ఉండి మళ్లీ ప్రయత్నించండి.
- `invalid-input`: చిరునామా http లేదా https లింక్ కాదు.
- Markdown ఖాళీగా ఉంది లేదా అందులో మెనూలు ఉన్నాయి: పేజీ తన టెక్స్ట్‌ను `article` మరియు `main` వెలుపల ఉంచుతుంది. పేజీ స్క్రిప్ట్ యొక్క మొదటి లైన్‌ను సరైన CSS సెలెక్టర్‌కు మార్చండి.

## తదుపరి దశలు

- ఒక చిన్న ఉదాహరణ: Cove యొక్క Examplesలోని `cove-sdk` ఫోల్డర్‌లో ఉన్న `web_summary.mjs` `web.evaluate`తో పేజీ శీర్షిక మరియు టెక్స్ట్‌ను పొంది, పరికరంలోనే దాన్ని సారాంశీకరిస్తుంది.
- బదులుగా పేజీ చిత్రాన్ని తీయండి: [web.screenshot](../reference/web.md#web.screenshot).
- సేవ్ చేసిన టెక్స్ట్‌ను పరికరంలోనే సారాంశీకరించండి: [క్లిప్‌బోర్డ్‌ను సారాంశీకరించండి](summarize-clipboard.md).

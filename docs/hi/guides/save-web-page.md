# वेब पेज को Markdown के रूप में सहेजें

`web.evaluate` किसी पेज को पृष्ठभूमि में लोड करता है और उसमें आपका JavaScript चलाता है; वहाँ एक छोटी सी स्क्रिप्ट लेख को Markdown में बदलती है, और आपकी Python या Node स्क्रिप्ट उसे एक फ़ाइल के रूप में सहेजती है।

## आप क्या बनाते हैं

`save_page.py https://example.com/post` Cove के फ़ोल्डर में `Clippings/<page title>.md` लिखता है: शीर्षक, पता और लेख के शीर्षक, पैराग्राफ, सूचियाँ, लिंक और कोड।

बिना किसी शॉर्टकट के सीधे Safari के एक्सटेंशन मेनू या iOS की शेयर शीट से स्क्रिप्ट चलाने के लिए, [Safari और शेयर शीट से स्क्रिप्ट चलाएँ](safari-and-share.md) देखें। नीचे शॉर्टकट वाला तरीका दिया गया है जब आप चाहते हैं कि `web.evaluate` पृष्ठभूमि में कोई लिंक फ़ेच करे।

## आपको क्या चाहिए

- iPhone या iPad पर Cove, और नेटवर्क।
- कोई अनुमति नहीं।

## पेज स्क्रिप्ट

`web.evaluate` लोड किए गए पेज के अंदर एक async फ़ंक्शन के मुख्य भाग के रूप में JavaScript चलाता है, और वह जो `return` करता है उसे वापस देता है। इसे `Scripts/page-to-markdown.js` के रूप में सहेजें; Python और Node दोनों स्क्रिप्ट इसका उपयोग करती हैं।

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

यह जानबूझकर छोटा रखा गया है। जो पेज JavaScript की मदद से खुद को बनाते हैं, उनके लिए `wait_for` (Python) या `waitFor` (Node) की आवश्यकता हो सकती है: एक CSS सेलेक्टर, जिसकी प्रतीक्षा स्क्रिप्ट चलने से पहले की जाती है।

<a id="in-python"></a>

## Python में स्क्रिप्ट

इसे `Scripts/save_page.py` के रूप में सहेजें।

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

पेज क्रमशः यहाँ से आता है: पहला तर्क (argument), शॉर्टकट का इनपुट, या स्क्रीन पर पूछा गया प्रश्न। जब आप रद्द करें (Cancel) पर टैप करते हैं तो `ui.prompt` `None` लौटाता है।

यदि आप Python के अपने टूल पसंद करते हैं, तो `cove.web.get_html(url=...)` JavaScript चलने के बाद पेज का HTML लौटाता है, और Beautiful Soup (पहले से इंस्टॉल) इसे पार्स कर सकता है।

<a id="in-node"></a>

## Node में स्क्रिप्ट

इसे `Scripts/save-page.mjs` के रूप में सहेजें।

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

## इसे चलाएँ

Cove के टर्मिनल में, Cove के फ़ोल्डर से:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

या स्क्रिप्ट खोलें और चलाएँ (Run) पर टैप करें: यह आपसे पता पूछेगा।

## Safari के शेयर मेनू से

एक शॉर्टकट शेयर मेनू में रह सकता है और पेज को आपकी स्क्रिप्ट को सौंप सकता है:

1. शॉर्टकट (Shortcuts) में, एक नया शॉर्टकट बनाएँ। इसके विवरण में, **शेयर शीट में दिखाएँ** चालू करें और इसे URL प्राप्त करने की अनुमति दें।
2. Cove की **Run Shell Command** क्रिया जोड़ें। कमांड: `python3 Scripts/save_page.py`। इनपुट: Shortcut Input।
3. वैकल्पिक रूप से, सहेजी गई फ़ाइल का पथ देखने के लिए परिणाम दिखाएँ (Show Result) जोड़ें।

Safari में, शेयर पर टैप करें और शॉर्टकट चुनें। कमांड बिना Cove खोले Cove के फ़ोल्डर में चलता है। स्क्रिप्ट `shortcuts.getInput()` के साथ पता पढ़ती है और `shortcuts.set_output()` के साथ पथ लौटाती है। अधिक जानकारी के लिए [शॉर्टकट से स्क्रिप्ट चलाएँ](shortcuts.md) देखें।

शेयर मेनू से स्क्रिप्ट के पास कोई विंडो नहीं होती, इसलिए `ui.prompt` `needs-foreground` के साथ विफल हो जाएगा। यह तभी चलता है जब कोई पता नहीं आया हो।

## कहीं और एक कॉपी सहेजें

जब आप इसे Cove में चलाते हैं, तो आप फ़ाइल को साझा करने का विकल्प भी दे सकते हैं:

- `cove.data.file_export.save(path=str(path))` आपको फ़ाइलें ऐप में कहीं भी एक कॉपी सहेजने देता है।
- `cove.device.share_sheet.share(paths=[str(path)])` शेयर शीट (Notes, Mail, AirDrop) खोलता है।

दोनों के लिए स्क्रीन पर Cove का खुला रहना ज़रूरी है और जब आप उन्हें बंद करते हैं तो वे `None` लौटाते हैं।

## क्या गलत हो सकता है

- `timeout`: पेज समय पर लोड नहीं हुआ। `timeout` बढ़ाएँ (290 सेकंड तक) या नेटवर्क की जाँच करें।
- `busy`: एक साथ चार से अधिक `web.*` पेज लोड हो रहे हैं। प्रतीक्षा करें और पुनः प्रयास करें।
- `invalid-input`: पता http या https लिंक नहीं है।
- Markdown खाली है या उसमें मेनू हैं: पेज अपना टेक्स्ट `article` और `main` के बाहर रखता है। पेज स्क्रिप्ट की पहली पंक्ति को सही CSS सेलेक्टर में बदलें।

## अगले कदम

- एक छोटा उदाहरण: Cove के Examples के `cove-sdk` फ़ोल्डर में `web_summary.mjs` `web.evaluate` के साथ पेज का शीर्षक और टेक्स्ट प्राप्त करता है और डिवाइस पर उसका सारांश तैयार करता है।
- इसके बजाय पेज की तस्वीर लें: [web.screenshot](../reference/web.md#web.screenshot)।
- सहेजे गए टेक्स्ट का डिवाइस पर सारांश तैयार करें: [क्लिपबोर्ड का सारांश तैयार करें](summarize-clipboard.md)।

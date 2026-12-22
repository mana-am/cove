# वेब पेजलाई Markdown का रूपमा सेभ गर्नुहोस्

`web.evaluate` ले नदेखिने गरी पेज लोड गर्छ र त्यसमा तपाईंको JavaScript चलाउँछ; त्यहाँको सानो स्क्रिप्टले लेखलाई Markdown मा बदल्छ, र तपाईंको Python वा Node स्क्रिप्टले त्यसलाई फाइलका रूपमा सेभ गर्छ।

## तपाईंले के बनाउनुहुन्छ

`save_page.py https://example.com/post` ले Cove को फोल्डरमा `Clippings/<page title>.md` लेख्छ: शीर्षक, ठेगाना र लेखका शीर्षकहरू, अनुच्छेदहरू, सूचीहरू, लिङ्कहरू र कोड।

सर्टकट बिना नै Safari को एक्सटेन्सन मेनु वा iOS को सेयर सिटबाट सिधै स्क्रिप्ट चलाउन, [Safari र सेयर सिटबाट स्क्रिप्टहरू चलाउनुहोस्](safari-and-share.md) हेर्नुहोस्। तपाईंले `web.evaluate` मार्फत पृष्ठभूमिमा लिङ्क तान्न चाहनुहुँदा सर्टकटको तरिका तल दिइएको छ।

## तपाईंलाई के चाहिन्छ

- iPhone वा iPad मा Cove, र नेटवर्क।
- कुनै अनुमति आवश्यक पर्दैन।

## पेज स्क्रिप्ट

`web.evaluate` ले लोड भएको पेज भित्र async फंक्सनको बडीका रूपमा JavaScript चलाउँछ, र त्यसले `return` गरेको कुरा फिर्ता दिन्छ। यसलाई `Scripts/page-to-markdown.js` का रूपमा सेभ गर्नुहोस्; Python र Node दुवै स्क्रिप्टले यसलाई प्रयोग गर्छन्।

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

यो जानाजानी छोटो राखिएको छ। JavaScript बाट आफैँ बन्ने पेजहरूलाई `wait_for` (Python) वा `waitFor` (Node) चाहिन सक्छ: स्क्रिप्ट चल्नुअघि पर्खनुपर्ने CSS सेलेक्टर।

<a id="in-python"></a>

## Python मा स्क्रिप्ट

यसलाई `Scripts/save_page.py` का रूपमा सेभ गर्नुहोस्।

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

पेज क्रमशः यहाँबाट आउँछ: पहिलो आर्गुमेन्ट, सर्टकटको इनपुट, वा स्क्रिनमा सोधिने प्रश्न। तपाईंले रद्द गर्नुहोस् मा ट्याप गर्दा `ui.prompt` ले `None` फिर्ता गर्छ।

यदि तपाईं Python कै आफ्नै टुलहरू रुचाउनुहुन्छ भने, `cove.web.get_html(url=...)` ले JavaScript चलिसकेपछिको पेजको HTML फिर्ता गर्छ, र Beautiful Soup (पहिले नै इन्स्टल गरिएको) ले त्यसलाई टुक्र्याउन सक्छ।

<a id="in-node"></a>

## Node मा स्क्रिप्ट

यसलाई `Scripts/save-page.mjs` का रूपमा सेभ गर्नुहोस्।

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

## यसलाई चलाउनुहोस्

Cove को टर्मिनलमा, Cove को फोल्डरबाट:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

वा स्क्रिप्ट खोल्नुहोस् र Run मा ट्याप गर्नुहोस्: यसले ठेगाना माग्छ।

## Safari को सेयर मेनुबाट

एउटा सर्टकट सेयर मेनुमा बसेर पेजलाई तपाईंको स्क्रिप्टमा पठाउन सक्छ:

1. Shortcuts मा, नयाँ सर्टकट बनाउनुहोस्। यसको विवरणमा, **सेयर सिटमा देखाउनुहोस्** अन गर्नुहोस् र यसलाई URL हरू प्राप्त गर्न दिनुहोस्।
2. Cove को **Run Shell Command** एक्सन थप्नुहोस्। कमान्ड: `python3 Scripts/save_page.py`। इनपुट: Shortcut Input।
3. सेभ गरिएको फाइलको पाथ हेर्न, ऐच्छिक रूपमा Show Result थप्नुहोस्।

Safari मा, Share मा ट्याप गर्नुहोस् र सर्टकट छान्नुहोस्। Cove नखोलिकनै Cove को फोल्डरमा कमान्ड चल्छ। स्क्रिप्टले `shortcuts.getInput()` बाट ठेगाना पढ्छ र `shortcuts.set_output()` बाट पाथ फिर्ता गर्छ। थप जानकारी [Shortcuts बाट स्क्रिप्टहरू चलाउनुहोस्](shortcuts.md) मा छ।

सेयर मेनुबाट स्क्रिप्टसँग कुनै विन्डो हुँदैन, त्यसैले `ui.prompt` `needs-foreground` त्रुटिसहित असफल हुन्छ। यो केवल कुनै ठेगाना नआएको बेला मात्र पुग्छ।

## अन्यत्र प्रतिलिपि राख्नुहोस्

तपाईंले यसलाई Cove मा चलाउँदा, फाइल पनि उपलब्ध गराउन सक्नुहुन्छ:

- `cove.data.file_export.save(path=str(path))` ले तपाईंलाई Files एपको जुनसुकै ठाउँमा प्रतिलिपि सेभ गर्न दिन्छ।
- `cove.device.share_sheet.share(paths=[str(path)])` ले सेयर सिट (Notes, Mail, AirDrop) खोल्छ।

दुवैलाई स्क्रिनमा Cove खुलेको चाहिन्छ र तपाईंले तिनलाई बन्द गर्दा `None` फिर्ता गर्छन्।

## के गल्ती हुन सक्छ

- `timeout`: पेज समयमै लोड भएन। `timeout` बढाउनुहोस् (२९० सेकेन्डसम्म) वा नेटवर्क जाँच गर्नुहोस्।
- `busy`: एकैपटकमा चारभन्दा बढी `web.*` पेजहरू लोड भइरहेका छन्। पर्खनुहोस् र फेरि प्रयास गर्नुहोस्।
- `invalid-input`: ठेगाना http वा https लिङ्क होइन।
- Markdown खाली छ वा त्यसमा मेनुहरू छन्: पेजले आफ्नो पाठ `article` र `main` बाहिर राखेको छ। पेज स्क्रिप्टको पहिलो लाइनलाई सही CSS सेलेक्टरमा बदल्नुहोस्।

## अर्को चरणहरू

- एउटा छोटो उदाहरण: Cove को Examples को `cove-sdk` फोल्डरमा रहेको `web_summary.mjs` ले `web.evaluate` मार्फत पेजको शीर्षक र पाठ तान्छ र डिभाइसमै त्यसको सारांश बनाउँछ।
- बरु पेजको तस्बिर लिनुहोस्: [web.screenshot](../reference/web.md#web.screenshot)।
- सेभ गरिएको पाठलाई डिभाइसमै सारांश बनाउनुहोस्: [क्लिपबोर्डको सारांश बनाउनुहोस्](summarize-clipboard.md)।

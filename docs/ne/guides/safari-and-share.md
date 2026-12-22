# Safari र Share Sheet बाट स्क्रिप्टहरू चलाउनुहोस्

Cove मा दुईवटा iOS एक्सटेन्सनहरू आउँछन्: एउटा **Safari एक्सटेन्सन** (वेब पेजहरू परिवर्तन गर्ने user script हरू र हालको पेजमा काम गर्ने Cove स्क्रिप्टहरूका लागि) र एउटा **Share एक्सटेन्सन** (कुनै पनि एपबाट पाठ, लिङ्क, फोटो र फाइलहरू तपाईंको स्क्रिप्टमा पठाउनका लागि)।

## स्क्रिप्टहरू कहाँ राख्ने

आफ्ना स्क्रिप्टहरू Cove को फोल्डरको माथिल्लो भागमा रहेका दुई फोल्डरहरूमा राख्नुहोस् (Files एपमा On My iPhone/iPad › Cove):

- `Safari Scripts`: Safari का लागि स्क्रिप्टहरू (`*.user.js` पेज स्क्रिप्टहरू र `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove स्क्रिप्टहरू)।
- `Share Scripts`: iOS share sheet मा देखिने Cove स्क्रिप्टहरू।

जब तपाईं Cove बाट बाहिरिनुहुन्छ, Cove ले स्क्रिप्ट सूची र `*.user.js` फाइलहरू आफ्ना एक्सटेन्सनहरूमा कपी गर्छ। तपाईं `Safari Scripts` लाई तुरुन्तै सिंक गर्न र एक्सटेन्सनले के देख्छ भनी जाँच्न पनि सक्नुहुन्छ:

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

## Safari user script हरू (`*.user.js`)

`Safari Scripts` मा रहेको `.user.js` फाइल मानक ब्राउजर API हरूसहित सीधै Safari भित्र चल्छ।

- **मिल्ने साइटहरूमा स्वचालित**: `@match` वा `@include` (साथै ऐच्छिक `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`) सहितको `// ==UserScript==` हेडर थप्नुहोस्।
- **मेनुबाट आवश्यकताअनुसार**: `@match` र `@include` नराख्नुहोस्। तपाईंले Safari को एक्सटेन्सन मेनुमा छान्दा मात्र स्क्रिप्ट चल्छ, र त्यसले जे `return` गर्छ, त्यो मेनुमा देखिन्छ।
- **Cove मा पठाउने**: पेज स्क्रिप्टले डिभाइस API हरू सीधै प्रयोग गर्न सक्दैन, त्यसैले हालको पेज र तपाईंको अतिरिक्त `data` सहित `Safari Scripts` मा रहेको Cove स्क्रिप्ट चलाउन र Cove खोल्न cove.run('script.py', data) कल गर्नुहोस्।

यसलाई `Safari Scripts/reading_mode.user.js` को रूपमा सेभ गर्नुहोस्:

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

एकपटक **Settings › Apps › Safari › Extensions › Cove** मा गएर एक्सटेन्सन अन गर्नुहोस्, र आफूले चाहेका साइटहरूमा अनुमति दिनुहोस्।

## हालको Safari पेजमा Cove स्क्रिप्ट चलाउनुहोस्

`Safari Scripts` मा रहेको कुनै पनि `.py`, `.mjs`, `.js`, `.ts` वा `.sh` स्क्रिप्ट Safari को पेज मेनु › **Cove** मा देखिन्छ। यसलाई छान्दा पेजको URL, शीर्षक, छानिएको पाठ, सादा पाठ र HTML (प्रत्येक १ MB सम्म) Cove मा पठाइन्छ र स्क्रिप्ट चल्छ।

`extension.safari.getInput` बाट पेज पढ्नुहोस्, र `extension.safari.setResult` बाट सारांश (साथै Safari मा फर्कँदा पेजमा चलाउन ऐच्छिक JavaScript) पठाउनुहोस्:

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

## कुनै पनि एपबाट सेयर गरिएका वस्तुहरू ह्यान्डल गर्नुहोस् (`Share Scripts`)

Cove को फोल्डरको माथिल्लो भागमा रहेको `Share Scripts` मा स्क्रिप्ट राख्नुहोस्, त्यसपछि share एक्सटेन्सनले यसबारे थाहा पाओस् भन्नका लागि एकपटक Cove बाट बाहिरिनुहोस्।

1. Photos, Safari, Notes वा Files मा **Share** › **Cove** (पहिलो पटक **More** भित्र) ट्याप गर्नुहोस् र आफ्नो स्क्रिप्ट छान्नुहोस्।
2. Share sheet ले वस्तुहरू सेभ गर्छ र Cove खोल्न भन्छ (iOS share एक्सटेन्सनहरूले आफैँ एप स्विच गर्न सक्दैनन्)।
3. Cove खोल्नुहोस्: यदि ५ मिनेटभन्दा कम समय भएको छ भने तपाईंको स्क्रिप्ट तुरुन्तै चल्छ; ५ मिनेटदेखि २४ घण्टाको बीचमा भए Cove ले पहिले सोध्छ।

`extension.share.getInput` बाट सेयर गरिएका वस्तुहरू पढ्नुहोस्। प्रत्येक वस्तुमा `type` (`"text"`, `"url"`, `"image"` वा `"file"`) हुन्छ। तस्बिर र फाइलहरू `~/Cove SDK/Shared` मा कपी गरिन्छन्:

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

## तयार उदाहरणहरू

Cove मा **Examples › cove-sdk** भित्र पूर्ण उदाहरणहरू आउँछन्:

- `Safari Scripts/reading_mode.user.js`: Wikipedia लेखहरूलाई पुनः स्टाइल गर्छ र Save बटन थप्छ।
- `Safari Scripts/word_count.user.js`: Safari को एक्सटेन्सन मेनुबाट आवश्यकताअनुसार शब्दहरू गन्छ।
- `Safari Scripts/page_to_markdown.py`: हालको Safari पेज र छानिएको भागलाई Markdown को रूपमा सेभ गर्छ र Safari मा toast देखाउँछ।
- `Share Scripts/share_inbox.py`: सेयर गरिएका पाठ, लिङ्क, फोटो र फाइलहरूलाई `Share Inbox/Share Inbox.md` मा थप्छ।

यिनलाई प्रयोग गरी हेर्न ती दुई फोल्डरहरूलाई Cove को फोल्डरको माथिल्लो भागमा कपी गर्नुहोस् र एकपटक Cove बाट बाहिरिनुहोस्। पूरा विवरण: [extension.safari](../reference/extension.md#extension.safari.getInput) र [extension.share](../reference/extension.md#extension.share.getInput)।

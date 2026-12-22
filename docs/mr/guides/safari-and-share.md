# Safari आणि शेअर शीटवरून स्क्रिप्ट्स चालवा

Cove दोन iOS एक्स्टेंशन्ससह येते: एक **Safari एक्स्टेंशन** (वेब पेजेस बदलणाऱ्या यूझर स्क्रिप्ट्ससाठी आणि सध्याच्या पेजवर काम करणाऱ्या Cove स्क्रिप्ट्ससाठी) आणि एक **शेअर एक्स्टेंशन** (कोणत्याही ॲपवरून मजकूर, लिंक्स, फोटो आणि फाइल्स तुमच्या स्क्रिप्ट्सकडे पाठवण्यासाठी).

## स्क्रिप्ट्स कुठे असतात

तुमच्या स्क्रिप्ट्स Cove च्या फोल्डरच्या सर्वात वरच्या दोन फोल्डर्समध्ये ठेवा (फाइल्स ॲपमध्ये On My iPhone/iPad › Cove):

- `Safari Scripts`: Safari साठी स्क्रिप्ट्स (`*.user.js` पेज स्क्रिप्ट्स आणि `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove स्क्रिप्ट्स).
- `Share Scripts`: iOS शेअर शीटमध्ये उपलब्ध असलेल्या Cove स्क्रिप्ट्स.

जेव्हा तुम्ही Cove मधून बाहेर पडता, तेव्हा Cove स्क्रिप्टची यादी आणि `*.user.js` फाइल्स तिच्या एक्स्टेंशन्सकडे कॉपी करते. तुम्ही `Safari Scripts` लगेच सिंक करू शकता आणि एक्स्टेंशनला काय दिसते ते तपासू शकता:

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

## Safari यूझर स्क्रिप्ट्स (`*.user.js`)

`Safari Scripts` मधील `.user.js` फाइल थेट Safari मध्ये स्टँडर्ड ब्राउझर APIs सह चालते.

- **जुळणाऱ्या साइट्सवर आपोआप**: `@match` किंवा `@include` सह `// ==UserScript==` हेडर जोडा (तसेच पर्यायी `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **मेनूमधून मागणीनुसार**: `@match` आणि `@include` वगळा. तुम्ही Safari च्या एक्स्टेंशन मेनूमधून निवडता तेव्हाच स्क्रिप्ट चालते, आणि ती जे `return` करते ते मेनूमध्ये दाखवले जाते.
- **Cove कडे सोपवणे**: पेज स्क्रिप्ट थेट डिव्हाइस APIs वापरू शकत नाही, त्यामुळे Cove उघडण्यासाठी आणि सध्याच्या पेजसह व तुमच्या अतिरिक्त `data` सह `Safari Scripts` मधील Cove स्क्रिप्ट चालवण्यासाठी cove.run('script.py', data) ला कॉल करा.

हे `Safari Scripts/reading_mode.user.js` म्हणून सेव्ह करा:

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

**सेटिंग्ज › ॲप्स › Safari › एक्स्टेंशन्स › Cove** मध्ये एक्स्टेंशन एकदा चालू करा आणि तुम्हाला हव्या असलेल्या साइट्सवर परवानगी द्या.

## सध्याच्या Safari पेजवर Cove स्क्रिप्ट चालवा

`Safari Scripts` मधील कोणतीही `.py`, `.mjs`, `.js`, `.ts` किंवा `.sh` स्क्रिप्ट Safari च्या पेज मेनू › **Cove** मध्ये दिसते. ती निवडल्यास पेजची URL, शीर्षक, निवडलेला मजकूर, साधा मजकूर आणि HTML (प्रत्येकी 1 MB पर्यंत) Cove कडे पाठवले जातात आणि स्क्रिप्ट चालते.

`extension.safari.getInput` ने पेज वाचा, आणि `extension.safari.setResult` ने सारांश (तसेच तुम्ही Safari मध्ये परत आल्यावर पेजमध्ये चालवण्यासाठी पर्यायी JavaScript) पाठवा:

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

## कोणत्याही ॲपवरून शेअर केलेले आयटम हाताळा (`Share Scripts`)

Cove च्या फोल्डरच्या सर्वात वर `Share Scripts` मध्ये एक स्क्रिप्ट ठेवा, नंतर एकदा Cove मधून बाहेर पडा म्हणजे शेअर एक्स्टेंशनला त्याची माहिती मिळेल.

1. फोटो, Safari, नोट्स किंवा फाइल्समध्ये **शेअर** › **Cove** (पहिल्यांदा **अधिक** अंतर्गत) वर टॅप करा आणि तुमची स्क्रिप्ट निवडा.
2. शेअर शीट आयटम सेव्ह करते आणि Cove उघडण्यास सांगते (iOS शेअर एक्स्टेंशन्स स्वतःहून ॲप्स बदलू शकत नाहीत).
3. Cove उघडा: 5 मिनिटांपेक्षा कमी वेळ झाला असल्यास, तुमची स्क्रिप्ट लगेच चालते; 5 मिनिटे ते 24 तासांच्या दरम्यान असल्यास, Cove आधी विचारते.

`extension.share.getInput` ने शेअर केलेले आयटम वाचा. प्रत्येक आयटममध्ये `type` (`"text"`, `"url"`, `"image"` किंवा `"file"`) असतो. इमेजेस आणि फाइल्स `~/Cove SDK/Shared` मध्ये कॉपी केल्या जातात:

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

## तयार उदाहरणे

Cove **Examples › cove-sdk** मध्ये पूर्ण उदाहरणे देते:

- `Safari Scripts/reading_mode.user.js`: Wikipedia लेखांची शैली बदलते आणि एक Save बटण जोडते.
- `Safari Scripts/word_count.user.js`: Safari च्या एक्स्टेंशन मेनूमधून मागणीनुसार शब्द मोजते.
- `Safari Scripts/page_to_markdown.py`: सध्याचे Safari पेज आणि निवड Markdown म्हणून सेव्ह करते आणि Safari मध्ये परत एक टोस्ट दाखवते.
- `Share Scripts/share_inbox.py`: शेअर केलेला मजकूर, लिंक्स, फोटो आणि फाइल्स `Share Inbox/Share Inbox.md` मध्ये जोडते.

ती दोन्ही फोल्डर्स Cove च्या फोल्डरच्या सर्वात वर कॉपी करा आणि ती वापरून पाहण्यासाठी एकदा Cove मधून बाहेर पडा. संपूर्ण तपशील: [extension.safari](../reference/extension.md#extension.safari.getInput) आणि [extension.share](../reference/extension.md#extension.share.getInput).

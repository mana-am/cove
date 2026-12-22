# Safari और शेयर शीट से स्क्रिप्ट चलाएँ

Cove दो iOS एक्सटेंशन के साथ आता है: एक **Safari एक्सटेंशन** (उन यूज़र स्क्रिप्ट के लिए जो वेब पेज बदलती हैं और उन Cove स्क्रिप्ट के लिए जो मौजूदा पेज पर काम करती हैं) और एक **शेयर एक्सटेंशन** (किसी भी ऐप से टेक्स्ट, लिंक, फ़ोटो और फ़ाइलें आपकी स्क्रिप्ट में भेजने के लिए)।

## स्क्रिप्ट कहाँ रहती हैं

अपनी स्क्रिप्ट को Cove के फ़ोल्डर के सबसे ऊपर दो फ़ोल्डरों में रखें (फ़ाइलें ऐप में मेरे iPhone/iPad पर › Cove):

- `Safari Scripts`: Safari के लिए स्क्रिप्ट (`*.user.js` पेज स्क्रिप्ट और `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove स्क्रिप्ट)।
- `Share Scripts`: iOS शेयर शीट में दिखने वाली Cove स्क्रिप्ट।

जब भी आप Cove से बाहर निकलते हैं, Cove स्क्रिप्ट की सूची और `*.user.js` फ़ाइलों को अपने एक्सटेंशन में कॉपी कर देता है। आप `Safari Scripts` को तुरंत सिंक भी कर सकते हैं और देख सकते हैं कि एक्सटेंशन को क्या दिख रहा है:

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

## Safari यूज़र स्क्रिप्ट (`*.user.js`)

`Safari Scripts` में मौजूद `.user.js` फ़ाइल मानक ब्राउज़र API के साथ सीधे Safari के अंदर चलती है।

- **मिलती-जुलती साइटों पर अपने-आप**: `@match` या `@include` (साथ ही वैकल्पिक `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`) के साथ `// ==UserScript==` हेडर जोड़ें।
- **मेनू से माँग पर**: `@match` और `@include` हटा दें। स्क्रिप्ट तभी चलेगी जब आप इसे Safari के एक्सटेंशन मेनू से चुनेंगे, और यह जो भी `return` करेगी वह मेनू में दिखेगा।
- **Cove को सौंपना**: पेज स्क्रिप्ट सीधे डिवाइस API का इस्तेमाल नहीं कर सकती, इसलिए मौजूदा पेज और अपने अतिरिक्त `data` के साथ `Safari Scripts` में मौजूद Cove स्क्रिप्ट चलाने और Cove खोलने के लिए cove.run('script.py', data) कॉल करें।

इसे `Safari Scripts/reading_mode.user.js` के रूप में सेव करें:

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

एक बार **सेटिंग्ज़ › ऐप्स › Safari › एक्सटेंशन › Cove** में जाकर एक्सटेंशन चालू करें, और उन साइटों पर अनुमति दें जिन पर आप इसे चलाना चाहते हैं।

## मौजूदा Safari पेज पर Cove स्क्रिप्ट चलाएँ

`Safari Scripts` में मौजूद कोई भी `.py`, `.mjs`, `.js`, `.ts` या `.sh` स्क्रिप्ट Safari के पेज मेनू › **Cove** में दिखती है। इसे चुनने पर पेज का URL, शीर्षक, चुना गया टेक्स्ट, सादा टेक्स्ट और HTML (हर एक अधिकतम 1 MB तक) Cove को भेजा जाता है और स्क्रिप्ट चलती है।

`extension.safari.getInput` से पेज पढ़ें, और `extension.safari.setResult` से सारांश भेजें (साथ ही Safari पर लौटने पर पेज में चलाने के लिए वैकल्पिक JavaScript भी):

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

## किसी भी ऐप से शेयर किए गए आइटम संभालें (`Share Scripts`)

Cove के फ़ोल्डर के सबसे ऊपर `Share Scripts` में एक स्क्रिप्ट रखें, फिर एक बार Cove से बाहर निकलें ताकि शेयर एक्सटेंशन को इसकी जानकारी मिल जाए।

1. तस्वीरें, Safari, नोट्स या फ़ाइलें में, **शेयर करें** › **Cove** (पहली बार **अधिक** के नीचे) पर टैप करें और अपनी स्क्रिप्ट चुनें।
2. शेयर शीट आइटम सेव कर लेती है और Cove खोलने के लिए कहती है (iOS शेयर एक्सटेंशन अपने-आप ऐप नहीं बदल सकते)।
3. Cove खोलें: अगर 5 मिनट से कम समय हुआ है, तो आपकी स्क्रिप्ट तुरंत चलती है; 5 मिनट से 24 घंटे के बीच होने पर Cove पहले पूछता है।

शेयर किए गए आइटम `extension.share.getInput` से पढ़ें। हर आइटम में `type` (`"text"`, `"url"`, `"image"` या `"file"`) होता है। इमेज और फ़ाइलें `~/Cove SDK/Shared` में कॉपी हो जाती हैं:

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

## तैयार उदाहरण

Cove **Examples › cove-sdk** में पूरे उदाहरण देता है:

- `Safari Scripts/reading_mode.user.js`: Wikipedia लेखों का स्टाइल बदलता है और एक Save बटन जोड़ता है।
- `Safari Scripts/word_count.user.js`: Safari के एक्सटेंशन मेनू से माँग पर शब्द गिनता है।
- `Safari Scripts/page_to_markdown.py`: मौजूदा Safari पेज और चुने गए हिस्से को Markdown के रूप में सेव करता है और Safari में वापस टोस्ट दिखाता है।
- `Share Scripts/share_inbox.py`: शेयर किए गए टेक्स्ट, लिंक, फ़ोटो और फ़ाइलों को `Share Inbox/Share Inbox.md` में जोड़ता है।

इन्हें आज़माने के लिए उन दोनों फ़ोल्डरों को Cove के फ़ोल्डर के सबसे ऊपर कॉपी करें और एक बार Cove से बाहर निकलें। पूरा विवरण: [extension.safari](../reference/extension.md#extension.safari.getInput) और [extension.share](../reference/extension.md#extension.share.getInput)।

# वेब पेज Markdown म्हणून सेव्ह करा

`web.evaluate` न दिसता पेज लोड करते आणि त्यात तुमची JavaScript चालवते; तिथली एक छोटी स्क्रिप्ट लेखाला Markdown मध्ये बदलते आणि तुमची Python किंवा Node स्क्रिप्ट तो फाइल म्हणून सेव्ह करते.

## तुम्ही काय तयार कराल

`save_page.py https://example.com/post` Cove च्या फोल्डरमध्ये `Clippings/<page title>.md` लिहिते: शीर्षक, पत्ता आणि लेखाचे मथळे, परिच्छेद, याद्या, लिंक्स आणि कोड.

शॉर्टकटशिवाय थेट Safari च्या एक्स्टेंशन मेनूमधून किंवा iOS च्या शेअर शीटमधून स्क्रिप्ट चालवण्यासाठी, [Safari आणि शेअर शीटवरून स्क्रिप्ट्स चालवा](safari-and-share.md) पहा. जेव्हा तुम्हाला `web.evaluate` ने बॅकग्राउंडमध्ये लिंक आणावी असे वाटते, तेव्हा खालील शॉर्टकट पद्धत वापरा.

## तुम्हाला काय लागेल

- iPhone किंवा iPad वर Cove आणि नेटवर्क.
- कोणत्याही परवानग्यांची गरज नाही.

## पेज स्क्रिप्ट

`web.evaluate` लोड केलेल्या पेजमध्ये async फंक्शनच्या बॉडीप्रमाणे JavaScript चालवते आणि ते जे `return` करते ते परत देते. हे `Scripts/page-to-markdown.js` म्हणून सेव्ह करा; Python आणि Node दोन्ही स्क्रिप्ट्स याचा वापर करतात.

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

ही स्क्रिप्ट मुद्दाम लहान ठेवली आहे. JavaScript ने स्वतः तयार होणाऱ्या पेजेसना स्क्रिप्ट चालण्यापूर्वी प्रतीक्षा करण्यासाठी `wait_for` (Python) किंवा `waitFor` (Node) या CSS सिलेक्टरची गरज लागू शकते.

<a id="in-python"></a>

## Python मधील स्क्रिप्ट

ती `Scripts/save_page.py` म्हणून सेव्ह करा.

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

पेज या क्रमाने घेतले जाते: पहिला आर्ग्युमेंट, शॉर्टकटचे इनपुट किंवा स्क्रीनवरील प्रश्न. तुम्ही Cancel वर टॅप केल्यास `ui.prompt` `None` परत देते.

तुम्हाला Python ची स्वतःची साधने आवडत असल्यास, `cove.web.get_html(url=...)` पेजची JavaScript चालल्यानंतरचा HTML परत देते आणि Beautiful Soup (आधीपासून इन्स्टॉल केलेले) त्याचे विश्लेषण करू शकते.

<a id="in-node"></a>

## Node मधील स्क्रिप्ट

ती `Scripts/save-page.mjs` म्हणून सेव्ह करा.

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

## ते चालवा

Cove च्या टर्मिनलमध्ये, Cove च्या फोल्डरमधून:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

किंवा स्क्रिप्ट उघडा आणि Run वर टॅप करा: ती पत्ता विचारेल.

## Safari च्या शेअर मेनूमधून

एक शॉर्टकट शेअर मेनूमध्ये राहू शकतो आणि पेज तुमच्या स्क्रिप्टकडे देऊ शकतो:

1. शॉर्टकट्समध्ये एक नवीन शॉर्टकट बनवा. त्याच्या तपशीलांमध्ये, **Show in Share Sheet** चालू करा आणि त्याला URLs स्वीकारू द्या.
2. Cove ची **Run Shell Command** कृती जोडा. कमांड: `python3 Scripts/save_page.py`. इनपुट: Shortcut Input.
3. सेव्ह केलेल्या फाइलचा पाथ पाहण्यासाठी, पर्यायाने Show Result जोडा.

Safari मध्ये, Share वर टॅप करा आणि शॉर्टकट निवडा. Cove न उघडता कमांड Cove च्या फोल्डरमध्ये चालते. स्क्रिप्ट `shortcuts.getInput()` ने पत्ता वाचते आणि `shortcuts.set_output()` ने पाथ परत देते. अधिक माहितीसाठी [शॉर्टकट्सवरून स्क्रिप्ट्स चालवा](shortcuts.md) पहा.

शेअर मेनूमधून स्क्रिप्टकडे कोणतीही विंडो नसते, त्यामुळे `ui.prompt` `needs-foreground` सह अयशस्वी होईल. कोणताही पत्ता आला नाही तरच तिथे पोहोचले जाते.

## दुसरीकडे प्रत ठेवा

जेव्हा तुम्ही ती Cove मध्ये चालवता, तेव्हा तुम्ही फाइल शेअर देखील करू शकता:

- `cove.data.file_export.save(path=str(path))` तुम्हाला फाइल्स ॲपमध्ये कुठेही एक प्रत सेव्ह करू देते.
- `cove.device.share_sheet.share(paths=[str(path)])` शेअर शीट (Notes, Mail, AirDrop) उघडते.

दोन्हींना स्क्रीनवर Cove उघडे असणे आवश्यक असते आणि तुम्ही ते बंद केल्यावर `None` परत देतात.

## काय चुकू शकते

- `timeout`: पेज वेळेत लोड झाले नाही. `timeout` वाढवा (290 सेकंदांपर्यंत) किंवा नेटवर्क तपासा.
- `busy`: एकाच वेळी चारपेक्षा जास्त `web.*` पेजेस लोड होत आहेत. थोडा वेळ थांबा आणि पुन्हा प्रयत्न करा.
- `invalid-input`: पत्ता http किंवा https लिंक नाही.
- Markdown रिकामे आहे किंवा त्यात मेनू आहेत: पेज त्याचा मजकूर `article` आणि `main` च्या बाहेर ठेवते. पेज स्क्रिप्टची पहिली ओळ योग्य CSS सिलेक्टरवर बदला.

## पुढील पायऱ्या

- एक लहान उदाहरण: Cove च्या Examples मधील `cove-sdk` फोल्डरमधील `web_summary.mjs` `web.evaluate` ने पेजचे शीर्षक आणि मजकूर मिळवते आणि डिव्हाइसवर त्याचा सारांश तयार करते.
- त्याऐवजी पेजचा फोटो घ्या: [web.screenshot](../reference/web.md#web.screenshot).
- सेव्ह केलेल्या मजकुराचा डिव्हाइसवर सारांश तयार करा: [क्लिपबोर्डचा सारांश तयार करा](summarize-clipboard.md).

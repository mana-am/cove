# Safari மற்றும் பகிர்வுத் தாளில் இருந்து ஸ்கிரிப்டுகளை இயக்குதல்

Cove இரண்டு iOS நீட்டிப்புகளுடன் வருகிறது: ஒரு **Safari நீட்டிப்பு** (இணையப் பக்கங்களை மாற்றும் பயனர் ஸ்கிரிப்டுகள் மற்றும் தற்போதைய பக்கத்தில் செயல்படும் Cove ஸ்கிரிப்டுகளுக்கு) மற்றும் ஒரு **பகிர்வு நீட்டிப்பு** (எந்தச் செயலியிலிருந்தும் உரை, இணைப்புகள், புகைப்படங்கள் மற்றும் கோப்புகளை உங்கள் ஸ்கிரிப்டுகளுக்கு அனுப்ப).

## ஸ்கிரிப்டுகள் எங்கே உள்ளன

உங்கள் ஸ்கிரிப்டுகளை Cove-இன் கோப்புறையின் மேல் பகுதியில் (கோப்புகள் செயலியில் எனது iPhone/iPad-இல் › Cove) உள்ள இரண்டு கோப்புறைகளில் வைக்கவும்:

- `Safari Scripts`: Safari-க்கான ஸ்கிரிப்டுகள் (`*.user.js` பக்க ஸ்கிரிப்டுகள் மற்றும் `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove ஸ்கிரிப்டுகள்).
- `Share Scripts`: iOS பகிர்வுத் தாளில் வழங்கப்படும் Cove ஸ்கிரிப்டுகள்.

நீங்கள் Cove-இல் இருந்து வெளியேறும் போதெல்லாம், Cove ஸ்கிரிப்ட் பட்டியலையும் `*.user.js` கோப்புகளையும் அதன் நீட்டிப்புகளுக்கு நகலெடுக்கிறது. நீங்கள் `Safari Scripts`-ஐ உடனடியாக ஒத்திசைத்து, நீட்டிப்பு எதைப் பார்க்கிறது என்பதையும் சரிபார்க்கலாம்:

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

## Safari பயனர் ஸ்கிரிப்டுகள் (`*.user.js`)

`Safari Scripts`-இல் உள்ள ஒரு `.user.js` கோப்பு நிலையான உலாவி API-களுடன் Safari-க்குள்ளேயே நேரடியாக இயங்கும்.

- **பொருந்தும் தளங்களில் தானாக இயங்குதல்**: `@match` அல்லது `@include` (கூடுதலாக விருப்பத்தேர்வு `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`) உடன் ஒரு `// ==UserScript==` தலைப்பைச் சேர்க்கவும்.
- **மெனுவிலிருந்து தேவைப்படும்போது**: `@match` மற்றும் `@include`-ஐத் தவிர்க்கவும். Safari-இன் நீட்டிப்பு மெனுவில் நீங்கள் அதைத் தேர்ந்தெடுக்கும்போது மட்டுமே ஸ்கிரிப்ட் இயங்கும், மேலும் அது எதை `return` செய்கிறதோ அது மெனுவில் காட்டப்படும்.
- **Cove-க்கு அனுப்புதல்**: ஒரு பக்க ஸ்கிரிப்டால் சாதன API-களை நேரடியாகப் பயன்படுத்த முடியாது, எனவே cove.run('script.py', data) என்பதை அழைத்து Cove-ஐத் திறந்து, தற்போதைய பக்கம் மற்றும் உங்கள் கூடுதல் `data` உடன் `Safari Scripts`-இல் உள்ள ஒரு Cove ஸ்கிரிப்டை இயக்கவும்.

இதை `Safari Scripts/reading_mode.user.js` ஆகச் சேமிக்கவும்:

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

**அமைப்புகள் › செயலிகள் › Safari › நீட்டிப்புகள் › Cove** என்பதில் நீட்டிப்பை ஒருமுறை இயக்கவும், மேலும் நீங்கள் விரும்பும் தளங்களில் அதை அனுமதிக்கவும்.

## தற்போதைய Safari பக்கத்தில் Cove ஸ்கிரிப்டை இயக்குதல்

`Safari Scripts`-இல் உள்ள எந்தவொரு `.py`, `.mjs`, `.js`, `.ts` அல்லது `.sh` ஸ்கிரிப்டும் Safari-இன் பக்க மெனு › **Cove** என்பதில் தோன்றும். அதைத் தேர்ந்தெடுப்பதன் மூலம் பக்கத்தின் URL, தலைப்பு, தேர்ந்தெடுக்கப்பட்ட உரை, எளிய உரை மற்றும் HTML (தலா 1 MB வரை) ஆகியவை Cove-க்கு அனுப்பப்பட்டு ஸ்கிரிப்ட் இயக்கப்படும்.

`extension.safari.getInput` மூலம் பக்கத்தைப் படிக்கவும், மேலும் `extension.safari.setResult` மூலம் சுருக்கத்தை (மற்றும் Safari-க்குத் திரும்பும்போது பக்கத்தில் இயக்க வேண்டிய விருப்பத்தேர்வு JavaScript-ஐயும்) அனுப்பவும்:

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

## எந்தச் செயலியிலிருந்தும் பகிரப்பட்ட உருப்படிகளைக் கையாளுதல் (`Share Scripts`)

Cove-இன் கோப்புறையின் மேல் பகுதியில் உள்ள `Share Scripts`-இல் ஒரு ஸ்கிரிப்டை வைக்கவும், பின்னர் பகிர்வு நீட்டிப்பு அதைப் பற்றி அறிந்துகொள்ள Cove-இல் இருந்து ஒருமுறை வெளியேறவும்.

1. புகைப்படங்கள், Safari, குறிப்புகள் அல்லது கோப்புகள் செயலியில், **பகிர்** › **Cove** (முதல் முறை **மேலும்** என்பதன் கீழ்) என்பதைத் தட்டி உங்கள் ஸ்கிரிப்டைத் தேர்ந்தெடுக்கவும்.
2. பகிர்வுத் தாள் உருப்படிகளைச் சேமித்து, Cove-ஐத் திறக்குமாறு கூறும் (iOS பகிர்வு நீட்டிப்புகளால் தாமாகவே செயலிகளை மாற்ற முடியாது).
3. Cove-ஐத் திறக்கவும்: 5 நிமிடங்களுக்குள் இருந்தால், உங்கள் ஸ்கிரிப்ட் உடனடியாக இயங்கும்; 5 நிமிடங்கள் முதல் 24 மணி நேரத்திற்குள் இருந்தால், Cove முதலில் கேட்கும்.

பகிரப்பட்ட உருப்படிகளை `extension.share.getInput` மூலம் படிக்கவும். ஒவ்வொரு உருப்படியிலும் `type` (`"text"`, `"url"`, `"image"` அல்லது `"file"`) இருக்கும். படங்கள் மற்றும் கோப்புகள் `~/Cove SDK/Shared`-க்குள் நகலெடுக்கப்படும்:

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

## தயார்நிலை எடுத்துக்காட்டுகள்

**Examples › cove-sdk** என்பதில் Cove முழுமையான எடுத்துக்காட்டுகளை வழங்குகிறது:

- `Safari Scripts/reading_mode.user.js`: Wikipedia கட்டுரைகளின் வடிவமைப்பை மாற்றி, சேமி பொத்தானைச் சேர்க்கிறது.
- `Safari Scripts/word_count.user.js`: Safari-இன் நீட்டிப்பு மெனுவிலிருந்து தேவைப்படும்போது சொற்களை எண்ணுகிறது.
- `Safari Scripts/page_to_markdown.py`: தற்போதைய Safari பக்கம் மற்றும் தேர்வை Markdown ஆகச் சேமித்து, Safari-இல் ஒரு அறிவிப்பைக் காட்டுகிறது.
- `Share Scripts/share_inbox.py`: பகிரப்பட்ட உரை, இணைப்புகள், புகைப்படங்கள் மற்றும் கோப்புகளை `Share Inbox/Share Inbox.md`-இல் சேர்க்கிறது.

அவற்றை முயற்சிக்க அந்த இரண்டு கோப்புறைகளையும் Cove-இன் கோப்புறையின் மேல் பகுதிக்கு நகலெடுத்து, Cove-இல் இருந்து ஒருமுறை வெளியேறவும். முழு விவரங்கள்: [extension.safari](../reference/extension.md#extension.safari.getInput) மற்றும் [extension.share](../reference/extension.md#extension.share.getInput).

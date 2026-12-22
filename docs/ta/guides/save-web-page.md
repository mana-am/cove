# வலைப்பக்கத்தை Markdown ஆகச் சேமிக்கவும்

`web.evaluate` ஒரு பக்கத்தைத் திரையில் காட்டாமல் ஏற்றி, அதில் உங்கள் JavaScript-ஐ இயக்கும்; அதிலுள்ள ஒரு சிறிய ஸ்கிரிப்ட் கட்டுரையை Markdown ஆக மாற்றும், உங்கள் Python அல்லது Node ஸ்கிரிப்ட் அதை ஒரு கோப்பாகச் சேமிக்கும்.

## நீங்கள் உருவாக்குவது

`save_page.py https://example.com/post` என்பது Cove-இன் கோப்புறையில் `Clippings/<page title>.md` கோப்பை எழுதும்: தலைப்பு, முகவரி மற்றும் கட்டுரையின் தலைப்புகள், பத்திகள், பட்டியல்கள், இணைப்புகள் மற்றும் குறியீடு ஆகியவை இதில் இருக்கும்.

குறுக்குவழி இல்லாமல் Safari-இன் நீட்டிப்பு மெனு அல்லது iOS-இன் பகிர்வுத் தாளிலிருந்து நேரடியாக ஒரு ஸ்கிரிப்டை இயக்க, [Safari மற்றும் பகிர்வுத் தாளிலிருந்து ஸ்கிரிப்டுகளை இயக்கவும்](safari-and-share.md) என்பதைப் பார்க்கவும். `web.evaluate` பின்னணியில் ஒரு இணைப்பைப் பெற வேண்டுமெனில், அதற்கான குறுக்குவழி முறை கீழே உள்ளது.

## உங்களுக்குத் தேவையானவை

- iPhone அல்லது iPad-இல் Cove, மற்றும் இணைய இணைப்பு.
- அனுமதிகள் எதுவும் தேவையில்லை.

## பக்க ஸ்கிரிப்ட்

`web.evaluate` ஏற்றப்பட்ட பக்கத்திற்குள் ஒரு async செயல்பாட்டின் உடலாக JavaScript-ஐ இயக்கி, அது `return` செய்வதைத் திருப்பித் தரும். இதை `Scripts/page-to-markdown.js` எனச் சேமிக்கவும்; Python மற்றும் Node ஸ்கிரிப்டுகள் இரண்டும் இதைப் பயன்படுத்தும்.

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

இது வேண்டுமென்றே சிறியதாக வைக்கப்பட்டுள்ளது. JavaScript மூலம் தங்களைத் தாங்களே உருவாக்கும் பக்கங்களுக்கு, ஸ்கிரிப்ட் இயங்கும் முன் காத்திருக்க ஒரு CSS செலக்டரான `wait_for` (Python) அல்லது `waitFor` (Node) தேவைப்படலாம்.

<a id="in-python"></a>

## Python-இல் ஸ்கிரிப்ட்

இதை `Scripts/save_page.py` எனச் சேமிக்கவும்.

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

பக்கம் இந்த வரிசையில் பெறப்படும்: முதல் ஆர்கியுமென்ட், குறுக்குவழியின் உள்ளீடு, அல்லது திரையில் கேட்கப்படும் கேள்வி. நீங்கள் ரத்து செய் என்பதைத் தட்டினால் `ui.prompt` என்பது `None` ஐத் திருப்பித் தரும்.

Python-இன் சொந்தக் கருவிகளை நீங்கள் விரும்பினால், `cove.web.get_html(url=...)` என்பது பக்கத்தின் JavaScript இயங்கிய பிறகான HTML-ஐத் திருப்பித் தரும், மேலும் Beautiful Soup (முன்பே நிறுவப்பட்டது) அதைப் பிரித்தெடுக்க முடியும்.

<a id="in-node"></a>

## Node-இல் ஸ்கிரிப்ட்

இதை `Scripts/save-page.mjs` எனச் சேமிக்கவும்.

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

## இதை இயக்கவும்

Cove-இன் டெர்மினலில், Cove-இன் கோப்புறையிலிருந்து:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

அல்லது ஸ்கிரிப்டைத் திறந்து இயக்கு என்பதைத் தட்டவும்: அது முகவரியைக் கேட்கும்.

## Safari-இன் பகிர்வு மெனுவிலிருந்து

ஒரு குறுக்குவழி பகிர்வு மெனுவில் இருந்துகொண்டு பக்கத்தை உங்கள் ஸ்கிரிப்டுக்கு அனுப்ப முடியும்:

1. குறுக்குவழிகள் செயலியில், ஒரு புதிய குறுக்குவழியை உருவாக்கவும். அதன் விவரங்களில், **பகிர்வுத் தாளில் காட்டு** என்பதை இயக்கி, அது URL-களைப் பெற அனுமதிக்கவும்.
2. Cove-இன் **Run Shell Command** செயலைச் சேர்க்கவும். கட்டளை: `python3 Scripts/save_page.py`. உள்ளீடு: குறுக்குவழி உள்ளீடு.
3. சேமிக்கப்பட்ட கோப்பின் பாதையைப் பார்க்க, விருப்பப்பட்டால் Show Result-ஐச் சேர்க்கவும்.

Safari-இல், பகிர் என்பதைத் தட்டி அந்தக் குறுக்குவழியைத் தேர்ந்தெடுக்கவும். Cove-ஐத் திறக்காமலேயே Cove-இன் கோப்புறையில் கட்டளை இயங்கும். ஸ்கிரிப்ட் `shortcuts.getInput()` மூலம் முகவரியைப் படித்து, `shortcuts.set_output()` மூலம் பாதையைத் திருப்பித் தரும். மேலும் விவரங்களுக்கு [குறுக்குவழிகளிலிருந்து ஸ்கிரிப்டுகளை இயக்கவும்](shortcuts.md) என்பதைப் பார்க்கவும்.

பகிர்வு மெனுவிலிருந்து இயக்கும்போது ஸ்கிரிப்டுக்குச் சாளரம் இருக்காது, எனவே `ui.prompt` என்பது `needs-foreground` உடன் தோல்வியடையும். எந்த முகவரியும் வராதபோது மட்டுமே அது அடையப்படும்.

## வேறொரு இடத்தில் நகலை வைத்திருக்கவும்

நீங்கள் இதை Cove-இல் இயக்கும்போது, கோப்பைப் பகிரவும் செய்யலாம்:

- `cove.data.file_export.save(path=str(path))` என்பது கோப்புகள் செயலியில் எங்கு வேண்டுமானாலும் ஒரு நகலைச் சேமிக்க உதவுகிறது.
- `cove.device.share_sheet.share(paths=[str(path)])` என்பது பகிர்வுத் தாளைத் (குறிப்புகள், அஞ்சல், AirDrop) திறக்கும்.

இரண்டிற்கும் Cove திரையில் திறந்திருக்க வேண்டும், மேலும் அவற்றை மூடும்போது `None` ஐத் திருப்பித் தரும்.

## என்ன தவறு நடக்கலாம்

- `timeout`: பக்கம் குறித்த நேரத்தில் ஏற்றப்படவில்லை. `timeout` மதிப்பை (290 வினாடிகள் வரை) அதிகரிக்கவும் அல்லது இணைய இணைப்பைச் சரிபார்க்கவும்.
- `busy`: நான்குக்கும் மேற்பட்ட `web.*` பக்கங்கள் ஒரே நேரத்தில் ஏற்றப்படுகின்றன. காத்திருந்து மீண்டும் முயற்சிக்கவும்.
- `invalid-input`: முகவரி http அல்லது https இணைப்பு அல்ல.
- Markdown காலியாக உள்ளது அல்லது அதில் மெனுக்கள் உள்ளன: பக்கம் அதன் உரையை `article` மற்றும் `main` ஆகியவற்றுக்கு வெளியே வைத்துள்ளது. பக்க ஸ்கிரிப்டின் முதல் வரியைச் சரியான CSS செலக்டருக்கு மாற்றவும்.

## அடுத்த படிகள்

- ஒரு சிறிய எடுத்துக்காட்டு: Cove-இன் Examples-இல் உள்ள `cove-sdk` கோப்புறையில் இருக்கும் `web_summary.mjs`, `web.evaluate` மூலம் ஒரு பக்கத்தின் தலைப்பையும் உரையையும் பெற்று சாதனத்திலேயே சுருக்கமாகத் தரும்.
- அதற்குப் பதிலாகப் பக்கத்தைப் படம் எடுக்க: [web.screenshot](../reference/web.md#web.screenshot).
- சேமித்த உரையைச் சாதனத்திலேயே சுருக்கமாகப் பெற: [கிளிப்போர்டைச் சுருக்கவும்](summarize-clipboard.md).

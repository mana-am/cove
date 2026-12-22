# ವೆಬ್ ಪುಟವನ್ನು Markdown ಆಗಿ ಉಳಿಸಿ

`web.evaluate` ಪುಟವನ್ನು ಹಿನ್ನೆಲೆಯಲ್ಲಿ ಲೋಡ್ ಮಾಡಿ, ಅದರಲ್ಲಿ ನಿಮ್ಮ JavaScript ಅನ್ನು ರನ್ ಮಾಡುತ್ತದೆ; ಅಲ್ಲಿರುವ ಸಣ್ಣ ಸ್ಕ್ರಿಪ್ಟ್ ಲೇಖನವನ್ನು Markdown ಆಗಿ ಪರಿವರ್ತಿಸುತ್ತದೆ, ಮತ್ತು ನಿಮ್ಮ Python ಅಥವಾ Node ಸ್ಕ್ರಿಪ್ಟ್ ಅದನ್ನು ಫೈಲ್ ಆಗಿ ಉಳಿಸುತ್ತದೆ.

## ನೀವು ಏನನ್ನು ನಿರ್ಮಿಸುತ್ತೀರಿ

`save_page.py https://example.com/post` Cove ನ ಫೋಲ್ಡರ್‌ನಲ್ಲಿ `Clippings/<page title>.md` ಅನ್ನು ಬರೆಯುತ್ತದೆ: ಶೀರ್ಷಿಕೆ, ವಿಳಾಸ ಮತ್ತು ಲೇಖನದ ಶೀರ್ಷಿಕೆಗಳು, ಪ್ಯಾರಾಗ್ರಾಫ್‌ಗಳು, ಪಟ್ಟಿಗಳು, ಲಿಂಕ್‌ಗಳು ಮತ್ತು ಕೋಡ್.

ಶಾರ್ಟ್‌ಕಟ್ ಇಲ್ಲದೆ Safari ನ ಎಕ್ಸ್‌ಟೆನ್ಶನ್ ಮೆನು ಅಥವಾ iOS ನ ಶೇರ್ ಶೀಟ್‌ನಿಂದ ನೇರವಾಗಿ ಸ್ಕ್ರಿಪ್ಟ್ ರನ್ ಮಾಡಲು, [Safari ಮತ್ತು ಶೇರ್ ಶೀಟ್‌ನಿಂದ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ರನ್ ಮಾಡಿ](safari-and-share.md) ನೋಡಿ. ಹಿನ್ನೆಲೆಯಲ್ಲಿ ಲಿಂಕ್ ಪಡೆಯಲು `web.evaluate` ಬೇಕಾದಾಗ ಬಳಸುವ ಶಾರ್ಟ್‌ಕಟ್ ವಿಧಾನ ಕೆಳಗಿದೆ.

## ನಿಮಗೆ ಏನು ಬೇಕು

- iPhone ಅಥವಾ iPad ನಲ್ಲಿ Cove, ಮತ್ತು ನೆಟ್‌ವರ್ಕ್.
- ಯಾವುದೇ ಅನುಮತಿಗಳ ಅಗತ್ಯವಿಲ್ಲ.

## ಪುಟದ ಸ್ಕ್ರಿಪ್ಟ್

`web.evaluate` ಲೋಡ್ ಆದ ಪುಟದ ಒಳಗೆ async ಫಂಕ್ಷನ್‌ನ ಭಾಗವಾಗಿ JavaScript ಅನ್ನು ರನ್ ಮಾಡುತ್ತದೆ ಮತ್ತು ಅದು `return` ಮಾಡುವುದನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಇದನ್ನು `Scripts/page-to-markdown.js` ಆಗಿ ಉಳಿಸಿ; Python ಮತ್ತು Node ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು ಎರಡೂ ಇದನ್ನು ಬಳಸುತ್ತವೆ.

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

ಇದನ್ನು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಚಿಕ್ಕದಾಗಿ ಇರಿಸಲಾಗಿದೆ. JavaScript ಮೂಲಕ ತಮ್ಮನ್ನು ತಾವೇ ನಿರ್ಮಿಸಿಕೊಳ್ಳುವ ಪುಟಗಳಿಗೆ ಸ್ಕ್ರಿಪ್ಟ್ ರನ್ ಆಗುವ ಮೊದಲು ಕಾಯಲು `wait_for` (Python) ಅಥವಾ `waitFor` (Node) ಎಂಬ CSS ಸೆಲೆಕ್ಟರ್ ಬೇಕಾಗಬಹುದು.

<a id="in-python"></a>

## Python ನಲ್ಲಿ ಸ್ಕ್ರಿಪ್ಟ್

ಇದನ್ನು `Scripts/save_page.py` ಆಗಿ ಉಳಿಸಿ.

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

ಪುಟವು ಈ ಕ್ರಮದಲ್ಲಿ ಬರುತ್ತದೆ: ಮೊದಲ ಆರ್ಗ್ಯುಮೆಂಟ್, ಶಾರ್ಟ್‌ಕಟ್‌ನ ಇನ್‌ಪುಟ್, ಅಥವಾ ಪರದೆಯ ಮೇಲಿನ ಪ್ರಶ್ನೆ. ನೀವು ರದ್ದು ಟ್ಯಾಪ್ ಮಾಡಿದಾಗ `ui.prompt` `None` ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ.

ನಿಮಗೆ Python ನ ಸ್ವಂತ ಟೂಲ್‌ಗಳು ಇಷ್ಟವಾದರೆ, `cove.web.get_html(url=...)` ಪುಟದ JavaScript ರನ್ ಆದ ನಂತರ ಅದರ HTML ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ, ಮತ್ತು Beautiful Soup (ಮೊದಲೇ ಇನ್‌ಸ್ಟಾಲ್ ಆಗಿದೆ) ಅದನ್ನು ಪ್ರತ್ಯೇಕಿಸಬಲ್ಲದು.

<a id="in-node"></a>

## Node ನಲ್ಲಿ ಸ್ಕ್ರಿಪ್ಟ್

ಇದನ್ನು `Scripts/save-page.mjs` ಆಗಿ ಉಳಿಸಿ.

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

## ಅದನ್ನು ರನ್ ಮಾಡಿ

Cove ನ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ, Cove ನ ಫೋಲ್ಡರ್‌ನಿಂದ:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

ಅಥವಾ ಸ್ಕ್ರಿಪ್ಟ್ ತೆರೆದು Run ಟ್ಯಾಪ್ ಮಾಡಿ: ಅದು ವಿಳಾಸವನ್ನು ಕೇಳುತ್ತದೆ.

## Safari ನ ಶೇರ್ ಮೆನುವಿನಿಂದ

ಶಾರ್ಟ್‌ಕಟ್ ಶೇರ್ ಮೆನುವಿನಲ್ಲಿ ಕುಳಿತು ಪುಟವನ್ನು ನಿಮ್ಮ ಸ್ಕ್ರಿಪ್ಟ್‌ಗೆ ನೀಡಬಹುದು:

1. ಶಾರ್ಟ್‌ಕಟ್‌ಗಳಲ್ಲಿ, ಹೊಸ ಶಾರ್ಟ್‌ಕಟ್ ರಚಿಸಿ. ಅದರ ವಿವರಗಳಲ್ಲಿ, **ಶೇರ್ ಶೀಟ್‌ನಲ್ಲಿ ತೋರಿಸಿ** ಅನ್ನು ಆನ್ ಮಾಡಿ ಮತ್ತು URL ಗಳನ್ನು ಸ್ವೀಕರಿಸಲು ಅನುಮತಿಸಿ.
2. Cove ನ **Run Shell Command** ಆ್ಯಕ್ಷನ್ ಸೇರಿಸಿ. ಕಮಾಂಡ್: `python3 Scripts/save_page.py`. ಇನ್‌ಪುಟ್: Shortcut Input.
3. ಉಳಿಸಿದ ಫೈಲ್‌ನ ಪಾತ್ ನೋಡಲು, ಬೇಕಿದ್ದರೆ Show Result ಸೇರಿಸಿ.

Safari ನಲ್ಲಿ, ಶೇರ್ ಟ್ಯಾಪ್ ಮಾಡಿ ಮತ್ತು ಶಾರ್ಟ್‌ಕಟ್ ಆಯ್ಕೆಮಾಡಿ. Cove ಅನ್ನು ತೆರೆಯದೆಯೇ Cove ನ ಫೋಲ್ಡರ್‌ನಲ್ಲಿ ಕಮಾಂಡ್ ರನ್ ಆಗುತ್ತದೆ. ಸ್ಕ್ರಿಪ್ಟ್ `shortcuts.getInput()` ಮೂಲಕ ವಿಳಾಸವನ್ನು ಓದುತ್ತದೆ ಮತ್ತು `shortcuts.set_output()` ಮೂಲಕ ಪಾತ್ ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಹೆಚ್ಚಿನ ಮಾಹಿತಿಗೆ [ಶಾರ್ಟ್‌ಕಟ್‌ಗಳಿಂದ ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳನ್ನು ರನ್ ಮಾಡಿ](shortcuts.md) ನೋಡಿ.

ಶೇರ್ ಮೆನುವಿನಿಂದ ಸ್ಕ್ರಿಪ್ಟ್‌ಗೆ ಯಾವುದೇ ವಿಂಡೋ ಇರುವುದಿಲ್ಲ, ಆದ್ದರಿಂದ `ui.prompt` `needs-foreground` ನೊಂದಿಗೆ ವಿಫಲವಾಗುತ್ತದೆ. ಯಾವುದೇ ವಿಳಾಸ ಬರದಿದ್ದಾಗ ಮಾತ್ರ ಅದು ಅಲ್ಲಿಗೆ ತಲುಪುತ್ತದೆ.

## ಬೇರೆಡೆ ಪ್ರತಿಯನ್ನು ಇರಿಸಿ

ನೀವು ಅದನ್ನು Cove ನಲ್ಲಿ ರನ್ ಮಾಡಿದಾಗ, ನೀವು ಫೈಲ್ ಅನ್ನು ಹೀಗೂ ನೀಡಬಹುದು:

- `cove.data.file_export.save(path=str(path))` ಫೈಲ್ಸ್ ಆ್ಯಪ್‌ನಲ್ಲಿ ಎಲ್ಲಿ ಬೇಕಾದರೂ ಪ್ರತಿಯನ್ನು ಉಳಿಸಲು ನಿಮಗೆ ಅನುಮತಿಸುತ್ತದೆ.
- `cove.device.share_sheet.share(paths=[str(path)])` ಶೇರ್ ಶೀಟ್ (Notes, Mail, AirDrop) ಅನ್ನು ತೆರೆಯುತ್ತದೆ.

ಇವೆರಡಕ್ಕೂ ಪರದೆಯ ಮೇಲೆ Cove ತೆರೆದಿರಬೇಕು ಮತ್ತು ನೀವು ಅವುಗಳನ್ನು ಮುಚ್ಚಿದಾಗ `None` ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತವೆ.

## ಏನು ತಪ್ಪಾಗಬಹುದು

- `timeout`: ಪುಟವು ಸಮಯಕ್ಕೆ ಸರಿಯಾಗಿ ಲೋಡ್ ಆಗಲಿಲ್ಲ. `timeout` ಅನ್ನು ಹೆಚ್ಚಿಸಿ (290 ಸೆಕೆಂಡ್‌ಗಳವರೆಗೆ) ಅಥವಾ ನೆಟ್‌ವರ್ಕ್ ಪರಿಶೀಲಿಸಿ.
- `busy`: ಒಂದೇ ಸಮಯದಲ್ಲಿ ನಾಲ್ಕಕ್ಕಿಂತ ಹೆಚ್ಚು `web.*` ಪುಟಗಳು ಲೋಡ್ ಆಗುತ್ತಿವೆ. ಕಾಯಿರಿ ಮತ್ತು ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.
- `invalid-input`: ವಿಳಾಸವು http ಅಥವಾ https ಲಿಂಕ್ ಅಲ್ಲ.
- Markdown ಖಾಲಿಯಾಗಿದೆ ಅಥವಾ ಅದರಲ್ಲಿ ಮೆನುಗಳಿವೆ: ಪುಟವು ತನ್ನ ಪಠ್ಯವನ್ನು `article` ಮತ್ತು `main` ನ ಹೊರಗೆ ಇರಿಸಿದೆ. ಪುಟದ ಸ್ಕ್ರಿಪ್ಟ್‌ನ ಮೊದಲ ಸಾಲನ್ನು ಸರಿಯಾದ CSS ಸೆಲೆಕ್ಟರ್‌ಗೆ ಬದಲಾಯಿಸಿ.

## ಮುಂದಿನ ಹಂತಗಳು

- ಚಿಕ್ಕ ಉದಾಹರಣೆ: Cove ನ Examples ನಲ್ಲಿರುವ `cove-sdk` ಫೋಲ್ಡರ್‌ನಲ್ಲಿರುವ `web_summary.mjs` `web.evaluate` ಮೂಲಕ ಪುಟದ ಶೀರ್ಷಿಕೆ ಮತ್ತು ಪಠ್ಯವನ್ನು ಪಡೆದು ಸಾಧನದಲ್ಲಿಯೇ ಅದರ ಸಾರಾಂಶವನ್ನು ನೀಡುತ್ತದೆ.
- ಬದಲಾಗಿ ಪುಟದ ಚಿತ್ರವನ್ನು ತೆಗೆದುಕೊಳ್ಳಿ: [web.screenshot](../reference/web.md#web.screenshot).
- ಉಳಿಸಿದ ಪಠ್ಯದ ಸಾರಾಂಶವನ್ನು ಸಾಧನದಲ್ಲಿಯೇ ಪಡೆಯಿರಿ: [ಕ್ಲಿಪ್‌ಬೋರ್ಡ್‌ನ ಸಾರಾಂಶ ಪಡೆಯಿರಿ](summarize-clipboard.md).

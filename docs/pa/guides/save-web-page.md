# ਵੈੱਬ ਪੰਨੇ ਨੂੰ Markdown ਵਜੋਂ ਸੁਰੱਖਿਅਤ ਕਰੋ

`web.evaluate` ਇੱਕ ਪੰਨੇ ਨੂੰ ਪਰਦੇ ਪਿੱਛੇ ਲੋਡ ਕਰਦਾ ਹੈ ਅਤੇ ਉਸ ਵਿੱਚ ਤੁਹਾਡਾ JavaScript ਚਲਾਉਂਦਾ ਹੈ; ਉੱਥੇ ਇੱਕ ਛੋਟੀ ਸਕ੍ਰਿਪਟ ਲੇਖ ਨੂੰ Markdown ਵਿੱਚ ਬਦਲਦੀ ਹੈ, ਅਤੇ ਤੁਹਾਡੀ Python ਜਾਂ Node ਸਕ੍ਰਿਪਟ ਇਸਨੂੰ ਇੱਕ ਫਾਈਲ ਵਜੋਂ ਸੁਰੱਖਿਅਤ ਕਰਦੀ ਹੈ।

## ਤੁਸੀਂ ਕੀ ਬਣਾਉਂਦੇ ਹੋ

`save_page.py https://example.com/post` Cove ਦੇ ਫੋਲਡਰ ਵਿੱਚ `Clippings/<page title>.md` ਲਿਖਦੀ ਹੈ: ਸਿਰਲੇਖ, ਪਤਾ ਅਤੇ ਲੇਖ ਦੇ ਹੈਡਿੰਗ, ਪੈਰੇ, ਸੂਚੀਆਂ, ਲਿੰਕ ਅਤੇ ਕੋਡ।

ਬਿਨਾਂ ਸ਼ਾਰਟਕੱਟ ਦੇ Safari ਦੇ ਐਕਸਟੈਂਸ਼ਨ ਮੀਨੂ ਜਾਂ iOS ਦੀ ਸ਼ੇਅਰ ਸ਼ੀਟ ਤੋਂ ਸਿੱਧਾ ਸਕ੍ਰਿਪਟ ਚਲਾਉਣ ਲਈ, [Safari ਅਤੇ Share Sheet ਤੋਂ ਸਕ੍ਰਿਪਟਾਂ ਚਲਾਓ](safari-and-share.md) ਦੇਖੋ। ਜਦੋਂ ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ ਕਿ `web.evaluate` ਬੈਕਗ੍ਰਾਊਂਡ ਵਿੱਚ ਲਿੰਕ ਪ੍ਰਾਪਤ ਕਰੇ, ਤਾਂ ਹੇਠਾਂ ਸ਼ਾਰਟਕੱਟ ਤਰੀਕਾ ਦਿੱਤਾ ਗਿਆ ਹੈ।

## ਤੁਹਾਨੂੰ ਕੀ ਚਾਹੀਦਾ ਹੈ

- iPhone ਜਾਂ iPad 'ਤੇ Cove, ਅਤੇ ਨੈੱਟਵਰਕ।
- ਕੋਈ ਇਜਾਜ਼ਤਾਂ ਨਹੀਂ।

## ਪੰਨਾ ਸਕ੍ਰਿਪਟ

`web.evaluate` ਲੋਡ ਕੀਤੇ ਪੰਨੇ ਦੇ ਅੰਦਰ ਇੱਕ async ਫੰਕਸ਼ਨ ਦੇ ਮੁੱਖ ਹਿੱਸੇ ਵਜੋਂ JavaScript ਚਲਾਉਂਦਾ ਹੈ, ਅਤੇ ਜੋ ਇਹ `return` ਕਰਦਾ ਹੈ ਉਸਨੂੰ ਵਾਪਸ ਕਰਦਾ ਹੈ। ਇਸਨੂੰ `Scripts/page-to-markdown.js` ਵਜੋਂ ਸੁਰੱਖਿਅਤ ਕਰੋ; Python ਅਤੇ Node ਸਕ੍ਰਿਪਟਾਂ ਦੋਵੇਂ ਇਸਦੀ ਵਰਤੋਂ ਕਰਦੀਆਂ ਹਨ।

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

ਇਹ ਜਾਣਬੁੱਝ ਕੇ ਛੋਟੀ ਰੱਖੀ ਗਈ ਹੈ। ਜੋ ਪੰਨੇ JavaScript ਨਾਲ ਆਪਣੇ ਆਪ ਨੂੰ ਬਣਾਉਂਦੇ ਹਨ, ਉਨ੍ਹਾਂ ਨੂੰ `wait_for` (Python) ਜਾਂ `waitFor` (Node) ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ: ਸਕ੍ਰਿਪਟ ਚੱਲਣ ਤੋਂ ਪਹਿਲਾਂ ਉਡੀਕ ਕਰਨ ਲਈ ਇੱਕ CSS ਸਿਲੈਕਟਰ।

<a id="in-python"></a>

## Python ਵਿੱਚ ਸਕ੍ਰਿਪਟ

ਇਸਨੂੰ `Scripts/save_page.py` ਵਜੋਂ ਸੁਰੱਖਿਅਤ ਕਰੋ।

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

ਪੰਨਾ ਕ੍ਰਮਵਾਰ ਇੱਥੋਂ ਆਉਂਦਾ ਹੈ: ਪਹਿਲਾ ਆਰਗੂਮੈਂਟ, ਸ਼ਾਰਟਕੱਟ ਦਾ ਇਨਪੁੱਟ, ਜਾਂ ਸਕ੍ਰੀਨ 'ਤੇ ਇੱਕ ਸਵਾਲ। ਜਦੋਂ ਤੁਸੀਂ ਰੱਦ ਕਰੋ 'ਤੇ ਟੈਪ ਕਰਦੇ ਹੋ ਤਾਂ `ui.prompt` `None` ਵਾਪਸ ਕਰਦਾ ਹੈ।

ਜੇਕਰ ਤੁਸੀਂ Python ਦੇ ਆਪਣੇ ਟੂਲ ਪਸੰਦ ਕਰਦੇ ਹੋ, ਤਾਂ `cove.web.get_html(url=...)` JavaScript ਚੱਲਣ ਤੋਂ ਬਾਅਦ ਪੰਨੇ ਦਾ HTML ਵਾਪਸ ਕਰਦਾ ਹੈ, ਅਤੇ Beautiful Soup (ਪਹਿਲਾਂ ਤੋਂ ਇੰਸਟੌਲ) ਇਸਨੂੰ ਵੱਖ ਕਰ ਸਕਦਾ ਹੈ।

<a id="in-node"></a>

## Node ਵਿੱਚ ਸਕ੍ਰਿਪਟ

ਇਸਨੂੰ `Scripts/save-page.mjs` ਵਜੋਂ ਸੁਰੱਖਿਅਤ ਕਰੋ।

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

## ਇਸਨੂੰ ਚਲਾਓ

Cove ਦੇ ਟਰਮੀਨਲ ਵਿੱਚ, Cove ਦੇ ਫੋਲਡਰ ਤੋਂ:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

ਜਾਂ ਸਕ੍ਰਿਪਟ ਖੋਲ੍ਹੋ ਅਤੇ ਚਲਾਓ 'ਤੇ ਟੈਪ ਕਰੋ: ਇਹ ਪਤਾ ਪੁੱਛਦਾ ਹੈ।

## Safari ਦੇ ਸ਼ੇਅਰ ਮੀਨੂ ਤੋਂ

ਇੱਕ ਸ਼ਾਰਟਕੱਟ ਸ਼ੇਅਰ ਮੀਨੂ ਵਿੱਚ ਬੈਠ ਸਕਦਾ ਹੈ ਅਤੇ ਪੰਨੇ ਨੂੰ ਤੁਹਾਡੀ ਸਕ੍ਰਿਪਟ ਨੂੰ ਸੌਂਪ ਸਕਦਾ ਹੈ:

1. ਸ਼ਾਰਟਕੱਟ ਵਿੱਚ, ਇੱਕ ਨਵਾਂ ਸ਼ਾਰਟਕੱਟ ਬਣਾਓ। ਇਸਦੇ ਵੇਰਵਿਆਂ ਵਿੱਚ, **ਸ਼ੇਅਰ ਸ਼ੀਟ ਵਿੱਚ ਦਿਖਾਓ** ਨੂੰ ਚਾਲੂ ਕਰੋ ਅਤੇ ਇਸਨੂੰ URL ਪ੍ਰਾਪਤ ਕਰਨ ਦਿਓ।
2. Cove ਦੀ **Run Shell Command** ਕਾਰਵਾਈ ਸ਼ਾਮਲ ਕਰੋ। ਕਮਾਂਡ: `python3 Scripts/save_page.py`। ਇਨਪੁੱਟ: ਸ਼ਾਰਟਕੱਟ ਇਨਪੁੱਟ।
3. ਵਿਕਲਪਿਕ ਤੌਰ 'ਤੇ ਸੁਰੱਖਿਅਤ ਕੀਤੀ ਫਾਈਲ ਦਾ ਮਾਰਗ ਦੇਖਣ ਲਈ ਨਤੀਜਾ ਦਿਖਾਓ ਸ਼ਾਮਲ ਕਰੋ।

Safari ਵਿੱਚ, ਸ਼ੇਅਰ 'ਤੇ ਟੈਪ ਕਰੋ ਅਤੇ ਸ਼ਾਰਟਕੱਟ ਚੁਣੋ। ਕਮਾਂਡ Cove ਨੂੰ ਖੋਲ੍ਹੇ ਬਿਨਾਂ Cove ਦੇ ਫੋਲਡਰ ਵਿੱਚ ਚੱਲਦੀ ਹੈ। ਸਕ੍ਰਿਪਟ `shortcuts.getInput()` ਨਾਲ ਪਤਾ ਪੜ੍ਹਦੀ ਹੈ ਅਤੇ `shortcuts.set_output()` ਨਾਲ ਮਾਰਗ ਵਾਪਸ ਕਰਦੀ ਹੈ। [ਸ਼ਾਰਟਕੱਟ ਤੋਂ ਸਕ੍ਰਿਪਟਾਂ ਚਲਾਓ](shortcuts.md) ਵਿੱਚ ਹੋਰ ਜਾਣਕਾਰੀ ਹੈ।

ਸ਼ੇਅਰ ਮੀਨੂ ਤੋਂ ਸਕ੍ਰਿਪਟ ਦੀ ਕੋਈ ਵਿੰਡੋ ਨਹੀਂ ਹੁੰਦੀ, ਇਸ ਲਈ `ui.prompt` `needs-foreground` ਨਾਲ ਅਸਫਲ ਹੋ ਜਾਵੇਗਾ। ਇਹ ਉਦੋਂ ਹੀ ਪਹੁੰਚਿਆ ਜਾਂਦਾ ਹੈ ਜਦੋਂ ਕੋਈ ਪਤਾ ਨਹੀਂ ਆਇਆ।

## ਕਿਤੇ ਹੋਰ ਇੱਕ ਕਾਪੀ ਰੱਖੋ

ਜਦੋਂ ਤੁਸੀਂ ਇਸਨੂੰ Cove ਵਿੱਚ ਚਲਾਉਂਦੇ ਹੋ, ਤਾਂ ਤੁਸੀਂ ਫਾਈਲ ਦੀ ਪੇਸ਼ਕਸ਼ ਵੀ ਕਰ ਸਕਦੇ ਹੋ:

- `cove.data.file_export.save(path=str(path))` ਤੁਹਾਨੂੰ ਫਾਈਲਾਂ ਐਪ ਵਿੱਚ ਕਿਤੇ ਵੀ ਇੱਕ ਕਾਪੀ ਸੁਰੱਖਿਅਤ ਕਰਨ ਦਿੰਦਾ ਹੈ।
- `cove.device.share_sheet.share(paths=[str(path)])` ਸ਼ੇਅਰ ਸ਼ੀਟ (ਨੋਟਸ, ਮੇਲ, AirDrop) ਖੋਲ੍ਹਦਾ ਹੈ।

ਦੋਵਾਂ ਨੂੰ ਸਕ੍ਰੀਨ 'ਤੇ Cove ਖੁੱਲ੍ਹਣ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ ਅਤੇ ਜਦੋਂ ਤੁਸੀਂ ਉਹਨਾਂ ਨੂੰ ਬੰਦ ਕਰਦੇ ਹੋ ਤਾਂ `None` ਵਾਪਸ ਕਰਦੇ ਹਨ।

## ਕੀ ਗਲਤ ਹੋ ਸਕਦਾ ਹੈ

- `timeout`: ਪੰਨਾ ਸਮੇਂ ਸਿਰ ਲੋਡ ਨਹੀਂ ਹੋਇਆ। `timeout` (290 ਸਕਿੰਟਾਂ ਤੱਕ) ਵਧਾਓ ਜਾਂ ਨੈੱਟਵਰਕ ਦੀ ਜਾਂਚ ਕਰੋ।
- `busy`: ਇੱਕੋ ਸਮੇਂ ਚਾਰ ਤੋਂ ਵੱਧ `web.*` ਪੰਨੇ ਲੋਡ ਹੁੰਦੇ ਹਨ। ਉਡੀਕ ਕਰੋ ਅਤੇ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ।
- `invalid-input`: ਪਤਾ http ਜਾਂ https ਲਿੰਕ ਨਹੀਂ ਹੈ।
- Markdown ਖਾਲੀ ਹੈ ਜਾਂ ਇਸ ਵਿੱਚ ਮੀਨੂ ਹਨ: ਪੰਨਾ ਆਪਣਾ ਟੈਕਸਟ `article` ਅਤੇ `main` ਤੋਂ ਬਾਹਰ ਰੱਖਦਾ ਹੈ। ਪੰਨਾ ਸਕ੍ਰਿਪਟ ਦੀ ਪਹਿਲੀ ਲਾਈਨ ਨੂੰ ਸਹੀ CSS ਸਿਲੈਕਟਰ ਵਿੱਚ ਬਦਲੋ।

## ਅਗਲੇ ਕਦਮ

- ਇੱਕ ਛੋਟੀ ਉਦਾਹਰਨ: Cove ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਦੇ `cove-sdk` ਫੋਲਡਰ ਵਿੱਚ `web_summary.mjs` `web.evaluate` ਨਾਲ ਪੰਨੇ ਦਾ ਸਿਰਲੇਖ ਅਤੇ ਟੈਕਸਟ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ ਅਤੇ ਡਿਵਾਈਸ 'ਤੇ ਇਸਦਾ ਸਾਰ ਦਿੰਦਾ ਹੈ।
- ਇਸ ਦੀ ਬਜਾਏ ਪੰਨੇ ਦੀ ਤਸਵੀਰ ਲਓ: [web.screenshot](../reference/web.md#web.screenshot)।
- ਡਿਵਾਈਸ 'ਤੇ ਸੁਰੱਖਿਅਤ ਕੀਤੇ ਟੈਕਸਟ ਦਾ ਸਾਰ ਦਿਓ: [ਕਲਿੱਪਬੋਰਡ ਦਾ ਸਾਰ ਦਿਓ](summarize-clipboard.md)।

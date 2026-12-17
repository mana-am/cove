# Save a web page as Markdown

`web.evaluate` loads a page out of sight and runs your JavaScript in it; a small script there turns the article into Markdown, and your Python or Node script saves it as a file.

## What you build

`save_page.py https://example.com/post` writes `Clippings/<page title>.md` in Cove's folder: the title, the address and the article's headings, paragraphs, lists, links and code.

To run a script directly from Safari's extension menu or iOS's share sheet without a shortcut, see [Run scripts from Safari and the Share Sheet](safari-and-share.md). Below is the shortcut way when you want `web.evaluate` to fetch a link in the background.

## What you need

- Cove on iPhone or iPad, and the network.
- No permissions.

## The page script

`web.evaluate` runs JavaScript as the body of an async function inside the loaded page, and returns what it `return`s. Save this as `Scripts/page-to-markdown.js`; the Python and Node scripts both use it.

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

It is short on purpose. Pages that build themselves with JavaScript may need `wait_for` (Python) or `waitFor` (Node): a CSS selector to wait for before the script runs.

<a id="in-python"></a>

## The script in Python

Save it as `Scripts/save_page.py`.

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

The page comes from, in order: the first argument, the input of a shortcut, or a question on screen. `ui.prompt` returns `None` when you tap Cancel.

If you prefer Python's own tools, `cove.web.get_html(url=...)` returns the page's HTML after its JavaScript ran, and Beautiful Soup (preinstalled) can take it apart.

<a id="in-node"></a>

## The script in Node

Save it as `Scripts/save-page.mjs`.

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

## Run it

In Cove's terminal, from Cove's folder:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Or open the script and tap Run: it asks for the address.

## From Safari's share menu

A shortcut can sit in the share menu and hand the page to your script:

1. In Shortcuts, make a new shortcut. In its details, turn on **Show in Share Sheet** and let it receive URLs.
2. Add Cove's **Run Shell Command** action. Command: `python3 Scripts/save_page.py`. Input: Shortcut Input.
3. Optionally add Show Result, to see the saved file's path.

In Safari, tap Share and choose the shortcut. The command runs in Cove's folder without opening Cove. The script reads the address with `shortcuts.getInput()` and returns the path with `shortcuts.set_output()`. More in [Run scripts from Shortcuts](shortcuts.md).

From the share menu the script has no window, so `ui.prompt` would fail with `needs-foreground`. It is only reached when no address came in.

## Keep a copy elsewhere

When you run it in Cove, you can also offer the file:

- `cove.data.file_export.save(path=str(path))` lets you save a copy anywhere in the Files app.
- `cove.device.share_sheet.share(paths=[str(path)])` opens the share sheet (Notes, Mail, AirDrop).

Both need Cove open on screen and return `None` when you close them.

## What can go wrong

- `timeout`: the page did not load in time. Raise `timeout` (up to 290 seconds) or check the network.
- `busy`: more than four `web.*` pages load at once. Wait and try again.
- `invalid-input`: the address is not an http or https link.
- The Markdown is empty or has menus in it: the page keeps its text outside `article` and `main`. Change the first line of the page script to the right CSS selector.

## Next steps

- A shorter example: `web_summary.mjs` in the `cove-sdk` folder of Cove's Examples gets a page's title and text with `web.evaluate` and summarizes it on the device.
- Take a picture of a page instead: [web.screenshot](../reference/web.md#web.screenshot).
- Summarize the saved text on the device: [Summarize the clipboard](summarize-clipboard.md).

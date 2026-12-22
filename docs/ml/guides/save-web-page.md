# ഒരു വെബ് പേജ് Markdown ആയി സേവ് ചെയ്യുക

`web.evaluate` ഒരു പേജ് പശ്ചാത്തലത്തിൽ ലോഡ് ചെയ്ത് അതിൽ നിങ്ങളുടെ JavaScript പ്രവർത്തിപ്പിക്കുന്നു; അവിടെയുള്ള ഒരു ചെറിയ സ്ക്രിപ്റ്റ് ലേഖനത്തെ Markdown ആക്കി മാറ്റുന്നു, തുടർന്ന് നിങ്ങളുടെ Python അല്ലെങ്കിൽ Node സ്ക്രിപ്റ്റ് അത് ഒരു ഫയലായി സേവ് ചെയ്യുന്നു.

## നിങ്ങൾ നിർമ്മിക്കുന്നത്

`save_page.py https://example.com/post` എന്നത് Cove-ന്റെ ഫോൾഡറിൽ `Clippings/<page title>.md` എന്ന ഫയൽ സൃഷ്ടിക്കുന്നു: പേജിന്റെ തലക്കെട്ട്, വിലാസം, ലേഖനത്തിലെ ഹെഡിംഗുകൾ, ഖണ്ഡികകൾ, ലിസ്റ്റുകൾ, ലിങ്കുകൾ, കോഡ് എന്നിവ ഇതിൽ ഉണ്ടാകും.

ഒരു ഷോർട്ട്‌കട്ട് ഇല്ലാതെ Safari-യുടെ എക്സ്റ്റൻഷൻ മെനുവിൽ നിന്നോ iOS-ന്റെ ഷെയർ ഷീറ്റിൽ നിന്നോ നേരിട്ട് ഒരു സ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കാൻ, [Safari-യിൽ നിന്നും ഷെയർ ഷീറ്റിൽ നിന്നും സ്ക്രിപ്റ്റുകൾ പ്രവർത്തിപ്പിക്കുക](safari-and-share.md) കാണുക. പശ്ചാത്തലത്തിൽ ഒരു ലിങ്ക് ലഭ്യമാക്കാൻ `web.evaluate` ഉപയോഗിക്കേണ്ടിവരുമ്പോഴുള്ള ഷോർട്ട്‌കട്ട് രീതിയാണ് താഴെ നൽകുന്നത്.

## നിങ്ങൾക്ക് ആവശ്യമുള്ളവ

- iPhone-ലോ iPad-ലോ Cove, കൂടാതെ നെറ്റ്‌വർക്ക്.
- അനുമതികളൊന്നും ആവശ്യമില്ല.

## പേജ് സ്ക്രിപ്റ്റ്

`web.evaluate` ലോഡ് ചെയ്ത പേജിനുള്ളിൽ ഒരു async ഫംഗ്ഷന്റെ ബോഡിയായി JavaScript പ്രവർത്തിപ്പിക്കുകയും, അത് `return` ചെയ്യുന്നത് തിരികെ നൽകുകയും ചെയ്യുന്നു. ഇത് `Scripts/page-to-markdown.js` ആയി സേവ് ചെയ്യുക; Python, Node സ്ക്രിപ്റ്റുകൾ രണ്ടും ഇത് ഉപയോഗിക്കുന്നു.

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

ഇത് മനഃപൂർവ്വം ചെറുതാക്കിയിട്ടുള്ളതാണ്. JavaScript ഉപയോഗിച്ച് സ്വയം നിർമ്മിക്കുന്ന പേജുകൾക്ക് സ്ക്രിപ്റ്റ് പ്രവർത്തിക്കുന്നതിന് മുമ്പ് കാത്തിരിക്കാൻ `wait_for` (Python) അല്ലെങ്കിൽ `waitFor` (Node) എന്ന CSS സെലക്ടർ ആവശ്യമായി വന്നേക്കാം.

<a id="in-python"></a>

## Python-ലുള്ള സ്ക്രിപ്റ്റ്

ഇത് `Scripts/save_page.py` ആയി സേവ് ചെയ്യുക.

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

പേജ് ലഭിക്കുന്നത് ഈ ക്രമത്തിലാണ്: ആദ്യത്തെ ആർഗ്യുമെന്റ്, ഒരു ഷോർട്ട്‌കട്ടിന്റെ ഇൻപുട്ട്, അല്ലെങ്കിൽ സ്ക്രീനിലെ ഒരു ചോദ്യം. നിങ്ങൾ Cancel ടാപ്പ് ചെയ്യുമ്പോൾ `ui.prompt` തിരികെ `None` നൽകുന്നു.

നിങ്ങൾ Python-ന്റെ സ്വന്തം ടൂളുകളാണ് ഇഷ്ടപ്പെടുന്നതെങ്കിൽ, `cove.web.get_html(url=...)` പേജിന്റെ JavaScript പ്രവർത്തിച്ചതിന് ശേഷമുള്ള HTML നൽകുന്നു, കൂടാതെ Beautiful Soup (മുൻകൂട്ടി ഇൻസ്റ്റാൾ ചെയ്തത്) ഉപയോഗിച്ച് അത് വേർതിരിക്കാനും സാധിക്കും.

<a id="in-node"></a>

## Node-ലുള്ള സ്ക്രിപ്റ്റ്

ഇത് `Scripts/save-page.mjs` ആയി സേവ് ചെയ്യുക.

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

## ഇത് പ്രവർത്തിപ്പിക്കുക

Cove-ന്റെ ടെർമിനലിൽ, Cove-ന്റെ ഫോൾഡറിൽ നിന്ന്:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

അല്ലെങ്കിൽ സ്ക്രിപ്റ്റ് തുറന്ന് Run ടാപ്പ് ചെയ്യുക: അത് വിലാസം ചോദിക്കും.

## Safari-യുടെ ഷെയർ മെനുവിൽ നിന്ന്

ഷെയർ മെനുവിൽ ഒരു ഷോർട്ട്‌കട്ട് വെച്ച് പേജ് നിങ്ങളുടെ സ്ക്രിപ്റ്റിലേക്ക് കൈമാറാം:

1. ഷോർട്ട്‌കട്ടുകളിൽ ഒരു പുതിയ ഷോർട്ട്‌കട്ട് ഉണ്ടാക്കുക. അതിന്റെ വിശദാംശങ്ങളിൽ **ഷെയർ ഷീറ്റിൽ കാണിക്കുക** ഓണാക്കി URL-കൾ സ്വീകരിക്കാൻ അനുവദിക്കുക.
2. Cove-ന്റെ **Run Shell Command** ആക്ഷൻ ചേർക്കുക. കമാൻഡ്: `python3 Scripts/save_page.py`. ഇൻപുട്ട്: Shortcut Input.
3. സേവ് ചെയ്ത ഫയലിന്റെ പാത്ത് കാണാൻ വേണമെങ്കിൽ Show Result ചേർക്കാം.

Safari-യിൽ Share ടാപ്പ് ചെയ്ത് ആ ഷോർട്ട്‌കട്ട് തിരഞ്ഞെടുക്കുക. Cove തുറക്കാതെ തന്നെ Cove-ന്റെ ഫോൾഡറിൽ കമാൻഡ് പ്രവർത്തിക്കുന്നു. സ്ക്രിപ്റ്റ് `shortcuts.getInput()` ഉപയോഗിച്ച് വിലാസം വായിക്കുകയും `shortcuts.set_output()` ഉപയോഗിച്ച് പാത്ത് തിരികെ നൽകുകയും ചെയ്യുന്നു. കൂടുതൽ വിവരങ്ങൾക്ക് [ഷോർട്ട്‌കട്ടുകളിൽ നിന്ന് സ്ക്രിപ്റ്റുകൾ പ്രവർത്തിപ്പിക്കുക](shortcuts.md) കാണുക.

ഷെയർ മെനുവിൽ നിന്ന് പ്രവർത്തിക്കുമ്പോൾ സ്ക്രിപ്റ്റിന് വിൻഡോ ഇല്ലാത്തതിനാൽ, `ui.prompt` എന്നത് `needs-foreground` എന്ന പിശകോടെ പരാജയപ്പെടും. വിലാസമൊന്നും ലഭിക്കാത്തപ്പോൾ മാത്രമേ അത് എത്തുകയുള്ളൂ.

## മറ്റൊരിടത്ത് ഒരു പകർപ്പ് സൂക്ഷിക്കുക

നിങ്ങൾ ഇത് Cove-ൽ പ്രവർത്തിപ്പിക്കുമ്പോൾ, ഫയൽ മറ്റൊരിടത്തേക്ക് നൽകാനും സാധിക്കും:

- `cove.data.file_export.save(path=str(path))` ഫയലുകൾ ആപ്പിൽ എവിടെയും ഒരു പകർപ്പ് സേവ് ചെയ്യാൻ നിങ്ങളെ അനുവദിക്കുന്നു.
- `cove.device.share_sheet.share(paths=[str(path)])` ഷെയർ ഷീറ്റ് (Notes, Mail, AirDrop) തുറക്കുന്നു.

രണ്ടിനും സ്ക്രീനിൽ Cove തുറന്നിരിക്കേണ്ടതുണ്ട്, അവ അടയ്ക്കുമ്പോൾ `None` തിരികെ നൽകുന്നു.

## എന്തൊക്കെ തെറ്റായി പോകാം

- `timeout`: പേജ് സമയബന്ധിതമായി ലോഡ് ആയില്ല. `timeout` ഉയർത്തുക (290 സെക്കൻഡ് വരെ) അല്ലെങ്കിൽ നെറ്റ്‌വർക്ക് പരിശോധിക്കുക.
- `busy`: ഒരേസമയം നാലിൽ കൂടുതൽ `web.*` പേജുകൾ ലോഡ് ആകുന്നു. കാത്തിരുന്ന് വീണ്ടും ശ്രമിക്കുക.
- `invalid-input`: വിലാസം ഒരു http അല്ലെങ്കിൽ https ലിങ്ക് അല്ല.
- Markdown ശൂന്യമാണ് അല്ലെങ്കിൽ അതിൽ മെനുകൾ ഉണ്ട്: പേജ് അതിന്റെ ടെക്സ്റ്റ് `article`, `main` എന്നിവയ്ക്ക് പുറത്താണ് സൂക്ഷിക്കുന്നത്. പേജ് സ്ക്രിപ്റ്റിന്റെ ആദ്യ വരി ശരിയായ CSS സെലക്ടറിലേക്ക് മാറ്റുക.

## അടുത്ത ഘട്ടങ്ങൾ

- ഒരു ചെറിയ ഉദാഹരണം: Cove-ന്റെ Examples-ലുള്ള `cove-sdk` ഫോൾഡറിലെ `web_summary.mjs`, `web.evaluate` ഉപയോഗിച്ച് ഒരു പേജിന്റെ തലക്കെട്ടും ടെക്സ്റ്റും എടുത്ത് ഡിവൈസിൽ തന്നെ സംഗ്രഹിക്കുന്നു.
- പകരം ഒരു പേജിന്റെ ചിത്രമെടുക്കാൻ: [web.screenshot](../reference/web.md#web.screenshot).
- സേവ് ചെയ്ത ടെക്സ്റ്റ് ഡിവൈസിൽ സംഗ്രഹിക്കാൻ: [ക്ലിപ്പ്ബോർഡ് സംഗ്രഹിക്കുക](summarize-clipboard.md).

# වෙබ් පිටුවක් Markdown ලෙස සුරකින්න

`web.evaluate` නොපෙනී පිටුවක් පූරණය කර ඔබේ JavaScript එහි ක්‍රියාත්මක කරයි; එහි ඇති කුඩා ස්ක්‍රිප්ට් එකක් ලිපිය Markdown බවට හරවන අතර, ඔබේ Python හෝ Node ස්ක්‍රිප්ට් එක එය ගොනුවක් ලෙස සුරකියි.

## ඔබ ගොඩනගන්නේ කුමක්ද

`save_page.py https://example.com/post` Cove හි ෆෝල්ඩරයේ `Clippings/<page title>.md` ලියයි: මාතෘකාව, ලිපිනය සහ ලිපියේ ශීර්ෂ, ඡේද, ලැයිස්තු, සබැඳි සහ කේතය.

කෙටිමඟක් නොමැතිව Safari හි extension මෙනුවෙන් හෝ iOS හි බෙදාගැනීමේ පත්‍රිකාවෙන් (share sheet) කෙලින්ම ස්ක්‍රිප්ට් එකක් ක්‍රියාත්මක කිරීමට, [Safari සහ Share Sheet වෙතින් ස්ක්‍රිප්ට් ක්‍රියාත්මක කරන්න](safari-and-share.md) බලන්න. පසුබිමින් සබැඳියක් ලබා ගැනීමට ඔබට `web.evaluate` අවශ්‍ය වූ විට කෙටිමං ක්‍රමය පහත දැක්වේ.

## ඔබට අවශ්‍ය දේ

- iPhone හෝ iPad හි Cove, සහ ජාල සම්බන්ධතාවය.
- අවසර අවශ්‍ය නොවේ.

## පිටු ස්ක්‍රිප්ට් එක

`web.evaluate` පූරණය කළ පිටුව ඇතුළත async ශ්‍රිතයක බඳ ලෙස JavaScript ක්‍රියාත්මක කර, එය `return` කරන දේ ආපසු ලබා දෙයි. මෙය `Scripts/page-to-markdown.js` ලෙස සුරකින්න; Python සහ Node ස්ක්‍රිප්ට් දෙකම එය භාවිතා කරයි.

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

එය හිතාමතාම කෙටි කර ඇත. JavaScript සමඟ තමන්වම ගොඩනගා ගන්නා පිටු සඳහා `wait_for` (Python) හෝ `waitFor` (Node) අවශ්‍ය විය හැකිය: එනම් ස්ක්‍රිප්ට් එක ක්‍රියාත්මක වීමට පෙර බලා සිටිය යුතු CSS තේරීම්කාරකයකි.

<a id="in-python"></a>

## Python හි ස්ක්‍රිප්ට් එක

එය `Scripts/save_page.py` ලෙස සුරකින්න.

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

පිටුව පිළිවෙලින් පැමිණෙන්නේ: පළමු argument එක, කෙටිමඟක ආදානය, හෝ තිරයේ ඇති ප්‍රශ්නයකිනි. ඔබ Cancel තට්ටු කළ විට `ui.prompt` විසින් `None` ආපසු ලබා දෙයි.

ඔබ Python හිම මෙවලම් වලට කැමති නම්, `cove.web.get_html(url=...)` එහි JavaScript ක්‍රියාත්මක වූ පසු පිටුවේ HTML ආපසු ලබා දෙන අතර, Beautiful Soup (පෙර-ස්ථාපිත) හට එය වෙන් කර ගත හැක.

<a id="in-node"></a>

## Node හි ස්ක්‍රිප්ට් එක

එය `Scripts/save-page.mjs` ලෙස සුරකින්න.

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

## එය ක්‍රියාත්මක කරන්න

Cove හි ටර්මිනලයේ, Cove හි ෆෝල්ඩරයෙන්:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

නැතහොත් ස්ක්‍රිප්ට් එක විවෘත කර Run තට්ටු කරන්න: එය ලිපිනය අසයි.

## Safari හි බෙදාගැනීමේ මෙනුවෙන්

කෙටිමඟකට බෙදාගැනීමේ මෙනුවේ රැඳී සිට පිටුව ඔබේ ස්ක්‍රිප්ට් එකට ලබා දිය හැකිය:

1. Shortcuts හි, නව කෙටිමඟක් සාදන්න. එහි විස්තර වල, **Show in Share Sheet** ක්‍රියාත්මක කර එයට URLs ලබා ගැනීමට ඉඩ දෙන්න.
2. Cove හි **Run Shell Command** ක්‍රියාව එක් කරන්න. විධානය: `python3 Scripts/save_page.py`. ආදානය: Shortcut Input.
3. විකල්පයක් ලෙස සුරකින ලද ගොනුවේ මාර්ගය බැලීමට Show Result එක් කරන්න.

Safari හි, Share තට්ටු කර කෙටිමඟ තෝරන්න. Cove විවෘත නොකරම Cove හි ෆෝල්ඩරයේ විධානය ක්‍රියාත්මක වේ. ස්ක්‍රිප්ට් එක `shortcuts.getInput()` සමඟ ලිපිනය කියවා `shortcuts.set_output()` සමඟ මාර්ගය ආපසු ලබා දෙයි. වැඩි විස්තර [Shortcuts වෙතින් ස්ක්‍රිප්ට් ක්‍රියාත්මක කරන්න](shortcuts.md) හි ඇත.

බෙදාගැනීමේ මෙනුවෙන් ස්ක්‍රිප්ට් එකට කවුළුවක් නොමැති බැවින් `ui.prompt` `needs-foreground` සමඟ අසාර්ථක වනු ඇත. එයට ළඟා වන්නේ කිසිදු ලිපිනයක් නොපැමිණි විට පමණි.

## වෙනත් තැනක පිටපතක් තබා ගන්න

ඔබ එය Cove හි ක්‍රියාත්මක කරන විට, ඔබට ගොනුව ඉදිරිපත් කිරීමටද හැකිය:

- `cove.data.file_export.save(path=str(path))` ඔබට Files යෙදුමේ ඕනෑම තැනක පිටපතක් සුරැකීමට ඉඩ දෙයි.
- `cove.device.share_sheet.share(paths=[str(path)])` බෙදාගැනීමේ පත්‍රිකාව (Notes, Mail, AirDrop) විවෘත කරයි.

දෙකටම තිරයේ Cove විවෘතව තිබීම අවශ්‍ය වන අතර ඔබ ඒවා වැසූ විට `None` ආපසු ලබා දෙයි.

## වැරදිය හැකි දේ

- `timeout`: පිටුව නියමිත වේලාවට පූරණය නොවීය. `timeout` වැඩි කරන්න (තත්පර 290 දක්වා) හෝ ජාලය පරීක්ෂා කරන්න.
- `busy`: එකවර `web.*` පිටු හතරකට වඩා පූරණය වේ. රැඳී සිට නැවත උත්සාහ කරන්න.
- `invalid-input`: ලිපිනය http හෝ https සබැඳියක් නොවේ.
- Markdown හිස්ය හෝ එහි මෙනු ඇත: පිටුව එහි පෙළ `article` සහ `main` වලින් පිටත තබා ගනී. පිටු ස්ක්‍රිප්ට් එකේ පළමු පේළිය නිවැරදි CSS තේරීම්කාරකයට වෙනස් කරන්න.

## ඊළඟ පියවර

- කෙටි උදාහරණයක්: Cove හි Examples හි `cove-sdk` ෆෝල්ඩරයේ ඇති `web_summary.mjs` `web.evaluate` සමඟ පිටුවක මාතෘකාව සහ පෙළ ලබාගෙන උපාංගය මත එය සාරාංශ කරයි.
- ඒ වෙනුවට පිටුවක පින්තූරයක් ගන්න: [web.screenshot](../reference/web.md#web.screenshot).
- සුරකින ලද පෙළ උපාංගය මත සාරාංශ කරන්න: [Clipboard එක සාරාංශ කරන්න](summarize-clipboard.md).

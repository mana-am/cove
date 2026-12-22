# Safari සහ Share Sheet වෙතින් ස්ක්‍රිප්ට් ධාවනය කරන්න

Cove සමඟ iOS දිගු (extensions) දෙකක් ලැබේ: **Safari extension** (වෙබ් පිටු වෙනස් කරන පරිශීලක ස්ක්‍රිප්ට් සහ වත්මන් පිටුව මත ක්‍රියා කරන Cove ස්ක්‍රිප්ට් සඳහා) සහ **Share extension** (ඕනෑම යෙදුමකින් පෙළ, සබැඳි, ඡායාරූප සහ ගොනු ඔබේ ස්ක්‍රිප්ට් වෙත යැවීම සඳහා).

## ස්ක්‍රිප්ට් ඇති ස්ථානය

ඔබේ ස්ක්‍රිප්ට් Cove ෆෝල්ඩරයේ ඉහළින්ම ඇති ෆෝල්ඩර දෙකේ තබන්න (Files යෙදුමේ On My iPhone/iPad › Cove):

- `Safari Scripts`: Safari සඳහා ස්ක්‍රිප්ට් (`*.user.js` පිටු ස්ක්‍රිප්ට් සහ `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove ස්ක්‍රිප්ට්).
- `Share Scripts`: iOS share sheet හි පෙන්වන Cove ස්ක්‍රිප්ට්.

ඔබ Cove වෙතින් පිටවන සෑම විටම, Cove විසින් ස්ක්‍රිප්ට් ලැයිස්තුව සහ `*.user.js` ගොනු එහි දිගු වෙත පිටපත් කරයි. ඔබට `Safari Scripts` එකවර සමමුහුර්ත (sync) කර දිගුවට පෙනෙන දේ පරීක්ෂා කළ හැකිය:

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

## Safari පරිශීලක ස්ක්‍රිප්ට් (`*.user.js`)

`Safari Scripts` හි ඇති `.user.js` ගොනුවක් සම්මත බ්‍රව්සර් API සමඟ Safari තුළම සෘජුවම ධාවනය වේ.

- **ගැළපෙන වෙබ් අඩවිවල ස්වයංක්‍රීයව**: `@match` හෝ `@include` සමඟ `// ==UserScript==` ශීර්ෂයක් එක් කරන්න (අවශ්‍ය නම් `@exclude`, `@exclude-match`, `@run-at`, `@inject-into` ද එක් කළ හැක).
- **මෙනුවෙන් අවශ්‍ය විට**: `@match` සහ `@include` ඉවත් කරන්න. ස්ක්‍රිප්ට් ධාවනය වන්නේ ඔබ එය Safari හි දිගු මෙනුවෙන් තෝරාගත් විට පමණක් වන අතර, එය `return` කරන ඕනෑම දෙයක් මෙනුවේ පෙන්වනු ඇත.
- **Cove වෙත භාර දීම**: පිටු ස්ක්‍රිප්ට් එකකට උපාංග API සෘජුවම භාවිතා කළ නොහැක, එබැවින් Cove විවෘත කර වත්මන් පිටුව සහ ඔබේ අමතර `data` සමඟ `Safari Scripts` හි ඇති Cove ස්ක්‍රිප්ට් එකක් ධාවනය කිරීමට cove.run('script.py', data) අමතන්න.

මෙය `Safari Scripts/reading_mode.user.js` ලෙස සුරකින්න:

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

**Settings › Apps › Safari › Extensions › Cove** හිදී දිගුව එක් වරක් ක්‍රියාත්මක කර, ඔබට අවශ්‍ය වෙබ් අඩවි සඳහා එයට අවසර දෙන්න.

## වත්මන් Safari පිටුව මත Cove ස්ක්‍රිප්ට් එකක් ධාවනය කරන්න

`Safari Scripts` හි ඇති ඕනෑම `.py`, `.mjs`, `.js`, `.ts` හෝ `.sh` ස්ක්‍රිප්ට් එකක් Safari හි පිටු මෙනුව › **Cove** හි දිස්වේ. එය තේරීමෙන් පිටුවේ URL, මාතෘකාව, තෝරාගත් පෙළ, සරල පෙළ සහ HTML (එකක් 1 MB දක්වා) Cove වෙත යවා ස්ක්‍රිප්ට් එක ධාවනය කරයි.

`extension.safari.getInput` සමඟ පිටුව කියවන්න, සහ `extension.safari.setResult` සමඟ සාරාංශයක් (සහ ඔබ නැවත Safari වෙත යන විට පිටුවේ ධාවනය කිරීමට අවශ්‍ය නම් JavaScript) යවන්න:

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

## ඕනෑම යෙදුමකින් බෙදාගත් අයිතම හසුරුවන්න (`Share Scripts`)

Cove ෆෝල්ඩරයේ ඉහළින්ම ඇති `Share Scripts` හි ස්ක්‍රිප්ට් එකක් තබා, share extension එකට එය හඳුනා ගැනීමට එක් වරක් Cove වෙතින් පිටවන්න.

1. Photos, Safari, Notes හෝ Files හි, **Share** › **Cove** (පළමු වරට **More** යටතේ) තට්ටු කර ඔබේ ස්ක්‍රිප්ට් එක තෝරන්න.
2. Share sheet මඟින් අයිතම සුරකින අතර Cove විවෘත කරන ලෙස පවසයි (iOS share extensions හට තනිවම යෙදුම් මාරු කළ නොහැක).
3. Cove විවෘත කරන්න: මිනිත්තු 5 කට අඩු නම්, ඔබේ ස්ක්‍රිප්ට් එක වහාම ධාවනය වේ; මිනිත්තු 5 සහ පැය 24 අතර නම්, Cove පළමුව අසයි.

`extension.share.getInput` සමඟ බෙදාගත් අයිතම කියවන්න. සෑම අයිතමයකටම `type` (`"text"`, `"url"`, `"image"` හෝ `"file"`) ඇත. පින්තූර සහ ගොනු `~/Cove SDK/Shared` වෙත පිටපත් කෙරේ:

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

## සූදානම් කළ උදාහරණ

Cove විසින් **Examples › cove-sdk** හි සම්පූර්ණ උදාහරණ ලබා දෙයි:

- `Safari Scripts/reading_mode.user.js`: Wikipedia ලිපි නැවත හැඩගස්වා Save බොත්තමක් එක් කරයි.
- `Safari Scripts/word_count.user.js`: Safari හි දිගු මෙනුවෙන් අවශ්‍ය විට වචන ගණන් කරයි.
- `Safari Scripts/page_to_markdown.py`: වත්මන් Safari පිටුව සහ තේරීම Markdown ලෙස සුරකින අතර නැවත Safari හි toast එකක් පෙන්වයි.
- `Share Scripts/share_inbox.py`: බෙදාගත් පෙළ, සබැඳි, ඡායාරූප සහ ගොනු `Share Inbox/Share Inbox.md` වෙත එක් කරයි.

ඒවා අත්හදා බැලීමට එම ෆෝල්ඩර දෙක Cove ෆෝල්ඩරයේ ඉහළට පිටපත් කර එක් වරක් Cove වෙතින් පිටවන්න. සම්පූර්ණ විස්තර: [extension.safari](../reference/extension.md#extension.safari.getInput) සහ [extension.share](../reference/extension.md#extension.share.getInput).

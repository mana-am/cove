# ဝဘ်စာမျက်နှာကို Markdown အဖြစ်သိမ်းရန်

`web.evaluate` သည် စာမျက်နှာကို မမြင်ရဘဲ ဖွင့်၍ ၎င်းအတွင်း၌ သင်၏ JavaScript ကို run ပေးသည်။ ၎င်းအတွင်းရှိ script အတိုလေးက ဆောင်းပါးကို Markdown အဖြစ်ပြောင်းပေးပြီး သင်၏ Python သို့မဟုတ် Node script က ဖိုင်အဖြစ် သိမ်းပေးသည်။

## သင်တည်ဆောက်မည့်အရာ

`save_page.py https://example.com/post` သည် Cove ၏ ဖိုင်တွဲအတွင်း `Clippings/<page title>.md` ကို ရေးသားပေးသည်- ခေါင်းစဉ်၊ လိပ်စာနှင့် ဆောင်းပါး၏ ခေါင်းစဉ်ငယ်များ၊ စာပိုဒ်များ၊ စာရင်းများ၊ လင့်ခ်များနှင့် ကုဒ်များ ပါဝင်သည်။

Shortcut မလိုဘဲ Safari ၏ extension မီနူး သို့မဟုတ် iOS ၏ share sheet မှ script ကို တိုက်ရိုက် run ရန် [Safari နှင့် Share Sheet မှ script များ run ရန်](safari-and-share.md) ကို ကြည့်ပါ။ နောက်ကွယ်မှ လင့်ခ်တစ်ခုကို `web.evaluate` ဖြင့် ရယူလိုသည့်အခါ အောက်ပါ shortcut နည်းလမ်းကို သုံးနိုင်သည်။

## သင်လိုအပ်မည့်အရာများ

- iPhone သို့မဟုတ် iPad ပေါ်ရှိ Cove နှင့် အင်တာနက်ချိတ်ဆက်မှု။
- ခွင့်ပြုချက်များ မလိုအပ်ပါ။

## စာမျက်နှာ script

`web.evaluate` သည် ဖွင့်ထားသော စာမျက်နှာအတွင်းရှိ async function တစ်ခု၏ ကိုယ်ထည်အဖြစ် JavaScript ကို run ပြီး ၎င်းက `return` ပြန်ပေးသည့်အရာကို ပြန်ပေးသည်။ ၎င်းကို `Scripts/page-to-markdown.js` အဖြစ် သိမ်းပါ။ Python နှင့် Node script နှစ်ခုလုံးက ၎င်းကို အသုံးပြုသည်။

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

ရည်ရွယ်ချက်ရှိရှိ တိုတိုရေးထားခြင်း ဖြစ်သည်။ JavaScript ဖြင့် ကိုယ်တိုင်တည်ဆောက်သော စာမျက်နှာများသည် script မ run မီ စောင့်ရန် CSS selector တစ်ခုဖြစ်သည့် `wait_for` (Python) သို့မဟုတ် `waitFor` (Node) လိုအပ်နိုင်သည်။

<a id="in-python"></a>

## Python ဖြင့် ရေးသားထားသော script

၎င်းကို `Scripts/save_page.py` အဖြစ် သိမ်းပါ။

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

စာမျက်နှာကို အစီအစဉ်အတိုင်း ပထမ argument၊ shortcut ၏ input သို့မဟုတ် မျက်နှာပြင်ပေါ်ရှိ မေးခွန်းမှ ရယူသည်။ Cancel ကို နှိပ်သောအခါ `ui.prompt` သည် `None` ကို ပြန်ပေးသည်။

Python ၏ ကိုယ်ပိုင် tool များကို ပိုနှစ်သက်ပါက `cove.web.get_html(url=...)` သည် JavaScript run ပြီးနောက် စာမျက်နှာ၏ HTML ကို ပြန်ပေးပြီး Beautiful Soup (ကြိုတင်ထည့်သွင်းထားပြီး) က ၎င်းကို ခွဲခြမ်းစိတ်ဖြာပေးနိုင်သည်။

<a id="in-node"></a>

## Node ဖြင့် ရေးသားထားသော script

၎င်းကို `Scripts/save-page.mjs` အဖြစ် သိမ်းပါ။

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

## Run ကြည့်ပါ

Cove ၏ terminal တွင် Cove ဖိုင်တွဲမှနေ၍-

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

သို့မဟုတ် script ကို ဖွင့်ပြီး Run ကို နှိပ်ပါ- ၎င်းက လိပ်စာကို မေးပါလိမ့်မည်။

## Safari ၏ share မီနူးမှ

Shortcut တစ်ခုသည် share မီနူးတွင် ရှိနေပြီး စာမျက်နှာကို သင်၏ script ထံ ပေးပို့နိုင်သည်-

1. Shortcuts တွင် shortcut အသစ်တစ်ခု ပြုလုပ်ပါ။ ၎င်း၏ အသေးစိတ်အချက်အလက်များတွင် **Show in Share Sheet** ကို ဖွင့်ပြီး URL များကို လက်ခံခွင့်ပြုပါ။
2. Cove ၏ **Run Shell Command** လုပ်ဆောင်ချက်ကို ထည့်ပါ။ Command- `python3 Scripts/save_page.py`။ Input- Shortcut Input။
3. သိမ်းထားသော ဖိုင်၏ လမ်းကြောင်းကို မြင်ရန် Show Result ကို ရွေးချယ်ထည့်သွင်းနိုင်သည်။

Safari တွင် Share ကို နှိပ်ပြီး shortcut ကို ရွေးချယ်ပါ။ Command သည် Cove ကို မဖွင့်ဘဲ Cove ဖိုင်တွဲတွင် run ပါသည်။ Script သည် လိပ်စာကို `shortcuts.getInput()` ဖြင့် ဖတ်ပြီး လမ်းကြောင်းကို `shortcuts.set_output()` ဖြင့် ပြန်ပေးသည်။ [Shortcuts မှ script များ run ရန်](shortcuts.md) တွင် ပိုမိုကြည့်ရှုပါ။

Share မီနူးမှ run သောအခါ script တွင် ဝင်းဒိုးမရှိသောကြောင့် `ui.prompt` သည် `needs-foreground` ဖြင့် မအောင်မြင်ဖြစ်လိမ့်မည်။ ၎င်းသည် လိပ်စာမဝင်လာသည့်အခါမှသာ ရောက်ရှိသည်။

## အခြားနေရာတွင် မိတ္တူသိမ်းထားရန်

Cove တွင် run သောအခါ ဖိုင်ကိုလည်း ပေးပို့နိုင်သည်-

- `cove.data.file_export.save(path=str(path))` သည် Files အက်ပ်ရှိ မည်သည့်နေရာတွင်မဆို မိတ္တူတစ်ခု သိမ်းဆည်းခွင့်ပြုသည်။
- `cove.device.share_sheet.share(paths=[str(path)])` သည် share sheet (Notes, Mail, AirDrop) ကို ဖွင့်ပေးသည်။

နှစ်ခုလုံးသည် မျက်နှာပြင်ပေါ်တွင် Cove ဖွင့်ထားရန် လိုအပ်ပြီး ပိတ်လိုက်သောအခါ `None` ကို ပြန်ပေးသည်။

## ဘာတွေ မှားယွင်းနိုင်သလဲ

- `timeout` - စာမျက်နှာသည် အချိန်မီ မဖွင့်နိုင်ခဲ့ပါ။ `timeout` ကို တိုးမြှင့်ပါ (၂၉၀ စက္ကန့်အထိ) သို့မဟုတ် အင်တာနက်ကို စစ်ဆေးပါ။
- `busy` - `web.*` စာမျက်နှာ လေးခုထက်ပို၍ တစ်ပြိုင်နက် ဖွင့်နေသည်။ ခဏစောင့်ပြီး ထပ်စမ်းကြည့်ပါ။
- `invalid-input` - လိပ်စာသည် http သို့မဟုတ် https လင့်ခ် မဟုတ်ပါ။
- Markdown သည် ဗလာဖြစ်နေခြင်း သို့မဟုတ် ၎င်းတွင် မီနူးများ ပါဝင်နေခြင်း - စာမျက်နှာသည် ၎င်း၏ စာသားကို `article` နှင့် `main` ပြင်ပတွင် သိမ်းဆည်းထားသည်။ စာမျက်နှာ script ၏ ပထမလိုင်းကို မှန်ကန်သော CSS selector သို့ ပြောင်းလဲပါ။

## နောက်ထပ်အဆင့်များ

- ပိုတိုသော ဥပမာတစ်ခု- Cove ၏ Examples ရှိ `cove-sdk` ဖိုင်တွဲထဲမှ `web_summary.mjs` သည် `web.evaluate` ဖြင့် စာမျက်နှာ၏ ခေါင်းစဉ်နှင့် စာသားကို ရယူပြီး စက်ပစ္စည်းပေါ်တွင် အကျဉ်းချုပ်ပေးသည်။
- ယင်းအစား စာမျက်နှာ၏ ပုံကို ရိုက်ယူရန်- [web.screenshot](../reference/web.md#web.screenshot)။
- သိမ်းထားသော စာသားကို စက်ပစ္စည်းပေါ်တွင် အကျဉ်းချုပ်ရန်- [Clipboard ကို အကျဉ်းချုပ်ရန်](summarize-clipboard.md)။

# Safari နှင့် Share Sheet မှ script များ run ရန်

Cove တွင် iOS extension နှစ်ခု ပါဝင်ပါသည်- **Safari extension** (ဝဘ်စာမျက်နှာများကို ပြောင်းလဲပေးသည့် user script များနှင့် လက်ရှိစာမျက်နှာပေါ်တွင် အလုပ်လုပ်သော Cove script များအတွက်) နှင့် **Share extension** (မည်သည့် app မှမဆို စာသား၊ လင့်ခ်၊ ဓာတ်ပုံနှင့် ဖိုင်များကို သင့် script များထံ ပေးပို့ရန်အတွက်) တို့ဖြစ်သည်။

## script များ ထားရှိရမည့်နေရာ

Cove ဖိုဒါ၏ အပေါ်ဆုံး (Files app ထဲရှိ On My iPhone/iPad › Cove) ရှိ ဖိုဒါနှစ်ခုတွင် သင့် script များကို ထည့်ပါ-

- `Safari Scripts`: Safari အတွက် script များ (`*.user.js` စာမျက်နှာ script များနှင့် `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove script များ)။
- `Share Scripts`: iOS share sheet တွင် ပြသပေးမည့် Cove script များ။

Cove မှ ထွက်ခွာတိုင်း Cove သည် script စာရင်းနှင့် `*.user.js` ဖိုင်များကို ၎င်း၏ extension များထံ ကူးယူပေးပါသည်။ `Safari Scripts` ကို ချက်ချင်း sync လုပ်ပြီး extension က မည်သည့်အရာများကို မြင်နေရကြောင်းလည်း စစ်ဆေးနိုင်ပါသည်-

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

## Safari user script များ (`*.user.js`)

`Safari Scripts` ထဲရှိ `.user.js` ဖိုင်တစ်ခုသည် ပုံမှန် browser API များဖြင့် Safari အတွင်း၌ တိုက်ရိုက် run ပါသည်။

- **ကိုက်ညီသော ဝဘ်ဆိုက်များတွင် အလိုအလျောက် run ရန်**: `@match` သို့မဟုတ် `@include` (အပိုအနေဖြင့် `@exclude`, `@exclude-match`, `@run-at`, `@inject-into` တို့လည်း ထည့်နိုင်သည်) ပါဝင်သော `// ==UserScript==` header ကို ထည့်ပါ။
- **မီနူးမှ လိုအပ်သလို run ရန်**: `@match` နှင့် `@include` တို့ကို ချန်ထားပါ။ Safari ၏ extension မီနူးမှ သင်ရွေးချယ်သည့်အခါမှသာ script run မည်ဖြစ်ပြီး ၎င်း `return` ပြန်သည့်အရာကို မီနူးတွင် ပြသပေးပါမည်။
- **Cove သို့ လွှဲပြောင်းပေးရန်**: စာမျက်နှာ script တစ်ခုသည် စက်ပစ္စည်း API များကို တိုက်ရိုက်အသုံးမပြုနိုင်သောကြောင့် Cove ကို ဖွင့်ပြီး လက်ရှိစာမျက်နှာနှင့် သင့်အပို `data` တို့ဖြင့် `Safari Scripts` ထဲရှိ Cove script တစ်ခုကို run ရန် cove.run('script.py', data) ကို ခေါ်ဆိုပါ။

၎င်းကို `Safari Scripts/reading_mode.user.js` အဖြစ် သိမ်းဆည်းပါ-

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

**Settings › Apps › Safari › Extensions › Cove** တွင် extension ကို တစ်ကြိမ် ဖွင့်ပေးပြီး သင်အလိုရှိသော ဝဘ်ဆိုက်များတွင် ခွင့်ပြုပေးပါ။

## လက်ရှိ Safari စာမျက်နှာပေါ်တွင် Cove script တစ်ခု run ရန်

`Safari Scripts` ထဲရှိ မည်သည့် `.py`, `.mjs`, `.js`, `.ts` သို့မဟုတ် `.sh` script မဆို Safari ၏ စာမျက်နှာမီနူး › **Cove** တွင် ပေါ်လာပါမည်။ ၎င်းကို ရွေးချယ်လိုက်ပါက စာမျက်နှာ၏ URL၊ ခေါင်းစဉ်၊ ရွေးချယ်ထားသော စာသား၊ ရိုးရိုးစာသားနှင့် HTML (တစ်ခုလျှင် အများဆုံး 1 MB) တို့ကို Cove သို့ ပေးပို့ပြီး script ကို run ပေးပါမည်။

စာမျက်နှာကို `extension.safari.getInput` ဖြင့် ဖတ်ရှုပြီး (Safari သို့ ပြန်သွားသည့်အခါ စာမျက်နှာထဲတွင် run နိုင်မည့် JavaScript နှင့်အတူ) အနှစ်ချုပ်ကို `extension.safari.setResult` ဖြင့် ပေးပို့ပါ-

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

## မည်သည့် app မှမဆို မျှဝေလာသော အရာများကို ကိုင်တွယ်ရန် (`Share Scripts`)

Cove ဖိုဒါ၏ အပေါ်ဆုံးရှိ `Share Scripts` ထဲတွင် script တစ်ခု ထည့်ပြီးနောက် share extension က ၎င်းကို သိရှိစေရန် Cove မှ တစ်ကြိမ် ထွက်ခွာပါ။

1. Photos၊ Safari၊ Notes သို့မဟုတ် Files ထဲတွင် **Share** › **Cove** (ပထမဆုံးအကြိမ်ဆိုလျှင် **More** အောက်တွင် ရှိသည်) ကို နှိပ်ပြီး သင့် script ကို ရွေးချယ်ပါ။
2. Share sheet သည် ထိုအရာများကို သိမ်းဆည်းပြီး Cove ကို ဖွင့်ရန် ပြောပါမည် (iOS share extension များသည် ၎င်းတို့ဘာသာ app များကို ပြောင်းလဲဖွင့်လှစ်နိုင်ခြင်း မရှိပါ)။
3. Cove ကို ဖွင့်ပါ- ၅ မိနစ်အောက်သာ ကြာသေးပါက သင့် script သည် ချက်ချင်း run ပါမည်။ ၅ မိနစ်မှ ၂၄ နာရီကြား ဖြစ်ပါက Cove က ဦးစွာ မေးမြန်းပါမည်။

မျှဝေလာသော အရာများကို `extension.share.getInput` ဖြင့် ဖတ်ရှုပါ။ အရာတစ်ခုစီတွင် `type` (`"text"`, `"url"`, `"image"` သို့မဟုတ် `"file"`) ပါရှိပါသည်။ ပုံများနှင့် ဖိုင်များကို `~/Cove SDK/Shared` ထဲသို့ ကူးယူထားပါသည်-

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

## အသင့်သုံး နမူနာများ

Cove တွင် ပြည့်စုံသော နမူနာများကို **Examples › cove-sdk** ၌ ထည့်သွင်းပေးထားပါသည်-

- `Safari Scripts/reading_mode.user.js`: Wikipedia ဆောင်းပါးများ၏ ပုံစံကို ပြန်လည်ပြင်ဆင်ပြီး Save ခလုတ်တစ်ခု ထည့်ပေးသည်။
- `Safari Scripts/word_count.user.js`: Safari ၏ extension မီနူးမှ လိုအပ်သလို စကားလုံးအရေအတွက်ကို ရေတွက်ပေးသည်။
- `Safari Scripts/page_to_markdown.py`: လက်ရှိ Safari စာမျက်နှာနှင့် ရွေးချယ်ထားသော အပိုင်းကို Markdown အဖြစ် သိမ်းဆည်းပြီး Safari ထဲတွင် toast ပြန်ပြပေးသည်။
- `Share Scripts/share_inbox.py`: မျှဝေလာသော စာသား၊ လင့်ခ်၊ ဓာတ်ပုံနှင့် ဖိုင်များကို `Share Inbox/Share Inbox.md` ထဲသို့ ထပ်ပေါင်းထည့်ပေးသည်။

၎င်းတို့ကို စမ်းသပ်ကြည့်ရန် ထိုဖိုဒါနှစ်ခုကို Cove ဖိုဒါ၏ အပေါ်ဆုံးသို့ ကူးယူပြီး Cove မှ တစ်ကြိမ် ထွက်ခွာပါ။ အသေးစိတ်အချက်အလက် အပြည့်အစုံ- [extension.safari](../reference/extension.md#extension.safari.getInput) နှင့် [extension.share](../reference/extension.md#extension.share.getInput)။

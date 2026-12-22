# একটি ওয়েব পেজ Markdown হিসেবে সেভ করুন

`web.evaluate` নেপথ্যে একটি পেজ লোড করে এবং তাতে আপনার JavaScript চালায়; সেখানে থাকা একটি ছোট স্ক্রিপ্ট নিবন্ধটিকে Markdown-এ রূপান্তর করে, আর আপনার Python বা Node স্ক্রিপ্ট সেটি ফাইল হিসেবে সেভ করে।

## আপনি যা তৈরি করবেন

`save_page.py https://example.com/post` Cove-এর ফোল্ডারে `Clippings/<page title>.md` লিখে রাখে: শিরোনাম, ঠিকানা এবং নিবন্ধের শিরোনামসমূহ, অনুচ্ছেদ, তালিকা, লিংক ও কোড।

কোনো শর্টকাট ছাড়াই সরাসরি Safari-এর এক্সটেনশন মেনু বা iOS-এর শেয়ার শিট থেকে স্ক্রিপ্ট চালাতে চাইলে [Safari ও শেয়ার শিট থেকে স্ক্রিপ্ট চালান](safari-and-share.md) দেখুন। যখন আপনি `web.evaluate` দিয়ে ব্যাকগ্রাউন্ডে কোনো লিংক আনতে চান, তার জন্য নিচে শর্টকাট পদ্ধতি দেওয়া হলো।

## আপনার যা প্রয়োজন

- iPhone বা iPad-এ Cove, এবং নেটওয়ার্ক সংযোগ।
- কোনো অনুমতির প্রয়োজন নেই।

## পেজ স্ক্রিপ্ট

`web.evaluate` লোড হওয়া পেজের ভেতরে একটি async ফাংশনের বডি হিসেবে JavaScript চালায় এবং সেটি যা `return` করে তা ফিরিয়ে দেয়। এটি `Scripts/page-to-markdown.js` হিসেবে সেভ করুন; Python এবং Node উভয় স্ক্রিপ্টই এটি ব্যবহার করে।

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

এটি উদ্দেশ্যমূলকভাবেই সংক্ষিপ্ত রাখা হয়েছে। যেসব পেজ JavaScript দিয়ে নিজেরা তৈরি হয়, সেগুলোর জন্য স্ক্রিপ্ট চলার আগে একটি CSS সিলেক্টরের জন্য অপেক্ষা করতে `wait_for` (Python) বা `waitFor` (Node) প্রয়োজন হতে পারে।

<a id="in-python"></a>

## Python-এ স্ক্রিপ্ট

এটি `Scripts/save_page.py` হিসেবে সেভ করুন।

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

পেজটি এই ক্রমানুসারে আসে: প্রথম আর্গুমেন্ট, শর্টকাটের ইনপুট, অথবা স্ক্রিনে একটি প্রশ্ন। আপনি বাতিল ট্যাপ করলে `ui.prompt` `None` ফেরত দেয়।

আপনি যদি Python-এর নিজস্ব টুল পছন্দ করেন, তবে `cove.web.get_html(url=...)` JavaScript চলার পরের পেজের HTML ফেরত দেয়, এবং Beautiful Soup (আগে থেকেই ইনস্টল করা) এটি বিশ্লেষণ করতে পারে।

<a id="in-node"></a>

## Node-এ স্ক্রিপ্ট

এটি `Scripts/save-page.mjs` হিসেবে সেভ করুন।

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

## এটি চালান

Cove-এর টার্মিনালে, Cove-এর ফোল্ডার থেকে:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

অথবা স্ক্রিপ্টটি খুলুন এবং Run-এ ট্যাপ করুন: এটি ঠিকানা জানতে চাইবে।

## Safari-এর শেয়ার মেনু থেকে

একটি শর্টকাট শেয়ার মেনুতে থাকতে পারে এবং পেজটি আপনার স্ক্রিপ্টে পাঠাতে পারে:

1. শর্টকাট অ্যাপে একটি নতুন শর্টকাট তৈরি করুন। এর বিস্তারিত অংশে **শেয়ার শিটে দেখান** চালু করুন এবং এটিকে URL গ্রহণ করতে দিন।
2. Cove-এর **Run Shell Command** অ্যাকশন যোগ করুন। কমান্ড: `python3 Scripts/save_page.py`। ইনপুট: Shortcut Input।
3. সেভ করা ফাইলের পাথ দেখতে চাইলে ঐচ্ছিকভাবে Show Result যোগ করুন।

Safari-তে শেয়ার-এ ট্যাপ করে শর্টকাটটি বেছে নিন। Cove না খুলেই Cove-এর ফোল্ডারে কমান্ডটি চলে। স্ক্রিপ্টটি `shortcuts.getInput()` দিয়ে ঠিকানা পড়ে এবং `shortcuts.set_output()` দিয়ে পাথ ফেরত দেয়। আরও জানতে [শর্টকাট থেকে স্ক্রিপ্ট চালান](shortcuts.md) দেখুন।

শেয়ার মেনু থেকে স্ক্রিপ্টের কোনো উইন্ডো থাকে না, তাই `ui.prompt` `needs-foreground` ত্রুটি দিয়ে ব্যর্থ হবে। কোনো ঠিকানা না এলেই কেবল এটি এখানে পৌঁছায়।

## অন্য কোথাও একটি কপি রাখুন

আপনি যখন এটি Cove-এ চালান, তখন ফাইলটি অন্যত্র দেওয়ার সুযোগও রাখতে পারেন:

- `cove.data.file_export.save(path=str(path))` আপনাকে ফাইল অ্যাপের যেকোনো জায়গায় একটি কপি সেভ করতে দেয়।
- `cove.device.share_sheet.share(paths=[str(path)])` শেয়ার শিট (নোট, মেইল, AirDrop) খোলে।

উভয়ের জন্যই স্ক্রিনে Cove খোলা থাকা প্রয়োজন এবং আপনি বন্ধ করলে এগুলো `None` ফেরত দেয়।

## কী কী সমস্যা হতে পারে

- `timeout`: পেজটি সময়মতো লোড হয়নি। `timeout` বাড়ান (২৯০ সেকেন্ড পর্যন্ত) অথবা নেটওয়ার্ক পরীক্ষা করুন।
- `busy`: একসাথে চারটির বেশি `web.*` পেজ লোড হচ্ছে। অপেক্ষা করে আবার চেষ্টা করুন।
- `invalid-input`: ঠিকানাটি কোনো http বা https লিংক নয়।
- Markdown ফাঁকা অথবা এতে মেনু রয়েছে: পেজটি তার টেক্সট `article` এবং `main`-এর বাইরে রাখে। পেজ স্ক্রিপ্টের প্রথম লাইনটি পরিবর্তন করে সঠিক CSS সিলেক্টর দিন।

## পরবর্তী ধাপ

- একটি সংক্ষিপ্ত উদাহরণ: Cove-এর Examples-এর `cove-sdk` ফোল্ডারে থাকা `web_summary.mjs` `web.evaluate` দিয়ে একটি পেজের শিরোনাম ও টেক্সট নিয়ে ডিভাইসেই তার সারসংক্ষেপ তৈরি করে।
- এর পরিবর্তে পেজের একটি ছবি তুলুন: [web.screenshot](../reference/web.md#web.screenshot)।
- সেভ করা টেক্সটের সারসংক্ষেপ ডিভাইসেই তৈরি করুন: [ক্লিপবোর্ডের সারসংক্ষেপ তৈরি করুন](summarize-clipboard.md)।

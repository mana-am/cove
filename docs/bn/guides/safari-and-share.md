# Safari ও Share Sheet থেকে স্ক্রিপ্ট চালান

Cove-এর সাথে দুটি iOS এক্সটেনশন থাকে: একটি **Safari এক্সটেনশন** (ওয়েব পেজ পরিবর্তনকারী ইউজার স্ক্রিপ্ট এবং বর্তমান পেজে কাজ করা Cove স্ক্রিপ্টের জন্য) এবং একটি **Share এক্সটেনশন** (যেকোনো অ্যাপ থেকে টেক্সট, লিংক, ছবি ও ফাইল আপনার স্ক্রিপ্টে পাঠানোর জন্য)।

## স্ক্রিপ্টগুলো কোথায় থাকে

আপনার স্ক্রিপ্টগুলো Cove ফোল্ডারের একদম ওপরে থাকা দুটি ফোল্ডারে রাখুন (Files অ্যাপে On My iPhone/iPad › Cove):

- `Safari Scripts`: Safari-এর জন্য স্ক্রিপ্ট (`*.user.js` পেজ স্ক্রিপ্ট এবং `.py`, `.mjs`, `.js`, `.ts`, `.sh` Cove স্ক্রিপ্ট)।
- `Share Scripts`: iOS শেয়ার শিটে দেখানো Cove স্ক্রিপ্ট।

আপনি যখনই Cove থেকে বের হন, Cove তার এক্সটেনশনগুলোতে স্ক্রিপ্টের তালিকা ও `*.user.js` ফাইলগুলো কপি করে। আপনি চাইলে সঙ্গে সঙ্গে `Safari Scripts` সিঙ্ক করে এক্সটেনশন কী দেখছে তা পরীক্ষা করতে পারেন:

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

## Safari ইউজার স্ক্রিপ্ট (`*.user.js`)

`Safari Scripts`-এ থাকা একটি `.user.js` ফাইল স্ট্যান্ডার্ড ব্রাউজার API ব্যবহার করে সরাসরি Safari-এর ভেতরে চলে।

- **মিলে যাওয়া সাইটে স্বয়ংক্রিয়ভাবে**: `@match` বা `@include` (এবং ঐচ্ছিক `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`) সহ একটি `// ==UserScript==` হেডার যোগ করুন।
- **মেনু থেকে প্রয়োজন অনুযায়ী**: `@match` এবং `@include` বাদ দিন। আপনি Safari-এর এক্সটেনশন মেনু থেকে বেছে নিলেই কেবল স্ক্রিপ্টটি চলবে, এবং এটি যা `return` করবে তা মেনুতে দেখানো হবে।
- **Cove-এ হস্তান্তর**: পেজ স্ক্রিপ্ট সরাসরি ডিভাইস API ব্যবহার করতে পারে না, তাই বর্তমান পেজ ও আপনার অতিরিক্ত `data` সহ `Safari Scripts`-এ থাকা একটি Cove স্ক্রিপ্ট চালাতে Cove খুলতে cove.run('script.py', data) কল করুন।

এটি `Safari Scripts/reading_mode.user.js` হিসেবে সেভ করুন:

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

**Settings › Apps › Safari › Extensions › Cove**-এ গিয়ে একবার এক্সটেনশনটি চালু করুন এবং আপনার পছন্দের সাইটগুলোতে এটির অনুমতি দিন।

## বর্তমান Safari পেজে একটি Cove স্ক্রিপ্ট চালান

`Safari Scripts`-এ থাকা যেকোনো `.py`, `.mjs`, `.js`, `.ts` বা `.sh` স্ক্রিপ্ট Safari-এর পেজ মেনু › **Cove**-এ দেখা যায়। এটি বেছে নিলে পেজের URL, শিরোনাম, নির্বাচিত টেক্সট, প্লেইন টেক্সট এবং HTML (প্রতিটি সর্বোচ্চ 1 MB পর্যন্ত) Cove-এ পাঠানো হয় এবং স্ক্রিপ্টটি চলে।

`extension.safari.getInput` দিয়ে পেজটি পড়ুন এবং `extension.safari.setResult` দিয়ে একটি সারাংশ (সাথে Safari-তে ফিরে গেলে পেজে চালানোর জন্য ঐচ্ছিক JavaScript) পাঠান:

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

## যেকোনো অ্যাপ থেকে শেয়ার করা আইটেম হ্যান্ডেল করুন (`Share Scripts`)

Cove ফোল্ডারের একদম ওপরে `Share Scripts`-এ একটি স্ক্রিপ্ট রাখুন, তারপর একবার Cove থেকে বের হন যাতে শেয়ার এক্সটেনশনটি সেটি সম্পর্কে জানতে পারে।

1. Photos, Safari, Notes বা Files-এ **Share** › **Cove** (প্রথমবার **More**-এর ভেতরে) ট্যাপ করুন এবং আপনার স্ক্রিপ্ট বেছে নিন।
2. শেয়ার শিট আইটেমগুলো সেভ করে এবং Cove খুলতে বলে (iOS শেয়ার এক্সটেনশন নিজে থেকে অ্যাপ পরিবর্তন করতে পারে না)।
3. Cove খুলুন: ৫ মিনিটের কম সময় হলে আপনার স্ক্রিপ্ট সঙ্গে সঙ্গেই চলবে; ৫ মিনিট থেকে ২৪ ঘণ্টার মধ্যে হলে Cove আগে জিজ্ঞাসা করবে।

`extension.share.getInput` দিয়ে শেয়ার করা আইটেমগুলো পড়ুন। প্রতিটি আইটেমে `type` (`"text"`, `"url"`, `"image"` বা `"file"`) থাকে। ছবি এবং ফাইলগুলো `~/Cove SDK/Shared`-এ কপি করা হয়:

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

## তৈরি করা উদাহরণ

Cove-এর **Examples › cove-sdk**-এ সম্পূর্ণ উদাহরণ দেওয়া আছে:

- `Safari Scripts/reading_mode.user.js`: Wikipedia নিবন্ধের স্টাইল পরিবর্তন করে এবং একটি Save বোতাম যোগ করে।
- `Safari Scripts/word_count.user.js`: Safari-এর এক্সটেনশন মেনু থেকে প্রয়োজন অনুযায়ী শব্দ সংখ্যা গোনে।
- `Safari Scripts/page_to_markdown.py`: বর্তমান Safari পেজ এবং নির্বাচিত অংশ Markdown হিসেবে সেভ করে এবং Safari-তে একটি টোস্ট দেখায়।
- `Share Scripts/share_inbox.py`: শেয়ার করা টেক্সট, লিংক, ছবি ও ফাইল `Share Inbox/Share Inbox.md`-এ যোগ করে।

এগুলো চালিয়ে দেখতে ওই দুটি ফোল্ডার Cove ফোল্ডারের একদম ওপরে কপি করুন এবং একবার Cove থেকে বের হন। বিস্তারিত জানতে দেখুন: [extension.safari](../reference/extension.md#extension.safari.getInput) এবং [extension.share](../reference/extension.md#extension.share.getInput)।

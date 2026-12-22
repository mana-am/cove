# ডিভাইসের মডেল দিয়ে ক্লিপবোর্ডের লেখার সারাংশ তৈরি করুন

`ai.local.generate` Apple-এর অন-ডিভাইস মডেল দিয়ে প্রম্পটের উত্তর দেয়। তাই স্ক্রিপ্ট কপি করা লেখা পড়ে তার সারাংশ তৈরি করে আবার ক্লিপবোর্ডে রাখতে পারে। সবই অফলাইনে, ডিভাইসের ভেতরেই হয়।

## যা তৈরি করবেন

একটি নিবন্ধ বা লম্বা বার্তা কপি করে স্ক্রিপ্ট চালান। একটি ডায়ালগে তিন বাক্যের সারাংশ দেখাবে। কপি করুন বোতামে ট্যাপ করলে ক্লিপবোর্ডে আগের লেখার জায়গায় সারাংশটি থাকবে।

## যা লাগবে

- iOS বা iPadOS 26 বা পরবর্তী ভার্সন এবং Apple Intelligence সমর্থন করে এমন ডিভাইস। Settings-এ Apple Intelligence চালু থাকতে হবে।
- Cove স্ক্রিনে খোলা থাকতে হবে। ক্লিপবোর্ড পড়া ও ডায়ালগ দেখানো, দুটির জন্যই এটি দরকার।
- ইন্টারনেট বা API কী লাগে না। কোনো ডেটা ডিভাইসের বাইরে যায় না।

মডেলটি ছোট। সারাংশ তৈরি, লেখা নতুনভাবে সাজানো ও লেখা থেকে তথ্য বের করতে এটি ভালো কাজ করে। আগে থেকে জানা তথ্যের ওপর নির্ভর করে এমন প্রশ্নে এর দক্ষতা সীমিত।

## মডেলটি ব্যবহার করা যাবে কি না দেখুন

```python
import cove

print(cove.ai.local.get_status())
```

ব্যবহার করা গেলে `available`-এর মান true হয়। তা না হলে `reason` কারণ জানায়, যেমন `os` (সিস্টেম 26-এর আগের) বা `device`। `detail` আরও নির্দিষ্ট কারণ জানায়, যেমন `appleIntelligenceNotEnabled` বা `modelNotReady` (এখনও ডাউনলোড হচ্ছে)। `message`-এ দেখানোর উপযোগী একটি বাক্য থাকে।

<a id="in-python"></a>

## Python স্ক্রিপ্ট

`Scripts/summarize.py` নামে সেভ করুন।

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` ও `cove.copy()` যথাক্রমে `cove.data.clipboard.read()` ও `cove.data.clipboard.write()`-এর সংক্ষিপ্ত নাম।
- `ui.alert` যে বোতামে ট্যাপ করা হয়েছে তার ইনডেক্স ফেরত দেয়। কপি করুন বোতামের ইনডেক্স ০। কোনো বোতাম না বেছে ডায়ালগ বন্ধ করলে `None` ফেরত দেয়।
- লেখার প্রথম ১২,০০০ অক্ষর নেওয়া হয়। মডেল একবারে সীমিত পরিমাণ লেখা পড়তে পারে। অতিরিক্ত লম্বা লেখা দিলে কল ব্যর্থ হয়।

<a id="in-node"></a>

## Node স্ক্রিপ্ট

`Scripts/summarize.mjs` নামে সেভ করুন।

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## স্ক্রিপ্ট চালান

কিছু লেখা কপি করে Cove-এ যান। তারপর চালানোর বোতামে ট্যাপ করুন বা টার্মিনালে টাইপ করুন।

```sh
python3 Scripts/summarize.py
```

অন্য অ্যাপ থেকে Cove-কে পেস্ট করতে দেওয়া হবে কি না, সিস্টেম জানতে চাইতে পারে। পেস্টের অনুমতি দিন।

## নির্দিষ্ট কাঠামোয় উত্তর

`ai.local.generate_object` (Node-এ `ai.local.generateObject`) JSON Schema অনুযায়ী সাজানো ডেটা ফেরত দেয়। যেমন, একটি বার্তা থেকে করণীয় কাজের তালিকা বের করতে পারেন।

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

উত্তর সব সময় ওই কাঠামোতেই আসে। প্রতিটি প্রপার্টির `description` মডেলকে নির্দেশনা দেয়।

## যেসব সমস্যা হতে পারে

- `capability-unavailable` — এখানে মডেলটি ব্যবহার করা যাচ্ছে না। `ai.local.getStatus()` কারণ জানায়।
- `needs-foreground` — ক্লিপবোর্ড পড়তে ও ডায়ালগ দেখাতে Cove স্ক্রিনে খোলা থাকতে হয়। তাই উইজেটের বোতাম বা ব্যাকগ্রাউন্ড শর্টকাট থেকে এই স্ক্রিপ্ট চলবে না। সে ক্ষেত্রে লেখাটি শর্টকাটের ইনপুট হিসেবে দিন এবং সারাংশটি নোটিফিকেশন হিসেবে পাঠান।
- `invalid-input` — প্রম্পট ও উত্তরের দৈর্ঘ্য মডেলের সীমা ছাড়িয়েছে, অথবা লেখার ভাষা মডেল সমর্থন করে না। সমর্থিত ভাষার তালিকা `status["languages"]`-এ পাবেন।

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## এরপর কী করতে পারেন

- Cove-এর উদাহরণগুলোর `cove-sdk` ফোল্ডারে সরাসরি চালানোর মতো দুটি স্ক্রিপ্ট পাবেন। `web_summary.mjs` ওয়েব পেজের সারাংশ দেয় বা মডেলটি কেন ব্যবহার করা যাচ্ছে না তা জানায়। `clipboard.mjs` কপি করা লেখা গুছিয়ে দেয়।
- [ai.translate.translate](../reference/ai.md#ai.translate.translate) দিয়ে সারাংশটি অফলাইনে অনুবাদ করুন।
- সারাংশটি শুনতে ব্যবহার করুন `cove.speak(text=summary)`।
- ওয়েব পেজের সারাংশ করতে দেখুন [ওয়েব পেজ Markdown হিসেবে সেভ করুন](save-web-page.md)।

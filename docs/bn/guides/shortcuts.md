# Shortcuts ও লিংক থেকে স্ক্রিপ্ট চালান

Cove-এর Shortcuts অ্যাকশন দিয়ে Cove না খুলেই Python, Node বা শেল স্ক্রিপ্ট চালাতে পারেন। `shortcuts.getInput` ও `shortcuts.setOutput` দিয়ে লেখা নেওয়া ও ফেরত দেওয়া যায়। `shortcuts.run` স্ক্রিপ্ট থেকে শর্টকাট চালায়, আর `cove://run` লিংক দিয়ে যেকোনো জায়গা থেকে স্ক্রিপ্ট শুরু করা যায়।

## Shortcuts-এ Cove-এর অ্যাকশন

| অ্যাকশন | কী করে |
| --- | --- |
| **Python কোড চালান** | Cove না খুলে আপনার লেখা কোড Cove Python-এ চালায়। আর্গুমেন্টগুলো `sys.argv[1:]`-এ যায়। কোড যা প্রিন্ট করে তা ফেরত দেয়। |
| **Python স্ক্রিপ্ট চালান** | Cove না খুলে তার ফোল্ডারের কোনো `.py` ফাইল চালায়, যেমন `Scripts/report.py`। আর্গুমেন্টগুলো `sys.argv[1:]`-এ যায়। |
| **শেল কমান্ড চালান** | Cove না খুলে তার Linux পরিবেশে Cove-এর ফোল্ডার থেকে কমান্ড চালায়। দেওয়া ইনপুট স্ট্যান্ডার্ড ইনপুটে যায়। Node (`node Scripts/tool.mjs`), Bash ও অন্যান্য ভাষার জন্য এটি ব্যবহার করুন। |
| **Cove-এ কমান্ড চালান** | Cove খুলে নতুন টার্মিনালে কমান্ড চালায়। সেখানেই আউটপুট দেখা যায়। |

সব অ্যাকশনই ব্যক্তিগত অটোমেশন ও Siri-এর সঙ্গে কাজ করে। প্রথম তিনটিতে ব্যর্থ হলে থামার অপশন চালু করা যায়। এতে স্ক্রিপ্ট ত্রুটি নিয়ে শেষ হলে শর্টকাট থেমে যায়।

## ইনপুট ও আউটপুট

`shortcuts.getInput()` এইবার শর্টকাট থেকে দেওয়া লেখা ফেরত দেয়, অর্থাৎ **শেল কমান্ড চালান** অ্যাকশনের ইনপুট। Shortcuts থেকে চালানো না হলে এটি `None` (Node-এ `null`) ফেরত দেয়। Python অ্যাকশনগুলোর জন্য আর্গুমেন্ট হিসেবে লেখা দিন এবং `sys.argv` থেকে পড়ুন।

অ্যাকশন সাধারণত স্ক্রিপ্টের প্রিন্ট করা সবকিছু ফেরত দেয়। `shortcuts.setOutput` দিয়ে ফেরত দেওয়ার মান ঠিক করতে পারেন। লেখা যেমন আছে তেমনই ফেরত আসে। তালিকা ও অবজেক্ট JSON টেক্সট হিসেবে আসে। Shortcuts থেকে শুরু না হলে মেথডটি false ফেরত দেয়।

**শেল কমান্ড চালান** অ্যাকশনের জন্য একটি Python স্ক্রিপ্ট। কমান্ড হিসেবে `python3 Scripts/words.py` এবং ইনপুট হিসেবে কিছু লেখা দিন।

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

শর্টকাটটি `{"words": 12, "characters": 64}` পায়। মানগুলো পড়তে ইনপুট থেকে ডিকশনারি নেওয়ার অ্যাকশন ব্যবহার করুন।

Node-এ একই কাজের কমান্ড `node Scripts/words.mjs`।

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

আর Bash-এ টার্মিনালের কমান্ড দিয়ে এভাবে করুন।

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## উইন্ডো ছাড়া কী কাজ করে

ওপরের অ্যাকশনগুলো, উইজেটের বোতাম এবং x-callback-url লিংক দিয়ে Cove বন্ধ রেখেই স্ক্রিপ্ট চালানো যায়। এভাবে চালালে নিচের নিয়মগুলো প্রযোজ্য।

- স্ক্রিনে কিছু দেখাতে হয় না এমন মেথডগুলো কাজ করে। এর মধ্যে নোটিফিকেশন, ক্যালেন্ডার, রিমাইন্ডার, পরিচিতি, ফাইল, Keychain, iCloud, `web.evaluate`, অন-ডিভাইস মডেল ও উইজেট আছে।
- স্ক্রিনে কিছু দেখায় বা Cove খোলা থাকা দরকার এমন মেথডগুলো `needs-foreground` দিয়ে ব্যর্থ হয়। এর মধ্যে `ui.*`, পিকার, ক্যামেরা, শেয়ার মেনু, ক্লিপবোর্ড পড়া, বর্তমান অবস্থান, হ্যাপটিকস ও `shortcuts.run` আছে।
- Cove খোলা থাকলেই অনুমতি চাওয়া হয়। স্ক্রিপ্টটি একবার Cove-এ চালিয়ে অনুমতির প্রশ্নগুলোর উত্তর দিন, তারপর অটোমেশনে যোগ করুন।
- ব্যাকগ্রাউন্ডে অ্যাপ কম মেমরি পায়। বড় NumPy অ্যারে বা Pandas টেবিল নিয়ে কাজ করা স্ক্রিপ্ট সিস্টেম থামিয়ে দিতে পারে। সেগুলোর জন্য **Cove-এ কমান্ড চালান** অ্যাকশনটি ব্যবহার করুন।

চালানোর আগে যাচাই করতে পারেন। উইন্ডো না থাকলে `cove.app.capabilities.get()["methods"]["ui.alert"]` থেকে `{"available": false, "reason": "needs-foreground"}` পাওয়া যায়।

## স্ক্রিপ্ট থেকে শর্টকাট চালান

`shortcuts.run` Shortcuts অ্যাপ খুলে হুবহু নাম মিলিয়ে আপনার একটি শর্টকাট চালায়। তারপর Cove-এ ফিরে এসে শর্টকাটের আউটপুট টেক্সট হিসেবে ফেরত দেয়। এর জন্য Cove স্ক্রিনে খোলা থাকতে হবে।

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

শর্টকাট কোনো আউটপুট না দিলে বা আপনি সেটি থামালে `None` (`null`) ফেরত আসে। Shortcuts থেকে ফেরত না এলে `timeout` সেকেন্ড পর (ডিফল্ট ৩০০) `timeout` ত্রুটি আসে। `shortcuts.open(name="Log Water")` শুধু শর্টকাটটি দেখায়।

## লিংক দিয়ে স্ক্রিপ্ট শুরু করুন

যেকোনো অ্যাপ, ওয়েব পেজ বা শর্টকাট (URL খোলার অ্যাকশন দিয়ে) Cove-এর ফোল্ডারে থাকা স্ক্রিপ্ট শুরু করতে পারে।

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` হলো Cove-এর ফোল্ডারের সাপেক্ষে আপেক্ষিক পাথ বা পূর্ণ পাথ। Python, Node (`.js`, `.mjs`, `.ts`), PHP, Ruby ও শেল স্ক্রিপ্ট চলে।
- প্রতিটি `arg` একটি করে আর্গুমেন্ট হয় (`sys.argv[1:]`, `process.argv.slice(2)`)।
- `input=` দিয়ে পাঠানো লেখা স্ক্রিপ্ট `cove.context["input"]`-এ পায়।
- Cove খুলে নতুন টার্মিনালে স্ক্রিপ্টটি চালায়। প্রথমবার Cove জিজ্ঞেস করে, চালাবেন, সব সময় অনুমতি দেবেন, নাকি বাতিল করবেন। যেকোনো ওয়েব পেজ এমন লিংক খুলতে পারে, তাই এভাবে শুধু বিশ্বস্ত স্ক্রিপ্ট চালানোর অনুমতি দিন।

টার্মিনাল না খুলে স্ক্রিপ্ট চালিয়ে তার আউটপুট পেতে x-callback-url ফরম্যাট ব্যবহার করুন।

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

স্ক্রিপ্ট স্ট্যাটাস ০ দিয়ে শেষ হলে Cove `result=<what it printed>` সহ `x-success` খোলে। অন্যথায় `errorMessage` ও `errorCode` সহ `x-error` খোলে।

## স্ক্রিপ্টটি কোথা থেকে শুরু হয়েছে

`cove.context` (Python) ও `context` (Node) স্ক্রিপ্টকে জানায় কীভাবে সেটি শুরু হয়েছে। নিজে চালালে বা Shortcuts অ্যাকশন থেকে চালালে এগুলোর মান `{}` হয়। Shortcuts অ্যাকশনে `shortcuts.getInput()` ব্যবহার করুন।

| `source` | যা থেকে শুরু হয়েছে | কনটেক্সটে আরও যা থাকে |
| --- | --- | --- |
| `link` | একটি `cove://run` লিংক | `url`, `input` |
| `x-callback-url` | একটি `cove://x-callback-url/run` লিংক | `url`, `input` |
| `notification` | `run` দিয়ে পাঠানো নোটিফিকেশনে ট্যাপ | `notification`: `{id, action}` (`open` বা বোতামের আইডি) |
| `widget` | উইজেটের বোতাম বা রিফ্রেশ স্ক্রিপ্ট | `widget` (উইজেটের আইডি), `action` (`button` বা `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

কনটেক্সট `COVE_CONTEXT` এনভায়রনমেন্ট ভেরিয়েবলে JSON হিসেবে থাকে। তাই শেল স্ক্রিপ্ট ও অন্য ভাষা থেকেও এটি পড়া যায়।

## যেসব সমস্যা হতে পারে

- অ্যাকশন কোনো ফল ফেরত দেয় না। স্ক্রিপ্ট কিছু প্রিন্ট করেনি এবং `setOutput`-ও কল করেনি। কী হয়েছে দেখতে Cove-এর সাম্প্রতিক রান দেখুন। এটি উইজেট হিসেবেও পাওয়া যায়।
- `needs-foreground` — স্ক্রিপ্ট এমন মেথড ব্যবহার করেছে যার জন্য Cove স্ক্রিনে খোলা থাকতে হয়। ওপরের তালিকাটি দেখুন।
- `permission-denied` — অনুমতি দেওয়া হয়নি। Settings › Apps › Cove-এ সেটি চালু করুন।
- লিংকে কিছু হয় না। Cove-এর ফোল্ডারে `script` পাথে ফাইলটি নেই, অথবা আপনি বাতিল করেছেন।

## এরপর কী করতে পারেন

- Cove-এর উদাহরণগুলোর `cove-sdk` ফোল্ডারে সরাসরি চালানোর মতো স্ক্রিপ্ট পাবেন। `shortcuts_io.sh` শেল কমান্ড চালানোর অ্যাকশনে ইনপুট ও আউটপুট দেখায়। `run_from_link.py` দেখায় কীভাবে `cove://run` লিংক ও Spotlight আইটেম দিয়ে স্ক্রিপ্ট শুরু হয়, আর তখন `cove.context` কী জানায়।
- [সকালের এক নোটিফিকেশনে সারা দিনের সূচি](morning-agenda.md) অটোমেশন থেকে প্রতিদিন সকালে চলে।
- [ওয়েব পেজ Markdown হিসেবে সেভ করুন](save-web-page.md) Safari-এর শেয়ার মেনু থেকে শর্টকাট দিয়ে চলে।
- অনুমতি, ব্যাকগ্রাউন্ড ও ত্রুটি সম্পর্কে বিস্তারিত জানতে পড়ুন [মূল ধারণা](../concepts.md)।

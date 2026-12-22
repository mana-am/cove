# শুরু করা

আপনার প্রথম Cove SDK স্ক্রিপ্ট তৈরি করতে মাত্র কয়েক মিনিট সময় লাগে: এটি একটি নোটিফিকেশন পাঠায় এবং জোরে হ্যালো বলে। আপনার শুধু Cove প্রয়োজন, আর কিছুই নয়: `cove` মডিউলটি (Cove-এর যে অংশের সাথে আপনার স্ক্রিপ্ট কথা বলে) আগে থেকেই বিল্ট-ইন আছে, তাই কিছুই ইনস্টল করতে হবে না।

## Python

Cove-এ খোলা যেকোনো ফোল্ডারে `hello.py` নামে একটি ফাইল তৈরি করুন:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

এডিটরের উপরের ডানদিকে ▶ (Run) চাপুন, অথবা Cove-এর টার্মিনালে `python3 hello.py` টাইপ করুন। প্রথমবার, iOS জিজ্ঞাসা করবে Cove নোটিফিকেশন পাঠাতে পারবে কিনা: Allow-তে ট্যাপ করুন। এরপর নোটিফিকেশনটি দেখা যাবে এবং আপনার ডিভাইস "Hello from Cove" বলবে।

Python-এ প্রতিটি কল শেষ না হওয়া পর্যন্ত অপেক্ষা করে এবং ফলাফল ফিরিয়ে দেয়। নামগুলোতে আন্ডারস্কোর ব্যবহার করা হয়, এবং প্রতিটি প্যারামিটারের (কলকে আপনি যে মান দেন) একটি নাম থাকে: `title="..."`।

### Cove Python এবং Linux Python

Cove-এ দুটি Python এনভায়রনমেন্ট রয়েছে, এবং `cove` মডিউলটি উভয় ক্ষেত্রেই কাজ করে:

- **Cove Python (`python3`, `pip`, ▶ Run বোতাম, নোটবুক এবং শর্টকাট)**: অ্যাপের ভেতরে নেটিভভাবে চলা Python 3.14। এটি মিলিসেকেন্ডে শুরু হয়, NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` এবং `apple_fm_sdk` আগে থেকেই বিল্ট-ইন থাকায় অফলাইনে কাজ করে এবং `pip install` দিয়ে pure-Python প্যাকেজ ইনস্টল করতে দেয়।
- **Linux Python (`python3-linux`, `pip-linux`, বা `COVE_PYTHON_DISABLE=1`)**: Cove-এর টার্মিনাল এনভায়রনমেন্টের ভেতরের সম্পূর্ণ Linux Python। যখন কোনো প্যাকেজের নেটিভ C/Rust কম্পাইলেশন বা Linux সিস্টেম লাইব্রেরির প্রয়োজন হয়, অথবা Cove-এর ফোল্ডারের বাইরের ফাইল নিয়ে কাজ করার সময় এটি ব্যবহার করুন।

## JavaScript এবং TypeScript

`hello.mjs` নামে একটি ফাইল তৈরি করুন:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (Run) চাপুন, অথবা টার্মিনালে `node hello.mjs` টাইপ করুন। Node-এ প্রতিটি কল একটি Promise রিটার্ন করে: এটি JavaScript-এর "উত্তরটি একটু পরে আসবে" বলার উপায়। ফলাফলের জন্য অপেক্ষা করতে কলের সামনে `await` লিখুন। প্যারামিটারগুলো একটি অবজেক্ট হিসেবে থাকে, `{ title: '...' }`। `.mjs` এক্সটেনশনটি আপনাকে ফাইলের শুরুতেই `await` ব্যবহার করতে দেয়। `.js` ফাইলে, একটি `async` ফাংশনের ভেতরে `const { notify } = require('cove')` ব্যবহার করুন। TypeScript পছন্দ করেন? ফাইলটির নাম দিন `hello.ts`: Cove এটি যেমন আছে তেমনই চালায়, এবং এডিটর প্রতিটি মেথডের টাইপ জানে।

## টার্মিনাল

Cove-এর টার্মিনালে থাকা যেকোনো প্রোগ্রাম `cove call` ব্যবহার করে SDK ব্যবহার করতে পারে, তাই এটি Bash, PHP, Ruby এবং Linux প্রোগ্রাম থেকেও কাজ করে:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` মেথডের পুরো নাম এবং এর প্যারামিটারগুলো JSON হিসেবে (টেক্সট হিসেবে লেখা ডেটা, যেমন `{"text":"Hi"}`) নেয় এবং ফলাফল JSON হিসেবে প্রিন্ট করে। যখন কোনো ফলাফল থাকে না (`null`, যেমন Cancel করার পর), তখন এটি কিছু প্রিন্ট করে না। `cove methods` প্রতিটি মেথড এবং সেটি এখন ব্যবহার করা যাবে কিনা তার তালিকা দেখায়।

## প্রশ্ন করুন

ডায়ালগগুলোও একইভাবে কাজ করে। এই স্ক্রিপ্টটি আপনার নাম জিজ্ঞাসা করে এবং আপনাকে অভিবাদন জানায়:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

আপনি যখন Cancel-এ ট্যাপ করেন, তখন কলটি Python-এ `None` এবং Node-এ `null` রিটার্ন করে। এটি কোনো এরর নয়।

## যখন কোনো সমস্যা হয়

কোনো কল কাজ না করলে একটি কোডসহ এরর দেখায় যা কারণটি বলে দেয়:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

সবচেয়ে সাধারণ কোডগুলো হলো: `permission-denied` (আপনি কোনো অনুমতির ক্ষেত্রে না বলেছেন; Settings › Apps › Cove-এ গিয়ে এটি পরিবর্তন করুন) এবং `needs-foreground` (মেথডটি স্ক্রিনে কিছু দেখায়, তাই Cove খোলা থাকতে হবে)। প্রতিটি কোড, সহজ ভাষায় এবং কী করতে হবে তা জানতে দেখুন: [যখন কোনো সমস্যা হয়](troubleshooting.md)।

## চালানোর জন্য প্রস্তুত উদাহরণ

Cove-এ SDK-এর প্রতিটি অংশের জন্য ছোট উদাহরণ স্ক্রিপ্ট দেওয়া আছে। Cove-এ **File › Open Examples** বেছে নিন (অথবা Cove-এর আইকন স্পর্শ করে ধরে রাখুন এবং **Examples & Courses** বেছে নিন), `cove-sdk` ফোল্ডারটি খুলুন, একটি ফাইল খুলুন এবং ▶ চাপুন। [উদাহরণসমূহ](examples.md)-এ সবগুলোর তালিকা আছে, যেখানে প্রতিটি কী করে এবং কোন অনুমতি চাইতে পারে তা উল্লেখ রয়েছে।

- `hello_device.py`: উপরের স্ক্রিপ্টগুলো একটি ফাইলে: ডিভাইসের তথ্য, অনুভব করার মতো একটি ট্যাপ, জোরে বলা একটি বাক্য।
- `dialogs.py`: টেক্সট ফিল্ড, তালিকা, তারিখ, অ্যালার্ট এবং ব্যানার।
- `notifications.py`: বোতামসহ একটি নোটিফিকেশন, যাতে ট্যাপ করলে স্ক্রিপ্টটি আবার চলে।
- `device_status.sh`: `cove call` এবং `jq` ব্যবহার করে bash থেকে একই কাজ।

ডিভাইসে নেই এমন কোনো ফিচার (সিমুলেটরে ক্যামেরা থাকে না) প্রতিটি উদাহরণ একটি ছোট মেসেজের মাধ্যমে সামলে নেয়, তাই আপনি সবগুলোই চালাতে পারবেন।

## পরবর্তী ধাপ

- একটি হোম স্ক্রিন উইজেট তৈরি করুন: [ওয়াটার উইজেট](guides/water-widget.md)।
- প্রতিদিন সকালে আজকের ইভেন্টগুলো পান: [সকালের এজেন্ডা](guides/morning-agenda.md)।
- শর্টকাট বা Siri থেকে একটি স্ক্রিপ্ট চালান: [শর্টকাট](guides/shortcuts.md)।
- Apple-এর নিজস্ব Python প্যাকেজ দিয়ে Apple-এর অন-ডিভাইস মডেলের সাথে কথা বলুন, Mac-এর মতোই একই কোড: [Apple-এর Python প্যাকেজ (apple_fm_sdk)](apple-foundation-models.md)।
- একটি AI অ্যাসিস্ট্যান্টকে আপনার জন্য স্ক্রিপ্ট লিখতে দিন: Command Palette থেকে **Cove SDK: Add Instructions for AI to This Project** চালান, অথবা দেখুন [AI অ্যাসিস্ট্যান্টের সাথে ব্যবহার](ai-assistants.md)।
- Cove থেকে এই ডকুমেন্টেশন খুলুন: Command Palette বা Help মেনু থেকে **Cove SDK: Open Documentation** চালান। এটি ওয়েবসাইটে আপনার ভাষায় খোলে, অথবা অফলাইনে থাকলে Cove-এর ভেতরে থাকা ইংরেজি কপিটি খোলে।
- প্রতিটি মেথড দেখুন: [রেফারেন্স](reference/index.md)।

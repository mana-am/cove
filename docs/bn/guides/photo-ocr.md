# ছবি থেকে লেখা কপি করুন

`media.photoPicker.pickSingle` দিয়ে ছবি বেছে নিন। `media.scan.text` ডিভাইসেই ছবির লেখা পড়ে। দশ লাইনের স্ক্রিপ্টেই কোনো পৃষ্ঠা, সাইনবোর্ড বা রসিদের ছবি থেকে লেখা কপি করতে পারবেন।

## যা তৈরি করবেন

স্ক্রিপ্ট চালিয়ে ছবি বেছে নিলে ছবির লেখা আউটপুটে দেখা যাবে এবং ক্লিপবোর্ডে কপি হবে।

## যা লাগবে

- iPhone বা iPad-এ Cove স্ক্রিনে খোলা রাখুন (ছবি বাছাইয়ের জন্য একটি উইন্ডো খোলে)।
- অনুমতি লাগে না। সিস্টেমের ছবি বাছাইয়ের উইন্ডো শুধু আপনার বেছে নেওয়া ছবিটিই শেয়ার করে। ডিভাইসেই লেখা পড়া হয়, তাই নেটওয়ার্কও লাগে না।

<a id="in-python"></a>

## Python স্ক্রিপ্ট

`Scripts/photo_text.py` নামে সেভ করুন।

```python
import sys

import cove

photo = cove.media.photo_picker.pick_single(type="image")
if photo is None:
    sys.exit("No photo picked.")

result = cove.media.scan.text(path=photo["path"])
if not result["text"]:
    sys.exit("No text found in the photo.")

print(result["text"])
cove.copy(text=result["text"])
cove.ui.toast(text=f"Copied {len(result['lines'])} lines", style="success")
```

- `pick_single` ছবিটি `~/Cove SDK/Photos`-এ কপি করে এবং `{path, type, width, height, ...}` ফেরত দেয়। বাতিল করলে `None` ফেরত দেয়।
- `scan.text` ফেরত দেয় `{text, lines}`। প্রতিটি লাইনে থাকে `text`, `confidence` (০ থেকে ১) ও `box`। ছবির ওপরের বাঁ কোণ থেকে আপেক্ষিক ভগ্নাংশে অবস্থান জানায় `box`।
- ছবি প্রায়ই HEIC ফরম্যাটে থাকে। `scan.text` HEIC, JPEG ও PNG পড়তে পারে।

<a id="in-node"></a>

## Node স্ক্রিপ্ট

`Scripts/photo-text.mjs` নামে সেভ করুন।

```js
import { data, media, ui } from 'cove';

const photo = await media.photoPicker.pickSingle({ type: 'image' });
if (!photo) {
  console.error('No photo picked.');
  process.exit(1);
}

const result = await media.scan.text({ path: photo.path });
if (!result.text) {
  console.error('No text found in the photo.');
  process.exit(1);
}

console.log(result.text);
await data.clipboard.write({ text: result.text });
await ui.toast({ text: `Copied ${result.lines.length} lines`, style: 'success' });
```

## স্ক্রিপ্ট চালান

স্ক্রিপ্ট এডিটরে Run-এ ট্যাপ করুন অথবা টার্মিনালে লিখুন:

```sh
python3 Scripts/photo_text.py
```

ছবি আগে থেকেই Cove-এর ফোল্ডারে থাকলে টার্মিনাল থেকেও কাজটি করতে পারেন:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

পুরো পাথ দিন, অথবা Cove-এর ফোল্ডারের (Files অ্যাপে On My iPhone › Cove) সাপেক্ষে পাথ দিন।

## আরও ভালো ফল পেতে

- ভাষাগুলো জানা থাকলে পছন্দের ক্রমে দিন: `languages=["en-US", "zh-Hans"]`। কিছু না দিলে ভাষা আপনা থেকেই শনাক্ত হয়।
- বড়, স্পষ্ট লেখার জন্য `level="fast"` দ্রুত কাজ করে। ছোট ছাপার জন্য ডিফল্ট `accurate` ভালো।
- মডেল যেসব লাইন নিয়ে যথেষ্ট নিশ্চিত, শুধু সেগুলো রাখুন: `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`।

## ছবি পাওয়ার আরও উপায়

- একসঙ্গে একাধিক ছবি বাছতে `cove.media.photo_picker.pick(limit=0)` ব্যবহার করুন। এটি একটি তালিকা ফেরত দেয় (০ মানে কোনো সীমা নেই)।
- নতুন ছবি তুলতে `cove.media.camera.take_photo()` ব্যবহার করুন। প্রথমবার ক্যামেরার অনুমতি চাইবে।
- নথি স্ক্যান করতে `cove.media.scan.document()` ব্যবহার করুন। এটি সিস্টেমের নথি স্ক্যানার খুলে প্রতিটি পৃষ্ঠা সোজা করে এবং পৃষ্ঠার ছবির পাথগুলো ক্রম অনুযায়ী ফেরত দেয়। প্রতিটি পাথ `scan.text`-এ দিন।
- সর্বশেষ স্ক্রিনশট পেতে `cove.media.photo_library.get_latest(limit=1)` ব্যবহার করুন। এটি বাছাইয়ের উইন্ডো ছাড়াই সাম্প্রতিক ছবি ও স্ক্রিনশট ফেরত দেয়। পুরো ফটো লাইব্রেরির অ্যাক্সেস লাগে, তাই প্রথমবার সিস্টেম অনুমতি চায়।
- QR কোড ও বারকোড পড়তে `cove.media.scan.barcode_in_image(path=...)` ব্যবহার করুন।

## কী সমস্যা হতে পারে

- `needs-foreground`: ছবি বাছাই করতে Cove স্ক্রিনে খোলা থাকা দরকার। ব্যাকগ্রাউন্ডে চলা শর্টকাট থেকে সরাসরি ফাইল দিন এবং শুধু `scan.text` কল করুন। এর জন্য উইন্ডো লাগে না।
- `invalid-input`: পাথটি কোনো ফাইল নির্দেশ করছে না। পুরো পাথ দিন, অথবা Cove-এর ফোল্ডারের সাপেক্ষে পাথ দিন।
- `permission-denied`: ক্যামেরা, নথি স্ক্যানার বা `photo_library.get_latest`-এর অ্যাক্সেস বন্ধ থাকলেই এই ত্রুটি আসে। Settings › Apps › Cove থেকে চালু করুন।

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## এরপর কী করবেন

- সরাসরি চালানোর মতো সংস্করণ পাবেন Cove-এর Examples-এর `cove-sdk` ফোল্ডারে, `photo_text.py` নামে। একই ফোল্ডারের `camera_and_photos.py` ছবি তোলে, Photos-এ ছবি সেভ করে এবং সর্বশেষ স্ক্রিনশট খুঁজে বের করে।
- লেখার সারাংশ তৈরি বা অনুবাদ করুন: [ক্লিপবোর্ডের লেখার সারাংশ তৈরি করুন](summarize-clipboard.md) ও [ai.translate.translate](../reference/ai.md#ai.translate.translate)।
- ফলাফল রিমাইন্ডার হিসেবে সেভ করুন: [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder)।
- স্ক্যান করার সব মেথড দেখুন: [মিডিয়া রেফারেন্স](../reference/media.md#media.scan.text)।

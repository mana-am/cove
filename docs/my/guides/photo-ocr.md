# ဓာတ်ပုံထဲက စာကို ကူးယူပါ

`media.photoPicker.pickSingle` နဲ့ ဓာတ်ပုံရွေးနိုင်ပြီး `media.scan.text` က ပုံထဲကစာကို စက်ပေါ်မှာပဲ ဖတ်ပေးပါတယ်။ စာမျက်နှာ၊ ဆိုင်းဘုတ်၊ ပြေစာတို့ရဲ့ ဓာတ်ပုံကို ကူးယူနိုင်တဲ့စာသားအဖြစ် ပြောင်းဖို့ script ဆယ်ကြောင်းလောက်ပဲ လိုပါတယ်။

## ဘာလုပ်နိုင်မလဲ

Script ကို run ပြီး ဓာတ်ပုံတစ်ပုံရွေးပါ။ ပုံထဲကစာကို output မှာ ပြပေးပြီး ကလစ်ဘုတ်ထဲ ကူးထည့်ပေးပါလိမ့်မယ်။

## လိုအပ်တာတွေ

- iPhone သို့မဟုတ် iPad မျက်နှာပြင်ပေါ်မှာ Cove ကို ဖွင့်ထားပါ။ ဓာတ်ပုံရွေးချယ်တဲ့ ဝင်းဒိုး ပေါ်လာပါမယ်။
- စနစ်ရဲ့ ဓာတ်ပုံရွေးချယ်မှုက သင်ရွေးတဲ့ပုံကိုပဲ မျှဝေလို့ သီးသန့်ခွင့်ပြုချက် မလိုပါ။ စာသားကို စက်ပေါ်မှာ ဖတ်တာကြောင့် ကွန်ရက်လည်း မလိုပါ။

<a id="in-python"></a>

## Python နဲ့ ရေးထားတဲ့ script

`Scripts/photo_text.py` အဖြစ် သိမ်းပါ။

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

- `pick_single` က ဓာတ်ပုံကို `~/Cove SDK/Photos` ထဲ ကူးပြီး `{path, type, width, height, ...}` ကို ပြန်ပေးပါတယ်။ ပယ်ဖျက်ရင် `None` ပြန်ပေးပါတယ်။
- `scan.text` က `{text, lines}` ကို ပြန်ပေးပါတယ်။ စာကြောင်းတိုင်းမှာ `text`၊ `confidence` (၀ မှ ၁ အထိ) နဲ့ ပုံရဲ့ ဘယ်ဘက်အပေါ်ထောင့်ကနေ အချိုးနဲ့ တိုင်းထားတဲ့ နေရာ `box` ပါပါတယ်။
- ဓာတ်ပုံအများစုက HEIC ဖြစ်တတ်ပါတယ်။ `scan.text` က HEIC၊ JPEG နဲ့ PNG ကို ဖတ်နိုင်ပါတယ်။

<a id="in-node"></a>

## Node နဲ့ ရေးထားတဲ့ script

`Scripts/photo-text.mjs` အဖြစ် သိမ်းပါ။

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

## Script ကို run ပါ

Script ကို ဖွင့်ထားတဲ့ editor မှာ Run ကို နှိပ်ပါ၊ ဒါမှမဟုတ် terminal မှာ အောက်ပါ command ကို ရိုက်ပါ။

```sh
python3 Scripts/photo_text.py
```

Cove ဖိုလ်ဒါထဲ ရှိပြီးသားပုံကိုလည်း terminal ကနေ အသုံးပြုနိုင်ပါတယ်။

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

ဖိုင်လမ်းကြောင်းအပြည့်အစုံ ဒါမှမဟုတ် Cove ဖိုလ်ဒါ (Files အက်ပ်ထဲက On My iPhone › Cove) ကို အခြေခံတဲ့ ဖိုင်လမ်းကြောင်းကို သုံးနိုင်ပါတယ်။

## ပိုကောင်းတဲ့ ရလဒ်ရဖို့

- ဘာသာစကားတွေ သိထားရင် ဦးစားပေး အစဉ်လိုက် `languages=["en-US", "zh-Hans"]` လို့ သတ်မှတ်ပါ။ မသတ်မှတ်ရင် အလိုအလျောက် ရှာဖွေပါတယ်။
- ကြီးပြီး ရှင်းတဲ့စာအတွက် `level="fast"` က ပိုမြန်ပါတယ်။ စာသေးသေးအတွက် မူလသတ်မှတ်ချက် `accurate` က ပိုသင့်တော်ပါတယ်။
- မော်ဒယ်က ယုံကြည်စိတ်ချရတယ်လို့ သတ်မှတ်ထားတဲ့ စာကြောင်းတွေကိုပဲ ရွေးသိမ်းနိုင်ပါတယ်။ `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]` ကို သုံးပါ။

## ပုံရယူနိုင်တဲ့ တခြားနည်းတွေ

- ဓာတ်ပုံအများကြီး တစ်ခါတည်းရွေးဖို့ `cove.media.photo_picker.pick(limit=0)` ကို သုံးပါ။ ရွေးထားတဲ့ပုံတွေကို စာရင်းအဖြစ် ပြန်ပေးပါတယ် (၀ ဆိုရင် အရေအတွက် အကန့်အသတ် မရှိပါ)။
- ဓာတ်ပုံအသစ်ရိုက်ဖို့ `cove.media.camera.take_photo()` ကို သုံးပါ။ ပထမဆုံးအကြိမ်မှာ ကင်မရာ အသုံးပြုခွင့် တောင်းပါမယ်။
- စာရွက်စာတမ်း စကင်ဖတ်ဖို့ `cove.media.scan.document()` ကို သုံးပါ။ စနစ်ရဲ့ စာရွက်စာတမ်းစကင်နာကို ဖွင့်ပြီး စာမျက်နှာတစ်ခုချင်းကို တည့်အောင်ညှိပေးပါတယ်။ ပြန်ရလာတဲ့ စာမျက်နှာပုံတွေရဲ့ ဖိုင်လမ်းကြောင်းတွေကို အစဉ်လိုက် `scan.text` ဆီ ပေးပါ။
- နောက်ဆုံးဖန်သားပြင်ဓာတ်ပုံကို ရယူဖို့ `cove.media.photo_library.get_latest(limit=1)` ကို သုံးပါ။ ဓာတ်ပုံရွေးစရာမလိုဘဲ နောက်ဆုံးရိုက်ထားတဲ့ ဓာတ်ပုံနဲ့ ဖန်သားပြင်ဓာတ်ပုံတွေကို ပြန်ပေးပါတယ်။ ဓာတ်ပုံစုစည်းမှု တစ်ခုလုံးကို ဝင်သုံးခွင့်လိုလို့ ပထမဆုံးအကြိမ်မှာ စနစ်က ခွင့်တောင်းပါမယ်။
- ပုံထဲက QR ကုဒ်နဲ့ ဘားကုဒ်တွေကို `cove.media.scan.barcode_in_image(path=...)` နဲ့ ဖတ်နိုင်ပါတယ်။

## ကြုံနိုင်တဲ့ ပြဿနာတွေ

- `needs-foreground` ဖြစ်ရင် ဓာတ်ပုံရွေးဖို့ Cove ကို မျက်နှာပြင်ပေါ် ဖွင့်ထားရပါမယ်။ နောက်ကွယ်မှာ run နေတဲ့ shortcut ကနေဆို ဖိုင်တစ်ခုကို ပေးပြီး ဝင်းဒိုးမလိုတဲ့ `scan.text` တစ်ခုတည်းကို ခေါ်ပါ။
- `invalid-input` ဆိုရင် လမ်းကြောင်းက ဖိုင်တစ်ခုကို ညွှန်းမထားပါ။ လမ်းကြောင်းအပြည့်အစုံ ဒါမှမဟုတ် Cove ဖိုလ်ဒါကို အခြေခံတဲ့ လမ်းကြောင်းကို သုံးပါ။
- ကင်မရာ၊ စာရွက်စာတမ်းစကင်နာ ဒါမှမဟုတ် `photo_library.get_latest` အတွက် အသုံးပြုခွင့် ပိတ်ထားရင် `permission-denied` ဖြစ်ပါတယ်။ Settings › Apps › Cove မှာ ပြန်ဖွင့်ပါ။

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## ဆက်လုပ်နိုင်တာတွေ

- အသင့် run နိုင်တဲ့ `photo_text.py` ကို Cove ရဲ့ နမူနာများထဲက `cove-sdk` ဖိုလ်ဒါမှာ ရှာနိုင်ပါတယ်။ အဲဒီမှာပဲ ရှိတဲ့ `camera_and_photos.py` က ဓာတ်ပုံရိုက်တာ၊ ပုံကို Photos ထဲ သိမ်းတာနဲ့ နောက်ဆုံးဖန်သားပြင်ဓာတ်ပုံ ရှာတာတို့ကို လုပ်ပေးပါတယ်။
- စာသားကို အနှစ်ချုပ်ဖို့ သို့မဟုတ် ဘာသာပြန်ဖို့ [ကလစ်ဘုတ်ထဲက စာကို အနှစ်ချုပ်ပါ](summarize-clipboard.md) နဲ့ [ai.translate.translate](../reference/ai.md#ai.translate.translate) ကို ကြည့်ပါ။
- ရလဒ်ကို သတိပေးချက်အဖြစ် သိမ်းဖို့ [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder) ကို သုံးပါ။
- စကင်ဖတ်နိုင်တဲ့ method အားလုံးကို [မီဒီယာ ကိုးကားချက်](../reference/media.md#media.scan.text) မှာ ကြည့်ပါ။

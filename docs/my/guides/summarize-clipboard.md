# စက်တွင်းမော်ဒယ်နဲ့ ကလစ်ဘုတ်ထဲက စာကို အနှစ်ချုပ်ပါ

`ai.local.generate` က Apple ရဲ့ စက်တွင်းမော်ဒယ်နဲ့ သင်မေးတာကို ဖြေပါတယ်။ Script တစ်ခုနဲ့ ကူးထားတဲ့စာကို ဖတ်ပြီး အနှစ်ချုပ်ကို ကလစ်ဘုတ်ထဲ ပြန်ထည့်နိုင်ပါတယ်။ အားလုံးကို စက်ပေါ်မှာပဲ လုပ်ပြီး အင်တာနက် မလိုပါဘူး။

## ဘာလုပ်မှာလဲ

ဆောင်းပါး ဒါမှမဟုတ် မက်ဆေ့ချ်ရှည်တစ်ခုကို ကူးပြီး script ကို ဖွင့်ပါ။ ပေါ်လာတဲ့ အကွက်မှာ သုံးကြောင်းစာ အနှစ်ချုပ်ကို မြင်ရပါမယ်။ Copy ကို နှိပ်ရင် ကလစ်ဘုတ်ထဲက စာကို အနှစ်ချုပ်နဲ့ အစားထိုးပေးပါတယ်။

## လိုအပ်တာတွေ

- iOS သို့မဟုတ် iPadOS 26 နှင့်အထက်၊ Apple Intelligence သုံးလို့ရတဲ့ စက်တစ်ခုနဲ့ Settings မှာ Apple Intelligence ဖွင့်ထားဖို့ လိုပါတယ်။
- ကလစ်ဘုတ်ကို ဖတ်ဖို့နဲ့ အကြောင်းကြားအကွက် ပြဖို့ Cove ကို ဖွင့်ထားပါ။
- အင်တာနက်နဲ့ API key မလိုပါဘူး။ အချက်အလက်အားလုံး စက်ထဲမှာပဲ ရှိနေပါတယ်။

မော်ဒယ်က သေးငယ်ပြီး အနှစ်ချုပ်တာ၊ ပြန်ရေးတာနဲ့ စာထဲက အသေးစိတ်အချက်တွေ ထုတ်ယူတာမှာ ကောင်းပါတယ်။ ပြင်ပအချက်အလက်တွေကို သိဖို့လိုတဲ့ မေးခွန်းတွေအတွက်တော့ အားမကိုးသင့်ပါဘူး။

## မော်ဒယ် သုံးလို့ရမရ စစ်ပါ

```python
import cove

print(cove.ai.local.get_status())
```

သုံးလို့ရရင် `available` က true ဖြစ်ပါတယ်။ သုံးလို့မရရင် `reason` မှာ အကြောင်းရင်းကို ပြပါတယ်။ `os` ဆိုတာ စနစ်ဗားရှင်း 26 မတိုင်ခင်က ဖြစ်ပြီး `device` ဆိုတာ စက်နဲ့ သက်ဆိုင်ပါတယ်။ `detail` မှာ `appleIntelligenceNotEnabled` ဒါမှမဟုတ် `modelNotReady` (ဒေါင်းလုဒ်လုပ်နေဆဲ) လို အသေးစိတ်အကြောင်းရင်း ပါပါတယ်။ `message` က ပြသနိုင်တဲ့ စာကြောင်းတစ်ကြောင်းပါ။

<a id="in-python"></a>

## Python script

`Scripts/summarize.py` အဖြစ် သိမ်းပါ။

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

- `cove.paste()` နဲ့ `cove.copy()` က `cove.data.clipboard.read()` နဲ့ `cove.data.clipboard.write()` တို့ရဲ့ အတိုကောက်နာမည်တွေပါ။
- `ui.alert` က နှိပ်လိုက်တဲ့ ခလုတ်ရဲ့ အစဉ်နံပါတ်ကို ပြန်ပေးပါတယ်။ 0 က Copy ပါ။ ခလုတ်မရွေးဘဲ အကွက်ပိတ်လိုက်ရင် `None` ပြန်ပေးပါတယ်။
- စာသားကို အက္ခရာ 12,000 အထိပဲ ယူပါတယ်။ မော်ဒယ်က တစ်ကြိမ်မှာ ဖတ်နိုင်တဲ့ ပမာဏ အကန့်အသတ်ရှိလို့ အရမ်းရှည်တဲ့ စာသားဆိုရင် အမှားတက်ပါတယ်။

<a id="in-node"></a>

## Node script

`Scripts/summarize.mjs` အဖြစ် သိမ်းပါ။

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

## စမ်းသုံးပါ

စာသားတစ်ခုကို ကူးပြီး Cove ကို ပြောင်းဖွင့်ပါ။ Run ကို နှိပ်ပါ၊ ဒါမှမဟုတ် terminal မှာ ဒီလို ရိုက်ပါ။

```sh
python3 Scripts/summarize.py
```

တခြားအက်ပ်ကနေ ကူးထားတာကို Cove မှာ ထည့်ခွင့်ပြုမလားလို့ စနစ်က မေးနိုင်ပါတယ်။ Allow Paste ကို နှိပ်ပါ။

## ပုံစံသတ်မှတ်ထားတဲ့ အဖြေများ

`ai.local.generate_object` (Node မှာ `ai.local.generateObject`) က JSON Schema မှာ သတ်မှတ်ထားတဲ့ ပုံစံအတိုင်း ဒေတာ ပြန်ပေးပါတယ်။ ဥပမာ မက်ဆေ့ချ်တစ်ခုထဲက လုပ်စရာတွေကို ဒီလို ထုတ်ယူနိုင်ပါတယ်။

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

အဖြေကို သတ်မှတ်ထားတဲ့ ပုံစံအတိုင်း အမြဲရပါတယ်။ Property တစ်ခုစီရဲ့ `description` က မော်ဒယ်ကို လမ်းညွှန်ပါတယ်။

## ပြဿနာဖြစ်ရင်

- `capability-unavailable` ဆိုရင် ဒီစက်မှာ မော်ဒယ်ကို သုံးလို့မရပါဘူး။ အကြောင်းရင်းကို `ai.local.getStatus()` နဲ့ စစ်ပါ။
- `needs-foreground` ဆိုရင် Cove ကို မျက်နှာပြင်ပေါ်မှာ ဖွင့်ထားဖို့ လိုပါတယ်။ ကလစ်ဘုတ်နဲ့ အကြောင်းကြားအကွက်ကို သုံးထားလို့ ဒီ script ကို ဝစ်ဂျက်ခလုတ်ကနေဖြစ်စေ၊ နောက်ကွယ်မှာ လုပ်ဆောင်တဲ့ shortcut ကနေဖြစ်စေ ဖွင့်လို့မရပါဘူး။ စာသားကို shortcut ရဲ့ input အဖြစ်ပေးပြီး အနှစ်ချုပ်ကို အသိပေးချက်နဲ့ ပို့နိုင်ပါတယ်။
- `invalid-input` ဆိုရင် မေးထားတဲ့စာနဲ့ အဖြေက မော်ဒယ်အတွက် ရှည်လွန်းတာ ဒါမှမဟုတ် စာသားရဲ့ ဘာသာစကားကို မော်ဒယ်က မပံ့ပိုးတာ ဖြစ်နိုင်ပါတယ် (ပံ့ပိုးတဲ့ ဘာသာစကားတွေကို `status["languages"]` မှာ ကြည့်ပါ)။

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## ဆက်လုပ်နိုင်တာတွေ

- Cove ရဲ့ Examples ထဲက `cove-sdk` ဖိုဒါမှာ အသင့်သုံးနိုင်တဲ့ `web_summary.mjs` (ဝဘ်စာမျက်နှာကို အနှစ်ချုပ်တာ၊ မော်ဒယ်သုံးလို့မရရင် အကြောင်းရင်းပြတာ) နဲ့ `clipboard.mjs` (ကူးထားတဲ့ စာသားကို သပ်ရပ်အောင်လုပ်တာ) ရှိပါတယ်။
- အနှစ်ချုပ်ကို အင်တာနက်မလိုဘဲ ဘာသာပြန်ဖို့ [ai.translate.translate](../reference/ai.md#ai.translate.translate) ကို သုံးပါ။
- အသံထွက်ဖတ်ဖို့ `cove.speak(text=summary)` ကို သုံးပါ။
- ဝဘ်စာမျက်နှာတွေကို အနှစ်ချုပ်ဖို့ [ဝဘ်စာမျက်နှာကို Markdown အဖြစ် သိမ်းပါ](save-web-page.md) ကို ကြည့်ပါ။

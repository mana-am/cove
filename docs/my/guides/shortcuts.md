# Shortcuts နဲ့ လင့်ခ်တွေကနေ script ဖွင့်ပါ

Cove ရဲ့ Shortcuts action တွေက Python၊ Node သို့မဟုတ် shell script တွေကို Cove ဖွင့်စရာမလိုဘဲ လုပ်ဆောင်ပေးပါတယ်။ `shortcuts.getInput` နဲ့ `shortcuts.setOutput` က စာသား လက်ခံတာနဲ့ ပြန်ပေးတာကို လုပ်ပါတယ်။ `shortcuts.run` က script ထဲကနေ shortcut တစ်ခုကို ခေါ်ပြီး `cove://run` လင့်ခ်က ဘယ်နေရာကမဆို script တစ်ခုကို စပေးနိုင်ပါတယ်။

## Shortcuts မှာ သုံးနိုင်တဲ့ Cove action တွေ

| Action | ဘာလုပ်ပေးလဲ |
| --- | --- |
| **Run Python Code** | သင်ရိုက်ထည့်တဲ့ကုဒ်ကို Cove ဖွင့်စရာမလိုဘဲ Cove Python မှာ လုပ်ဆောင်ပါတယ်။ Argument တွေကို `sys.argv[1:]` မှာ ရနိုင်ပါတယ်။ ကုဒ်က ထုတ်ပြတဲ့ စာသားကို ပြန်ပေးပါတယ်။ |
| **Run Python Script** | Cove ဖိုဒါထဲက `.py` ဖိုင် (ဥပမာ `Scripts/report.py`) ကို Cove ဖွင့်စရာမလိုဘဲ လုပ်ဆောင်ပါတယ်။ Argument တွေကို `sys.argv[1:]` မှာ ရနိုင်ပါတယ်။ |
| **Run Shell Command** | Cove မဖွင့်ဘဲ Cove ရဲ့ Linux ထဲမှာ၊ Cove ဖိုဒါကနေ command တစ်ခု လုပ်ဆောင်ပါတယ်။ Input ကို စံအဝင်ဒေတာအဖြစ် ပေးပါတယ်။ Node (`node Scripts/tool.mjs`)၊ Bash နဲ့ တခြားဘာသာစကားတွေအတွက် သုံးနိုင်ပါတယ်။ |
| **Run Command in Cove** | Cove ကို ဖွင့်ပြီး terminal အသစ်မှာ command ကို လုပ်ဆောင်ပါတယ်။ ရလဒ်ကို အဲဒီမှာ ကြည့်နိုင်ပါတယ်။ |

Action အားလုံးကို ကိုယ်ပိုင်အလိုအလျောက် လုပ်ဆောင်မှုတွေနဲ့ Siri မှာ သုံးနိုင်ပါတယ်။ ပထမသုံးခုမှာ Stop if It Fails ကို ဖွင့်ထားရင် script အမှားနဲ့ ရပ်သွားတဲ့အခါ shortcut ပါ ရပ်ပါတယ်။

## အဝင်နဲ့ အထွက်

`shortcuts.getInput()` က အခုအကြိမ်အတွက် shortcut က ပေးတဲ့စာသား၊ တစ်နည်းအားဖြင့် **Run Shell Command** ရဲ့ Input ကို ပြန်ပေးပါတယ်။ Shortcuts ကနေ စတာမဟုတ်ရင် `None` (Node မှာ `null`) ပြန်ပေးပါတယ်။ Python action တွေအတွက် စာသားကို Arguments မှာ ပေးပြီး `sys.argv` ကနေ ဖတ်ပါ။

`shortcuts.setOutput` နဲ့ action က ပြန်ပေးမယ့်တန်ဖိုးကို သတ်မှတ်နိုင်ပါတယ်။ စာသားကို မူလအတိုင်း ပြန်ပေးပြီး စာရင်းနဲ့ object တွေကို JSON စာသားအဖြစ် ပြန်ပေးပါတယ်။ Shortcuts ကနေ စတာမဟုတ်ရင် false ပြန်ပေးပါတယ်။

**Run Shell Command** အတွက် Python script ကို သုံးဖို့ Command မှာ `python3 Scripts/words.py`၊ Input မှာ စာသားတစ်ခု ထည့်ပါ။

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

Shortcut က `{"words": 12, "characters": 64}` ကို ရပါတယ်။ တန်ဖိုးတွေကို ဖတ်ဖို့ Get Dictionary from Input ကို သုံးပါ။

Node မှာ အလားတူလုပ်ဖို့ `node Scripts/words.mjs` ကို သုံးပါ။

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bash မှာ terminal command နဲ့ ဒီလို လုပ်နိုင်ပါတယ်။

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## ဝင်းဒိုးမဖွင့်ဘဲ သုံးလို့ရတာတွေ

အပေါ်က action တွေ၊ ဝစ်ဂျက်ခလုတ်တွေနဲ့ x-callback-url လင့်ခ်တွေက Cove ပိတ်ထားချိန်မှာ script ကို လုပ်ဆောင်ပေးပါတယ်။ အဲဒီအခါ အောက်ပါအတိုင်း သုံးနိုင်ပါတယ်။

- မျက်နှာပြင်ပေါ်မှာ ဘာမှပြဖို့ မလိုတဲ့ method တွေ အလုပ်လုပ်ပါတယ်။ ဥပမာ အသိပေးချက်၊ ပြက္ခဒိန်၊ သတိပေးချက်၊ အဆက်အသွယ်၊ ဖိုင်၊ Keychain၊ iCloud၊ `web.evaluate`၊ စက်တွင်းမော်ဒယ်နဲ့ ဝစ်ဂျက်တွေပါ။
- မျက်နှာပြင်ပေါ်မှာ တစ်ခုခု ပြတဲ့ method တွေနဲ့ Cove ဖွင့်ထားဖို့ လိုတဲ့ method တွေက `needs-foreground` အမှား ပြန်ပေးပါတယ်။ အဲဒီထဲမှာ `ui.*`၊ ရွေးစရာဝင်းဒိုး၊ ကင်မရာ၊ မျှဝေစရာ၊ ကလစ်ဘုတ်ဖတ်တာ၊ လက်ရှိတည်နေရာ၊ တုန်ခါမှုနဲ့ `shortcuts.run` တို့ ပါပါတယ်။
- Cove ဖွင့်ထားချိန်မှာပဲ ခွင့်ပြုချက် မေးနိုင်ပါတယ်။ Script ကို Cove မှာ တစ်ခါဖွင့်ပြီး ခွင့်ပြုချက်တွေ ဖြေထားမှ အလိုအလျောက် လုပ်ဆောင်ဖို့ သတ်မှတ်ပါ။
- နောက်ကွယ်မှာ အလုပ်လုပ်တဲ့ အက်ပ်တွေက မမ်မိုရီ ပိုနည်းနည်းပဲ ရပါတယ်။ ကြီးမားတဲ့ NumPy array တွေ၊ Pandas ဇယားတွေ ပါတဲ့ script တွေကို စနစ်က ရပ်ပစ်နိုင်ပါတယ်။ အဲဒီအတွက် **Run Command in Cove** ကို သုံးပါ။

မသုံးခင် စစ်ကြည့်ပါ။ ဝင်းဒိုးမရှိရင် `cove.app.capabilities.get()["methods"]["ui.alert"]` က `{"available": false, "reason": "needs-foreground"}` ပြန်ပေးပါတယ်။

## Script ထဲကနေ shortcut ဖွင့်ပါ

`shortcuts.run` က Shortcuts အက်ပ်ကို ဖွင့်ပြီး နာမည်အတိအကျနဲ့ သင့် shortcut တစ်ခုကို လုပ်ဆောင်ပါတယ်။ ပြီးရင် Cove ကို ပြန်လာပြီး shortcut ရဲ့ အထွက်ကို စာသားအဖြစ် ပြန်ပေးပါတယ်။ Cove ကို မျက်နှာပြင်ပေါ်မှာ ဖွင့်ထားရပါတယ်။

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

Shortcut က အထွက်မပေးရင် ဒါမှမဟုတ် သင်ရပ်လိုက်ရင် `None` (`null`) ပြန်ပေးပါတယ်။ Shortcuts ကနေ ပြန်မလာရင် `timeout` စက္ကန့် (မူလသတ်မှတ်ချက် 300) ပြည့်တဲ့အခါ `timeout` အမှား ပေးပါတယ်။ `shortcuts.open(name="Log Water")` က shortcut ကို ဖွင့်ပြပေးရုံပါပဲ။

## လင့်ခ်နဲ့ script တစ်ခု စပါ

ဘယ်အက်ပ်၊ ဝဘ်စာမျက်နှာ ဒါမှမဟုတ် shortcut (Open URLs) ကမဆို Cove ဖိုဒါထဲက script တစ်ခုကို စနိုင်ပါတယ်။

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` မှာ Cove ဖိုဒါကို အခြေခံတဲ့ လမ်းကြောင်း ဒါမှမဟုတ် လမ်းကြောင်းအပြည့်အစုံ ပေးနိုင်ပါတယ်။ Python၊ Node (`.js`၊ `.mjs`၊ `.ts`)၊ PHP၊ Ruby နဲ့ shell script တွေ သုံးနိုင်ပါတယ်။
- `arg` တစ်ခုစီက argument တစ်ခုစီ ဖြစ်လာပါတယ် (`sys.argv[1:]`၊ `process.argv.slice(2)`)။
- `input=` နဲ့ ပေးတဲ့စာသားကို script က `cove.context["input"]` မှာ ဖတ်နိုင်ပါတယ်။
- Cove ပွင့်လာပြီး terminal အသစ်မှာ script ကို လုပ်ဆောင်ပါတယ်။ ပထမအကြိမ်မှာ Run၊ Always Allow သို့မဟုတ် Cancel ကို Cove က ရွေးခိုင်းပါတယ်။ ဘယ်ဝဘ်စာမျက်နှာကမဆို ဒီလိုလင့်ခ်ကို ဖွင့်နိုင်လို့ သင်ယုံကြည်တဲ့ script တွေကိုပဲ ဒီနည်းနဲ့ ဖွင့်ခွင့်ပြုပါ။

Terminal မဖွင့်ဘဲ script ကို လုပ်ဆောင်ပြီး အထွက်ပြန်ယူဖို့ x-callback-url ပုံစံကို သုံးပါ။

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

Script က status 0 နဲ့ ပြီးသွားရင် Cove က `result=<what it printed>` နဲ့အတူ `x-success` ကို ဖွင့်ပါတယ်။ တခြား status နဲ့ ပြီးရင် `errorMessage` နဲ့ `errorCode` ပါတဲ့ `x-error` ကို ဖွင့်ပါတယ်။

## Script ကို ဘယ်ကနေ စခဲ့လဲ

`cove.context` (Python) နဲ့ `context` (Node) က ဘယ်ကနေ စခဲ့လဲဆိုတာ script ကို ပြောပြပါတယ်။ ကိုယ်တိုင်ဖွင့်ရင်ရော Shortcuts action ကနေ ဖွင့်ရင်ပါ `{}` ဖြစ်ပါတယ်။ Shortcuts action အတွက် `shortcuts.getInput()` ကို သုံးပါ။

| `source` | စတင်ခဲ့တဲ့နေရာ | context ထဲက တခြားအချက်အလက် |
| --- | --- | --- |
| `link` | `cove://run` လင့်ခ် | `url`၊ `input` |
| `x-callback-url` | `cove://x-callback-url/run` လင့်ခ် | `url`၊ `input` |
| `notification` | `run` နဲ့ ပို့ထားတဲ့ အသိပေးချက်ကို နှိပ်ခြင်း | `notification` မှာ `{id, action}` (`open` သို့မဟုတ် ခလုတ်ရဲ့ id) |
| `widget` | ဝစ်ဂျက်ခလုတ် သို့မဟုတ် ဝစ်ဂျက်ကို အပ်ဒိတ်လုပ်တဲ့ script | `widget` (ဝစ်ဂျက် id)၊ `action` (`button` သို့မဟုတ် `refresh`) |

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

Context ကို `COVE_CONTEXT` environment variable ထဲမှာ JSON အဖြစ် ထည့်ပေးထားလို့ shell script တွေနဲ့ တခြားဘာသာစကားတွေကလည်း ဖတ်နိုင်ပါတယ်။

## ပြဿနာဖြစ်ရင်

- Action က ဘာမှ ပြန်မပေးရင် script က စာသား မထုတ်ထားသလို `setOutput` လည်း မခေါ်ထားလို့ပါ။ Cove ရဲ့ Recent Runs (ဝစ်ဂျက်အဖြစ်လည်း ရှိပါတယ်) မှာ ဘာဖြစ်ခဲ့လဲ ကြည့်ပါ။
- `needs-foreground` ဆိုရင် script က Cove ကို မျက်နှာပြင်ပေါ်မှာ ဖွင့်ထားမှ သုံးလို့ရတဲ့ method တစ်ခုကို ခေါ်ထားပါတယ်။ အပေါ်က စာရင်းကို ကြည့်ပါ။
- `permission-denied` ဆိုရင် ခွင့်ပြုချက် ငြင်းထားပါတယ်။ Settings › Apps › Cove မှာ ဖွင့်ပါ။
- လင့်ခ်ကို နှိပ်လို့ ဘာမှမဖြစ်ရင် Cove ဖိုဒါထဲမှာ `script` လမ်းကြောင်း မရှိတာ ဒါမှမဟုတ် Cancel ကို နှိပ်ထားတာ ဖြစ်နိုင်ပါတယ်။

## ဆက်လုပ်နိုင်တာတွေ

- Cove ရဲ့ Examples ထဲက `cove-sdk` ဖိုဒါမှာ အသင့်သုံးနိုင်တဲ့ `shortcuts_io.sh` (Run Shell Command နဲ့ အဝင်၊ အထွက် သုံးပုံ) နဲ့ `run_from_link.py` (script စပေးတဲ့ `cove://run` လင့်ခ်နဲ့ Spotlight ရလဒ်၊ `cove.context` က ပေးတဲ့အချက်အလက်) ရှိပါတယ်။
- [မနက်ခင်း အသိပေးချက်တစ်ခုနဲ့ တစ်နေ့တာကို ကြည့်ပါ](morning-agenda.md) က အလိုအလျောက် သတ်မှတ်ချက်နဲ့ မနက်တိုင်း အလုပ်လုပ်ပါတယ်။
- [ဝဘ်စာမျက်နှာကို Markdown အဖြစ် သိမ်းပါ](save-web-page.md) ကို Safari ရဲ့ မျှဝေမီနူးကနေ shortcut နဲ့ လုပ်ဆောင်နိုင်ပါတယ်။
- ခွင့်ပြုချက်၊ နောက်ကွယ်မှာ လုပ်ဆောင်ပုံနဲ့ အမှားတွေအကြောင်း [အခြေခံသဘောတရားများ](../concepts.md) မှာ ဖတ်ပါ။

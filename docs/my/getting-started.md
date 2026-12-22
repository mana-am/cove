# စတင်ခြင်း

သင်၏ ပထမဆုံး Cove SDK script သည် မိနစ်အနည်းငယ်သာ ကြာမြင့်ပါသည်- ၎င်းသည် အကြောင်းကြားချက်တစ်ခု ပို့ပြီး အသံထွက်၍ နှုတ်ဆက်ပေးပါသည်။ သင်သည် Cove မှလွဲ၍ အခြားမည်သည့်အရာမှ မလိုအပ်ပါ- `cove` module (သင်၏ script များက ဆက်သွယ်ပြောဆိုသည့် Cove ၏ အစိတ်အပိုင်း) သည် တစ်ပါတည်း ပါဝင်ပြီးဖြစ်သောကြောင့် မည်သည့်အရာမှ ထည့်သွင်းရန် မလိုအပ်ပါ။

## Python

Cove တွင် ဖွင့်ထားသည့် မည်သည့်ဖိုဒါတွင်မဆို `hello.py` ဟု အမည်ပေးထားသော ဖိုင်တစ်ဖိုင် ဖန်တီးပါ-

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

တည်းဖြတ်သည့်နေရာ၏ ညာဘက်အပေါ်ထောင့်ရှိ ▶ (Run) ကို နှိပ်ပါ သို့မဟုတ် Cove ၏ terminal တွင် `python3 hello.py` ဟု ရိုက်ထည့်ပါ။ ပထမဆုံးအကြိမ်တွင် iOS က Cove အား အကြောင်းကြားချက်များ ပို့ခွင့်ပြုမပြု မေးပါလိမ့်မည်- ခွင့်ပြုရန် (Allow) ကို နှိပ်ပါ။ ထို့နောက် အကြောင်းကြားချက် ပေါ်လာပြီး သင့်စက်က "Hello from Cove" ဟု ပြောပါလိမ့်မည်။

Python တွင် ခေါ်ဆိုမှုတိုင်းသည် ပြီးဆုံးသည်အထိ စောင့်ဆိုင်းပြီး ရလဒ်ကို ပြန်ပေးပါသည်။ အမည်များတွင် underscore များကို အသုံးပြုပြီး parameter တိုင်း (သင်ခေါ်ဆိုမှုသို့ ပေးလိုက်သည့် တန်ဖိုးတစ်ခု) ကို အမည်ပေးထားပါသည်- `title="..."`။

### Cove Python နှင့် Linux Python

Cove တွင် Python ပတ်ဝန်းကျင် နှစ်ခု ပါဝင်ပြီး `cove` module သည် နှစ်ခုလုံးတွင် အလုပ်လုပ်ပါသည်-

- **Cove Python (`python3`, `pip`, ▶ Run ခလုတ်, notebook များနှင့် Shortcuts)**- အက်ပ်အတွင်း၌ တိုက်ရိုက်အလုပ်လုပ်သော Python 3.14 ဖြစ်သည်။ ၎င်းသည် မီလီစက္ကန့်ပိုင်းအတွင်း စတင်နိုင်ပြီး NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` နှင့် `apple_fm_sdk` တို့ တစ်ပါတည်း ပါဝင်ပြီးဖြစ်၍ အော့ဖ်လိုင်းတွင် အလုပ်လုပ်နိုင်သည့်အပြင် `pip install` ဖြင့် pure-Python package များကို ထည့်သွင်းနိုင်ပါသည်။
- **Linux Python (`python3-linux`, `pip-linux`, သို့မဟုတ် `COVE_PYTHON_DISABLE=1`)**- Cove ၏ terminal ပတ်ဝန်းကျင်အတွင်းရှိ Linux Python အပြည့်အစုံ ဖြစ်သည်။ package တစ်ခုသည် native C/Rust compilation သို့မဟုတ် Linux စနစ် library များ လိုအပ်သည့်အခါ သို့မဟုတ် Cove ၏ ဖိုဒါများ ပြင်ပရှိ ဖိုင်များနှင့် အလုပ်လုပ်သည့်အခါ ၎င်းကို အသုံးပြုပါ။

## JavaScript နှင့် TypeScript

`hello.mjs` ဟု အမည်ပေးထားသော ဖိုင်တစ်ဖိုင် ဖန်တီးပါ-

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶ (Run) ကို နှိပ်ပါ သို့မဟုတ် terminal တွင် `node hello.mjs` ဟု ရိုက်ထည့်ပါ။ Node တွင် ခေါ်ဆိုမှုတိုင်းသည် Promise တစ်ခု ပြန်ပေးပါသည်- ၎င်းမှာ "အဖြေသည် ခဏအကြာတွင် ရောက်လာမည်" ဟု JavaScript က ပြောသည့် နည်းလမ်းဖြစ်သည်။ ၎င်းကို စောင့်ဆိုင်းရန် ခေါ်ဆိုမှု၏ အရှေ့တွင် `await` ကို ရေးပါ။ parameter များသည် object တစ်ခုတည်း ဖြစ်သည်- `{ title: '...' }`။ `.mjs` အဆုံးသတ်သည် ဖိုင်၏ အပေါ်ဆုံးတွင် `await` ကို အသုံးပြုခွင့် ပေးပါသည်။ `.js` ဖိုင်တွင်မူ `async` function တစ်ခုအတွင်း `const { notify } = require('cove')` ကို အသုံးပြုပါ။ TypeScript ကို ပိုနှစ်သက်ပါသလား။ ဖိုင်ကို `hello.ts` ဟု အမည်ပေးပါ- Cove သည် ၎င်းကို ရှိသည့်အတိုင်း run ပေးပြီး editor က method တိုင်း၏ type များကို သိရှိပါသည်။

## Terminal

Cove ၏ terminal ရှိ မည်သည့်ပရိုဂရမ်မဆို `cove call` ဖြင့် SDK ကို အသုံးပြုနိုင်သောကြောင့် Bash, PHP, Ruby နှင့် Linux ပရိုဂရမ်များမှလည်း အလုပ်လုပ်ပါသည်-

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` သည် method ၏ အမည်အပြည့်အစုံနှင့် ၎င်း၏ parameter များကို JSON (`{"text":"Hi"}` ကဲ့သို့ စာသားအဖြစ် ရေးထားသော ဒေတာ) အဖြစ် လက်ခံပြီး ရလဒ်ကို JSON အဖြစ် ထုတ်ပေးပါသည်။ ရလဒ်မရှိသည့်အခါ (`null`၊ ဥပမာ Cancel နှိပ်ပြီးနောက်) မည်သည့်အရာမှ မထုတ်ပေးပါ။ `cove methods` သည် method တိုင်းနှင့် ၎င်းကို ယခုချက်ချင်း အသုံးပြုနိုင်ခြင်း ရှိမရှိ စာရင်းပြုစုပေးပါသည်။

## မေးခွန်းတစ်ခု မေးခြင်း

Dialog များသည်လည်း အလားတူပင် အလုပ်လုပ်ပါသည်။ ဤ script သည် သင့်အမည်ကို မေးပြီး နှုတ်ဆက်ပါသည်-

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

Cancel ကို နှိပ်သည့်အခါ ခေါ်ဆိုမှုသည် Python တွင် `None` နှင့် Node တွင် `null` ကို ပြန်ပေးပါသည်။ ၎င်းသည် error မဟုတ်ပါ။

## တစ်ခုခု မှားယွင်းသွားသည့်အခါ

အလုပ်မလုပ်သည့် ခေါ်ဆိုမှုတစ်ခုသည် အဘယ်ကြောင့်ဖြစ်ကြောင်း ဖော်ပြသည့် code တစ်ခုနှင့်အတူ error တစ်ခုကို ထုတ်ပေးပါသည်-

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

အဖြစ်အများဆုံး code များ- `permission-denied` (ခွင့်ပြုချက်တစ်ခုကို သင် ငြင်းပယ်ခဲ့သည်- Settings › Apps › Cove တွင် ပြောင်းလဲပါ) နှင့် `needs-foreground` (method သည် မျက်နှာပြင်ပေါ်တွင် တစ်ခုခု ပြသသောကြောင့် Cove ကို ဖွင့်ထားရမည်)။ code တိုင်းကို ရိုးရှင်းသော စကားလုံးများဖြင့် လုပ်ဆောင်ရမည့်အရာများနှင့်တကွ ကြည့်ရန်- [တစ်ခုခု မှားယွင်းသွားသည့်အခါ](troubleshooting.md)။

## အသင့် run နိုင်သော ဥပမာများ

Cove တွင် SDK ၏ အစိတ်အပိုင်းတိုင်းအတွက် တိုတောင်းသော ဥပမာ script များ ပါဝင်ပါသည်။ Cove တွင် **File › Open Examples** ကို ရွေးချယ်ပါ (သို့မဟုတ် Cove ၏ အိုင်ကွန်ကို ဖိထားပြီး **Examples & Courses** ကို ရွေးချယ်ပါ)၊ `cove-sdk` ဖိုဒါကို ဖွင့်ပါ၊ ဖိုင်တစ်ဖိုင်ကို ဖွင့်ပြီး ▶ ကို နှိပ်ပါ။ [ဥပမာများ](examples.md) တွင် ၎င်းတို့အားလုံးကို တစ်ခုချင်းစီ လုပ်ဆောင်သည့်အရာနှင့် တောင်းဆိုနိုင်သည့် ခွင့်ပြုချက်များနှင့်တကွ စာရင်းပြုစုထားပါသည်။

- `hello_device.py`- အထက်ပါ script များကို ဖိုင်တစ်ဖိုင်တည်းတွင် စုစည်းထားခြင်း- စက်ပစ္စည်း အချက်အလက်၊ သင် ခံစားနိုင်သည့် တုန်ခါမှုတစ်ခု၊ အသံထွက်၍ ပြောသော စာကြောင်းတစ်ကြောင်း။
- `dialogs.py`- စာသားအကွက်များ၊ စာရင်းများ၊ ရက်စွဲများ၊ သတိပေးချက်များနှင့် banner များ။
- `notifications.py`- နှိပ်လိုက်သည့်အခါ script ကို ပြန်လည် run ပေးသည့် ခလုတ်များပါသော အကြောင်းကြားချက်တစ်ခု။
- `device_status.sh`- bash မှ `cove call` နှင့် `jq` ကို အသုံးပြု၍ အလားတူ လုပ်ဆောင်ခြင်း။

ဥပမာတစ်ခုစီသည် စက်ပစ္စည်းတွင် မပါဝင်သည့် လုပ်ဆောင်ချက်တစ်ခု (simulator တွင် ကင်မရာ မရှိပါ) ကို တိုတောင်းသော မက်ဆေ့ချ်တစ်ခုဖြင့် ကိုင်တွယ်ထားသောကြောင့် ၎င်းတို့အားလုံးကို run နိုင်ပါသည်။

## နောက်ထပ် အဆင့်များ

- ပင်မမျက်နှာပြင် widget တစ်ခု ပြုလုပ်ပါ- [ရေသောက် widget](guides/water-widget.md)။
- မနက်တိုင်း ယနေ့၏ အစီအစဉ်များကို ရယူပါ- [မနက်ခင်း အစီအစဉ်](guides/morning-agenda.md)။
- Shortcuts သို့မဟုတ် Siri မှ script တစ်ခုကို run ပါ- [Shortcuts](guides/shortcuts.md)။
- Mac တွင်ကဲ့သို့ပင် Apple ၏ ကိုယ်ပိုင် Python package ဖြင့် Apple ၏ စက်ပစ္စည်းပေါ်ရှိ မော်ဒယ်နှင့် စကားပြောပါ- [Apple ၏ Python package (apple_fm_sdk)](apple-foundation-models.md)။
- AI လက်ထောက်တစ်ဦးအား သင့်အတွက် script များ ရေးခိုင်းပါ- Command Palette မှ **Cove SDK: Add Instructions for AI to This Project** ကို run ပါ သို့မဟုတ် [AI လက်ထောက်များနှင့် အသုံးပြုခြင်း](ai-assistants.md) ကို ကြည့်ပါ။
- ဤစာရွက်စာတမ်းများကို Cove မှ ဖွင့်ပါ- Command Palette သို့မဟုတ် Help မီနူးမှ **Cove SDK: Open Documentation** ကို run ပါ။ ၎င်းသည် ဝဘ်ဆိုက်ပေါ်တွင် သင့်ဘာသာစကားဖြင့် ဖွင့်ပေးမည်ဖြစ်ပြီး အော့ဖ်လိုင်းဖြစ်နေချိန်တွင် Cove အတွင်း၌ တစ်ပါတည်း ပါဝင်သည့် အင်္ဂလိပ်မူကို ဖွင့်ပေးပါမည်။
- method တိုင်းကို ကြည့်ရန်- [အကိုးအကား](reference/index.md)။

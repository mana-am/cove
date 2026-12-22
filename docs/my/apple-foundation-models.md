# Apple ၏ Python ပက်ကေ့ဂျ် (apple_fm_sdk)

`apple_fm_sdk` သည် Apple Intelligence ၏ နောက်ကွယ်မှ စက်ပေါ်ရှိ မော်ဒယ်အတွက် Apple ၏ တရားဝင် Python ပက်ကေ့ဂျ် ဖြစ်ပါသည်။ Mac ပေါ်တွင် ၎င်းကို `pip install apple-fm-sdk` ဖြင့် ထည့်သွင်းရပါသည်။ iPhone နှင့် iPad ပေါ်တွင် ၎င်းအလုပ်လုပ်သည့် တစ်ခုတည်းသော နေရာမှာ Cove ဖြစ်ပါသည်။ ၎င်းသည် တစ်ပါတည်း ပါဝင်ပြီးဖြစ်သောကြောင့် မည်သည့်အရာမှ ထည့်သွင်းစရာမလိုဘဲ `import apple_fm_sdk` ဖြင့် အလုပ်လုပ်ပြီး Mac ပေါ်တွင် သင်ရေးသားခဲ့သော script သည် Cove တွင် ပြောင်းလဲစရာမလိုဘဲ အလုပ်လုပ်ပါသည်။

၎င်းသည် [`cove.ai.local`](reference/ai.md#ai.local.generate) နှင့် တူညီသော မော်ဒယ်ကို အသုံးပြုပါသည်။ မြန်ဆန်သော မေးခွန်းတစ်ခုအတွက် `cove.ai.local.generate` သည် ပိုတိုပြီး Python၊ Node နှင့် terminal တို့တွင် အလုပ်လုပ်ပါသည်။ စကားပြောဆိုမှုများ၊ ရေးသားနေစဉ် ပေါ်လာသော အဖြေများ၊ မော်ဒယ်မှ ခေါ်ဆိုနိုင်သော tools များ၊ အမျိုးအစားသတ်မှတ်ထားသော အဖြေများနှင့် Mac နှင့် မျှဝေသည့် ကုဒ်များအတွက် `apple_fm_sdk` ကို အသုံးပြုပါ။

## သင်လိုအပ်မည့်အရာများ

- Apple Intelligence ကို ပံ့ပိုးပေးသော iPhone သို့မဟုတ် iPad ပေါ်ရှိ iOS 26 နှင့်အထက်။
- Settings › Apple Intelligence & Siri တွင် Apple Intelligence ကို ဖွင့်ထားပြီး မော်ဒယ်ကို ဒေါင်းလုဒ်လုပ်ထားရန်။ ၎င်းကို ဖွင့်လိုက်သည်နှင့် ဒေါင်းလုဒ် စတင်ပါမည်။
- စက်အစစ်တစ်လုံး။ Simulator တွင် မော်ဒယ် မပါရှိပါ။
- `token_count` အတွက် iOS 26.4 နှင့်အထက် လိုအပ်ပါသည်။

ခွင့်ပြုချက် တောင်းခံမည် မဟုတ်ပါ။ အရာအားလုံးသည် စက်ပေါ်တွင် အော့ဖ်လိုင်းဖြင့် အခမဲ့ အလုပ်လုပ်ပါသည်။

Cove တွင် Python နှစ်ခုရှိပြီး နှစ်ခုစလုံးတွင် ပက်ကေ့ဂျ် ပါရှိပါသည်။ နှစ်ခုစလုံးတွင် သင့်ကုဒ်သည် အတူတူပင် ဖြစ်ပါသည်-

- Terminal ရှိ `python3` နှင့် တည်းဖြတ်သူ၏ Run ခလုတ်သည် Cove Python (အက်ပ်အတွင်းရှိ CPython 3.14) ကို အသုံးပြုပါသည်။ ၎င်းတွင် ပြောင်းလဲခြင်းမရှိသော Apple ၏ ကိုယ်ပိုင် ပက်ကေ့ဂျ် ပါရှိပါသည်။
- `python3-linux` သည် Cove ၏ Linux အတွင်းရှိ Debian ၏ Python ဖြစ်ပါသည်။ ၎င်းတွင် တူညီသော အမည်များ၊ arguments များ၊ ရလဒ်များနှင့် အမှားများ ပါရှိသော Cove ၏ ပက်ကေ့ဂျ် မိတ္တူ ပါရှိပါသည်။ အနည်းငယ် ကွာခြားမှုများ ရှိပါသည်- [Mac နှင့် ကွာခြားချက်များ](#differences-from-the-mac) ကို ကြည့်ပါ။

## မေးခွန်းတစ်ခုနှင့် အဖြေတစ်ခု

```python
import asyncio
import apple_fm_sdk as fm


async def main():
    model = fm.SystemLanguageModel()
    available, reason = model.is_available()
    if not available:
        print("The on-device model is not available here:", reason)
        return

    session = fm.LanguageModelSession(instructions="Answer in one or two short sentences.")
    print(await session.respond("What is a haiku?"))


asyncio.run(main())
```

Apple ၏ ပက်ကေ့ဂျ်အတိုင်း `respond`၊ `stream_response` နှင့် tool ၏ `call` တို့သည် `async` များ ဖြစ်ကြပါသည်။ ၎င်းတို့ကို `asyncio.run` ဖြင့် run ပါ။

မော်ဒယ် ရေးသားပုံကို ပြောင်းလဲရန် options များ ထည့်သွင်းပါ-

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` သည် အသုံးပြုမည့် ပုံစံ (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) သို့မဟုတ် ပိုမိုဖြေလျှော့ထားသော guardrails (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`) ကို ရွေးချယ်ပေးပါသည်။ မော်ဒယ်ကို `fm.LanguageModelSession(model=model)` ဖြင့် session သို့ ပေးပါ။

## ရေးသားနေစဉ် အဖြေကို ပြသခြင်း

`stream_response` သည် မော်ဒယ် ရေးသားနေစဉ်အတွင်း အဖြေကို ပေးပါသည်။ တန်ဖိုးတစ်ခုစီသည် အသစ်ထွက်လာသော အပိုင်းသာမက ယခုအချိန်အထိ ရရှိထားသော အဖြေတစ်ခုလုံး ဖြစ်ပါသည်-

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

Streaming သည် စာသားကိုသာ ပေးပါသည်။ ရပ်တန့်ရန် Ctrl+C ကို နှိပ်ပါ- အက်ပ်ထဲတွင်လည်း မော်ဒယ် ရပ်တန့်သွားပါမည်။

## @generable ဖြင့် အမျိုးအစားသတ်မှတ်ထားသော အဖြေများ

အဖြေကို class တစ်ခုအဖြစ် ဖော်ပြပါက မော်ဒယ်က ၎င်းကို ဖြည့်စွက်ပေးပါမည်။ `fm.guide` သည် field တစ်ခုစီက မည်သည့်အရာဖြစ်ကြောင်း ပြောပြပြီး ၎င်း၏ တန်ဖိုးများကို ကန့်သတ်ပေးပါသည်-

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` သည် `anyOf`၊ `constant`၊ `count`၊ `element`၊ `max_items`၊ `maximum`၊ `min_items`၊ `minimum` နှင့် `regex` တို့ကိုလည်း လက်ခံပါသည်။ Class မပါဘဲ `schema=` (`fm.GenerationSchema` တစ်ခု) သို့မဟုတ် `json_schema=` (dict တစ်ခု) ကို ထည့်သွင်းပါ။ ထို့နောက် `fm.GeneratedContent` တစ်ခုကို ရရှိပါမည်။ Field တစ်ခုကို `content.value(str, for_property="name")` ဖြင့် ဖတ်ရှုပါ။

## မော်ဒယ်မှ ခေါ်ဆိုနိုင်သော Tools များ

Tool ဆိုသည်မှာ မော်ဒယ် မသိနိုင်သော အရာများအတွက် အဖြေပေးနေစဉ် မော်ဒယ်က ခေါ်ဆိုသည့် သင့် script အတွင်းရှိ function တစ်ခု ဖြစ်ပါသည်-

```python
@fm.generable("Which city")
class CityArguments:
    city: str = fm.guide("The city's name")


class LocalTime(fm.Tool):
    name = "local_time"
    description = "The current time in a city"

    @property
    def arguments_schema(self) -> fm.GenerationSchema:
        return CityArguments.generation_schema()

    async def call(self, args: fm.GeneratedContent) -> str:
        city = args.value(str, for_property="city")
        times = {"tokyo": "21:30", "paris": "13:30"}
        return f"It is {times.get(city.lower(), '12:00')} in {city}."


session = fm.LanguageModelSession(tools=[LocalTime()])
print(await session.respond("What time is it in Tokyo right now?"))
```

`call` မှ exception တစ်ခု ထုတ်ပေးပါက မော်ဒယ်သည် "Tool error: " နှင့် မက်ဆေ့ချ်ကို ရရှိပြီး ဆက်လက်လုပ်ဆောင်ပါမည်။

## စကားပြောဆိုမှုတစ်ခု

Session တစ်ခုသည် ပြောခဲ့သမျှကို မှတ်မိနေသောကြောင့် နောက်မေးခွန်းသည် ယခင်မေးခွန်းအပေါ် အခြေခံ၍ ဆက်မေးနိုင်ပါသည်-

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Session တစ်ခုသည် တစ်ကြိမ်လျှင် တောင်းဆိုမှုတစ်ခုကိုသာ ဖြေကြားပါသည်။ ဒုတိယတောင်းဆိုမှုသည် ပထမတစ်ခု ပြီးဆုံးသည်အထိ စောင့်ဆိုင်းရပါမည်။ စကားပြောဆိုမှုတစ်ခုစီအတွက် session တစ်ခုစီ အသုံးပြုပါ။

## စကားပြောဆိုမှုကို သိမ်းဆည်းပြီး နောက်မှ ဆက်လက်လုပ်ဆောင်ခြင်း

`session.transcript` တွင် စကားပြောဆိုမှုတစ်ခုလုံး ပါရှိပါသည်။ ၎င်းကို JSON အဖြစ် သိမ်းဆည်းပြီး နောက်မှ ၎င်းမှတစ်ဆင့် session အသစ်တစ်ခု စတင်ပါ-

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Mac ပေါ်တွင် သိမ်းဆည်းထားသော transcript သည်လည်း အလုပ်လုပ်ပြီး အပြန်အလှန်အားဖြင့်လည်း အလုပ်လုပ်ပါသည်။

## ဥပမာအပြည့်အစုံ

Cove တွင် ၎င်းကို run နိုင်သော script တစ်ခုအဖြစ် ထည့်သွင်းပေးထားပါသည်- **File › Open Examples** ကို ရွေးချယ်ပြီး `cove-sdk` ဖိုဒါကို ဖွင့်ကာ `apple_foundation_models.py` ကို ဖွင့်ပါ။ ၎င်းသည် မေးခွန်းတစ်ခု မေးခြင်း၊ အဖြေကို stream လုပ်ခြင်း၊ အမျိုးအစားသတ်မှတ်ထားသော အဖြေတစ်ခု ပြုလုပ်ခြင်း၊ tool တစ်ခု ခေါ်ဆိုခြင်းနှင့် စကားပြောဆိုမှုကို သိမ်းဆည်းခြင်းတို့ကို ပြုလုပ်ပါသည်။ [ဥပမာများ](examples.md) ကို ကြည့်ပါ။

## Mac နှင့် ကွာခြားချက်များ

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| ထည့်သွင်းခြင်း | တစ်ပါတည်း ပါဝင်ပြီး | တစ်ပါတည်း ပါဝင်ပြီး။ `pip install apple-fm-sdk` က ထည့်သွင်းပြီးဖြစ်ကြောင်း ပြောပါမည် | `pip install apple-fm-sdk` (Apple ၏ Swift library ကို တည်ဆောက်ပေးသည်) |
| ပုံများ (`fm.ImageAttachment`) | iOS 27 တွင် အလုပ်လုပ်သည် | `python3` ကို သုံးရန် ပြောသည့် `fm.ImagePromptError` (`NotImplementedError` လည်း ဖြစ်သည်) ကို ထုတ်ပေးသည် | macOS 27 တွင် အလုပ်လုပ်သည် |
| `model.variant` | iOS 27 တွင် ရှိသည် | အမြဲတမ်း `None` | Apple ၏ စာရွက်စာတမ်းများအတိုင်း |
| `token_count` | iOS 26.4 နှင့်အထက် | iOS 26.4 နှင့်အထက် | Apple ၏ စာရွက်စာတမ်းများအတိုင်း |
| အခြားအရာအားလုံး | အလုပ်လုပ်သည် | အလုပ်လုပ်သည် | အလုပ်လုပ်သည် |

"အခြားအရာအားလုံး" ဆိုသည်မှာ `is_available`၊ `context_size` နှင့် `token_count` တို့ပါဝင်သော `SystemLanguageModel`၊ `respond` (စာသား၊ `generating=`၊ `schema=`၊ `json_schema=`၊ `options=`) နှင့် `stream_response` တို့ပါဝင်သော `LanguageModelSession`၊ transcripts များ၊ tools များ၊ `@fm.generable` နှင့် `fm.guide` နှင့် အမှား class အားလုံးတို့ ဖြစ်ကြပါသည်။ Cove မလုပ်နိုင်သော အရာတစ်ခုခုဆိုပါက ထိုသို့ဖြစ်ကြောင်း ပြောသည့် အမှားတစ်ခု ထုတ်ပေးပါမည်။ အလုပ်လုပ်သယောင် ဘယ်တော့မှ ဟန်မဆောင်ပါ။

`python3-linux` တွင် ၁၀ မိနစ်ကြာ မည်သူမျှ အသုံးမပြုသော session တစ်ခုကို အက်ပ်က ပိတ်ပစ်မည်ဖြစ်ပြီး တစ်ကြိမ်လျှင် session ၁၆ ခုအထိသာ ဖွင့်ထားနိုင်ပါသည်။ Cove ၏ ပြင်ပတွင် Cove ၏ မိတ္တူကို import လုပ်ပါက `ImportError` ထုတ်ပေးမည်ဖြစ်ပြီး Mac ပေါ်တွင် `pip install apple-fm-sdk` လုပ်ရန် ပြောပါမည်။

## အမှားများ

Python နှစ်ခုစလုံးတွင် အမှားများသည် Apple ၏ အမှားများ ဖြစ်ကြပါသည်။ ၎င်းတို့အားလုံးသည် `fm.FoundationModelsError` ဖြစ်ကြပြီး မော်ဒယ် ဖြေကြားနေစဉ် ဖြစ်ပေါ်သော အမှားများသည် `fm.GenerationError` လည်း ဖြစ်ကြပါသည်-

```python
try:
    print(await session.respond("Summarize this chapter: ..."))
except fm.ExceededContextWindowSizeError:
    print("The conversation is too long. Start a new session.")
except fm.GuardrailViolationError:
    print("The model will not answer this.")
except fm.FoundationModelsError as error:
    print("The model failed:", error)
```

အခြားအမှားများမှာ- `fm.AssetsUnavailableError`၊ `fm.RateLimitedError`၊ `fm.ConcurrentRequestsError`၊ `fm.RefusalError`၊ `fm.UnsupportedLanguageOrLocaleError`၊ `fm.UnsupportedGuideError`၊ `fm.DecodingFailureError` နှင့် `fm.InvalidGenerationSchemaError` တို့ ဖြစ်ကြပါသည်။

Session တစ်ခုသည် `model.context_size` tokens အထိ ထိန်းသိမ်းထားနိုင်ပါသည်။ `await model.token_count(prompt)` သည် prompt တစ်ခုက မည်မျှ နေရာယူကြောင်း ပြောပြပါသည်။ ၎င်းသည် `instructions=`၊ schema တစ်ခု၊ tools စာရင်းတစ်ခု သို့မဟုတ် transcript တစ်ခုကိုလည်း ရေတွက်ပေးပါသည်။

## Node နှင့် terminal မှ အသုံးပြုခြင်း

`apple_fm_sdk` သည် Python အတွက်သာ ဖြစ်ပါသည်။ Node နှင့် `cove call` တို့သည် Cove ၏ မိတ္တူကို တည်ဆောက်ထားသော session methods များမှ တူညီသော လုပ်ဆောင်ချက်များကို ရရှိပါသည်- [ai.local.session.create](reference/ai.md#ai.local.session.create)၊ [respond](reference/ai.md#ai.local.session.respond)၊ [next](reference/ai.md#ai.local.session.next)၊ [toolResult](reference/ai.md#ai.local.session.toolResult)၊ [cancel](reference/ai.md#ai.local.session.cancel)၊ [getTranscript](reference/ai.md#ai.local.session.getTranscript) နှင့် [close](reference/ai.md#ai.local.session.close) တို့ဖြစ်ပြီး tokens များအတွက် [ai.local.countTokens](reference/ai.md#ai.local.countTokens) ကို သုံးနိုင်ပါသည်။ [ai.local.getStatus](reference/ai.md#ai.local.getStatus) သည်လည်း `contextSize` ကို ပေးပါသည်။

```js
import { ai } from 'cove';

const { id } = await ai.local.session.create({ instructions: 'Answer in one sentence.' });
const { requestId } = await ai.local.session.respond({ id, prompt: 'What is a haiku?' });
let event;
do {
  event = await ai.local.session.next({ id, requestId });
} while (event?.type !== 'done');
console.log(event.content);
await ai.local.session.close({ id });
```

မေးခွန်းတစ်ခုတည်းအတွက် [ai.local.generate](reference/ai.md#ai.local.generate) သည် ပိုမိုရိုးရှင်းပါသည်။

## တစ်ခုခု မှားယွင်းနေသည့်အခါ

- **`is_available()` မှ `(False, reason)` ပြန်ပေးခြင်း။** `APPLE_INTELLIGENCE_NOT_ENABLED`- Settings › Apple Intelligence & Siri တွင် Apple Intelligence ကို ဖွင့်ပါ။ `MODEL_NOT_READY`- မော်ဒယ်ကို ဒေါင်းလုဒ်လုပ်နေဆဲ ဖြစ်ပါသည်၊ စက်ကို Wi-Fi နှင့် ပါဝါကြိုး တပ်ထားပြီး နောက်မှ ထပ်စမ်းကြည့်ပါ။ `DEVICE_NOT_ELIGIBLE`- ဤစက်သည် မော်ဒယ်ကို run ၍ မရပါ သို့မဟုတ် iOS သည် 26 ထက် နိမ့်နေပါသည်။
- **Simulator အတွင်း၌။** Simulator တွင် မော်ဒယ် မပါရှိပါ။ iPhone သို့မဟုတ် iPad အစစ်ကို အသုံးပြုပါ။
- **`token_count` မအောင်မြင်ခြင်း။** ၎င်းသည် iOS 26.4 နှင့်အထက် လိုအပ်ပါသည်။ iOS ကို အပ်ဒိတ်လုပ်ပါ။
- **`python3-linux` တွင် `ImagePromptError` ဖြစ်ခြင်း။** iOS 27 တွင် ပုံများကို လက်ခံသော `python3` ဖြင့် script ကို run ပါ။
- **Mac ပေါ်တွင် `ImportError` ဖြစ်ခြင်း။** Cove ၏ မိတ္တူသည် Cove အတွင်း၌သာ အလုပ်လုပ်ပါသည်။ Mac ပေါ်တွင် Apple ၏ ပက်ကေ့ဂျ်ကို ရယူရန် `pip install apple-fm-sdk` ကို run ပါ။

ရိုးရှင်းသော စကားလုံးများဖြင့် နောက်ထပ် အမှားများ- [တစ်ခုခု မှားယွင်းနေသည့်အခါ](troubleshooting.md)။

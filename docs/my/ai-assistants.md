# AI assistant များဖြင့် သုံးခြင်း

ChatGPT, Claude, Codex, Cursor နှင့် GitHub Copilot ကဲ့သို့သော AI assistant များသည် Cove SDK ကို သိရှိသွားသည်နှင့် သင့်အတွက် Cove script များကို ရေးသားပေးနိုင်ပါသည်။ Cove သည် ၎င်းတို့လိုအပ်သောအရာများကို ထုတ်ပြန်ပေးထားပါသည်- skill တစ်ခု၊ သင့်ပရောဂျက်အတွက် မှတ်စုတိုတစ်ခုနှင့် ဖိုင်တစ်ခုတည်းတွင် ပါဝင်သော စာရွက်စာတမ်းအပြည့်အစုံတို့ဖြစ်ပါသည်။

## အမြန်ဆုံးနည်းလမ်း- လင့်ခ်တစ်ခုတည်း

Chat assistant တစ်ခုတွင် စာရွက်စာတမ်းအပြည့်အစုံ၏ လင့်ခ်ဖြင့် သင့်တောင်းဆိုမှုကို စတင်ပါ-

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Assistant သည် လင့်ခ်များကို ဖွင့်၍မရပါက ဖိုင်ကို ဒေါင်းလုဒ်လုပ်ပြီး chat ထဲသို့ ပူးတွဲထည့်သွင်းပါ။

## Cove ထဲတွင်- command တစ်ခုတည်း

Cove တွင် သင့်ပရောဂျက်ကို ဖွင့်ပြီး Help မီနူး သို့မဟုတ် Command Palette (Cove ၏ command အားလုံးကို ရှာဖွေနိုင်သော စာရင်း; ကီးဘုတ်ပေါ်တွင် ⇧⌘P) မှ **Cove SDK: Add Instructions for AI to This Project** ကို run ပါ။ ၎င်းသည် ပရောဂျက်၏ `AGENTS.md` ထဲသို့ Cove SDK အပိုင်းတစ်ခုကို ထည့်သွင်းပေးပြီး `cove-sdk` skill ကို `.agents/skills/` နှင့် `.claude/skills/` ထဲသို့ (လင့်ခ်များအဖြစ်မဟုတ်ဘဲ မိတ္တူများအဖြစ်) ထည့်သွင်းပေးပါသည်။

ဖိုင်များသည် iCloud Drive သို့မဟုတ် Git မှတစ်ဆင့် ပရောဂျက်နှင့်အတူ ပါသွားသောကြောင့် သင့်ကွန်ပျူတာပေါ်ရှိ AI tool က ၎င်းတို့ကို ရှာတွေ့နိုင်ပြီး ၎င်းရေးသားသော script များသည် Cove တွင် run နိုင်ပါသည်။

သင့် API key ဖြင့် သုံးနိုင်သော Cove ၏ ကိုယ်ပိုင် chat ဖြစ်သည့် Cove AI သည် SDK ကို သိရှိပြီးသားဖြစ်ကာ လိုအပ်သည့်အခါတိုင်း တိကျသော method parameter များနှင့် ဥပမာများကို ရှာဖွေကြည့်ရှုနိုင်ပါသည်။ ဘာမှ သီးသန့်ပြင်ဆင်ရန် မလိုပါ။

Cove တွင် sidebar ၌ open-source **Cline** agent ၏ ကိုယ်ပိုင် key ထည့်သုံးနိုင်သော (bring-your-own-key) build တစ်ခုလည်း ပါဝင်ပါသည်။ Cline ကလည်း `AGENTS.md` နှင့် `cove-sdk` skill ကို ဖတ်ရှုနိုင်စေရန် သင့်ပရောဂျက်တွင် အထက်ပါ command ကို run ပါ။

## ကိုယ်တိုင်ထည့်သွင်းခြင်း- skill

Skill ဆိုသည်မှာ လုပ်ငန်းတစ်ခုအတွက် လိုအပ်သည့်အခါ AI tool က ဖတ်ရှုသော ညွှန်ကြားချက် ဖိုင်တွဲတစ်ခုဖြစ်ပါသည်။ Cove SDK skill တွင် လမ်းညွှန်တို (`SKILL.md`)၊ method အားလုံး၏ စာရင်း (`INDEX.md`) နှင့် အပြည့်အစုံ အကိုးအကား (`references/`) တို့ ပါဝင်ပါသည်။

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) ကို ဒေါင်းလုဒ်လုပ်ပြီး zip ဖြည်ပါ။ `cove-sdk` ဟုခေါ်သော ဖိုင်တွဲတစ်ခု ရရှိပါမည်။
2. ထိုဖိုင်တွဲကို သင့် tool က skill များ ရှာဖွေသည့်နေရာတွင် ထားပါ။ Claude Code- သင့်ပရောဂျက်ထဲရှိ `.claude/skills/cove-sdk`၊ သို့မဟုတ် ပရောဂျက်တိုင်းအတွက် `~/.claude/skills/cove-sdk`။ Codex- သင့်ပရောဂျက်ထဲရှိ `.agents/skills/cove-sdk`၊ သို့မဟုတ် `~/.agents/skills/cove-sdk`။
3. "a Cove script that reads the text in a photo" ကဲ့သို့ သင်လိုချင်သည့်အရာကို တောင်းဆိုပါ။ လုပ်ငန်းသည် Cove နှင့်သက်ဆိုင်သည့်အခါ tool သည် skill ကို အလိုအလျောက် ဖွင့်ပါလိမ့်မည်။

Cursor, GitHub Copilot နှင့် skill များကို မဖတ်ရှုနိုင်သော အခြား tool များသည် အောက်ပါမှတ်စုကို အသုံးပြုကြပါသည်။

## မည်သည့် tool အတွက်မဆို- AGENTS.md မှတ်စု

AI tool အများစုသည် သင့်ပရောဂျက်၏ ထိပ်ဆုံးရှိ `AGENTS.md` ဟုခေါ်သော ဖိုင်တစ်ခုကို ဖတ်ရှုကြပါသည်။ [Cove SDK မှတ်စု](https://coveide.app/docs/skill/AGENTS.md) ကို ၎င်းထဲသို့ ကူးထည့်ပါ။ ၎င်းသည် တိုတောင်းပါသည်- Python, Node နှင့် terminal အတွက် စည်းမျဉ်းများ၊ error များ၊ ခွင့်ပြုချက်များ၊ ဖိုင်များနှင့် method တိုင်းကို ရှာဖွေရမည့်နေရာတို့ ပါဝင်ပါသည်။

တူညီသော စာသားသည် `CLAUDE.md` (Claude Code) နှင့် `.github/copilot-instructions.md` (GitHub Copilot) တို့တွင်လည်း အလုပ်လုပ်ပါသည်။

## ရလဒ်ကောင်းများရရှိရန် အကြံပြုချက်များ

- Script မည်သည့်နေရာတွင် run မည်ကို ပြောပါ- "a script for Cove on iPhone"၊ Python, Node သို့မဟုတ် terminal ဖြင့်။
- Cancel (Python တွင် `None`၊ Node တွင် `null`) နှင့် `permission-denied` ကဲ့သို့သော သင်ပြင်ဆင်နိုင်သည့် error များကို ကိုင်တွယ်ဖြေရှင်းရန် တောင်းဆိုပါ။
- iOS က ခွင့်ပြုချက်များ တောင်းခံနိုင်စေရန် script အသစ်ကို app ဖွင့်ထားလျက် Cove တွင် တစ်ကြိမ် run ကြည့်ပါ။
- အမည်တစ်ခု မရှိပါက script သည် error တစ်ခုဖြင့် ရပ်တန့်သွားပါမည်။ Assistant ကို `INDEX.md` ထဲတွင် ထိုအမည်ကို စစ်ဆေးခိုင်းပါ။

## ဖိုင်အားလုံး

| ဖိုင် | ၎င်းသည် အဘယ်နည်း |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI tool များအတွက် Cove ၏ ဝဘ်စာမျက်နှာများနှင့် စာရွက်စာတမ်းများ စာရင်း။ |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | စာရွက်စာတမ်း စာမျက်နှာများချည်းသာ ပါဝင်သော စာရင်း။ |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Markdown ဖိုင်တစ်ခုတည်းတွင် ပါဝင်သော စာရွက်စာတမ်းအပြည့်အစုံ။ |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Zip ဖြည်ရန် ဖိုင်တွဲအဖြစ် ပေးထားသော skill။ |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | [INDEX.md](https://coveide.app/docs/skill/INDEX.md) နှင့် `references/<namespace>.md` တို့ပါဝင်သော skill ၏ လမ်းညွှန်။ |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | ပရောဂျက်တစ်ခု၏ `AGENTS.md` အတွက် မှတ်စု။ |

ဤစာရွက်စာတမ်းများ၏ စာမျက်နှာတိုင်းသည် ၎င်း၏လိပ်စာ နောက်ဆုံး slash နေရာတွင် `.md` ထည့်ထားသည့် ရိုးရှင်းသော Markdown များလည်း ဖြစ်ပါသည်၊ ဥပမာ [docs/getting-started.md](https://coveide.app/docs/getting-started.md)။ စတင်ရန် စာမျက်နှာမှာ [docs/index.md](https://coveide.app/docs/index.md) ဖြစ်ပါသည်။

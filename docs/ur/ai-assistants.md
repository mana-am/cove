# AI اسسٹنٹس کے ساتھ استعمال

ChatGPT، Claude، Codex، Cursor اور GitHub Copilot جیسے AI اسسٹنٹس آپ کے لیے Cove اسکرپٹس لکھ سکتے ہیں، بس انہیں Cove SDK کے بارے میں معلوم ہونا چاہیے۔ Cove وہ سب کچھ شائع کرتا ہے جس کی انہیں ضرورت ہے: ایک skill، آپ کے پروجیکٹ کے لیے ایک مختصر نوٹ، اور مکمل دستاویزات ایک ہی فائل میں۔

## سب سے تیز طریقہ: ایک لنک

کسی چیٹ اسسٹنٹ میں، اپنی درخواست کی شروعات مکمل دستاویزات کے لنک سے کریں:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

اگر اسسٹنٹ لنکس نہیں کھول سکتا، تو اس کے بجائے فائل ڈاؤن لوڈ کریں اور اسے چیٹ میں منسلک کر دیں۔

## Cove میں: ایک کمانڈ

Cove میں اپنا پروجیکٹ کھولیں اور Help مینو یا Command Palette (Cove کی تمام کمانڈز کی تلاش کے قابل فہرست؛ کی بورڈ پر ⇧⌘P) سے **Cove SDK: Add Instructions for AI to This Project** چلائیں۔ یہ پروجیکٹ کی `AGENTS.md` میں ایک Cove SDK سیکشن، اور `.agents/skills/` اور `.claude/skills/` میں `cove-sdk` skill (کاپیوں کے طور پر، لنکس کے طور پر نہیں) شامل کر دیتا ہے۔

یہ فائلیں iCloud Drive یا Git کے ذریعے پروجیکٹ کے ساتھ رہتی ہیں، اس لیے آپ کے کمپیوٹر پر موجود AI ٹول انہیں تلاش کر لیتا ہے، اور جو اسکرپٹس یہ لکھتا ہے وہ Cove میں چلتی ہیں۔

Cove AI، آپ کی API key کے ساتھ Cove کی اپنی چیٹ، پہلے ہی SDK کو جانتی ہے اور ضرورت پڑنے پر درست method parameters اور مثالیں دیکھ سکتی ہے۔ اس میں کچھ سیٹ اپ کرنے کی ضرورت نہیں ہے۔

Cove کے سائڈبار میں اوپن سورس **Cline** ایجنٹ کا bring-your-own-key ورژن بھی شامل ہے۔ اپنے پروجیکٹ میں اوپر دی گئی کمانڈ چلائیں تاکہ Cline بھی `AGENTS.md` اور `cove-sdk` skill پڑھ سکے۔

## دستی طور پر: skill

ایک skill ہدایات کا ایک فولڈر ہوتا ہے جسے AI ٹول اس وقت پڑھتا ہے جب کسی کام کے لیے اس کی ضرورت ہو۔ Cove SDK skill میں ایک مختصر گائیڈ (`SKILL.md`)، ہر method کی فہرست (`INDEX.md`) اور مکمل حوالہ (`references/`) شامل ہے۔

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) ڈاؤن لوڈ کریں اور اسے unzip کریں۔ آپ کو `cove-sdk` نامی ایک فولڈر ملے گا۔
2. اس فولڈر کو وہاں رکھیں جہاں آپ کا ٹول skills تلاش کرتا ہے۔ Claude Code: آپ کے پروجیکٹ میں `.claude/skills/cove-sdk`، یا ہر پروجیکٹ کے لیے `~/.claude/skills/cove-sdk`۔ Codex: آپ کے پروجیکٹ میں `.agents/skills/cove-sdk`، یا `~/.agents/skills/cove-sdk`۔
3. جو آپ چاہتے ہیں وہ مانگیں، مثلاً "a Cove script that reads the text in a photo"۔ جب کام Cove سے متعلق ہو گا تو ٹول خود ہی skill کھول لے گا۔

Cursor، GitHub Copilot اور دیگر ٹولز جو skills نہیں پڑھتے، وہ نیچے دیا گیا نوٹ استعمال کرتے ہیں۔

## کوئی بھی ٹول: AGENTS.md نوٹ

بہت سے AI ٹولز آپ کے پروجیکٹ کے اوپری حصے میں `AGENTS.md` نامی فائل پڑھتے ہیں۔ اس میں [Cove SDK نوٹ](https://coveide.app/docs/skill/AGENTS.md) کاپی کریں۔ یہ مختصر ہے: Python، Node اور ٹرمینل کے اصول، غلطیاں، اجازتیں، فائلیں، اور ہر method کہاں تلاش کرنا ہے۔

یہی متن `CLAUDE.md` (Claude Code) اور `.github/copilot-instructions.md` (GitHub Copilot) میں بھی کام کرتا ہے۔

## بہتر نتائج کے لیے مشورے

- بتائیں کہ اسکرپٹ کہاں چلے گی: "a script for Cove on iPhone"، Python، Node یا ٹرمینل میں۔
- اس سے Cancel (Python میں `None`، Node میں `null`) اور ایسی غلطیاں ہینڈل کرنے کو کہیں جنہیں آپ ٹھیک کر سکتے ہیں، جیسے `permission-denied`۔
- نئی اسکرپٹ کو ایک بار Cove میں ایپ کھلی رکھ کر چلائیں، تاکہ iOS اجازتیں مانگ سکے۔
- اگر کوئی نام موجود نہ ہو، تو اسکرپٹ ایرر کے ساتھ رک جاتی ہے۔ اسسٹنٹ سے `INDEX.md` میں نام چیک کرنے کو کہیں۔

## ہر فائل

| فائل | یہ کیا ہے |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI ٹولز کے لیے Cove کے ویب صفحات اور دستاویزات کی فہرست۔ |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | صرف دستاویزات کے صفحات کی فہرست۔ |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | مکمل دستاویزات ایک ہی Markdown فائل میں۔ |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | skill، unzip کرنے کے لیے ایک فولڈر کے طور پر۔ |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | skill کی گائیڈ، [INDEX.md](https://coveide.app/docs/skill/INDEX.md) اور `references/<namespace>.md` کے ساتھ۔ |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | پروجیکٹ کی `AGENTS.md` کے لیے نوٹ۔ |

ان دستاویزات کا ہر صفحہ سادہ Markdown میں بھی دستیاب ہے، اس کے پتے پر آخری slash کی جگہ `.md` کے ساتھ، مثلاً [docs/getting-started.md](https://coveide.app/docs/getting-started.md)۔ ابتدائی صفحہ [docs/index.md](https://coveide.app/docs/index.md) ہے۔

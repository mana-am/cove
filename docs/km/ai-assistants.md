# ប្រើជាមួយជំនួយការ AI

ជំនួយការ AI ដូចជា ChatGPT, Claude, Codex, Cursor និង GitHub Copilot អាចសរសេរស្គ្រីប Cove ឲ្យអ្នកបាន នៅពេលពួកវាស្គាល់ Cove SDK។ Cove ផ្សព្វផ្សាយអ្វីដែលពួកវាត្រូវការ៖ skill មួយ កំណត់ត្រាខ្លីមួយសម្រាប់គម្រោងរបស់អ្នក និងឯកសារទាំងមូលក្នុងឯកសារតែមួយ។

## វិធីលឿនបំផុត៖ តំណភ្ជាប់តែមួយ

នៅក្នុងជំនួយការជជែក ចាប់ផ្តើមសំណើរបស់អ្នកជាមួយតំណភ្ជាប់ទៅកាន់ឯកសារទាំងមូល៖

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

ប្រសិនបើជំនួយការមិនអាចបើកតំណភ្ជាប់បានទេ សូមទាញយកឯកសារនោះ ហើយភ្ជាប់វាទៅក្នុងការជជែកជំនួសវិញ។

## នៅក្នុង Cove៖ ពាក្យបញ្ជាតែមួយ

បើកគម្រោងរបស់អ្នកនៅក្នុង Cove ហើយដំណើរការ **Cove SDK: Add Instructions for AI to This Project** ពីម៉ឺនុយ Help ឬ Command Palette (បញ្ជីពាក្យបញ្ជាទាំងអស់របស់ Cove ដែលអាចស្វែងរកបាន; ⇧⌘P នៅលើក្តារចុច)។ វានឹងបន្ថែមផ្នែក Cove SDK ទៅក្នុង `AGENTS.md` របស់គម្រោង និង `cove-sdk` skill ទៅក្នុង `.agents/skills/` និង `.claude/skills/` (ជាច្បាប់ចម្លង មិនមែនជាតំណភ្ជាប់ទេ)។

ឯកសារទាំងនោះធ្វើដំណើរជាមួយគម្រោងតាមរយៈ iCloud Drive ឬ Git ដូច្នេះឧបករណ៍ AI នៅលើកុំព្យូទ័ររបស់អ្នកអាចរកពួកវាឃើញ ហើយស្គ្រីបដែលវាសរសេរនឹងដំណើរការនៅក្នុង Cove។

Cove AI ដែលជាការជជែកផ្ទាល់របស់ Cove ជាមួយ API key របស់អ្នក ស្គាល់ SDK រួចជាស្រេច ហើយអាចស្វែងរកប៉ារ៉ាម៉ែត្រវិធីសាស្ត្រពិតប្រាកដ និងឧទាហរណ៍តាមតម្រូវការ។ មិនមានអ្វីត្រូវដំឡើងទេ។

Cove ក៏រួមបញ្ចូលកំណែប្រើ API key ផ្ទាល់ខ្លួនរបស់ភ្នាក់ងារកូដបើកចំហ **Cline** នៅក្នុងរបារចំហៀងផងដែរ។ ដំណើរការពាក្យបញ្ជាខាងលើនៅក្នុងគម្រោងរបស់អ្នក ដើម្បីឲ្យ Cline អាន `AGENTS.md` និង `cove-sdk` skill ផងដែរ។

## ដោយដៃ៖ skill

skill គឺជាថតឯកសារនៃការណែនាំដែលឧបករណ៍ AI អាននៅពេលកិច្ចការត្រូវការវា។ Cove SDK skill មានមគ្គុទ្ទេសក៍ខ្លី (`SKILL.md`) បញ្ជីវិធីសាស្ត្រនីមួយៗ (`INDEX.md`) និងឯកសារយោងពេញលេញ (`references/`)។

1. ទាញយក [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) ហើយពន្លាវា។ អ្នកនឹងទទួលបានថតឯកសារឈ្មោះ `cove-sdk`។
2. ដាក់ថតឯកសារនោះនៅកន្លែងដែលឧបករណ៍របស់អ្នកស្វែងរក skills។ Claude Code៖ `.claude/skills/cove-sdk` នៅក្នុងគម្រោងរបស់អ្នក ឬ `~/.claude/skills/cove-sdk` សម្រាប់គ្រប់គម្រោង។ Codex៖ `.agents/skills/cove-sdk` នៅក្នុងគម្រោងរបស់អ្នក ឬ `~/.agents/skills/cove-sdk`។
3. សួររកអ្វីដែលអ្នកចង់បាន ដូចជា "a Cove script that reads the text in a photo"។ ឧបករណ៍នឹងបើក skill ដោយខ្លួនឯងនៅពេលកិច្ចការនោះទាក់ទងនឹង Cove។

Cursor, GitHub Copilot និងឧបករណ៍ផ្សេងទៀតដែលមិនអាន skills ប្រើកំណត់ត្រាខាងក្រោម។

## ឧបករណ៍ណាមួយ៖ កំណត់ត្រា AGENTS.md

ឧបករណ៍ AI ជាច្រើនអានឯកសារឈ្មោះ `AGENTS.md` នៅផ្នែកខាងលើនៃគម្រោងរបស់អ្នក។ ចម្លង [កំណត់ត្រា Cove SDK](https://coveide.app/docs/skill/AGENTS.md) ចូលទៅក្នុងវា។ វាខ្លី៖ វិធានសម្រាប់ Python, Node និង terminal, កំហុស, សិទ្ធិអនុញ្ញាត, ឯកសារ និងកន្លែងស្វែងរកវិធីសាស្ត្រនីមួយៗ។

អត្ថបទដូចគ្នានេះដំណើរការនៅក្នុង `CLAUDE.md` (Claude Code) និង `.github/copilot-instructions.md` (GitHub Copilot)។

## គន្លឹះសម្រាប់លទ្ធផលល្អ

- ប្រាប់កន្លែងដែលស្គ្រីបដំណើរការ៖ "a script for Cove on iPhone" ជា Python, Node ឬ terminal។
- សុំឲ្យវាដោះស្រាយ Cancel (`None` នៅក្នុង Python, `null` នៅក្នុង Node) និងកំហុសដែលអ្នកអាចជួសជុលបាន ដូចជា `permission-denied`។
- ដំណើរការស្គ្រីបថ្មីម្តងនៅក្នុង Cove ដោយបើកកម្មវិធី ដើម្បីឲ្យ iOS អាចសុំសិទ្ធិអនុញ្ញាត។
- ប្រសិនបើឈ្មោះមិនមានទេ ស្គ្រីបនឹងឈប់ដោយមានកំហុស។ សុំឲ្យជំនួយការពិនិត្យឈ្មោះនៅក្នុង `INDEX.md`។

## ឯកសារនីមួយៗ

| ឯកសារ | វាគឺជាអ្វី |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | បញ្ជីទំព័រគេហទំព័រ និងឯកសាររបស់ Cove សម្រាប់ឧបករណ៍ AI។ |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | បញ្ជីទំព័រឯកសារតែប៉ុណ្ណោះ។ |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | ឯកសារទាំងមូលក្នុងឯកសារ Markdown តែមួយ។ |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | skill ជាថតឯកសារសម្រាប់ពន្លា។ |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | មគ្គុទ្ទេសក៍របស់ skill ជាមួយ [INDEX.md](https://coveide.app/docs/skill/INDEX.md) និង `references/<namespace>.md`។ |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | កំណត់ត្រាសម្រាប់ `AGENTS.md` របស់គម្រោង។ |

ទំព័រនីមួយៗនៃឯកសារទាំងនេះក៏ជា Markdown ធម្មតាផងដែរ នៅអាសយដ្ឋានរបស់វាដោយដាក់ `.md` ជំនួសសញ្ញាទ្រង់ទ្រាយចុងក្រោយ ដូចជា [docs/getting-started.md](https://coveide.app/docs/getting-started.md)។ ទំព័រចាប់ផ្តើមគឺ [docs/index.md](https://coveide.app/docs/index.md)។

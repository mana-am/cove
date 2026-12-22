# AI ସହାୟକଙ୍କ ସହ ବ୍ୟବହାର

ChatGPT, Claude, Codex, Cursor ଏବଂ GitHub Copilot ଭଳି AI ସହାୟକମାନେ Cove SDK ବିଷୟରେ ଜାଣିବା ପରେ ଆପଣଙ୍କ ପାଇଁ Cove ସ୍କ୍ରିପ୍ଟ ଲେଖିପାରିବେ। ସେମାନଙ୍କୁ ଯାହା ଦରକାର, Cove ତାହା ପ୍ରକାଶ କରେ: ଏକ ସ୍କିଲ୍, ଆପଣଙ୍କ ପ୍ରୋଜେକ୍ଟ ପାଇଁ ଏକ ଛୋଟ ନୋଟ୍ ଏବଂ ଗୋଟିଏ ଫାଇଲରେ ସମ୍ପୂର୍ଣ୍ଣ ଡକ୍ୟୁମେଣ୍ଟେସନ୍।

## ସବୁଠାରୁ ଦ୍ରୁତ ଉପାୟ: ଗୋଟିଏ ଲିଙ୍କ୍

ଏକ ଚାଟ୍ ସହାୟକରେ, ସମ୍ପୂର୍ଣ୍ଣ ଡକ୍ୟୁମେଣ୍ଟେସନ୍ ଲିଙ୍କ୍ ସହିତ ଆପଣଙ୍କ ଅନୁରୋଧ ଆରମ୍ଭ କରନ୍ତୁ:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

ଯଦି ସହାୟକ ଲିଙ୍କ୍ ଖୋଲିପାରୁନାହାଁନ୍ତି, ତେବେ ଫାଇଲ୍ ଡାଉନଲୋଡ୍ କରି ଚାଟ୍‌ରେ ଆଟାଚ୍ କରନ୍ତୁ।

## Cove ରେ: ଗୋଟିଏ କମାଣ୍ଡ୍

Cove ରେ ଆପଣଙ୍କ ପ୍ରୋଜେକ୍ଟ ଖୋଲନ୍ତୁ ଏବଂ Help ମେନୁ କିମ୍ବା Command Palette (Cove ର ସମସ୍ତ କମାଣ୍ଡ୍‌ର ସର୍ଚ୍ଚଯୋଗ୍ୟ ତାଲିକା; କିବୋର୍ଡରେ ⇧⌘P) ରୁ **Cove SDK: Add Instructions for AI to This Project** ଚଲାନ୍ତୁ। ଏହା ପ୍ରୋଜେକ୍ଟର `AGENTS.md` ରେ ଏକ Cove SDK ସେକ୍ସନ୍ ଏବଂ `.agents/skills/` ଓ `.claude/skills/` ରେ `cove-sdk` ସ୍କିଲ୍ (ଲିଙ୍କ୍ ନୁହେଁ, କପି ଭାବରେ) ଯୋଗ କରେ।

ଫାଇଲଗୁଡ଼ିକ iCloud Drive କିମ୍ବା Git ମାଧ୍ୟମରେ ପ୍ରୋଜେକ୍ଟ ସହିତ ଯାତ୍ରା କରେ, ତେଣୁ ଆପଣଙ୍କ କମ୍ପ୍ୟୁଟରରେ ଥିବା AI ଟୁଲ୍ ସେଗୁଡ଼ିକୁ ପାଇଯାଏ ଏବଂ ଏହା ଲେଖୁଥିବା ସ୍କ୍ରିପ୍ଟଗୁଡ଼ିକ Cove ରେ ଚାଲେ।

Cove AI, ଆପଣଙ୍କ API key ସହିତ Cove ର ନିଜସ୍ୱ ଚାଟ୍, ପୂର୍ବରୁ SDK ଜାଣେ ଏବଂ ଆବଶ୍ୟକ ଅନୁଯାୟୀ ସଠିକ୍ ମେଥଡ୍ ପାରାମିଟର ଏବଂ ଉଦାହରଣ ଖୋଜିପାରେ। ଏଥିପାଇଁ କିଛି ସେଟ୍ ଅପ୍ କରିବାକୁ ପଡ଼େ ନାହିଁ।

Cove ସାଇଡବାରରେ ଓପନ୍-ସୋର୍ସ **Cline** ଏଜେଣ୍ଟର ଏକ bring-your-own-key ବିଲ୍ଡ ମଧ୍ୟ ଅନ୍ତର୍ଭୁକ୍ତ କରେ। ଆପଣଙ୍କ ପ୍ରୋଜେକ୍ଟରେ ଉପରୋକ୍ତ କମାଣ୍ଡ୍ ଚଲାନ୍ତୁ ଯାହାଫଳରେ Cline ମଧ୍ୟ `AGENTS.md` ଏବଂ `cove-sdk` ସ୍କିଲ୍ ପଢ଼ିପାରିବ।

## ହାତରେ: ସ୍କିଲ୍

ସ୍କିଲ୍ ହେଉଛି ନିର୍ଦ୍ଦେଶାବଳୀର ଏକ ଫୋଲ୍ଡର୍ ଯାହାକୁ ଏକ AI ଟୁଲ୍ କାମ ଆବଶ୍ୟକ ହେଲେ ପଢ଼େ। Cove SDK ସ୍କିଲ୍‌ରେ ଏକ ଛୋଟ ଗାଇଡ୍ (`SKILL.md`), ପ୍ରତ୍ୟେକ ମେଥଡ୍‌ର ଏକ ତାଲିକା (`INDEX.md`) ଏବଂ ସମ୍ପୂର୍ଣ୍ଣ ରେଫରେନ୍ସ (`references/`) ଅଛି।

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) ଡାଉନଲୋଡ୍ କରି ଅନ୍‌ଜିପ୍ କରନ୍ତୁ। ଆପଣ `cove-sdk` ନାମକ ଏକ ଫୋଲ୍ଡର୍ ପାଇବେ।
2. ଆପଣଙ୍କ ଟୁଲ୍ ଯେଉଁଠାରେ ସ୍କିଲ୍ ଖୋଜେ ସେହି ସ୍ଥାନରେ ସେହି ଫୋଲ୍ଡର୍ ରଖନ୍ତୁ। Claude Code: ଆପଣଙ୍କ ପ୍ରୋଜେକ୍ଟରେ `.claude/skills/cove-sdk`, କିମ୍ବା ପ୍ରତ୍ୟେକ ପ୍ରୋଜେକ୍ଟ ପାଇଁ `~/.claude/skills/cove-sdk`। Codex: ଆପଣଙ୍କ ପ୍ରୋଜେକ୍ଟରେ `.agents/skills/cove-sdk`, କିମ୍ବା `~/.agents/skills/cove-sdk`।
3. ଆପଣ ଯାହା ଚାହୁଁଛନ୍ତି ତାହା ମାଗନ୍ତୁ, ଯେପରିକି "a Cove script that reads the text in a photo"। କାମଟି Cove ବିଷୟରେ ହୋଇଥିଲେ ଟୁଲ୍ ଆପେ ଆପେ ସ୍କିଲ୍ ଖୋଲିବ।

Cursor, GitHub Copilot ଏବଂ ସ୍କିଲ୍ ପଢ଼ୁନଥିବା ଅନ୍ୟ ଟୁଲ୍‌ଗୁଡ଼ିକ ନିମ୍ନରେ ଥିବା ନୋଟ୍ ବ୍ୟବହାର କରନ୍ତି।

## ଯେକୌଣସି ଟୁଲ୍: AGENTS.md ନୋଟ୍

ଅନେକ AI ଟୁଲ୍ ଆପଣଙ୍କ ପ୍ରୋଜେକ୍ଟର ଶୀର୍ଷରେ ଥିବା `AGENTS.md` ନାମକ ଏକ ଫାଇଲ୍ ପଢ଼ନ୍ତି। ଏଥିରେ [Cove SDK ନୋଟ୍](https://coveide.app/docs/skill/AGENTS.md) କପି କରନ୍ତୁ। ଏହା ଛୋଟ ଅଟେ: Python, Node ଏବଂ ଟର୍ମିନାଲ୍ ପାଇଁ ନିୟମ, ତ୍ରୁଟି, ଅନୁମତି, ଫାଇଲ୍ ଏବଂ ପ୍ରତ୍ୟେକ ମେଥଡ୍ କେଉଁଠାରେ ମିଳିବ।

ସମାନ ଟେକ୍ସଟ୍ `CLAUDE.md` (Claude Code) ଏବଂ `.github/copilot-instructions.md` (GitHub Copilot) ରେ କାମ କରେ।

## ଭଲ ଫଳାଫଳ ପାଇଁ ଟିପ୍ସ

- ସ୍କ୍ରିପ୍ଟ କେଉଁଠାରେ ଚାଲିବ କୁହନ୍ତୁ: Python, Node କିମ୍ବା ଟର୍ମିନାଲ୍‌ରେ "a script for Cove on iPhone"।
- Cancel (Python ରେ `None`, Node ରେ `null`) ଏବଂ ଆପଣ ଠିକ୍ କରିପାରୁଥିବା ତ୍ରୁଟି, ଯେପରିକି `permission-denied`, ହ୍ୟାଣ୍ଡେଲ୍ କରିବାକୁ କୁହନ୍ତୁ।
- ଆପ୍ ଖୋଲା ଥିବା ଅବସ୍ଥାରେ Cove ରେ ନୂଆ ସ୍କ୍ରିପ୍ଟକୁ ଥରେ ଚଲାନ୍ତୁ, ଯାହାଫଳରେ iOS ଅନୁମତି ମାଗିପାରିବ।
- ଯଦି କୌଣସି ନାମ ବିଦ୍ୟମାନ ନଥାଏ, ତେବେ ସ୍କ୍ରିପ୍ଟ ଏକ ତ୍ରୁଟି ସହିତ ବନ୍ଦ ହୋଇଯାଏ। ସହାୟକଙ୍କୁ `INDEX.md` ରେ ନାମ ଯାଞ୍ଚ କରିବାକୁ କୁହନ୍ତୁ।

## ପ୍ରତ୍ୟେକ ଫାଇଲ୍

| ଫାଇଲ୍ | ଏହା କ’ଣ |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI ଟୁଲ୍‌ଗୁଡ଼ିକ ପାଇଁ Cove ର ୱେବ୍ ପୃଷ୍ଠା ଏବଂ ଡକ୍ସର ଏକ ତାଲିକା। |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | କେବଳ ଡକ୍ୟୁମେଣ୍ଟେସନ୍ ପୃଷ୍ଠାଗୁଡ଼ିକର ଏକ ତାଲିକା। |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | ଗୋଟିଏ Markdown ଫାଇଲ୍‌ରେ ସମ୍ପୂର୍ଣ୍ଣ ଡକ୍ୟୁମେଣ୍ଟେସନ୍। |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | ଅନ୍‌ଜିପ୍ କରିବା ପାଇଁ ଏକ ଫୋଲ୍ଡର୍ ଭାବରେ ସ୍କିଲ୍। |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | [INDEX.md](https://coveide.app/docs/skill/INDEX.md) ଏବଂ `references/<namespace>.md` ସହିତ ସ୍କିଲ୍‌ର ଗାଇଡ୍। |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | ଏକ ପ୍ରୋଜେକ୍ଟର `AGENTS.md` ପାଇଁ ନୋଟ୍। |

ଏହି ଡକ୍ସର ପ୍ରତ୍ୟେକ ପୃଷ୍ଠା ଶେଷ ସ୍ଲାଶ୍ ବଦଳରେ `.md` ସହିତ ଏହାର ଠିକଣାରେ ସାଦା Markdown ଭାବରେ ମଧ୍ୟ ଉପଲବ୍ଧ, ଯେପରିକି [docs/getting-started.md](https://coveide.app/docs/getting-started.md)। ଆରମ୍ଭ ପୃଷ୍ଠାଟି ହେଉଛି [docs/index.md](https://coveide.app/docs/index.md)।

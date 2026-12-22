# ከ AI ረዳቶች ጋር ይጠቀሙ

እንደ ChatGPT፣ Claude፣ Codex፣ Cursor እና GitHub Copilot ያሉ የ AI ረዳቶች የ Cove SDKን ካወቁ በኋላ የ Cove ስክሪፕቶችን ሊጽፉልዎ ይችላሉ። Cove የሚያስፈልጋቸውን ነገር ያትማል፦ አንድ skill፣ ለፕሮጀክትዎ አጭር ማስታወሻ እና ሙሉውን ሰነድ በአንድ ፋይል ውስጥ።

## ፈጣኑ መንገድ፦ አንድ አገናኝ

በቻት ረዳት ውስጥ፣ ጥያቄዎን ወደ ሙሉው ሰነድ በሚወስደው አገናኝ ይጀምሩ፦

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

ረዳቱ አገናኞችን መክፈት ካልቻለ፣ በምትኩ ፋይሉን አውርደው ከቻቱ ጋር ያያይዙት።

## በ Cove ውስጥ፦ አንድ ትዕዛዝ

ፕሮጀክትዎን በ Cove ውስጥ ይክፈቱ እና ከ Help ምናሌ ወይም ከ Command Palette (የሁሉም የ Cove ትዕዛዞች ሊፈለግ የሚችል ዝርዝር፤ በቁልፍ ሰሌዳ ላይ ⇧⌘P) **Cove SDK: Add Instructions for AI to This Project**ን ያስኪዱ። የ Cove SDK ክፍልን ወደ ፕሮጀክቱ `AGENTS.md`፣ እንዲሁም የ `cove-sdk` skillን ወደ `.agents/skills/` እና `.claude/skills/` (እንደ ቅጂዎች እንጂ እንደ አገናኞች አይደለም) ያክላል።

ፋይሎቹ ከፕሮጀክቱ ጋር በ iCloud Drive ወይም Git በኩል ይጓዛሉ፣ ስለዚህ በኮምፒውተርዎ ላይ ያለው የ AI መሣሪያ ያገኛቸዋል፣ እና የሚጽፋቸው ስክሪፕቶች በ Cove ውስጥ ይሰራሉ።

Cove AI፣ በእርስዎ API key የሚሰራ የ Cove የራሱ ቻት፣ SDKን አስቀድሞ ያውቃል እና በሚፈልጉበት ጊዜ ትክክለኛ የ method መለኪያዎችን እና ምሳሌዎችን መፈለግ ይችላል። ማዋቀር የሚያስፈልገው ምንም ነገር የለም።

Cove እንዲሁም በጎን አሞሌው ውስጥ የ open-source **Cline** ወኪል የራስዎን-key-የሚያመጡበት ስሪት ያካትታል። Clineም `AGENTS.md`ን እና `cove-sdk` skillን እንዲያነብ ከላይ ያለውን ትዕዛዝ በፕሮጀክትዎ ውስጥ ያስኪዱ።

## በእጅ፦ skill

skill አንድ ተግባር በሚፈልግበት ጊዜ የ AI መሣሪያ የሚያነበው የመመሪያዎች አቃፊ ነው። የ Cove SDK skill አጭር መመሪያ (`SKILL.md`)፣ የእያንዳንዱን method ዝርዝር (`INDEX.md`) እና ሙሉ ማጣቀሻ (`references/`) አለው።

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip)ን ያውርዱ እና unzip ያድርጉት። `cove-sdk` የሚባል አቃፊ ያገኛሉ።
2. መሣሪያዎ skillsን በሚፈልግበት ቦታ ያንን አቃፊ ያስቀምጡት። Claude Code፦ በፕሮጀክትዎ ውስጥ `.claude/skills/cove-sdk`፣ ወይም ለእያንዳንዱ ፕሮጀክት `~/.claude/skills/cove-sdk`። Codex፦ በፕሮጀክትዎ ውስጥ `.agents/skills/cove-sdk`፣ ወይም `~/.agents/skills/cove-sdk`።
3. የሚፈልጉትን ይጠይቁ፣ ለምሳሌ "በፎቶ ውስጥ ያለውን ጽሑፍ የሚያነብ የ Cove ስክሪፕት"። ተግባሩ ስለ Cove ሲሆን መሣሪያው skillን በራሱ ይከፍታል።

Cursor፣ GitHub Copilot እና skillsን የማያነቡ ሌሎች መሣሪያዎች ከታች ያለውን ማስታወሻ ይጠቀማሉ።

## ማንኛውም መሣሪያ፦ የ AGENTS.md ማስታወሻ

ብዙ የ AI መሣሪያዎች በፕሮጀክትዎ አናት ላይ `AGENTS.md` የሚባል ፋይል ያነባሉ። [የ Cove SDK ማስታወሻን](https://coveide.app/docs/skill/AGENTS.md) ወደ እሱ ይቅዱት። አጭር ነው፦ ለ Python፣ Node እና ተርሚናል የሚሆኑ ደንቦች፣ ስህተቶች፣ ፈቃዶች፣ ፋይሎች እና እያንዳንዱን method የት ማግኘት እንደሚቻል።

ተመሳሳዩ ጽሑፍ በ `CLAUDE.md` (Claude Code) እና `.github/copilot-instructions.md` (GitHub Copilot) ውስጥ ይሰራል።

## ለጥሩ ውጤቶች ምክሮች

- ስክሪፕቱ የት እንደሚሰራ ይናገሩ፦ "በ iPhone ላይ ለ Cove የሚሆን ስክሪፕት"፣ በ Python፣ Node ወይም ተርሚናል ውስጥ።
- ሰርዝን (`None` በ Python፣ `null` በ Node) እና ማስተካከል የሚችሏቸውን ስህተቶች፣ ለምሳሌ `permission-denied`ን እንዲይዝ ይጠይቁት።
- iOS ፈቃዶችን መጠየቅ እንዲችል አዲሱን ስክሪፕት መተግበሪያው ክፍት ሆኖ በ Cove ውስጥ አንድ ጊዜ ያስኪዱት።
- አንድ ስም ከሌለ፣ ስክሪፕቱ በስህተት ይቆማል። ረዳቱ ስሙን በ `INDEX.md` ውስጥ እንዲያረጋግጥ ይጠይቁት።

## እያንዳንዱ ፋይል

| ፋይል | ምንድን ነው |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | ለ AI መሣሪያዎች የ Cove ድረ-ገጾች እና ሰነዶች ዝርዝር። |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | የሰነድ ገጾች ዝርዝር ብቻ። |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | ሙሉው ሰነድ በአንድ Markdown ፋይል ውስጥ። |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | skill፣ unzip ለማድረግ እንደ አቃፊ። |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | የ skill መመሪያ፣ ከ [INDEX.md](https://coveide.app/docs/skill/INDEX.md) እና `references/<namespace>.md` ጋር። |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | ለፕሮጀክት `AGENTS.md` የሚሆን ማስታወሻ። |

እያንዳንዱ የእነዚህ ሰነዶች ገጽ እንዲሁ በመጨረሻው slash ምትክ `.md` ባለው አድራሻው ላይ ተራ Markdown ነው፣ ለምሳሌ [docs/getting-started.md](https://coveide.app/docs/getting-started.md)። መነሻ ገጹ [docs/index.md](https://coveide.app/docs/index.md) ነው።

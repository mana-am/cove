# AI සහායකයින් සමඟ භාවිතය

ChatGPT, Claude, Codex, Cursor සහ GitHub Copilot වැනි AI සහායකයින්ට Cove SDK පිළිබඳව දැනගත් පසු ඔබ වෙනුවෙන් Cove ස්ක්‍රිප්ට් ලිවිය හැකිය. ඔවුන්ට අවශ්‍ය දේ Cove ප්‍රකාශයට පත් කරයි: skill එකක්, ඔබේ ව්‍යාපෘතිය සඳහා කෙටි සටහනක් සහ සම්පූර්ණ ලේඛනගත කිරීම එකම ගොනුවකින්.

## ඉක්මන්ම ක්‍රමය: එක සබැඳියක්

චැට් සහායකයෙකු තුළ, සම්පූර්ණ ලේඛනගත කිරීම වෙත යන සබැඳියෙන් ඔබේ ඉල්ලීම ආරම්භ කරන්න:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

සහායකයාට සබැඳි විවෘත කළ නොහැකි නම්, ගොනුව බාගත කර ඒ වෙනුවට චැට් එකට අමුණන්න.

## Cove තුළ: එක විධානයක්

Cove තුළ ඔබේ ව්‍යාපෘතිය විවෘත කර Help මෙනුවෙන් හෝ Command Palette (Cove හි සියලුම විධාන සෙවිය හැකි ලැයිස්තුව; යතුරුපුවරුවේ ⇧⌘P) වෙතින් **Cove SDK: Add Instructions for AI to This Project** ක්‍රියාත්මක කරන්න. එමගින් ව්‍යාපෘතියේ `AGENTS.md` වෙත Cove SDK කොටසක් ද, `.agents/skills/` සහ `.claude/skills/` වෙත `cove-sdk` skill එක ද (සබැඳි ලෙස නොව පිටපත් ලෙස) එක් කරයි.

මෙම ගොනු iCloud Drive හෝ Git හරහා ව්‍යාපෘතිය සමඟ ගමන් කරන බැවින්, ඔබේ පරිගණකයේ ඇති AI මෙවලම ඒවා සොයා ගන්නා අතර, එය ලියන ස්ක්‍රිප්ට් Cove තුළ ක්‍රියාත්මක වේ.

ඔබේ API යතුර සමඟ ක්‍රියාත්මක වන Cove හිම චැට් එක වන Cove AI, දැනටමත් SDK දන්නා අතර අවශ්‍ය විටෙක නිවැරදි ක්‍රම පරාමිතීන් (method parameters) සහ උදාහරණ සොයා බැලිය හැකිය. සැකසීමට කිසිවක් නැත.

Cove හි පැති තීරුවේ විවෘත මූලාශ්‍ර **Cline** නියෝජිතයාගේ ඔබේම යතුර ගෙන එන (bring-your-own-key) අනුවාදයක් ද ඇතුළත් වේ. Cline හට ද `AGENTS.md` සහ `cove-sdk` skill කියවීමට හැකි වන පරිදි ඔබේ ව්‍යාපෘතියේ ඉහත විධානය ක්‍රියාත්මක කරන්න.

## අතින්: skill එක

skill එකක් යනු කාර්යයකට අවශ්‍ය වූ විට AI මෙවලමක් විසින් කියවනු ලබන උපදෙස් අඩංගු ෆෝල්ඩරයකි. Cove SDK skill එකේ කෙටි මාර්ගෝපදේශයක් (`SKILL.md`), සෑම ක්‍රමයකම ලැයිස්තුවක් (`INDEX.md`) සහ සම්පූර්ණ යොමුව (`references/`) ඇත.

1. [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) බාගත කර unzip කරන්න. ඔබට `cove-sdk` නමින් ෆෝල්ඩරයක් ලැබේ.
2. ඔබේ මෙවලම skills සොයන ස්ථානයේ එම ෆෝල්ඩරය තබන්න. Claude Code: ඔබේ ව්‍යාපෘතියේ `.claude/skills/cove-sdk`, හෝ සෑම ව්‍යාපෘතියක් සඳහාම `~/.claude/skills/cove-sdk`. Codex: ඔබේ ව්‍යාපෘතියේ `.agents/skills/cove-sdk`, හෝ `~/.agents/skills/cove-sdk`.
3. ඔබට අවශ්‍ය දේ ඉල්ලන්න, උදාහරණයක් ලෙස "ඡායාරූපයක ඇති පෙළ කියවන Cove ස්ක්‍රිප්ට් එකක්". කාර්යය Cove ගැන වන විට මෙවලම විසින්ම skill එක විවෘත කරයි.

Cursor, GitHub Copilot සහ skills නොකියවන අනෙකුත් මෙවලම් පහත සටහන භාවිතා කරයි.

## ඕනෑම මෙවලමක්: AGENTS.md සටහන

බොහෝ AI මෙවලම් ඔබේ ව්‍යාපෘතියේ ඉහළින්ම ඇති `AGENTS.md` නම් ගොනුවක් කියවයි. [Cove SDK සටහන](https://coveide.app/docs/skill/AGENTS.md) එයට පිටපත් කරන්න. එය කෙටි ය: Python, Node සහ ටර්මිනලය සඳහා වන නීති, දෝෂ, අවසර, ගොනු සහ සෑම ක්‍රමයක්ම සොයා ගත යුතු ස්ථානය එහි ඇත.

එම පෙළම `CLAUDE.md` (Claude Code) සහ `.github/copilot-instructions.md` (GitHub Copilot) තුළ ද ක්‍රියා කරයි.

## හොඳ ප්‍රතිඵල සඳහා ඉඟි

- ස්ක්‍රිප්ටය ක්‍රියාත්මක වන ස්ථානය පවසන්න: "iPhone මත Cove සඳහා ස්ක්‍රිප්ට් එකක්", Python, Node හෝ ටර්මිනලය තුළ.
- Cancel (Python හි `None`, Node හි `null`) සහ `permission-denied` වැනි ඔබට නිවැරදි කළ හැකි දෝෂ හැසිරවීමට එයින් ඉල්ලන්න.
- iOS හට අවසර ඉල්ලීමට හැකි වන පරිදි, යෙදුම විවෘතව තබාගෙන Cove තුළ නව ස්ක්‍රිප්ටය එක් වරක් ක්‍රියාත්මක කරන්න.
- නමක් නොපවතී නම්, ස්ක්‍රිප්ටය දෝෂයක් සමඟ නතර වේ. `INDEX.md` හි නම පරීක්ෂා කරන ලෙස සහායකයාගෙන් ඉල්ලන්න.

## සෑම ගොනුවක්ම

| ගොනුව | එය කුමක්ද |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | AI මෙවලම් සඳහා Cove හි වෙබ් පිටු සහ ලේඛන ලැයිස්තුවක්. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | ලේඛන පිටු පමණක් ඇති ලැයිස්තුවක්. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | සම්පූර්ණ ලේඛනගත කිරීම එක Markdown ගොනුවකින්. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | unzip කිරීමට ඇති ෆෝල්ඩරයක් ලෙස skill එක. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | [INDEX.md](https://coveide.app/docs/skill/INDEX.md) සහ `references/<namespace>.md` සමඟ skill හි මාර්ගෝපදේශය. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | ව්‍යාපෘතියක `AGENTS.md` සඳහා සටහන. |

මෙම ලේඛනවල සෑම පිටුවක්ම එහි ලිපිනයේ අවසාන slash එක වෙනුවට `.md` යෙදූ විට සාමාන්‍ය Markdown ලෙස ද පවතී, උදාහරණයක් ලෙස [docs/getting-started.md](https://coveide.app/docs/getting-started.md). ආරම්භක පිටුව [docs/index.md](https://coveide.app/docs/index.md) වේ.

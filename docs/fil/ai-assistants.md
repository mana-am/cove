# Gamitin sa mga AI assistant

Maaaring sumulat ng mga Cove script para sa iyo ang mga AI assistant gaya ng ChatGPT, Claude, Codex, Cursor at GitHub Copilot, kapag alam na nila ang Cove SDK. Inilalathala ng Cove ang kailangan nila: isang skill, isang maikling note para sa iyong proyekto, at ang buong dokumentasyon sa isang file.

## Ang pinakamabilis na paraan: isang link

Sa isang chat assistant, simulan ang iyong kahilingan gamit ang link sa buong dokumentasyon:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Kung hindi mabuksan ng assistant ang mga link, i-download ang file at i-attach ito sa chat sa halip.

## Sa Cove: isang command

Buksan ang iyong proyekto sa Cove at patakbuhin ang **Cove SDK: Add Instructions for AI to This Project** mula sa Help menu o sa Command Palette (ang nahahanap na listahan ng lahat ng command ng Cove; ⇧⌘P sa keyboard). Nagdaragdag ito ng seksyon ng Cove SDK sa `AGENTS.md` ng proyekto, at ng `cove-sdk` skill sa `.agents/skills/` at `.claude/skills/` (bilang mga kopya, hindi mga link).

Sumasama ang mga file sa proyekto sa pamamagitan ng iCloud Drive o Git, kaya nahahanap sila ng AI tool sa iyong computer, at gumagana sa Cove ang mga script na isinulat nito.

Alam na ng Cove AI, ang sariling chat ng Cove gamit ang iyong API key, ang SDK at maaari itong maghanap ng eksaktong mga parameter ng method at halimbawa kapag kailangan. Walang kailangang i-set up.

May kasama ring bring-your-own-key build ng open-source na **Cline** agent ang Cove sa sidebar. Patakbuhin ang command sa itaas sa iyong proyekto para mabasa rin ng Cline ang `AGENTS.md` at ang `cove-sdk` skill.

## Mano-mano: ang skill

Ang skill ay isang folder ng mga tagubilin na binabasa ng isang AI tool kapag kailangan ito ng isang gawain. Ang Cove SDK skill ay may maikling gabay (`SKILL.md`), listahan ng bawat method (`INDEX.md`) at buong sanggunian (`references/`).

1. I-download ang [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) at i-unzip ito. Makakakuha ka ng folder na tinatawag na `cove-sdk`.
2. Ilagay ang folder na iyon kung saan naghahanap ng mga skill ang iyong tool. Claude Code: `.claude/skills/cove-sdk` sa iyong proyekto, o `~/.claude/skills/cove-sdk` para sa bawat proyekto. Codex: `.agents/skills/cove-sdk` sa iyong proyekto, o `~/.agents/skills/cove-sdk`.
3. Hilingin ang gusto mo, gaya ng "isang Cove script na nagbabasa ng text sa isang larawan". Kusang binubuksan ng tool ang skill kapag tungkol sa Cove ang gawain.

Ang note sa ibaba ang ginagamit ng Cursor, GitHub Copilot at iba pang tool na hindi nagbabasa ng mga skill.

## Anumang tool: ang AGENTS.md note

Maraming AI tool ang nagbabasa ng file na tinatawag na `AGENTS.md` sa pinakaitaas ng iyong proyekto. Kopyahin [ang Cove SDK note](https://coveide.app/docs/skill/AGENTS.md) dito. Maikli lang ito: ang mga panuntunan para sa Python, Node at terminal, mga error, mga pahintulot, mga file, at kung saan mahahanap ang bawat method.

Gumagana rin ang parehong text sa `CLAUDE.md` (Claude Code) at `.github/copilot-instructions.md` (GitHub Copilot).

## Mga tip para sa magagandang resulta

- Sabihin kung saan tatakbo ang script: "isang script para sa Cove sa iPhone", sa Python, Node o sa terminal.
- Hilingin ditong hawakan ang Cancel (`None` sa Python, `null` sa Node) at mga error na maaari mong ayusin, gaya ng `permission-denied`.
- Patakbuhin nang isang beses ang bagong script sa Cove habang bukas ang app, para makahingi ng mga pahintulot ang iOS.
- Kung walang ganoong pangalan, hihinto ang script nang may error. Hilingin sa assistant na tingnan ang pangalan sa `INDEX.md`.

## Bawat file

| File | Ano ito |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Listahan ng mga web page at docs ng Cove, para sa mga AI tool. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Listahan ng mga documentation page lamang. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Ang buong dokumentasyon sa isang Markdown file. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Ang skill, bilang folder na ia-unzip. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Ang gabay ng skill, kasama ang [INDEX.md](https://coveide.app/docs/skill/INDEX.md) at `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Ang note para sa `AGENTS.md` ng isang proyekto. |

Ang bawat page ng docs na ito ay plain Markdown din, sa address nito na may `.md` kapalit ng huling slash, gaya ng [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Ang panimulang page ay [docs/index.md](https://coveide.app/docs/index.md).

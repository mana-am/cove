# Користење со AI асистенти

AI асистентите како ChatGPT, Claude, Codex, Cursor и GitHub Copilot можат да пишуваат скрипти за Cove наместо вас, откако ќе го запознаат Cove SDK. Cove го објавува сето она што им е потребно: skill, кратка белешка за вашиот проект и целата документација во една датотека.

## Најбрзиот начин: еден линк

Во чат-асистент, започнете го вашето барање со линкот до целата документација:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Ако асистентот не може да отвора линкови, преземете ја датотеката и прикачете ја во разговорот.

## Во Cove: една команда

Отворете го вашиот проект во Cove и извршете **Cove SDK: Add Instructions for AI to This Project** од менито Help или од Command Palette (пребарливата листа на сите команди на Cove; ⇧⌘P на тастатура). Ова додава секција за Cove SDK во `AGENTS.md` на проектот, како и `cove-sdk` skill во `.agents/skills/` и `.claude/skills/` (како копии, не линкови).

Датотеките патуваат заедно со проектот преку iCloud Drive или Git, па AI алатката на вашиот компјутер ги наоѓа, а скриптите што ги пишува се извршуваат во Cove.

Cove AI, сопствениот разговор на Cove со ваш API клуч, веќе го познава SDK и може да ги провери точните параметри на методите и примерите по потреба. Нема ништо за поставување.

Cove исто така вклучува верзија со ваш сопствен клуч (bring-your-own-key) на агентот со отворен код **Cline** во страничната лента. Извршете ја командата погоре во вашиот проект за и Cline да ги чита `AGENTS.md` и `cove-sdk` skill.

## Рачно: skill

Skill е папка со инструкции што AI алатката ги чита кога задачата го бара тоа. Cove SDK skill содржи краток водич (`SKILL.md`), листа на секој метод (`INDEX.md`) и целосна референца (`references/`).

1. Преземете го [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) и отпакувајте го. Ќе добиете папка наречена `cove-sdk`.
2. Ставете ја таа папка таму каде што вашата алатка бара skills. Claude Code: `.claude/skills/cove-sdk` во вашиот проект, или `~/.claude/skills/cove-sdk` за секој проект. Codex: `.agents/skills/cove-sdk` во вашиот проект, или `~/.agents/skills/cove-sdk`.
3. Побарајте го она што го сакате, како на пример „a Cove script that reads the text in a photo“. Алатката сама го отвора skill кога задачата е поврзана со Cove.

Cursor, GitHub Copilot и другите алатки што не читаат skills ја користат белешката подолу.

## Секоја алатка: белешката AGENTS.md

Многу AI алатки читаат датотека наречена `AGENTS.md` на врвот од вашиот проект. Копирајте ја [белешката за Cove SDK](https://coveide.app/docs/skill/AGENTS.md) во неа. Кратка е: правилата за Python, Node и терминалот, грешки, дозволи, датотеки и каде да се најде секој метод.

Истиот текст функционира и во `CLAUDE.md` (Claude Code) и `.github/copilot-instructions.md` (GitHub Copilot).

## Совети за добри резултати

- Кажете каде се извршува скриптата: „a script for Cove on iPhone“, во Python, Node или терминалот.
- Побарајте да се справи со Cancel (`None` во Python, `null` во Node) и грешки што можете да ги поправите, како `permission-denied`.
- Извршете ја новата скрипта еднаш во Cove со отворена апликација, за iOS да може да побара дозволи.
- Ако некое име не постои, скриптата запира со грешка. Побарајте од асистентот да го провери името во `INDEX.md`.

## Секоја датотека

| Датотека | Што е |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Листа на веб-страниците и документацијата на Cove, за AI алатки. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Листа само на страниците од документацијата. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Целата документација во една Markdown датотека. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill, како папка за отпакување. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Водичот на skill, со [INDEX.md](https://coveide.app/docs/skill/INDEX.md) и `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Белешката за `AGENTS.md` на проектот. |

Секоја страница од оваа документација е исто така обичен Markdown, на нејзината адреса со `.md` наместо последната коса црта, како [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Почетната страница е [docs/index.md](https://coveide.app/docs/index.md).

# Коришћење са AI асистентима

AI асистенти као што су ChatGPT, Claude, Codex, Cursor и GitHub Copilot могу да пишу Cove скрипте уместо вас чим упознају Cove SDK. Cove објављује све што им је потребно: skill, кратку белешку за ваш пројекат и целу документацију у једној датотеци.

## Најбржи начин: један линк

У чет асистенту започните захтев линком ка целој документацији:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Ако асистент не може да отвара линкове, преузмите датотеку и приложите је у чет.

## У апликацији Cove: једна команда

Отворите пројекат у апликацији Cove и покрените **Cove SDK: Add Instructions for AI to This Project** из менија Help или палете команди (претражива листа свих Cove команди; ⇧⌘P на тастатури). Овим се додаје одељак Cove SDK у `AGENTS.md` пројекта, а `cove-sdk` skill у `.agents/skills/` и `.claude/skills/` (као копије, не као линкови).

Датотеке путују са пројектом преко iCloud Drive-а или Git-а, тако да их AI алат на вашем рачунару проналази, а скрипте које напише раде у апликацији Cove.

Cove AI, уграђени чет у апликацији Cove са вашим API кључем, већ познаје SDK и може по потреби да потражи тачне параметре метода и примере. Није потребно никакво подешавање.

Cove такође укључује у бочној траци верзију агента отвореног кода **Cline** са вашим сопственим API кључем. Покрените горњу команду у свом пројекту да би и Cline читао `AGENTS.md` и `cove-sdk` skill.

## Ручно: skill

Skill је фасцикла са упутствима коју AI алат чита када задатак то захтева. Cove SDK skill садржи кратак водич (`SKILL.md`), листу свих метода (`INDEX.md`) и комплетну референцу (`references/`).

1. Преузмите [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) и распакујте га. Добићете фасциклу под називом `cove-sdk`.
2. Ставите ту фасциклу тамо где ваш алат тражи skill-ове. Claude Code: `.claude/skills/cove-sdk` у вашем пројекту, или `~/.claude/skills/cove-sdk` за сваки пројекат. Codex: `.agents/skills/cove-sdk` у вашем пројекту, или `~/.agents/skills/cove-sdk`.
3. Затражите оно што желите, на пример „Cove скрипта која чита текст са фотографије“. Алат сам отвара skill када се задатак односи на Cove.

Cursor, GitHub Copilot и други алати који не читају skill-ове користе белешку у наставку.

## Било који алат: белешка AGENTS.md

Многи AI алати читају датотеку под називом `AGENTS.md` на врху вашег пројекта. Копирајте [Cove SDK белешку](https://coveide.app/docs/skill/AGENTS.md) у њу. Кратка је: правила за Python, Node и терминал, грешке, дозволе, датотеке и где да пронађете сваки метод.

Исти текст ради и у `CLAUDE.md` (Claude Code) и `.github/copilot-instructions.md` (GitHub Copilot).

## Савети за добре резултате

- Наведите где се скрипта покреће: „скрипта за Cove на iPhone-у“, у Python-у, Node-у или терминалу.
- Затражите да обради отказивање (`None` у Python-у, `null` у Node-у) и грешке које можете да исправите, као што је `permission-denied`.
- Покрените нову скрипту једном у апликацији Cove док је отворена, како би iOS могао да затражи дозволе.
- Ако назив не постоји, скрипта се зауставља са грешком. Замолите асистента да провери назив у `INDEX.md`.

## Све датотеке

| Датотека | Шта је то |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Листа Cove веб-страница и документације, за AI алате. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Листа само страница документације. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Цела документација у једној Markdown датотеци. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill, као фасцикла за распакивање. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Водич за skill, са [INDEX.md](https://coveide.app/docs/skill/INDEX.md) и `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Белешка за `AGENTS.md` пројекта. |

Свака страница ове документације је такође обичан Markdown, на својој адреси са `.md` уместо последње косе црте, као што је [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Почетна страница је [docs/index.md](https://coveide.app/docs/index.md).

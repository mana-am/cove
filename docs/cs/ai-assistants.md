# Použití s AI asistenty

AI asistenti jako ChatGPT, Claude, Codex, Cursor a GitHub Copilot za vás dokážou psát skripty pro Cove, jakmile znají Cove SDK. Cove proto zveřejňuje vše, co potřebují: skill, krátkou poznámku pro váš projekt a celou dokumentaci v jednom souboru.

## Nejrychlejší cesta: jeden odkaz

V chatovacím asistentovi začněte požadavek odkazem na celou dokumentaci:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Pokud asistent neumí otevírat odkazy, soubor stáhněte a přiložte ho do chatu.

## V Cove: jeden příkaz

Otevřete projekt v Cove a spusťte **Cove SDK: Add Instructions for AI to This Project** z nabídky Nápověda nebo z palety příkazů (prohledávatelný seznam všech příkazů Cove; na klávesnici ⇧⌘P). Přidá sekci Cove SDK do souboru `AGENTS.md` projektu a skill `cove-sdk` do `.agents/skills/` a `.claude/skills/` (jako kopie, ne odkazy).

Soubory cestují s projektem přes iCloud Drive nebo Git, takže je AI nástroj na vašem počítači najde a skripty, které napíše, poběží v Cove.

Cove AI, vlastní chat v Cove s vaším API klíčem, už SDK zná a dokáže si podle potřeby dohledat přesné parametry metod i příklady. Není potřeba nic nastavovat.

Cove také v bočním panelu obsahuje sestavení open-source agenta **Cline** s vlastním API klíčem. Spusťte v projektu výše uvedený příkaz, aby Cline četl i `AGENTS.md` a skill `cove-sdk`.

## Ručně: skill

Skill je složka s instrukcemi, kterou si AI nástroj přečte, když to úkol vyžaduje. Skill Cove SDK obsahuje stručného průvodce (`SKILL.md`), seznam všech metod (`INDEX.md`) a úplnou referenci (`references/`).

1. Stáhněte [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) a rozbalte ho. Získáte složku s názvem `cove-sdk`.
2. Dejte tuto složku tam, kde váš nástroj hledá skills. Claude Code: `.claude/skills/cove-sdk` ve vašem projektu, nebo `~/.claude/skills/cove-sdk` pro všechny projekty. Codex: `.agents/skills/cove-sdk` ve vašem projektu, nebo `~/.agents/skills/cove-sdk`.
3. Požádejte o to, co potřebujete, například "a Cove script that reads the text in a photo". Nástroj si skill otevře sám, když se úkol týká Cove.

Cursor, GitHub Copilot a další nástroje, které skills nečtou, používají poznámku níže.

## Jakýkoli nástroj: poznámka AGENTS.md

Mnoho AI nástrojů čte soubor `AGENTS.md` v kořenové složce projektu. Zkopírujte do něj [poznámku Cove SDK](https://coveide.app/docs/skill/AGENTS.md). Je krátká: obsahuje pravidla pro Python, Node a terminál, chyby, oprávnění, soubory a kde najít každou metodu.

Stejný text funguje i v `CLAUDE.md` (Claude Code) a `.github/copilot-instructions.md` (GitHub Copilot).

## Tipy pro dobré výsledky

- Uveďte, kde skript poběží: "a script for Cove on iPhone", v jazyce Python, Node nebo v terminálu.
- Požádejte ho, aby ošetřil zrušení (`None` v Pythonu, `null` v Node) a chyby, které můžete opravit, například `permission-denied`.
- Nový skript spusťte poprvé v Cove s otevřenou aplikací, aby si iOS mohl vyžádat oprávnění.
- Pokud název neexistuje, skript se zastaví s chybou. Požádejte asistenta, aby název zkontroloval v `INDEX.md`.

## Všechny soubory

| Soubor | Co to je |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Seznam webových stránek a dokumentace Cove pro AI nástroje. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Seznam pouze stránek dokumentace. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Celá dokumentace v jednom souboru Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill jako složka k rozbalení. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Průvodce skillem spolu s [INDEX.md](https://coveide.app/docs/skill/INDEX.md) a `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Poznámka do souboru `AGENTS.md` projektu. |

Každá stránka této dokumentace je k dispozici také jako prostý Markdown na své adrese s `.md` místo posledního lomítka, například [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Úvodní stránka je [docs/index.md](https://coveide.app/docs/index.md).

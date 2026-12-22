# Používanie s AI asistentmi

AI asistenti ako ChatGPT, Claude, Codex, Cursor a GitHub Copilot dokážu písať skripty pre Cove za vás, ak poznajú Cove SDK. Cove zverejňuje všetko, čo potrebujú: skill, krátku poznámku pre váš projekt a celú dokumentáciu v jednom súbore.

## Najrýchlejší spôsob: jeden odkaz

V chatovom asistentovi začnite svoju požiadavku odkazom na celú dokumentáciu:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Ak asistent nedokáže otvárať odkazy, stiahnite súbor a priložte ho priamo do chatu.

## V Cove: jeden príkaz

Otvorte svoj projekt v Cove a spustite **Cove SDK: Add Instructions for AI to This Project** z ponuky Pomocník alebo z palety príkazov (vyhľadávateľný zoznam všetkých príkazov v Cove; na klávesnici ⇧⌘P). Pridá to sekciu Cove SDK do súboru `AGENTS.md` vášho projektu a skill `cove-sdk` do `.agents/skills/` a `.claude/skills/` (ako kópie, nie odkazy).

Súbory sa presúvajú spolu s projektom cez iCloud Drive alebo Git, takže ich AI nástroj vo vašom počítači nájde a skripty, ktoré napíše, budú fungovať v Cove.

Cove AI, vlastný chat v Cove s vaším API kľúčom, už SDK pozná a dokáže si na požiadanie vyhľadať presné parametre metód aj príklady. Netreba nič nastavovať.

Cove obsahuje aj open-source agenta **Cline** v bočnom paneli, do ktorého si pridáte vlastný kľúč. Spustite vyššie uvedený príkaz vo svojom projekte, aby Cline tiež čítal `AGENTS.md` a skill `cove-sdk`.

## Ručne: skill

Skill je priečinok s pokynmi, ktorý AI nástroj prečíta, keď to úloha vyžaduje. Skill pre Cove SDK obsahuje krátkeho sprievodcu (`SKILL.md`), zoznam všetkých metód (`INDEX.md`) a úplnú referenciu (`references/`).

1. Stiahnite si [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) a rozbaľte ho. Získate priečinok s názvom `cove-sdk`.
2. Umiestnite tento priečinok tam, kde váš nástroj hľadá skilly. Claude Code: `.claude/skills/cove-sdk` vo vašom projekte alebo `~/.claude/skills/cove-sdk` pre všetky projekty. Codex: `.agents/skills/cove-sdk` vo vašom projekte alebo `~/.agents/skills/cove-sdk`.
3. Požiadajte o to, čo potrebujete, napríklad „skript pre Cove, ktorý prečíta text na fotke“. Nástroj si skill otvorí sám, keď sa úloha týka Cove.

Cursor, GitHub Copilot a ďalšie nástroje, ktoré skilly nečítajú, používajú poznámku nižšie.

## Akýkoľvek nástroj: poznámka AGENTS.md

Mnohé AI nástroje čítajú súbor s názvom `AGENTS.md` v koreňovom priečinku vášho projektu. Skopírujte doň [poznámku Cove SDK](https://coveide.app/docs/skill/AGENTS.md). Je krátka: obsahuje pravidlá pre Python, Node a terminál, chyby, povolenia, súbory a informáciu, kde nájsť každú metódu.

Rovnaký text funguje aj v `CLAUDE.md` (Claude Code) a `.github/copilot-instructions.md` (GitHub Copilot).

## Tipy pre dobré výsledky

- Povedzte, kde skript pobeží: „skript pre Cove na iPhone“, v jazyku Python, Node alebo v termináli.
- Požiadajte ho, aby ošetril zrušenie (`None` v jazyku Python, `null` v Node) a chyby, ktoré môžete opraviť, napríklad `permission-denied`.
- Nový skript spustite prvýkrát v Cove s otvorenou aplikáciou, aby mohol iOS požiadať o povolenia.
- Ak názov neexistuje, skript sa zastaví s chybou. Požiadajte asistenta, aby názov skontroloval v `INDEX.md`.

## Všetky súbory

| Súbor | Čo to je |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Zoznam webových stránok a dokumentácie Cove pre AI nástroje. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Zoznam iba dokumentačných stránok. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Celá dokumentácia v jednom súbore Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill ako priečinok na rozbalenie. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Sprievodca pre skill spolu s [INDEX.md](https://coveide.app/docs/skill/INDEX.md) a `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Poznámka do súboru `AGENTS.md` projektu. |

Každá stránka tejto dokumentácie je dostupná aj ako čistý Markdown na svojej adrese s príponou `.md` namiesto posledného lomítka, napríklad [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Úvodná stránka je [docs/index.md](https://coveide.app/docs/index.md).

# Brug med AI-assistenter

AI-assistenter som ChatGPT, Claude, Codex, Cursor og GitHub Copilot kan skrive Cove-scripts for dig, når de kender Cove SDK. Cove udgiver det, de har brug for: en skill, en kort note til dit projekt og hele dokumentationen i én fil.

## Den hurtigste vej: ét link

Start din forespørgsel i en chatassistent med linket til hele dokumentationen:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Hvis assistenten ikke kan åbne links, kan du downloade filen og vedhæfte den i chatten i stedet.

## I Cove: én kommando

Åbn dit projekt i Cove, og kør **Cove SDK: Add Instructions for AI to This Project** fra menuen Hjælp eller kommandopaletten (den søgbare liste over alle Coves kommandoer; ⇧⌘P på et tastatur). Den tilføjer et Cove SDK-afsnit til projektets `AGENTS.md` og `cove-sdk`-skillen til `.agents/skills/` og `.claude/skills/` (som kopier, ikke links).

Filerne følger med projektet via iCloud Drive eller Git, så AI-værktøjet på din computer finder dem, og de scripts, det skriver, kører i Cove.

Cove AI, Coves egen chat med din API-nøgle, kender allerede SDK'et og kan slå præcise metodeparametre og eksempler op efter behov. Der er intet, der skal sættes op.

Cove indeholder også en version af open source-agenten **Cline** i sidepanelet, hvor du bruger din egen nøgle. Kør kommandoen ovenfor i dit projekt, så Cline også læser `AGENTS.md` og `cove-sdk`-skillen.

## Manuelt: skillen

En skill er en mappe med instruktioner, som et AI-værktøj læser, når en opgave kræver det. Cove SDK-skillen indeholder en kort vejledning (`SKILL.md`), en liste over alle metoder (`INDEX.md`) og den fulde reference (`references/`).

1. Download [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) og pak den ud. Du får en mappe med navnet `cove-sdk`.
2. Læg mappen der, hvor dit værktøj leder efter skills. Claude Code: `.claude/skills/cove-sdk` i dit projekt, eller `~/.claude/skills/cove-sdk` for alle projekter. Codex: `.agents/skills/cove-sdk` i dit projekt, eller `~/.agents/skills/cove-sdk`.
3. Bed om det, du vil have, f.eks. "et Cove-script, der læser teksten i et billede". Værktøjet åbner selv skillen, når opgaven handler om Cove.

Cursor, GitHub Copilot og andre værktøjer, der ikke læser skills, bruger noten nedenfor.

## Alle værktøjer: AGENTS.md-noten

Mange AI-værktøjer læser en fil med navnet `AGENTS.md` øverst i dit projekt. Kopiér [Cove SDK-noten](https://coveide.app/docs/skill/AGENTS.md) ind i den. Den er kort: reglerne for Python, Node og terminalen, fejl, tilladelser, filer og hvor man finder hver metode.

Den samme tekst virker i `CLAUDE.md` (Claude Code) og `.github/copilot-instructions.md` (GitHub Copilot).

## Tips til gode resultater

- Fortæl, hvor scriptet skal køre: "et script til Cove på iPhone", i Python, Node eller terminalen.
- Bed den håndtere Annuller (`None` i Python, `null` i Node) og fejl, du kan rette, såsom `permission-denied`.
- Kør det nye script én gang i Cove med appen åben, så iOS kan spørge om tilladelser.
- Hvis et navn ikke findes, stopper scriptet med en fejl. Bed assistenten om at tjekke navnet i `INDEX.md`.

## Alle filer

| Fil | Hvad det er |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | En liste over Coves websider og dokumentation til AI-værktøjer. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Kun en liste over dokumentationssiderne. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Hele dokumentationen i én Markdown-fil. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skillen som en mappe, der kan pakkes ud. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Skillens vejledning, med [INDEX.md](https://coveide.app/docs/skill/INDEX.md) og `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Noten til et projekts `AGENTS.md`. |

Hver side i denne dokumentation findes også som ren Markdown på sin adresse med `.md` i stedet for den sidste skråstreg, f.eks. [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Startsiden er [docs/index.md](https://coveide.app/docs/index.md).

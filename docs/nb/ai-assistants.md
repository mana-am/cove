# Bruk med AI-assistenter

AI-assistenter som ChatGPT, Claude, Codex, Cursor og GitHub Copilot kan skrive Cove-skripter for deg når de kjenner til Cove SDK. Cove publiserer det de trenger: en skill, et kort notat for prosjektet ditt og hele dokumentasjonen i én fil.

## Den raskeste måten: én lenke

I en chatteassistent starter du forespørselen med lenken til hele dokumentasjonen:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Hvis assistenten ikke kan åpne lenker, laster du ned filen og legger den ved i chatten i stedet.

## I Cove: én kommando

Åpne prosjektet ditt i Cove og kjør **Cove SDK: Add Instructions for AI to This Project** fra Hjelp-menyen eller kommandopaletten (den søkbare listen over alle kommandoer i Cove; ⇧⌘P på et tastatur). Den legger til en Cove SDK-del i prosjektets `AGENTS.md`, og `cove-sdk`-skillen i `.agents/skills/` og `.claude/skills/` (som kopier, ikke lenker).

Filene følger med prosjektet gjennom iCloud Drive eller Git, slik at AI-verktøyet på datamaskinen din finner dem, og skriptene det skriver kjører i Cove.

Cove AI, Coves egen chat med din API-nøkkel, kjenner allerede til SDK-et og kan slå opp nøyaktige metodeparametere og eksempler ved behov. Det er ingenting å sette opp.

Cove inkluderer også en versjon av den åpne **Cline**-agenten i sidepanelet der du bruker din egen nøkkel. Kjør kommandoen ovenfor i prosjektet ditt slik at Cline også leser `AGENTS.md` og `cove-sdk`-skillen.

## Manuelt: skillen

En skill er en mappe med instruksjoner som et AI-verktøy leser når en oppgave krever det. Cove SDK-skillen har en kort veiledning (`SKILL.md`), en liste over alle metoder (`INDEX.md`) og den fullstendige referansen (`references/`).

1. Last ned [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) og pakk den ut. Du får en mappe som heter `cove-sdk`.
2. Legg denne mappen der verktøyet ditt ser etter skills. Claude Code: `.claude/skills/cove-sdk` i prosjektet ditt, eller `~/.claude/skills/cove-sdk` for alle prosjekter. Codex: `.agents/skills/cove-sdk` i prosjektet ditt, eller `~/.agents/skills/cove-sdk`.
3. Be om det du ønsker, for eksempel «et Cove-skript som leser teksten i et bilde». Verktøyet åpner skillen av seg selv når oppgaven handler om Cove.

Cursor, GitHub Copilot og andre verktøy som ikke leser skills, bruker notatet nedenfor.

## Alle verktøy: AGENTS.md-notatet

Mange AI-verktøy leser en fil som heter `AGENTS.md` øverst i prosjektet ditt. Kopier [Cove SDK-notatet](https://coveide.app/docs/skill/AGENTS.md) inn i den. Det er kort: reglene for Python, Node og terminalen, feil, tillatelser, filer og hvor man finner alle metoder.

Den samme teksten fungerer i `CLAUDE.md` (Claude Code) og `.github/copilot-instructions.md` (GitHub Copilot).

## Tips for gode resultater

- Si hvor skriptet kjører: «et skript for Cove på iPhone», i Python, Node eller terminalen.
- Be det håndtere Avbryt (`None` i Python, `null` i Node) og feil du kan fikse, som `permission-denied`.
- Kjør det nye skriptet én gang i Cove med appen åpen, slik at iOS kan be om tillatelser.
- Hvis et navn ikke finnes, stopper skriptet med en feil. Be assistenten om å sjekke navnet i `INDEX.md`.

## Alle filer

| Fil | Hva det er |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | En liste over Coves nettsider og dokumentasjon, for AI-verktøy. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | En liste over bare dokumentasjonssidene. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Hele dokumentasjonen i én Markdown-fil. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skillen, som en mappe du pakker ut. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Skillens veiledning, med [INDEX.md](https://coveide.app/docs/skill/INDEX.md) og `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Notatet for et prosjekts `AGENTS.md`. |

Hver side i denne dokumentasjonen er også ren Markdown, på adressen sin med `.md` i stedet for den siste skråstreken, som [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Startsiden er [docs/index.md](https://coveide.app/docs/index.md).

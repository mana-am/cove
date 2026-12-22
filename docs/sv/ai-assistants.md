# Använd med AI-assistenter

AI-assistenter som ChatGPT, Claude, Codex, Cursor och GitHub Copilot kan skriva Cove-skript åt dig så fort de känner till Cove SDK. Cove publicerar det de behöver: en skill, en kort anteckning för ditt projekt och hela dokumentationen i en fil.

## Snabbaste sättet: en länk

I en chattassistent börjar du din förfrågan med länken till hela dokumentationen:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Om assistenten inte kan öppna länkar kan du i stället ladda ner filen och bifoga den i chatten.

## I Cove: ett kommando

Öppna ditt projekt i Cove och kör **Cove SDK: Add Instructions for AI to This Project** från Hjälp-menyn eller kommandopaletten (den sökbara listan över alla Coves kommandon; ⇧⌘P på ett tangentbord). Det lägger till ett Cove SDK-avsnitt i projektets `AGENTS.md` samt `cove-sdk`-skillen i `.agents/skills/` och `.claude/skills/` (som kopior, inte länkar).

Filerna följer med projektet via iCloud Drive eller Git, så att AI-verktyget på din dator hittar dem och skripten det skriver körs i Cove.

Cove AI, Coves egen chatt med din API-nyckel, känner redan till SDK:n och kan slå upp exakta metodparametrar och exempel vid behov. Det finns inget att konfigurera.

Cove innehåller också en variant av den öppna **Cline**-agenten i sidofältet där du använder din egen API-nyckel. Kör kommandot ovan i ditt projekt så att Cline också läser `AGENTS.md` och `cove-sdk`-skillen.

## Manuellt: skillen

En skill är en mapp med instruktioner som ett AI-verktyg läser när en uppgift kräver det. Cove SDK-skillen har en kort guide (`SKILL.md`), en lista över varje metod (`INDEX.md`) och den fullständiga referensen (`references/`).

1. Ladda ner [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) och packa upp den. Du får en mapp som heter `cove-sdk`.
2. Lägg mappen där ditt verktyg letar efter skills. Claude Code: `.claude/skills/cove-sdk` i ditt projekt, eller `~/.claude/skills/cove-sdk` för alla projekt. Codex: `.agents/skills/cove-sdk` i ditt projekt, eller `~/.agents/skills/cove-sdk`.
3. Be om det du vill ha, till exempel "ett Cove-skript som läser texten i ett foto". Verktyget öppnar skillen av sig självt när uppgiften handlar om Cove.

Cursor, GitHub Copilot och andra verktyg som inte läser skills använder anteckningen nedan.

## Alla verktyg: AGENTS.md-anteckningen

Många AI-verktyg läser en fil som heter `AGENTS.md` överst i ditt projekt. Kopiera in [Cove SDK-anteckningen](https://coveide.app/docs/skill/AGENTS.md) i den. Den är kort: reglerna för Python, Node och terminalen, fel, behörigheter, filer och var varje metod finns.

Samma text fungerar i `CLAUDE.md` (Claude Code) och `.github/copilot-instructions.md` (GitHub Copilot).

## Tips för bra resultat

- Ange var skriptet ska köras: "ett skript för Cove på iPhone", i Python, Node eller terminalen.
- Be den hantera Avbryt (`None` i Python, `null` i Node) och fel som du kan åtgärda, som `permission-denied`.
- Kör det nya skriptet en gång i Cove med appen öppen, så att iOS kan fråga om behörigheter.
- Om ett namn inte finns stannar skriptet med ett fel. Be assistenten kontrollera namnet i `INDEX.md`.

## Alla filer

| Fil | Vad det är |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | En lista över Coves webbsidor och dokumentation, för AI-verktyg. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | En lista över enbart dokumentationssidorna. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Hela dokumentationen i en enda Markdown-fil. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skillen, som en mapp att packa upp. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Skillens guide, med [INDEX.md](https://coveide.app/docs/skill/INDEX.md) och `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Anteckningen för ett projekts `AGENTS.md`. |

Varje sida i den här dokumentationen finns också som vanlig Markdown, på sin adress med `.md` i stället för det sista snedstrecket, till exempel [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Startsidan är [docs/index.md](https://coveide.app/docs/index.md).

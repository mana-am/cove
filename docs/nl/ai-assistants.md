# Gebruiken met AI-assistenten

AI-assistenten zoals ChatGPT, Claude, Codex, Cursor en GitHub Copilot kunnen Cove-scripts voor je schrijven zodra ze de Cove SDK kennen. Cove publiceert wat ze nodig hebben: een skill, een korte notitie voor je project en alle documentatie in één bestand.

## De snelste manier: één link

Begin je verzoek in een chatassistent met de link naar de volledige documentatie:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Als de assistent geen links kan openen, download je het bestand en voeg je het als bijlage toe aan de chat.

## In Cove: één commando

Open je project in Cove en voer **Cove SDK: Add Instructions for AI to This Project** uit via het menu Help of het Command Palette (de doorzoekbare lijst van alle Cove-commando's; ⇧⌘P op een toetsenbord). Dit voegt een Cove SDK-sectie toe aan de `AGENTS.md` van het project en zet de `cove-sdk`-skill in `.agents/skills/` en `.claude/skills/` (als kopieën, niet als links).

De bestanden reizen met het project mee via iCloud Drive of Git, zodat de AI-tool op je computer ze vindt en de geschreven scripts in Cove werken.

Cove AI, de eigen chat van Cove met jouw API-sleutel, kent de SDK al en kan op verzoek exacte methodeparameters en voorbeelden opzoeken. Je hoeft niets in te stellen.

Cove bevat ook een bring-your-own-key-versie van de opensource-agent **Cline** in de navigatiekolom. Voer het bovenstaande commando uit in je project, zodat Cline ook `AGENTS.md` en de `cove-sdk`-skill leest.

## Handmatig: de skill

Een skill is een map met instructies die een AI-tool leest wanneer een taak dat vereist. De Cove SDK-skill bevat een korte gids (`SKILL.md`), een lijst van elke methode (`INDEX.md`) en de volledige referentie (`references/`).

1. Download [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) en pak het uit. Je krijgt een map genaamd `cove-sdk`.
2. Zet die map op de plek waar jouw tool naar skills zoekt. Claude Code: `.claude/skills/cove-sdk` in je project, of `~/.claude/skills/cove-sdk` voor elk project. Codex: `.agents/skills/cove-sdk` in je project, of `~/.agents/skills/cove-sdk`.
3. Vraag wat je wilt, zoals "een Cove-script dat de tekst in een foto leest". De tool opent de skill vanzelf wanneer de taak over Cove gaat.

Cursor, GitHub Copilot en andere tools die geen skills lezen, gebruiken de onderstaande notitie.

## Elke tool: de AGENTS.md-notitie

Veel AI-tools lezen een bestand genaamd `AGENTS.md` bovenin je project. Kopieer [de Cove SDK-notitie](https://coveide.app/docs/skill/AGENTS.md) daarin. Deze is kort: de regels voor Python, Node en de terminal, fouten, machtigingen, bestanden en waar elke methode te vinden is.

Dezelfde tekst werkt in `CLAUDE.md` (Claude Code) en `.github/copilot-instructions.md` (GitHub Copilot).

## Tips voor goede resultaten

- Geef aan waar het script draait: "een script voor Cove op iPhone", in Python, Node of de terminal.
- Vraag om Annuleren (`None` in Python, `null` in Node) en oplosbare fouten, zoals `permission-denied`, af te handelen.
- Voer het nieuwe script één keer uit in Cove met de app open, zodat iOS om machtigingen kan vragen.
- Als een naam niet bestaat, stopt het script met een foutmelding. Vraag de assistent om de naam te controleren in `INDEX.md`.

## Alle bestanden

| Bestand | Wat het is |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Een lijst van de webpagina's en documentatie van Cove, voor AI-tools. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Een lijst met alleen de documentatiepagina's. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | De volledige documentatie in één Markdown-bestand. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | De skill, als map om uit te pakken. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | De gids van de skill, met [INDEX.md](https://coveide.app/docs/skill/INDEX.md) en `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | De notitie voor de `AGENTS.md` van een project. |

Elke pagina van deze documentatie is ook beschikbaar als platte Markdown, op het adres met `.md` in plaats van de laatste slash, zoals [docs/getting-started.md](https://coveide.app/docs/getting-started.md). De startpagina is [docs/index.md](https://coveide.app/docs/index.md).

# Gebruik met KI-assistente

KI-assistente soos ChatGPT, Claude, Codex, Cursor en GitHub Copilot kan Cove-skripte vir jou skryf sodra hulle die Cove SDK ken. Cove publiseer wat hulle nodig het: 'n skill, 'n kort nota vir jou projek, en die hele dokumentasie in een lêer.

## Die vinnigste manier: een skakel

Begin jou versoek in 'n kletsassistent met die skakel na die hele dokumentasie:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

As die assistent nie skakels kan oopmaak nie, laai die lêer af en heg dit eerder aan die klets.

## In Cove: een opdrag

Maak jou projek in Cove oop en voer **Cove SDK: Add Instructions for AI to This Project** uit vanaf die Help-kieslys of die Command Palette (die soekbare lys van al Cove se opdragte; ⇧⌘P op 'n sleutelbord). Dit voeg 'n Cove SDK-afdeling by die projek se `AGENTS.md`, en die `cove-sdk`-skill by `.agents/skills/` en `.claude/skills/` (as kopieë, nie skakels nie).

Die lêers reis saam met die projek deur iCloud Drive of Git, sodat die KI-hulpmiddel op jou rekenaar dit vind, en die skripte wat dit skryf in Cove loop.

Cove AI, Cove se eie klets met jou API-sleutel, ken reeds die SDK en kan presiese metodeparameters en voorbeelde op aanvraag opsoek. Daar is niks om op te stel nie.

Cove sluit ook 'n bring-jou-eie-sleutel-bou van die oopbron **Cline**-agent in die sybalk in. Voer die opdrag hierbo in jou projek uit sodat Cline ook `AGENTS.md` en die `cove-sdk`-skill lees.

## Met die hand: die skill

'n Skill is 'n gids met instruksies wat 'n KI-hulpmiddel lees wanneer 'n taak dit vereis. Die Cove SDK-skill het 'n kort gids (`SKILL.md`), 'n lys van elke metode (`INDEX.md`) en die volledige verwysing (`references/`).

1. Laai [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) af en pak dit uit. Jy kry 'n gids genaamd `cove-sdk`.
2. Sit daardie gids waar jou hulpmiddel vir skills soek. Claude Code: `.claude/skills/cove-sdk` in jou projek, of `~/.claude/skills/cove-sdk` vir elke projek. Codex: `.agents/skills/cove-sdk` in jou projek, of `~/.agents/skills/cove-sdk`.
3. Vra vir wat jy wil hê, soos "'n Cove-skrip wat die teks in 'n foto lees". Die hulpmiddel maak die skill self oop wanneer die taak oor Cove gaan.

Cursor, GitHub Copilot en ander hulpmiddels wat nie skills lees nie, gebruik die nota hieronder.

## Enige hulpmiddel: die AGENTS.md-nota

Baie KI-hulpmiddels lees 'n lêer genaamd `AGENTS.md` bo-aan jou projek. Kopieer [die Cove SDK-nota](https://coveide.app/docs/skill/AGENTS.md) daarin. Dit is kort: die reëls vir Python, Node en die terminaal, foute, toestemmings, lêers, en waar om elke metode te vind.

Dieselfde teks werk in `CLAUDE.md` (Claude Code) en `.github/copilot-instructions.md` (GitHub Copilot).

## Wenke vir goeie resultate

- Sê waar die skrip loop: "'n skrip vir Cove op iPhone", in Python, Node of die terminaal.
- Vra dit om Kanselleer (`None` in Python, `null` in Node) en foute wat jy kan regmaak, soos `permission-denied`, te hanteer.
- Loop die nuwe skrip een keer in Cove met die app oop, sodat iOS vir toestemmings kan vra.
- As 'n naam nie bestaan nie, stop die skrip met 'n fout. Vra die assistent om die naam in `INDEX.md` na te gaan.

## Elke lêer

| Lêer | Wat dit is |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | 'n Lys van Cove se webblaaie en dokumentasie, vir KI-hulpmiddels. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Slegs 'n lys van die dokumentasieblaaie. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Die hele dokumentasie in een Markdown-lêer. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Die skill, as 'n gids om uit te pak. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Die skill se gids, met [INDEX.md](https://coveide.app/docs/skill/INDEX.md) en `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Die nota vir 'n projek se `AGENTS.md`. |

Elke bladsy van hierdie dokumentasie is ook gewone Markdown, by sy adres met `.md` in plaas van die laaste skuinsstreep, soos [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Die beginbladsy is [docs/index.md](https://coveide.app/docs/index.md).

# Ús amb assistents d'IA

Els assistents d'IA com ChatGPT, Claude, Codex, Cursor i GitHub Copilot poden escriure scripts per a Cove un cop coneixen el Cove SDK. Cove publica el que necessiten: una skill, una nota breu per al teu projecte i tota la documentació en un sol fitxer.

## La manera més ràpida: un enllaç

En un assistent de xat, comença la petició amb l'enllaç a tota la documentació:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Si l'assistent no pot obrir enllaços, baixa el fitxer i adjunta'l al xat.

## A Cove: una ordre

Obre el teu projecte a Cove i executa **Cove SDK: Add Instructions for AI to This Project** des del menú Ajuda o des de la paleta d'ordres (la llista cercable de totes les ordres de Cove; ⇧⌘P en un teclat). Afegeix una secció del Cove SDK al fitxer `AGENTS.md` del projecte i la skill `cove-sdk` a `.agents/skills/` i `.claude/skills/` (com a còpies, no com a enllaços).

Els fitxers viatgen amb el projecte a través d'iCloud Drive o Git, de manera que l'eina d'IA del teu ordinador els troba i els scripts que escriu s'executen a Cove.

Cove AI, el xat propi de Cove amb la teva clau d'API, ja coneix l'SDK i pot consultar els paràmetres exactes dels mètodes i exemples sota demanda. No cal configurar res.

Cove també inclou a la barra lateral una versió amb clau pròpia de l'agent de codi obert **Cline**. Executa l'ordre anterior al teu projecte perquè Cline també llegeixi `AGENTS.md` i la skill `cove-sdk`.

## Manualment: la skill

Una skill és una carpeta d'instruccions que una eina d'IA llegeix quan una tasca ho requereix. La skill del Cove SDK conté una guia breu (`SKILL.md`), una llista de tots els mètodes (`INDEX.md`) i la referència completa (`references/`).

1. Baixa [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) i descomprimeix-lo. Obtindràs una carpeta anomenada `cove-sdk`.
2. Posa aquesta carpeta on la teva eina busqui les skills. Claude Code: `.claude/skills/cove-sdk` al teu projecte, o `~/.claude/skills/cove-sdk` per a tots els projectes. Codex: `.agents/skills/cove-sdk` al teu projecte, o `~/.agents/skills/cove-sdk`.
3. Demana el que vulguis, com ara "un script de Cove que llegeixi el text d'una foto". L'eina obre la skill per si sola quan la tasca tracta sobre Cove.

Cursor, GitHub Copilot i altres eines que no llegeixen skills fan servir la nota següent.

## Qualsevol eina: la nota AGENTS.md

Moltes eines d'IA llegeixen un fitxer anomenat `AGENTS.md` a l'arrel del projecte. Copia-hi [la nota del Cove SDK](https://coveide.app/docs/skill/AGENTS.md). És breu: inclou les regles per a Python, Node i el terminal, errors, permisos, fitxers i on trobar cada mètode.

El mateix text funciona a `CLAUDE.md` (Claude Code) i `.github/copilot-instructions.md` (GitHub Copilot).

## Consells per obtenir bons resultats

- Indica on s'executa l'script: "un script per a Cove a l'iPhone", en Python, Node o al terminal.
- Demana-li que gestioni Cancel (`None` en Python, `null` en Node) i els errors que puguis corregir, com ara `permission-denied`.
- Executa el nou script un cop a Cove amb l'app oberta, perquè iOS pugui demanar els permisos.
- Si un nom no existeix, l'script s'atura amb un error. Demana a l'assistent que comprovi el nom a `INDEX.md`.

## Tots els fitxers

| Fitxer | Què és |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Una llista de les pàgines web i la documentació de Cove, per a eines d'IA. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Una llista només de les pàgines de documentació. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Tota la documentació en un sol fitxer Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | La skill, com a carpeta per descomprimir. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | La guia de la skill, amb [INDEX.md](https://coveide.app/docs/skill/INDEX.md) i `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | La nota per al fitxer `AGENTS.md` d'un projecte. |

Cada pàgina d'aquesta documentació també està disponible en Markdown pla, a la seva adreça amb `.md` en lloc de l'última barra, com ara [docs/getting-started.md](https://coveide.app/docs/getting-started.md). La pàgina d'inici és [docs/index.md](https://coveide.app/docs/index.md).

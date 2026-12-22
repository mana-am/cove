# Korištenje s AI pomoćnicima

AI pomoćnici kao što su ChatGPT, Claude, Codex, Cursor i GitHub Copilot mogu pisati Cove skripte za vas, čim upoznaju Cove SDK. Cove objavljuje sve što im je potrebno: skill, kratku bilješku za vaš projekt i cijelu dokumentaciju u jednoj datoteci.

## Najbrži način: jedna poveznica

U chat pomoćniku započnite svoj zahtjev poveznicom na cijelu dokumentaciju:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Ako pomoćnik ne može otvoriti poveznice, preuzmite datoteku i priložite je u chat.

## U aplikaciji Cove: jedna naredba

Otvorite svoj projekt u aplikaciji Cove i pokrenite **Cove SDK: Add Instructions for AI to This Project** iz izbornika Pomoć ili palete naredbi (pretraživog popisa svih Cove naredbi; ⇧⌘P na tipkovnici). Time se dodaje odjeljak Cove SDK u datoteku `AGENTS.md` projekta te skill `cove-sdk` u `.agents/skills/` i `.claude/skills/` (kao kopije, ne poveznice).

Datoteke putuju s projektom putem iCloud Drivea ili alata Git, pa ih AI alat na vašem računalu pronalazi, a skripte koje napiše pokreću se u aplikaciji Cove.

Cove AI, ugrađeni chat aplikacije Cove s vašim API ključem, već poznaje SDK i može po potrebi potražiti točne parametre metoda i primjere. Ništa ne treba postavljati.

Cove također uključuje verziju open-source agenta **Cline** u bočnoj traci za koju koristite vlastiti ključ. Pokrenite gornju naredbu u svom projektu kako bi i Cline čitao `AGENTS.md` i skill `cove-sdk`.

## Ručno: skill

Skill je mapa s uputama koju AI alat čita kada to zadatak zahtijeva. Cove SDK skill sadrži kratki vodič (`SKILL.md`), popis svih metoda (`INDEX.md`) i potpunu referencu (`references/`).

1. Preuzmite [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) i raspakirajte ga. Dobit ćete mapu pod nazivom `cove-sdk`.
2. Stavite tu mapu tamo gdje vaš alat traži skillove. Claude Code: `.claude/skills/cove-sdk` u vašem projektu, ili `~/.claude/skills/cove-sdk` za svaki projekt. Codex: `.agents/skills/cove-sdk` u vašem projektu, ili `~/.agents/skills/cove-sdk`.
3. Zatražite što želite, na primjer "Cove skripta koja čita tekst s fotografije". Alat sam otvara skill kada je zadatak vezan uz Cove.

Cursor, GitHub Copilot i drugi alati koji ne čitaju skillove koriste bilješku u nastavku.

## Bilo koji alat: bilješka AGENTS.md

Mnogi AI alati čitaju datoteku pod nazivom `AGENTS.md` na vrhu vašeg projekta. Kopirajte [bilješku za Cove SDK](https://coveide.app/docs/skill/AGENTS.md) u nju. Kratka je: sadrži pravila za Python, Node i terminal, greške, dopuštenja, datoteke i gdje pronaći svaku metodu.

Isti tekst radi i u datotekama `CLAUDE.md` (Claude Code) i `.github/copilot-instructions.md` (GitHub Copilot).

## Savjeti za dobre rezultate

- Navedite gdje se skripta pokreće: "skripta za Cove na iPhoneu", u jeziku Python, Node ili u terminalu.
- Zatražite da obradi odustajanje (`None` u jeziku Python, `null` u Nodeu) i greške koje možete ispraviti, kao što je `permission-denied`.
- Pokrenite novu skriptu jednom u aplikaciji Cove dok je aplikacija otvorena kako bi iOS mogao zatražiti dopuštenja.
- Ako naziv ne postoji, skripta se zaustavlja s greškom. Zamolite pomoćnika da provjeri naziv u `INDEX.md`.

## Sve datoteke

| Datoteka | Što je to |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Popis web-stranica i dokumentacije aplikacije Cove, za AI alate. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Popis samo stranica dokumentacije. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Cijela dokumentacija u jednoj Markdown datoteci. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill, kao mapa za raspakiravanje. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Vodič za skill, uz [INDEX.md](https://coveide.app/docs/skill/INDEX.md) i `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Bilješka za datoteku `AGENTS.md` projekta. |

Svaka stranica ove dokumentacije dostupna je i kao obični Markdown, na svojoj adresi s `.md` umjesto zadnje kose crte, kao što je [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Početna stranica je [docs/index.md](https://coveide.app/docs/index.md).

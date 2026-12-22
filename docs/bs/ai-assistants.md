# Upotreba uz AI asistente

AI asistenti kao što su ChatGPT, Claude, Codex, Cursor i GitHub Copilot mogu pisati Cove skripte za vas čim upoznaju Cove SDK. Cove objavljuje ono što im je potrebno: vještinu (skill), kratku bilješku za vaš projekt i svu dokumentaciju u jednoj datoteci.

## Najbrži način: jedan link

U chat asistentu započnite zahtjev linkom do cijele dokumentacije:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Ako asistent ne može otvoriti linkove, preuzmite datoteku i priložite je u chat.

## U aplikaciji Cove: jedna komanda

Otvorite svoj projekt u aplikaciji Cove i pokrenite **Cove SDK: Add Instructions for AI to This Project** iz menija Help ili palete komandi (Command Palette – lista svih Cove komandi s mogućnošću pretrage; ⇧⌘P na tastaturi). Time se dodaje odjeljak Cove SDK u `AGENTS.md` vašeg projekta, a vještina `cove-sdk` u `.agents/skills/` i `.claude/skills/` (kao kopije, ne kao linkovi).

Datoteke se prenose s projektom putem servisa iCloud Drive ili Git, tako da ih AI alat na vašem računaru pronalazi, a skripte koje napiše rade u aplikaciji Cove.

Cove AI, vlastiti chat aplikacije Cove s vašim API ključem, već poznaje SDK i može po potrebi potražiti tačne parametre metoda i primjere. Ništa ne trebate podešavati.

Cove također uključuje verziju open-source agenta **Cline** u bočnoj traci, gdje unosite vlastiti ključ. Pokrenite gornju komandu u svom projektu kako bi i Cline čitao `AGENTS.md` i vještinu `cove-sdk`.

## Ručno: vještina

Vještina je fascikla s uputstvima koju AI alat čita kada to zadatak zahtijeva. Vještina Cove SDK sadrži kratak vodič (`SKILL.md`), spisak svih metoda (`INDEX.md`) i potpunu referencu (`references/`).

1. Preuzmite [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) i raspakujte ga. Dobit ćete fasciklu pod nazivom `cove-sdk`.
2. Stavite tu fasciklu tamo gdje vaš alat traži vještine. Claude Code: `.claude/skills/cove-sdk` u vašem projektu, ili `~/.claude/skills/cove-sdk` za svaki projekt. Codex: `.agents/skills/cove-sdk` u vašem projektu, ili `~/.agents/skills/cove-sdk`.
3. Zatražite ono što želite, na primjer "Cove skripta koja čita tekst na fotografiji". Alat sam otvara vještinu kada se zadatak odnosi na Cove.

Cursor, GitHub Copilot i drugi alati koji ne čitaju vještine koriste bilješku u nastavku.

## Bilo koji alat: bilješka AGENTS.md

Mnogi AI alati čitaju datoteku pod nazivom `AGENTS.md` na vrhu vašeg projekta. Kopirajte [bilješku za Cove SDK](https://coveide.app/docs/skill/AGENTS.md) u nju. Kratka je: pravila za Python, Node i terminal, greške, dozvole, datoteke i gdje pronaći svaku metodu.

Isti tekst radi i u `CLAUDE.md` (Claude Code) i `.github/copilot-instructions.md` (GitHub Copilot).

## Savjeti za dobre rezultate

- Navedite gdje se skripta pokreće: "skripta za Cove na iPhoneu", u jeziku Python, Node ili u terminalu.
- Zatražite da obradi otkazivanje (`None` u Pythonu, `null` u Nodeu) i greške koje možete ispraviti, kao što je `permission-denied`.
- Pokrenite novu skriptu jednom u aplikaciji Cove dok je otvorena, kako bi iOS mogao zatražiti dozvole.
- Ako naziv ne postoji, skripta se zaustavlja uz grešku. Zamolite asistenta da provjeri naziv u `INDEX.md`.

## Sve datoteke

| Datoteka | Šta je |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Spisak Cove web stranica i dokumentacije za AI alate. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Spisak samo stranica dokumentacije. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Cijela dokumentacija u jednoj Markdown datoteci. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Vještina, kao fascikla za raspakivanje. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Vodič za vještinu, uz [INDEX.md](https://coveide.app/docs/skill/INDEX.md) i `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Bilješka za `AGENTS.md` projekta. |

Svaka stranica ove dokumentacije dostupna je i kao obični Markdown, na svojoj adresi s `.md` umjesto posljednje kose crte, kao što je [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Početna stranica je [docs/index.md](https://coveide.app/docs/index.md).

# Uporaba s pomočniki AI

Pomočniki AI, kot so ChatGPT, Claude, Codex, Cursor in GitHub Copilot, lahko namesto vas pišejo skripte za Cove, takoj ko spoznajo Cove SDK. Cove objavlja vse, kar potrebujejo: veščino, kratko opombo za vaš projekt in celotno dokumentacijo v eni datoteki.

## Najhitrejši način: ena povezava

V klepetalnem pomočniku začnite svojo zahtevo s povezavo do celotne dokumentacije:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Če pomočnik ne more odpreti povezav, datoteko prenesite in jo namesto tega priložite klepetu.

## V aplikaciji Cove: en ukaz

Odprite svoj projekt v aplikaciji Cove in zaženite **Cove SDK: Add Instructions for AI to This Project** iz menija Pomoč ali palete ukazov (iskalni seznam vseh ukazov v Cove; ⇧⌘P na tipkovnici). To doda razdelek Cove SDK v datoteko `AGENTS.md` projekta ter veščino `cove-sdk` v `.agents/skills/` in `.claude/skills/` (kot kopiji, ne povezavi).

Datoteke potujejo s projektom prek iCloud Drive ali Git, tako da jih orodje AI na vašem računalniku najde, skripte, ki jih napiše, pa se izvajajo v aplikaciji Cove.

Cove AI, lasten klepet aplikacije Cove z vašim ključem API, že pozna SDK in lahko po potrebi poišče natančne parametre metod in primere. Nastavitev ni potrebna.

Cove vključuje tudi različico odprtokodnega agenta **Cline** v stranski vrstici, kjer uporabite svoj ključ API. Zaženite zgornji ukaz v svojem projektu, da bo tudi Cline prebral `AGENTS.md` in veščino `cove-sdk`.

## Ročno: veščina

Veščina je mapa z navodili, ki jo orodje AI prebere, ko jo naloga zahteva. Veščina Cove SDK vsebuje kratek vodnik (`SKILL.md`), seznam vseh metod (`INDEX.md`) in popoln priročnik (`references/`).

1. Prenesite [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) in ga razširite. Dobili boste mapo z imenom `cove-sdk`.
2. Postavite to mapo tja, kjer vaše orodje išče veščine. Claude Code: `.claude/skills/cove-sdk` v vašem projektu ali `~/.claude/skills/cove-sdk` za vsak projekt. Codex: `.agents/skills/cove-sdk` v vašem projektu ali `~/.agents/skills/cove-sdk`.
3. Prosite za to, kar želite, na primer »skripta za Cove, ki prebere besedilo na fotografiji«. Orodje samo odpre veščino, ko je naloga povezana s Cove.

Cursor, GitHub Copilot in druga orodja, ki ne berejo veščin, uporabljajo spodnjo opombo.

## Katero koli orodje: opomba AGENTS.md

Številna orodja AI berejo datoteko z imenom `AGENTS.md` na vrhu vašega projekta. Vanjo kopirajte [opombo Cove SDK](https://coveide.app/docs/skill/AGENTS.md). Je kratka: pravila za Python, Node in terminal, napake, dovoljenja, datoteke in kje najti vsako metodo.

Enako besedilo deluje v `CLAUDE.md` (Claude Code) in `.github/copilot-instructions.md` (GitHub Copilot).

## Nasveti za dobre rezultate

- Povejte, kje se skripta izvaja: »skripta za Cove na iPhone«, v Python, Node ali terminalu.
- Prosite ga, naj obravnava preklic (`None` v Python, `null` v Node) in napake, ki jih lahko odpravite, kot je `permission-denied`.
- Novo skripto enkrat zaženite v aplikaciji Cove z odprto aplikacijo, da lahko iOS zaprosi za dovoljenja.
- Če ime ne obstaja, se skripta ustavi z napako. Prosite pomočnika, naj preveri ime v `INDEX.md`.

## Vse datoteke

| Datoteka | Kaj je |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Seznam spletnih strani in dokumentacije Cove za orodja AI. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Seznam samo strani z dokumentacijo. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Celotna dokumentacija v eni datoteki Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Veščina kot mapa za razširitev. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Vodnik veščine z [INDEX.md](https://coveide.app/docs/skill/INDEX.md) in `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Opomba za datoteko `AGENTS.md` projekta. |

Vsaka stran te dokumentacije je na voljo tudi kot navaden Markdown na svojem naslovu s končnico `.md` namesto zadnje poševnice, na primer [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Začetna stran je [docs/index.md](https://coveide.app/docs/index.md).

# Naudojimas su DI asistentais

DI asistentai, tokie kaip ChatGPT, Claude, Codex, Cursor ir GitHub Copilot, gali rašyti jums Cove scenarijus, kai tik žino Cove SDK. Cove pateikia tai, ko jiems reikia: įgūdį (skill), trumpą pastabą jūsų projektui ir visą dokumentaciją viename faile.

## Greičiausias būdas: viena nuoroda

Pokalbių asistentui pradėkite užklausą nuoroda į visą dokumentaciją:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Jei asistentas negali atidaryti nuorodų, atsisiųskite failą ir prisekite jį prie pokalbio.

## Programoje Cove: viena komanda

Atidarykite savo projektą programoje Cove ir paleiskite **Cove SDK: Add Instructions for AI to This Project** iš meniu Help arba komandų paletės (Command Palette – sąrašo su paieška, kuriame yra visos Cove komandos; klaviatūroje ⇧⌘P). Ji prideda Cove SDK skiltį į projekto `AGENTS.md` failą, o `cove-sdk` įgūdį – į `.agents/skills/` ir `.claude/skills/` (kaip kopijas, ne nuorodas).

Failai keliauja kartu su projektu per iCloud Drive arba Git, todėl jūsų kompiuteryje esantis DI įrankis juos randa, o jo parašyti scenarijai veikia programoje Cove.

Cove AI – pačios Cove pokalbių funkcija su jūsų API raktu – jau žino SDK ir prireikus gali pati peržiūrėti tikslius metodų parametrus bei pavyzdžius. Nieko nereikia nustatyti.

Cove šoninėje juostoje taip pat turi atvirojo kodo **Cline** agento versiją, kurioje naudojamas jūsų pačių API raktas. Paleiskite aukščiau nurodytą komandą savo projekte, kad Cline taip pat skaitytų `AGENTS.md` ir `cove-sdk` įgūdį.

## Rankiniu būdu: įgūdis

Įgūdis yra instrukcijų aplankas, kurį DI įrankis perskaito, kai to prireikia užduočiai. Cove SDK įgūdyje yra trumpas vadovas (`SKILL.md`), visų metodų sąrašas (`INDEX.md`) ir išsami nuoroda (`references/`).

1. Atsisiųskite [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) ir išarchyvuokite. Gausite aplanką pavadinimu `cove-sdk`.
2. Įdėkite tą aplanką ten, kur jūsų įrankis ieško įgūdžių. Claude Code: `.claude/skills/cove-sdk` jūsų projekte arba `~/.claude/skills/cove-sdk` visiems projektams. Codex: `.agents/skills/cove-sdk` jūsų projekte arba `~/.agents/skills/cove-sdk`.
3. Paprašykite to, ko norite, pavyzdžiui, „a Cove script that reads the text in a photo“. Įrankis pats atidarys įgūdį, kai užduotis bus susijusi su Cove.

Cursor, GitHub Copilot ir kiti įrankiai, kurie neskaito įgūdžių, naudoja toliau pateiktą pastabą.

## Bet kuriam įrankiui: AGENTS.md pastaba

Daugelis DI įrankių skaito failą pavadinimu `AGENTS.md` jūsų projekto viršutiniame aplanke. Nukopijuokite [Cove SDK pastabą](https://coveide.app/docs/skill/AGENTS.md) į jį. Ji trumpa: taisyklės Python, Node ir terminalui, klaidos, leidimai, failai ir kur rasti kiekvieną metodą.

Tas pats tekstas veikia ir failuose `CLAUDE.md` (Claude Code) bei `.github/copilot-instructions.md` (GitHub Copilot).

## Patarimai geriems rezultatams

- Nurodykite, kur scenarijus veiks: „a script for Cove on iPhone“, naudojant Python, Node arba terminalą.
- Paprašykite apdoroti atšaukimą (`None` Python kalboje, `null` Node) ir klaidas, kurias galite ištaisyti, pavyzdžiui, `permission-denied`.
- Naują scenarijų vieną kartą paleiskite programoje Cove, kai programa atidaryta, kad iOS galėtų paprašyti leidimų.
- Jei pavadinimas neegzistuoja, scenarijus sustoja su klaida. Paprašykite asistento patikrinti pavadinimą faile `INDEX.md`.

## Visi failai

| Failas | Kas tai yra |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Cove tinklalapių ir dokumentacijos sąrašas DI įrankiams. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Tik dokumentacijos puslapių sąrašas. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Visa dokumentacija viename Markdown faile. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Įgūdis kaip aplankas, kurį reikia išarchyvuoti. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Įgūdžio vadovas kartu su [INDEX.md](https://coveide.app/docs/skill/INDEX.md) ir `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Pastaba projekto `AGENTS.md` failui. |

Kiekvienas šios dokumentacijos puslapis taip pat pasiekiamas kaip paprastas Markdown tekstas tuo pačiu adresu, paskutinį pasvirąjį brūkšnį pakeitus į `.md`, pavyzdžiui, [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Pradinis puslapis yra [docs/index.md](https://coveide.app/docs/index.md).

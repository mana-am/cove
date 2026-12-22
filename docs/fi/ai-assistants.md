# Käytä tekoälyapurien kanssa

Tekoälyapurit, kuten ChatGPT, Claude, Codex, Cursor ja GitHub Copilot, osaavat kirjoittaa puolestasi Cove-skriptejä, kunhan ne tuntevat Cove SDK:n. Cove julkaisee kaiken tarvitsemansa: taidon (skill), lyhyen ohjeen projektiisi sekä koko dokumentaation yhdessä tiedostossa.

## Nopein tapa: yksi linkki

Aloita pyyntösi keskusteluapurissa linkillä koko dokumentaatioon:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Jos apuri ei pysty avaamaan linkkejä, lataa tiedosto ja liitä se keskusteluun.

## Covessa: yksi komento

Avaa projektisi Covessa ja suorita **Cove SDK: Add Instructions for AI to This Project** Ohje-valikosta tai komentovalikoimasta (kaikkien Coven komentojen haettava luettelo; ⇧⌘P näppäimistöllä). Se lisää Cove SDK -osion projektin `AGENTS.md`-tiedostoon sekä `cove-sdk`-taidon kansioihin `.agents/skills/` ja `.claude/skills/` (kopioina, ei linkkeinä).

Tiedostot kulkevat projektin mukana iCloud Driven tai Gitin kautta, joten tietokoneesi tekoälytyökalu löytää ne ja sen kirjoittamat skriptit toimivat Covessa.

Cove AI, Coven oma keskustelu omalla API-avaimellasi, tuntee jo SDK:n ja pystyy hakemaan tarkat metodiparametrit ja esimerkit tarpeen mukaan. Mitään ei tarvitse erikseen määrittää.

Cove sisältää myös sivupalkissa avoimen lähdekoodin **Cline**-agentin, johon voit tuoda oman avaimesi. Suorita yllä oleva komento projektissasi, jotta Clinekin lukee `AGENTS.md`-tiedoston ja `cove-sdk`-taidon.

## Käsin: taito

Taito on ohjekansio, jonka tekoälytyökalu lukee, kun tehtävä sitä vaatii. Cove SDK -taito sisältää lyhyen oppaan (`SKILL.md`), luettelon kaikista metodeista (`INDEX.md`) sekä täydellisen viiteoppaan (`references/`).

1. Lataa [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) ja pura se. Saat kansion nimeltä `cove-sdk`.
2. Laita kansio paikkaan, josta työkalusi etsii taitoja. Claude Code: `.claude/skills/cove-sdk` projektissasi tai `~/.claude/skills/cove-sdk` kaikille projekteille. Codex: `.agents/skills/cove-sdk` projektissasi tai `~/.agents/skills/cove-sdk`.
3. Pyydä haluamaasi asiaa, kuten "Cove-skripti, joka lukee tekstin valokuvasta". Työkalu avaa taidon itse, kun tehtävä liittyy Coveen.

Cursor, GitHub Copilot ja muut työkalut, jotka eivät lue taitoja, käyttävät alla olevaa ohjetta.

## Mikä tahansa työkalu: AGENTS.md-ohje

Monet tekoälytyökalut lukevat projektisi juuresta `AGENTS.md`-nimisen tiedoston. Kopioi siihen [Cove SDK -ohje](https://coveide.app/docs/skill/AGENTS.md). Se on lyhyt: säännöt Pythonille, Nodelle ja päätteelle, virheet, käyttöoikeudet, tiedostot ja mistä löytää jokaisen metodin.

Sama teksti toimii myös tiedostoissa `CLAUDE.md` (Claude Code) ja `.github/copilot-instructions.md` (GitHub Copilot).

## Vinkkejä hyviin tuloksiin

- Kerro, missä skripti ajetaan: "skripti Covelle iPhonessa", Pythonilla, Nodella tai päätteessä.
- Pyydä sitä käsittelemään peruutus (`None` Pythonissa, `null` Nodessa) ja virheet, jotka voit korjata, kuten `permission-denied`.
- Aja uusi skripti kerran Covessa sovelluksen ollessa auki, jotta iOS voi kysyä käyttöoikeuksia.
- Jos nimeä ei ole olemassa, skripti pysähtyy virheeseen. Pyydä apuria tarkistamaan nimi tiedostosta `INDEX.md`.

## Kaikki tiedostot

| Tiedosto | Mikä se on |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Luettelo Coven verkkosivuista ja dokumentaatiosta tekoälytyökaluille. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Luettelo pelkistä dokumentaatiosivuista. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Koko dokumentaatio yhdessä Markdown-tiedostossa. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Taito purettavana kansiona. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Taidon opas, mukana [INDEX.md](https://coveide.app/docs/skill/INDEX.md) ja `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Ohje projektin `AGENTS.md`-tiedostoon. |

Jokainen tämän dokumentaation sivu on saatavilla myös pelkkänä Markdownina osoitteestaan, kun viimeisen vinoviivan tilalle vaihtaa `.md`, kuten [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Aloitussivu on [docs/index.md](https://coveide.app/docs/index.md).

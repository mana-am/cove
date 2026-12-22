# Notkun með gervigreindaraðstoð

Gervigreindaraðstoðarmenn eins og ChatGPT, Claude, Codex, Cursor og GitHub Copilot geta skrifað Cove skriftur fyrir þig um leið og þeir þekkja Cove SDK. Cove birtir það sem þeir þurfa: skill, stutta glósu fyrir verkefnið þitt og öll skjölin í einni skrá.

## Fljótlegasta leiðin: einn tengill

Í spjallaðstoðarmanni skaltu hefja beiðnina með tenglinum á öll skjölin:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Ef aðstoðarmaðurinn getur ekki opnað tengla skaltu hlaða skránni niður og hengja hana við spjallið í staðinn.

## Í Cove: ein skipun

Opnaðu verkefnið þitt í Cove og keyrðu **Cove SDK: Add Instructions for AI to This Project** úr Help valmyndinni eða Command Palette (leitanlegum lista yfir allar skipanir Cove; ⇧⌘P á lyklaborði). Það bætir Cove SDK hluta við `AGENTS.md` skrá verkefnisins og `cove-sdk` skill í `.agents/skills/` og `.claude/skills/` (sem afritum, ekki tenglum).

Skrárnar ferðast með verkefninu í gegnum iCloud Drive eða Git, þannig að gervigreindarverkfærið í tölvunni þinni finnur þær og skrifturnar sem það skrifar keyra í Cove.

Cove AI, eigið spjall Cove með þínum API lykli, þekkir SDK nú þegar og getur flett upp nákvæmum færibreytum aðferða og dæmum eftir þörfum. Það þarf ekkert að stilla.

Cove inniheldur einnig útgáfu af opna **Cline** fulltrúanum í hliðarstikunni þar sem þú notar eigin lykil. Keyrðu skipunina hér að ofan í verkefninu þínu svo Cline lesi `AGENTS.md` og `cove-sdk` skill líka.

## Handvirkt: skill pakkinn

Skill er mappa með leiðbeiningum sem gervigreindarverkfæri les þegar verkefni krefst þess. Cove SDK skill pakkinn inniheldur stuttan leiðarvísi (`SKILL.md`), lista yfir allar aðferðir (`INDEX.md`) og ítarlegar tilvísanir (`references/`).

1. Hladdu niður [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) og afþjappaðu hana. Þú færð möppu sem heitir `cove-sdk`.
2. Settu þá möppu þar sem verkfærið þitt leitar að skills. Claude Code: `.claude/skills/cove-sdk` í verkefninu þínu, eða `~/.claude/skills/cove-sdk` fyrir öll verkefni. Codex: `.agents/skills/cove-sdk` í verkefninu þínu, eða `~/.agents/skills/cove-sdk`.
3. Biddu um það sem þú vilt, svo sem „Cove skrifta sem les textann á mynd“. Verkfærið opnar skill pakkann sjálft þegar verkefnið snýst um Cove.

Cursor, GitHub Copilot og önnur verkfæri sem lesa ekki skills nota glósuna hér að neðan.

## Hvaða verkfæri sem er: AGENTS.md glósan

Mörg gervigreindarverkfæri lesa skrá sem heitir `AGENTS.md` efst í verkefninu þínu. Afritaðu [Cove SDK glósuna](https://coveide.app/docs/skill/AGENTS.md) inn í hana. Hún er stutt: reglurnar fyrir Python, Node og skipanalínuna, villur, heimildir, skrár og hvar á að finna hverja aðferð.

Sami texti virkar í `CLAUDE.md` (Claude Code) og `.github/copilot-instructions.md` (GitHub Copilot).

## Ráð fyrir góðan árangur

- Taktu fram hvar skriftan keyrir: „skrifta fyrir Cove á iPhone“, í Python, Node eða skipanalínunni.
- Biddu um að hún höndli Cancel (`None` í Python, `null` í Node) og villur sem þú getur lagað, eins og `permission-denied`.
- Keyrðu nýju skriftuna einu sinni í Cove með appið opið, svo iOS geti beðið um heimildir.
- Ef nafn er ekki til stöðvast skriftan með villu. Biddu aðstoðarmanninn um að athuga nafnið í `INDEX.md`.

## Allar skrár

| Skrá | Hvað hún er |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Listi yfir vefsíður og skjöl Cove, fyrir gervigreindarverkfæri. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Listi yfir skjölunarsíðurnar eingöngu. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Öll skjölunin í einni Markdown skrá. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill pakkinn, sem mappa til að afþjappa. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Leiðarvísir skill pakkans, með [INDEX.md](https://coveide.app/docs/skill/INDEX.md) og `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Glósan fyrir `AGENTS.md` í verkefni. |

Sérhver síða í þessari skjölun er einnig til sem hreint Markdown, á slóðinni sinni með `.md` í stað síðasta skástriksins, eins og [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Upphafssíðan er [docs/index.md](https://coveide.app/docs/index.md).

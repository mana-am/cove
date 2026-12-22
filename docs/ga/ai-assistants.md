# Úsáid le cúntóirí AI

Is féidir le cúntóirí AI ar nós ChatGPT, Claude, Codex, Cursor agus GitHub Copilot scripteanna Cove a scríobh duit, nuair a bhíonn eolas acu ar an Cove SDK. Foilsíonn Cove a bhfuil uathu: scil, nóta gairid do do thionscadal, agus an doiciméadú iomlán in aon chomhad amháin.

## An bealach is tapúla: nasc amháin

I gcúntóir comhrá, cuir tús le d'iarratas leis an nasc chuig an doiciméadú iomlán:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Mura bhfuil an cúntóir in ann naisc a oscailt, íoslódáil an comhad agus ceangail leis an gcomhrá é ina ionad sin.

## I Cove: ordú amháin

Oscail do thionscadal i Cove agus rith **Cove SDK: Add Instructions for AI to This Project** ón roghchlár Help nó ón Command Palette (an liosta inchuardaithe d'orduithe uile Cove; ⇧⌘P ar mhéarchlár). Cuireann sé rannóg Cove SDK le `AGENTS.md` an tionscadail, agus an scil `cove-sdk` le `.agents/skills/` agus `.claude/skills/` (mar chóipeanna, ní mar naisc).

Taistealaíonn na comhaid leis an tionscadal trí iCloud Drive nó Git, ionas go bhfaigheann an uirlis AI ar do ríomhaire iad, agus ritheann na scripteanna a scríobhann sí i Cove.

Tá eolas ag Cove AI, comhrá Cove féin le d'eochair API, ar an SDK cheana féin agus is féidir leis paraiméadair mhodha chruinne agus samplaí a chuardach ar éileamh. Níl aon rud le socrú.

Cuimsíonn Cove tógáil tabhair-d'eochair-féin den ghníomhaire foinse oscailte **Cline** sa bharra taoibh freisin. Rith an t-ordú thuas i do thionscadal ionas go léann Cline `AGENTS.md` agus an scil `cove-sdk` freisin.

## De láimh: an scil

Is fillteán treoracha í scil a léann uirlis AI nuair a bhíonn sí ag teastáil do thasc. Tá treoir ghearr (`SKILL.md`), liosta de gach modh (`INDEX.md`) agus an tagairt iomlán (`references/`) i scil an Cove SDK.

1. Íoslódáil [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) agus díphacáil é. Gheobhaidh tú fillteán dar ainm `cove-sdk`.
2. Cuir an fillteán sin san áit a bhféachann d'uirlis le haghaidh scileanna. Claude Code: `.claude/skills/cove-sdk` i do thionscadal, nó `~/.claude/skills/cove-sdk` do gach tionscadal. Codex: `.agents/skills/cove-sdk` i do thionscadal, nó `~/.agents/skills/cove-sdk`.
3. Iarr a bhfuil uait, mar shampla "script Cove a léann an téacs i ngrianghraf". Osclaíonn an uirlis an scil léi féin nuair a bhaineann an tasc le Cove.

Úsáideann Cursor, GitHub Copilot agus uirlisí eile nach léann scileanna an nóta thíos.

## Aon uirlis: an nóta AGENTS.md

Léann go leor uirlisí AI comhad dar ainm `AGENTS.md` ag barr do thionscadail. Cóipeáil [nóta an Cove SDK](https://coveide.app/docs/skill/AGENTS.md) isteach ann. Tá sé gearr: na rialacha do Python, Node agus an teirminéal, earráidí, ceadanna, comhaid, agus cá háit le gach modh a fháil.

Oibríonn an téacs céanna i `CLAUDE.md` (Claude Code) agus `.github/copilot-instructions.md` (GitHub Copilot).

## Leideanna le haghaidh torthaí maithe

- Abair cá ritheann an script: "script do Cove ar iPhone", i Python, Node nó sa teirminéal.
- Iarr air láimhseáil a dhéanamh ar Cancel (`None` i Python, `null` i Node) agus ar earráidí is féidir leat a dheisiú, mar shampla `permission-denied`.
- Rith an script nua uair amháin i Cove agus an aip oscailte, ionas gur féidir le iOS ceadanna a iarraidh.
- Mura bhfuil ainm ann, stopann an script le hearráid. Iarr ar an gcúntóir an t-ainm a sheiceáil in `INDEX.md`.

## Gach comhad

| Comhad | Cad é |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Liosta de leathanaigh ghréasáin agus doiciméid Cove, d'uirlisí AI. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Liosta de na leathanaigh doiciméadaithe amháin. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | An doiciméadú iomlán in aon chomhad Markdown amháin. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | An scil, mar fhillteán le díphacáil. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Treoir na scile, le [INDEX.md](https://coveide.app/docs/skill/INDEX.md) agus `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | An nóta do `AGENTS.md` tionscadail. |

Is gnáth-Markdown é gach leathanach de na doiciméid seo freisin, ag a sheoladh le `.md` in áit na slaise deireanaí, mar shampla [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Is é [docs/index.md](https://coveide.app/docs/index.md) an leathanach tosaigh.

# Defnyddio gyda chynorthwywyr AI

Gall cynorthwywyr AI megis ChatGPT, Claude, Codex, Cursor a GitHub Copilot ysgrifennu sgriptiau Cove i chi, unwaith y byddant yn adnabod Cove SDK. Mae Cove yn cyhoeddi'r hyn sydd ei angen arnynt: sgil, nodyn byr ar gyfer eich prosiect, a'r holl ddogfennaeth mewn un ffeil.

## Y ffordd gyflymaf: un ddolen

Mewn cynorthwyydd sgwrsio, dechreuwch eich cais gyda'r ddolen i'r holl ddogfennaeth:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Os na all y cynorthwyydd agor dolenni, lawrlwythwch y ffeil a'i hatodi i'r sgwrs yn lle hynny.

## Yn Cove: un gorchymyn

Agorwch eich prosiect yn Cove a rhedwch **Cove SDK: Add Instructions for AI to This Project** o'r ddewislen Help neu'r Command Palette (y rhestr chwilio o holl orchmynion Cove; ⇧⌘P ar fysellfwrdd). Mae'n ychwanegu adran Cove SDK at `AGENTS.md` y prosiect, a'r sgil `cove-sdk` i `.agents/skills/` a `.claude/skills/` (fel copïau, nid dolenni).

Mae'r ffeiliau'n teithio gyda'r prosiect drwy iCloud Drive neu Git, felly mae'r offeryn AI ar eich cyfrifiadur yn dod o hyd iddynt, ac mae'r sgriptiau y mae'n eu hysgrifennu yn rhedeg yn Cove.

Mae Cove AI, sgwrs Cove ei hun gyda'ch allwedd API, eisoes yn adnabod yr SDK a gall chwilio am baramedrau dulliau union ac enghreifftiau ar alw. Nid oes dim i'w osod.

Mae Cove hefyd yn cynnwys adeiladwaith dod-â'ch-allwedd-eich-hun o'r asiant ffynhonnell agored **Cline** yn y bar ochr. Rhedwch y gorchymyn uchod yn eich prosiect fel bod Cline yn darllen `AGENTS.md` a'r sgil `cove-sdk` hefyd.

## Â llaw: y sgil

Mae sgil yn ffolder o gyfarwyddiadau y mae offeryn AI yn ei darllen pan fydd tasg ei hangen. Mae gan sgil Cove SDK ganllaw byr (`SKILL.md`), rhestr o bob dull (`INDEX.md`) a'r cyfeirnod llawn (`references/`).

1. Lawrlwythwch [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) a'i ddadsipio. Byddwch yn cael ffolder o'r enw `cove-sdk`.
2. Rhowch y ffolder honno lle mae eich offeryn yn chwilio am sgiliau. Claude Code: `.claude/skills/cove-sdk` yn eich prosiect, neu `~/.claude/skills/cove-sdk` ar gyfer pob prosiect. Codex: `.agents/skills/cove-sdk` yn eich prosiect, neu `~/.agents/skills/cove-sdk`.
3. Gofynnwch am yr hyn rydych ei eisiau, megis "sgript Cove sy'n darllen y testun mewn llun". Mae'r offeryn yn agor y sgil ar ei ben ei hun pan fydd y dasg yn ymwneud â Cove.

Mae Cursor, GitHub Copilot ac offer eraill nad ydynt yn darllen sgiliau yn defnyddio'r nodyn isod.

## Unrhyw offeryn: y nodyn AGENTS.md

Mae llawer o offer AI yn darllen ffeil o'r enw `AGENTS.md` ar frig eich prosiect. Copïwch [nodyn Cove SDK](https://coveide.app/docs/skill/AGENTS.md) i mewn iddo. Mae'n fyr: y rheolau ar gyfer Python, Node a'r terfynell, gwallau, hawliau, ffeiliau, a ble i ddod o hyd i bob dull.

Mae'r un testun yn gweithio yn `CLAUDE.md` (Claude Code) a `.github/copilot-instructions.md` (GitHub Copilot).

## Awgrymiadau ar gyfer canlyniadau da

- Dywedwch ble mae'r sgript yn rhedeg: "sgript ar gyfer Cove ar iPhone", yn Python, Node neu'r terfynell.
- Gofynnwch iddo drin Cancel (`None` yn Python, `null` yn Node) a gwallau y gallwch eu trwsio, megis `permission-denied`.
- Rhedwch y sgript newydd unwaith yn Cove gyda'r ap ar agor, fel y gall iOS ofyn am hawliau.
- Os nad yw enw yn bodoli, mae'r sgript yn stopio gyda gwall. Gofynnwch i'r cynorthwyydd wirio'r enw yn `INDEX.md`.

## Pob ffeil

| Ffeil | Beth ydyw |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Rhestr o dudalennau gwe a dogfennau Cove, ar gyfer offer AI. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Rhestr o'r tudalennau dogfennaeth yn unig. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Yr holl ddogfennaeth mewn un ffeil Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Y sgil, fel ffolder i'w dadsipio. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Canllaw'r sgil, gyda [INDEX.md](https://coveide.app/docs/skill/INDEX.md) a `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Y nodyn ar gyfer `AGENTS.md` prosiect. |

Mae pob tudalen o'r dogfennau hyn hefyd yn Markdown plaen, yn ei chyfeiriad gyda `.md` yn lle'r slaes olaf, megis [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Y dudalen gychwyn yw [docs/index.md](https://coveide.app/docs/index.md).

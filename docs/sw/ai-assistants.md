# Tumia na wasaidizi wa AI

Wasaidizi wa AI kama vile ChatGPT, Claude, Codex, Cursor na GitHub Copilot wanaweza kukuandikia hati za Cove, mara tu wanapojua Cove SDK. Cove huchapisha wanachohitaji: skill, dokezo fupi kwa mradi wako, na nyaraka zote katika faili moja.

## Njia ya haraka zaidi: kiungo kimoja

Katika msaidizi wa mazungumzo, anza ombi lako na kiungo cha nyaraka zote:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Ikiwa msaidizi hawezi kufungua viungo, pakua faili na uiambatanishe kwenye mazungumzo badala yake.

## Ndani ya Cove: amri moja

Fungua mradi wako katika Cove na uendeshe **Cove SDK: Add Instructions for AI to This Project** kutoka kwenye menyu ya Msaada au Command Palette (orodha inayoweza kutafutwa ya amri zote za Cove; ⇧⌘P kwenye kibodi). Inaongeza sehemu ya Cove SDK kwenye `AGENTS.md` ya mradi, na skill ya `cove-sdk` kwenye `.agents/skills/` na `.claude/skills/` (kama nakala, si viungo).

Faili husafiri pamoja na mradi kupitia iCloud Drive au Git, kwa hivyo zana ya AI kwenye kompyuta yako huzipata, na hati inazoandika huendeshwa katika Cove.

Cove AI, mazungumzo ya Cove yenyewe na ufunguo wako wa API, tayari inajua SDK na inaweza kutafuta vigezo halisi vya mbinu na mifano inapohitajika. Hakuna cha kusanidi.

Cove pia inajumuisha toleo la wakala wa chanzo huria **Cline** linalotumia ufunguo wako mwenyewe kwenye upau wa pembeni. Endesha amri iliyo hapo juu katika mradi wako ili Cline isome `AGENTS.md` na skill ya `cove-sdk` pia.

## Kwa mkono: skill

Skill ni folda ya maelekezo ambayo zana ya AI husoma wakati jukumu linapoihitaji. Skill ya Cove SDK ina mwongozo mfupi (`SKILL.md`), orodha ya kila mbinu (`INDEX.md`) na marejeleo kamili (`references/`).

1. Pakua [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) na uifungue (unzip). Utapata folda inayoitwa `cove-sdk`.
2. Weka folda hiyo mahali ambapo zana yako hutafuta skills. Claude Code: `.claude/skills/cove-sdk` katika mradi wako, au `~/.claude/skills/cove-sdk` kwa kila mradi. Codex: `.agents/skills/cove-sdk` katika mradi wako, au `~/.agents/skills/cove-sdk`.
3. Omba unachotaka, kama vile "hati ya Cove inayosoma maandishi kwenye picha". Zana hufungua skill yenyewe wakati jukumu linahusu Cove.

Cursor, GitHub Copilot na zana zingine ambazo hazisomi skills hutumia dokezo lililo hapa chini.

## Zana yoyote: dokezo la AGENTS.md

Zana nyingi za AI husoma faili inayoitwa `AGENTS.md` juu ya mradi wako. Nakili [dokezo la Cove SDK](https://coveide.app/docs/skill/AGENTS.md) ndani yake. Ni fupi: sheria za Python, Node na terminal, hitilafu, ruhusa, faili, na mahali pa kupata kila mbinu.

Maandishi yaleyale hufanya kazi katika `CLAUDE.md` (Claude Code) na `.github/copilot-instructions.md` (GitHub Copilot).

## Vidokezo kwa matokeo mazuri

- Sema mahali hati inapoendeshwa: "hati ya Cove kwenye iPhone", katika Python, Node au terminal.
- Iombe ishughulikie Ghairi (`None` katika Python, `null` katika Node) na hitilafu unazoweza kurekebisha, kama vile `permission-denied`.
- Endesha hati mpya mara moja katika Cove programu ikiwa wazi, ili iOS iweze kuomba ruhusa.
- Ikiwa jina halipo, hati husimama na hitilafu. Mwombe msaidizi aangalie jina katika `INDEX.md`.

## Kila faili

| Faili | Ni nini |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Orodha ya kurasa za wavuti na nyaraka za Cove, kwa zana za AI. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Orodha ya kurasa za nyaraka pekee. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Nyaraka zote katika faili moja la Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill, kama folda ya kufungua. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Mwongozo wa skill, pamoja na [INDEX.md](https://coveide.app/docs/skill/INDEX.md) na `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Dokezo kwa ajili ya `AGENTS.md` ya mradi. |

Kila ukurasa wa nyaraka hizi pia ni Markdown tupu, kwenye anwani yake ikiwa na `.md` badala ya mkwaju wa mwisho, kama vile [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Ukurasa wa mwanzo ni [docs/index.md](https://coveide.app/docs/index.md).

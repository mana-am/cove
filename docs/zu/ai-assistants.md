# Sebenzisa nabasizi be-AI

Abasizi be-AI abanjengo-ChatGPT, Claude, Codex, Cursor ne-GitHub Copilot bangakubhalela izikripthi ze-Cove, uma sebeyazi i-Cove SDK. I-Cove ishicilela abakudingayo: i-skill, inothi elifushane lephrojekthi yakho, kanye nemibhalo yonke efayeleni elilodwa.

## Indlela eshesha kakhulu: isixhumanisi esisodwa

Kumsizi wengxoxo, qala isicelo sakho ngesixhumanisi semibhalo yonke:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Uma umsizi engakwazi ukuvula izixhumanisi, dawuniloda ifayela bese ulinamathisela engxoxweni esikhundleni salokho.

## Ku-Cove: umyalo owodwa

Vula iphrojekthi yakho ku-Cove bese ugijima **Cove SDK: Add Instructions for AI to This Project** kumenyu ye-Help noma ku-Command Palette (uhlu oluseshekayo lwayo yonke imiyalo ye-Cove; ⇧⌘P kukhibhodi). Kwengeza isigaba se-Cove SDK ku-`AGENTS.md` yephrojekthi, kanye ne-skill ye-`cove-sdk` ku-`.agents/skills/` naku-`.claude/skills/` (njengamakhophi, hhayi izixhumanisi).

Amafayela ahamba nephrojekthi nge-iCloud Drive noma nge-Git, ngakho ithuluzi le-AI kukhompyutha yakho liyawathola, futhi izikripthi elizibhalayo zisebenza ku-Cove.

I-Cove AI, ingxoxo ye-Cove uqobo nge-API key yakho, isiyayazi i-SDK futhi ingabheka amapharamitha endlela aqondile nezibonelo uma kudingeka. Akukho okumele kusethwe.

I-Cove ibuye ifake ukwakhiwa kwe-bring-your-own-key kwe-ejenti ye-open-source i-**Cline** kubha eseceleni. Gijima umyalo ongenhla kuphrojekthi yakho ukuze i-Cline ifunde i-`AGENTS.md` ne-skill ye-`cove-sdk` nayo.

## Ngesandla: i-skill

I-skill iyifolda yemiyalelo efundwa yithuluzi le-AI uma umsebenzi uyidinga. I-skill ye-Cove SDK inesiqondiso esifushane (`SKILL.md`), uhlu lwayo yonke indlela (`INDEX.md`) kanye nereferensi ephelele (`references/`).

1. Dawuniloda i-[cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) bese uyikhipha ku-zip. Uthola ifolda ebizwa nge-`cove-sdk`.
2. Beka leyo folda lapho ithuluzi lakho libheka khona ama-skill. I-Claude Code: `.claude/skills/cove-sdk` kuphrojekthi yakho, noma `~/.claude/skills/cove-sdk` kuyo yonke iphrojekthi. I-Codex: `.agents/skills/cove-sdk` kuphrojekthi yakho, noma `~/.agents/skills/cove-sdk`.
3. Cela lokho okufunayo, njengokuthi "iskripthi se-Cove esifunda umbhalo esithombeni". Ithuluzi livula i-skill ngokwalo uma umsebenzi umayelana ne-Cove.

I-Cursor, i-GitHub Copilot namanye amathuluzi angawafundi ama-skill asebenzisa inothi elingezansi.

## Noma yiliphi ithuluzi: inothi le-AGENTS.md

Amathuluzi amaningi e-AI afunda ifayela elibizwa nge-`AGENTS.md` phezulu kuphrojekthi yakho. Kopisha [inothi le-Cove SDK](https://coveide.app/docs/skill/AGENTS.md) kulo. Lifushane: imithetho ye-Python, i-Node netheminali, amaphutha, izimvume, amafayela, nokuthi ungathola kuphi yonke indlela.

Umbhalo ofanayo usebenza ku-`CLAUDE.md` (i-Claude Code) naku-`.github/copilot-instructions.md` (i-GitHub Copilot).

## Amathiphu emiphumela emihle

- Yisho lapho iskripthi sisebenza khona: "iskripthi se-Cove ku-iPhone", nge-Python, i-Node noma itheminali.
- Licele liphathe u-Cancel (`None` ku-Python, `null` ku-Node) namaphutha ongawalungisa, njenge-`permission-denied`.
- Gijima iskripthi esisha kanye ku-Cove i-app ivuliwe, ukuze i-iOS ikwazi ukucela izimvume.
- Uma igama lingekho, iskripthi siyama ngephutha. Cela umsizi ahlole igama ku-`INDEX.md`.

## Wonke amafayela

| Ifayela | Liyini |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Uhlu lwamakhasi ewebhu nemibhalo ye-Cove, lwamathuluzi e-AI. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Uhlu lwamakhasi emibhalo kuphela. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Imibhalo yonke efayeleni elilodwa le-Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | I-skill, njengefolda ongayikhipha ku-zip. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Isiqondiso se-skill, nge-[INDEX.md](https://coveide.app/docs/skill/INDEX.md) ne-`references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Inothi le-`AGENTS.md` yephrojekthi. |

Lonke ikhasi lale mibhalo liphinde libe yi-Markdown engenalutho, ekhelini lalo nge-`.md` esikhundleni se-slash yokugcina, njenge-[docs/getting-started.md](https://coveide.app/docs/getting-started.md). Ikhasi lokuqala yi-[docs/index.md](https://coveide.app/docs/index.md).

# Përdorimi me asistentët e IA-së

Asistentët e IA-së si ChatGPT, Claude, Codex, Cursor dhe GitHub Copilot mund të shkruajnë skripte Cove për ju, pasi ta njohin Cove SDK. Cove publikon atë që u nevojitet: një skill, një shënim të shkurtër për projektin tuaj dhe të gjithë dokumentimin në një skedar.

## Mënyra më e shpejtë: një lidhje

Në një asistent bisede, filloni kërkesën tuaj me lidhjen drejt të gjithë dokumentimit:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Nëse asistenti nuk mund t'i hapë lidhjet, shkarkoni skedarin dhe bashkëngjiteni në bisedë.

## Në Cove: një komandë

Hapni projektin tuaj në Cove dhe ekzekutoni **Cove SDK: Add Instructions for AI to This Project** nga menyja Ndihmë ose nga Paleta e Komandave (lista e kërkueshme e të gjitha komandave të Cove; ⇧⌘P në tastierë). Ajo shton një seksion Cove SDK në skedarin `AGENTS.md` të projektit, si dhe skill-in `cove-sdk` te `.agents/skills/` dhe `.claude/skills/` (si kopje, jo si lidhje).

Skedarët udhëtojnë me projektin përmes iCloud Drive ose Git, kështu që mjeti i IA-së në kompjuterin tuaj i gjen ato dhe skriptet që ai shkruan ekzekutohen në Cove.

Cove AI, biseda vetjake e Cove me çelësin tuaj API, e njeh tashmë SDK-në dhe mund të kërkojë parametrat e saktë të metodave dhe shembujt sipas nevojës. Nuk ka asgjë për të konfiguruar.

Cove përfshin gjithashtu një version të agjentit me burim të hapur **Cline** në shiritin anësor, ku përdorni çelësin tuaj. Ekzekutoni komandën e mësipërme në projektin tuaj që edhe Cline të lexojë `AGENTS.md` dhe skill-in `cove-sdk`.

## Me dorë: skill-i

Një skill është një dosje me udhëzime që një mjet IA e lexon kur një detyrë ka nevojë për të. Skill-i i Cove SDK ka një udhëzues të shkurtër (`SKILL.md`), një listë të çdo metode (`INDEX.md`) dhe referencën e plotë (`references/`).

1. Shkarkoni [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) dhe çkomprimojeni. Do të merrni një dosje të quajtur `cove-sdk`.
2. Vendoseni atë dosje aty ku mjeti juaj kërkon për skills. Claude Code: `.claude/skills/cove-sdk` në projektin tuaj, ose `~/.claude/skills/cove-sdk` për çdo projekt. Codex: `.agents/skills/cove-sdk` në projektin tuaj, ose `~/.agents/skills/cove-sdk`.
3. Kërkoni atë që dëshironi, si p.sh. "një skript Cove që lexon tekstin në një foto". Mjeti e hap vetë skill-in kur detyra lidhet me Cove.

Cursor, GitHub Copilot dhe mjetet e tjera që nuk lexojnë skills përdorin shënimin më poshtë.

## Çdo mjet: shënimi AGENTS.md

Shumë mjete IA lexojnë një skedar të quajtur `AGENTS.md` në krye të projektit tuaj. Kopjoni [shënimin e Cove SDK](https://coveide.app/docs/skill/AGENTS.md) në të. Është i shkurtër: rregullat për Python, Node dhe terminalin, gabimet, lejet, skedarët dhe ku ta gjeni çdo metodë.

I njëjti tekst funksionon në `CLAUDE.md` (Claude Code) dhe `.github/copilot-instructions.md` (GitHub Copilot).

## Këshilla për rezultate të mira

- Thoni se ku ekzekutohet skripti: "një skript për Cove në iPhone", në Python, Node ose në terminal.
- Kërkojini të trajtojë Anulimin (`None` në Python, `null` në Node) dhe gabimet që mund t'i rregulloni, si `permission-denied`.
- Ekzekutojeni skriptin e ri një herë në Cove me aplikacionin të hapur, në mënyrë që iOS të mund të kërkojë lejet.
- Nëse një emër nuk ekziston, skripti ndalon me një gabim. Kërkojini asistentit të kontrollojë emrin në `INDEX.md`.

## Çdo skedar

| Skedari | Çfarë është |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Një listë e faqeve të uebit dhe dokumenteve të Cove, për mjetet e IA-së. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Një listë vetëm e faqeve të dokumentimit. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | I gjithë dokumentimi në një skedar Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill-i, si dosje për t'u çkomprimuar. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Udhëzuesi i skill-it, me [INDEX.md](https://coveide.app/docs/skill/INDEX.md) dhe `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Shënimi për skedarin `AGENTS.md` të një projekti. |

Çdo faqe e këtij dokumentimi është gjithashtu Markdown i thjeshtë, në adresën e saj me `.md` në vend të pjerrëses së fundit, si [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Faqja fillestare është [docs/index.md](https://coveide.app/docs/index.md).

# Izmantošana ar AI asistentiem

AI asistenti, piemēram, ChatGPT, Claude, Codex, Cursor un GitHub Copilot, var rakstīt jums Cove skriptus, tiklīdz tie pārzina Cove SDK. Cove publicē visu, kas tiem nepieciešams: prasmi (skill), īsu piezīmi jūsu projektam un visu dokumentāciju vienā failā.

## Ātrākais veids: viena saite

Tērzēšanas asistentā sāciet savu pieprasījumu ar saiti uz visu dokumentāciju:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Ja asistents nevar atvērt saites, lejupielādējiet failu un pievienojiet to tērzēšanai.

## Lietotnē Cove: viena komanda

Atveriet savu projektu lietotnē Cove un palaidiet **Cove SDK: Add Instructions for AI to This Project** no izvēlnes Help vai Command Palette (meklējamais visu Cove komandu saraksts; ⇧⌘P uz tastatūras). Tas pievieno Cove SDK sadaļu projekta failam `AGENTS.md` un `cove-sdk` prasmi mapēm `.agents/skills/` un `.claude/skills/` (kā kopijas, nevis saites).

Faili ceļo kopā ar projektu caur iCloud Drive vai Git, tāpēc AI rīks jūsu datorā tos atrod, un tā uzrakstītie skripti darbojas lietotnē Cove.

Cove AI — Cove iebūvētā tērzēšana ar jūsu API atslēgu — jau pārzina SDK un pēc pieprasījuma var uzmeklēt precīzus metožu parametrus un piemērus. Nekas nav jāiestata.

Cove sānjoslā ir iekļauta arī atvērtā pirmkoda aģenta **Cline** versija, kurā varat izmantot savu API atslēgu. Palaidiet iepriekš minēto komandu savā projektā, lai arī Cline lasītu `AGENTS.md` un `cove-sdk` prasmi.

## Manuāli: prasme

Prasme ir instrukciju mape, kuru AI rīks nolasa, kad uzdevumam tā ir nepieciešama. Cove SDK prasmē ir īss ceļvedis (`SKILL.md`), visu metožu saraksts (`INDEX.md`) un pilna atsauce (`references/`).

1. Lejupielādējiet [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) un atzipojiet to. Jūs iegūsiet mapi ar nosaukumu `cove-sdk`.
2. Ievietojiet šo mapi tur, kur jūsu rīks meklē prasmes. Claude Code: `.claude/skills/cove-sdk` jūsu projektā vai `~/.claude/skills/cove-sdk` visiem projektiem. Codex: `.agents/skills/cove-sdk` jūsu projektā vai `~/.agents/skills/cove-sdk`.
3. Palūdziet to, ko vēlaties, piemēram, "a Cove script that reads the text in a photo". Rīks pats atvērs prasmi, kad uzdevums būs saistīts ar Cove.

Cursor, GitHub Copilot un citi rīki, kas nelasa prasmes, izmanto tālāk norādīto piezīmi.

## Jebkuram rīkam: piezīme AGENTS.md

Daudzi AI rīki nolasa failu ar nosaukumu `AGENTS.md` jūsu projekta augšējā mapē. Iekopējiet tajā [Cove SDK piezīmi](https://coveide.app/docs/skill/AGENTS.md). Tā ir īsa: noteikumi Python, Node un terminālim, kļūdas, atļaujas, faili un tas, kur atrast katru metodi.

Tas pats teksts darbojas arī failos `CLAUDE.md` (Claude Code) un `.github/copilot-instructions.md` (GitHub Copilot).

## Padomi labiem rezultātiem

- Norādiet, kur skripts darbosies: "a script for Cove on iPhone", izmantojot Python, Node vai termināli.
- Palūdziet apstrādāt atcelšanu (`None` valodā Python, `null` valodā Node) un kļūdas, kuras varat novērst, piemēram, `permission-denied`.
- Pirmo reizi palaidiet jauno skriptu lietotnē Cove, kad lietotne ir atvērta, lai iOS varētu pieprasīt atļaujas.
- Ja nosaukums neeksistē, skripts apstājas ar kļūdu. Palūdziet asistentam pārbaudīt nosaukumu failā `INDEX.md`.

## Visi faili

| Fails | Kas tas ir |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Cove tīmekļa lapu un dokumentācijas saraksts AI rīkiem. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Tikai dokumentācijas lapu saraksts. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Visa dokumentācija vienā Markdown failā. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Prasme kā mape atzipošanai. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Prasmes ceļvedis ar [INDEX.md](https://coveide.app/docs/skill/INDEX.md) un `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Piezīme projekta failam `AGENTS.md`. |

Katra šīs dokumentācijas lapa ir pieejama arī kā parasts Markdown tās adresē, pēdējās slīpsvītras vietā liekot `.md`, piemēram, [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Sākumlapa ir [docs/index.md](https://coveide.app/docs/index.md).

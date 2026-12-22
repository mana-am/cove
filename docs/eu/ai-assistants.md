# Erabili IA laguntzaileekin

IA laguntzaileek (hala nola ChatGPT, Claude, Codex, Cursor eta GitHub Copilot) Cove scriptak idatz ditzakete zuretzat, Cove SDK ezagutzen dutenean. Cove-k behar dutena argitaratzen du: skill bat, zure proiekturako ohar labur bat eta dokumentazio osoa fitxategi bakarrean.

## Biderik azkarrena: esteka bat

Txat laguntzaile batean, hasi zure eskaera dokumentazio osorako estekarekin:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Laguntzaileak ezin baditu estekak ireki, deskargatu fitxategia eta erantsi txatean horren ordez.

## Cove-n: komando bat

Ireki zure proiektua Cove-n eta exekutatu **Cove SDK: Add Instructions for AI to This Project** Laguntza menuan edo Komando Paletan (Cove-ren komando guztien zerrenda bilagarria; ⇧⌘P teklatuan). Cove SDK atal bat gehitzen dio proiektuaren `AGENTS.md` fitxategiari, eta `cove-sdk` skill-a `.agents/skills/` eta `.claude/skills/` karpetetara (kopia gisa, ez esteka gisa).

Fitxategiak proiektuarekin batera bidaiatzen dute iCloud Drive edo Git bidez, beraz, zure ordenagailuko IA tresnak aurkitzen ditu, eta idazten dituen scriptak Cove-n exekutatzen dira.

Cove AI-k, zure API gakoarekin funtzionatzen duen Cove-ren beraren txatak, dagoeneko ezagutzen du SDK-a eta metodoen parametro zehatzak eta adibideak kontsulta ditzake eskatutakoan. Ez dago ezer konfiguratu beharrik.

Cove-k kode irekiko **Cline** agentearen bertsio bat ere badakar alboko barran, zure gakoa erabiltzeko. Exekutatu goiko komandoa zure proiektuan Cline-k ere `AGENTS.md` eta `cove-sdk` skill-a irakur ditzan.

## Eskuz: skill-a

Skill bat jarraibideen karpeta bat da, IA tresna batek zereginak behar duenean irakurtzen duena. Cove SDK skill-ak gida labur bat (`SKILL.md`), metodo guztien zerrenda bat (`INDEX.md`) eta erreferentzia osoa (`references/`) ditu.

1. Deskargatu [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) eta deskonprimitu. `cove-sdk` izeneko karpeta bat lortuko duzu.
2. Jarri karpeta hori zure tresnak skill-ak bilatzen dituen tokian. Claude Code: `.claude/skills/cove-sdk` zure proiektuan, edo `~/.claude/skills/cove-sdk` proiektu guztietarako. Codex: `.agents/skills/cove-sdk` zure proiektuan, edo `~/.agents/skills/cove-sdk`.
3. Eskatu nahi duzuna, adibidez "argazki bateko testua irakurtzen duen Cove script bat". Tresnak berak irekitzen du skill-a zeregina Cove-ri buruzkoa denean.

Cursor, GitHub Copilot eta skill-ak irakurtzen ez dituzten beste tresnek beheko oharra erabiltzen dute.

## Edozein tresna: AGENTS.md oharra

IA tresna askok `AGENTS.md` izeneko fitxategi bat irakurtzen dute zure proiektuaren goiko aldean. Kopiatu [Cove SDK oharra](https://coveide.app/docs/skill/AGENTS.md) bertan. Laburra da: Python, Node eta terminalerako arauak, erroreak, baimenak, fitxategiak eta metodo bakoitza non aurkitu.

Testu berak `CLAUDE.md` (Claude Code) eta `.github/copilot-instructions.md` (GitHub Copilot) fitxategietan ere funtzionatzen du.

## Emaitza onak lortzeko aholkuak

- Esan non exekutatzen den scripta: "iPhone-ko Cove-rako script bat", Python-en, Node-n edo terminalean.
- Eskatu Utzi (`None` Python-en, `null` Node-n) eta konpon ditzakezun erroreak kudeatzeko, hala nola `permission-denied`.
- Exekutatu script berria behin Cove-n aplikazioa irekita dagoela, iOS-ek baimenak eska ditzan.
- Izen bat existitzen ez bada, scripta errore batekin gelditzen da. Eskatu laguntzaileari izena `INDEX.md` fitxategian egiaztatzeko.

## Fitxategi guztiak

| Fitxategia | Zer den |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Cove-ren webguneen eta dokumentuen zerrenda, IA tresnentzat. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Dokumentazio-orrien zerrenda soilik. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Dokumentazio osoa Markdown fitxategi bakarrean. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill-a, deskonprimitzeko karpeta gisa. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Skill-aren gida, [INDEX.md](https://coveide.app/docs/skill/INDEX.md) eta `references/<namespace>.md`-rekin. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Proiektu baten `AGENTS.md`-rako oharra. |

Dokumentazio honetako orri bakoitza Markdown arrunta ere bada, bere helbidean azken barraren ordez `.md` jarrita, adibidez [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Hasierako orria [docs/index.md](https://coveide.app/docs/index.md) da.

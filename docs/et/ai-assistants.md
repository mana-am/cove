# Kasutamine AI-abilistega

AI-abilised nagu ChatGPT, Claude, Codex, Cursor ja GitHub Copilot oskavad sulle Cove'i skripte kirjutada kohe, kui nad tunnevad Cove SDK-d. Cove avaldab kõik, mida nad vajavad: oskuse (skill), lühikese märkuse sinu projekti jaoks ja kogu dokumentatsiooni ühes failis.

## Kiireim viis: üks link

Alusta vestlusabilises oma päringut lingiga kogu dokumentatsioonile:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Kui abiline ei saa linke avada, laadi fail alla ja lisa see hoopis vestlusele.

## Cove'is: üks käsk

Ava oma projekt Cove'is ja käivita menüüst Help või käsupaletist (otsitav loend kõigist Cove'i käskudest; klaviatuuril ⇧⌘P) käsk **Cove SDK: Add Instructions for AI to This Project**. See lisab projekti faili `AGENTS.md` Cove SDK jaotise ning kopeerib `cove-sdk` oskuse kaustadesse `.agents/skills/` ja `.claude/skills/` (koopiatena, mitte linkidena).

Failid liiguvad projektiga kaasa iCloud Drive'i või Git'i kaudu, nii et sinu arvutis olev AI-tööriist leiab need üles ja selle kirjutatud skriptid töötavad Cove'is.

Cove AI, Cove'i enda vestlus sinu API-võtmega, tunneb SDK-d juba niigi ja oskab vajadusel otsida täpseid meetodi parameetreid ja näiteid. Midagi ei ole vaja seadistada.

Cove sisaldab külgribal ka avatud lähtekoodiga agendi **Cline** versiooni, kus saad kasutada oma API-võtit. Käivita ülalmainitud käsk oma projektis, et ka Cline loeks faili `AGENTS.md` ja `cove-sdk` oskust.

## Käsitsi: oskus (skill)

Oskus on juhiste kaust, mida AI-tööriist loeb siis, kui ülesanne seda vajab. Cove SDK oskus sisaldab lühikest juhendit (`SKILL.md`), kõigi meetodite loendit (`INDEX.md`) ja täielikku viidet (`references/`).

1. Laadi alla [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) ja paki see lahti. Saad kausta nimega `cove-sdk`.
2. Pane see kaust sinna, kust sinu tööriist oskusi otsib. Claude Code: `.claude/skills/cove-sdk` sinu projektis või `~/.claude/skills/cove-sdk` kõigi projektide jaoks. Codex: `.agents/skills/cove-sdk` sinu projektis või `~/.agents/skills/cove-sdk`.
3. Küsi seda, mida soovid, näiteks "a Cove script that reads the text in a photo". Tööriist avab oskuse ise, kui ülesanne puudutab Cove'i.

Cursor, GitHub Copilot ja teised tööriistad, mis oskusi ei loe, kasutavad allolevat märkust.

## Iga tööriist: AGENTS.md märkus

Paljud AI-tööriistad loevad sinu projekti juurkaustas olevat faili nimega `AGENTS.md`. Kopeeri sinna [Cove SDK märkus](https://coveide.app/docs/skill/AGENTS.md). See on lühike: reeglid Pythoni, Node'i ja terminali jaoks, vead, õigused, failid ning kust leida iga meetod.

Sama tekst töötab ka failides `CLAUDE.md` (Claude Code) ja `.github/copilot-instructions.md` (GitHub Copilot).

## Näpunäiteid heade tulemuste saamiseks

- Ütle, kus skript töötab: "a script for Cove on iPhone", Pythonis, Node'is või terminalis.
- Palu tal käsitleda tühistamist (`None` Pythonis, `null` Node'is) ja vigu, mida saad parandada, näiteks `permission-denied`.
- Käivita uus skript üks kord Cove'is nii, et rakendus on avatud, et iOS saaks õigusi küsida.
- Kui nime ei ole olemas, peatub skript veaga. Palu abilisel kontrollida nime failis `INDEX.md`.

## Kõik failid

| Fail | Mis see on |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Cove'i veebilehtede ja dokumentide loend AI-tööriistadele. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Ainult dokumentatsiooni lehtede loend. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Kogu dokumentatsioon ühes Markdown-failis. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Oskus lahtipakitava kaustana. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Oskuse juhend koos failidega [INDEX.md](https://coveide.app/docs/skill/INDEX.md) ja `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Märkus projekti faili `AGENTS.md` jaoks. |

Iga selle dokumentatsiooni leht on saadaval ka lihtsa Markdownina, kui asendad selle aadressis viimase kaldkriipsu laiendiga `.md`, näiteks [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Avaleht on [docs/index.md](https://coveide.app/docs/index.md).

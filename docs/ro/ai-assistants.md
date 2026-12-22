# Folosire cu asistenți AI

Asistenții AI precum ChatGPT, Claude, Codex, Cursor și GitHub Copilot pot scrie scripturi Cove pentru tine, odată ce cunosc Cove SDK. Cove publică tot ce au nevoie: un skill, o scurtă notă pentru proiectul tău și întreaga documentație într-un singur fișier.

## Cea mai rapidă metodă: un singur link

Într-un asistent de chat, începe cererea cu linkul către întreaga documentație:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Dacă asistentul nu poate deschide linkuri, descarcă fișierul și atașează-l în chat.

## În Cove: o singură comandă

Deschide proiectul în Cove și rulează **Cove SDK: Add Instructions for AI to This Project** din meniul Help sau din Command Palette (lista cu căutare a tuturor comenzilor Cove; ⇧⌘P pe tastatură). Aceasta adaugă o secțiune Cove SDK în fișierul `AGENTS.md` al proiectului și skill-ul `cove-sdk` în `.agents/skills/` și `.claude/skills/` (ca și copii, nu linkuri).

Fișierele călătoresc împreună cu proiectul prin iCloud Drive sau Git, astfel încât instrumentul AI de pe computerul tău le găsește, iar scripturile pe care le scrie rulează în Cove.

Cove AI, chatul propriu al Cove cu cheia ta API, cunoaște deja SDK-ul și poate căuta la cerere parametrii exacți ai metodelor și exemple. Nu este nimic de configurat.

Cove include și o versiune bring-your-own-key a agentului open-source **Cline** în bara laterală. Rulează comanda de mai sus în proiectul tău pentru ca și Cline să citească `AGENTS.md` și skill-ul `cove-sdk`.

## Manual: skill-ul

Un skill este un dosar cu instrucțiuni pe care un instrument AI îl citește atunci când o sarcină are nevoie de el. Skill-ul Cove SDK conține un ghid scurt (`SKILL.md`), o listă a fiecărei metode (`INDEX.md`) și referința completă (`references/`).

1. Descarcă [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) și dezarhivează-l. Vei obține un dosar numit `cove-sdk`.
2. Pune acel dosar acolo unde instrumentul tău caută skill-uri. Claude Code: `.claude/skills/cove-sdk` în proiectul tău sau `~/.claude/skills/cove-sdk` pentru fiecare proiect. Codex: `.agents/skills/cove-sdk` în proiectul tău sau `~/.agents/skills/cove-sdk`.
3. Cere ceea ce dorești, cum ar fi „un script Cove care citește textul dintr-o fotografie”. Instrumentul deschide singur skill-ul atunci când sarcina este despre Cove.

Cursor, GitHub Copilot și alte instrumente care nu citesc skill-uri folosesc nota de mai jos.

## Orice instrument: nota AGENTS.md

Multe instrumente AI citesc un fișier numit `AGENTS.md` în rădăcina proiectului tău. Copiază [nota Cove SDK](https://coveide.app/docs/skill/AGENTS.md) în el. Este scurtă: regulile pentru Python, Node și terminal, erori, permisiuni, fișiere și unde găsești fiecare metodă.

Același text funcționează în `CLAUDE.md` (Claude Code) și `.github/copilot-instructions.md` (GitHub Copilot).

## Sfaturi pentru rezultate bune

- Spune unde rulează scriptul: „un script pentru Cove pe iPhone”, în Python, Node sau terminal.
- Cere-i să gestioneze anularea (`None` în Python, `null` în Node) și erorile pe care le poți remedia, cum ar fi `permission-denied`.
- Rulează noul script o dată în Cove cu aplicația deschisă, astfel încât iOS să poată cere permisiunile.
- Dacă un nume nu există, scriptul se oprește cu o eroare. Cere asistentului să verifice numele în `INDEX.md`.

## Toate fișierele

| Fișier | Ce este |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | O listă a paginilor web și a documentației Cove, pentru instrumente AI. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | O listă doar cu paginile de documentație. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Întreaga documentație într-un singur fișier Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | Skill-ul, ca dosar de dezarhivat. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | Ghidul skill-ului, cu [INDEX.md](https://coveide.app/docs/skill/INDEX.md) și `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | Nota pentru fișierul `AGENTS.md` al unui proiect. |

Fiecare pagină a acestei documentații este disponibilă și ca Markdown simplu, la adresa ei cu `.md` în locul ultimului slash, cum ar fi [docs/getting-started.md](https://coveide.app/docs/getting-started.md). Pagina de start este [docs/index.md](https://coveide.app/docs/index.md).

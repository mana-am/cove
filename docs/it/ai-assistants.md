# Usa con gli assistenti AI

Assistenti AI come ChatGPT, Claude, Codex, Cursor e GitHub Copilot possono scrivere script Cove al posto tuo, una volta che conoscono Cove SDK. Cove pubblica tutto ciò di cui hanno bisogno: una skill, una breve nota per il tuo progetto e l'intera documentazione in un unico file.

## Il modo più veloce: un link

In un assistente chat, inizia la tua richiesta con il link all'intera documentazione:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Se l'assistente non riesce ad aprire i link, scarica il file e allegalo alla chat.

## In Cove: un comando

Apri il tuo progetto in Cove ed esegui **Cove SDK: Add Instructions for AI to This Project** dal menu Aiuto o dalla Command Palette (l'elenco ricercabile di tutti i comandi di Cove; ⇧⌘P su tastiera). Aggiunge una sezione Cove SDK al file `AGENTS.md` del progetto e la skill `cove-sdk` in `.agents/skills/` e `.claude/skills/` (come copie, non come collegamenti).

I file viaggiano con il progetto tramite iCloud Drive o Git, quindi lo strumento AI sul tuo computer li trova e gli script che scrive funzionano in Cove.

Cove AI, la chat integrata di Cove con la tua chiave API, conosce già l'SDK e può cercare su richiesta i parametri esatti dei metodi e gli esempi. Non c'è nulla da configurare.

Cove include anche nella barra laterale una versione dell'agente open source **Cline** da usare con la tua chiave API. Esegui il comando qui sopra nel tuo progetto così anche Cline leggerà `AGENTS.md` e la skill `cove-sdk`.

## Manualmente: la skill

Una skill è una cartella di istruzioni che uno strumento AI legge quando un'attività lo richiede. La skill di Cove SDK contiene una breve guida (`SKILL.md`), un elenco di tutti i metodi (`INDEX.md`) e il riferimento completo (`references/`).

1. Scarica [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) ed estrailo. Otterrai una cartella chiamata `cove-sdk`.
2. Metti quella cartella dove il tuo strumento cerca le skill. Claude Code: `.claude/skills/cove-sdk` nel tuo progetto, oppure `~/.claude/skills/cove-sdk` per tutti i progetti. Codex: `.agents/skills/cove-sdk` nel tuo progetto, oppure `~/.agents/skills/cove-sdk`.
3. Chiedi quello che vuoi, ad esempio "uno script Cove che legge il testo in una foto". Lo strumento apre la skill da solo quando l'attività riguarda Cove.

Cursor, GitHub Copilot e altri strumenti che non leggono le skill usano la nota qui sotto.

## Qualsiasi strumento: la nota AGENTS.md

Molti strumenti AI leggono un file chiamato `AGENTS.md` nella cartella principale del tuo progetto. Copia [la nota di Cove SDK](https://coveide.app/docs/skill/AGENTS.md) al suo interno. È breve: contiene le regole per Python, Node e il terminale, gli errori, i permessi, i file e dove trovare ogni metodo.

Lo stesso testo funziona anche in `CLAUDE.md` (Claude Code) e `.github/copilot-instructions.md` (GitHub Copilot).

## Consigli per ottenere buoni risultati

- Specifica dove viene eseguito lo script: "uno script per Cove su iPhone", in Python, Node o nel terminale.
- Chiedi di gestire l'annullamento (`None` in Python, `null` in Node) e gli errori che puoi risolvere, come `permission-denied`.
- Esegui il nuovo script una prima volta in Cove con l'app aperta, in modo che iOS possa richiedere i permessi.
- Se un nome non esiste, lo script si ferma con un errore. Chiedi all'assistente di verificare il nome in `INDEX.md`.

## Tutti i file

| File | Cos'è |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Un elenco delle pagine web e dei documenti di Cove, per gli strumenti AI. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Un elenco delle sole pagine della documentazione. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | L'intera documentazione in un unico file Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | La skill, come cartella da estrarre. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | La guida della skill, con [INDEX.md](https://coveide.app/docs/skill/INDEX.md) e `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | La nota per il file `AGENTS.md` di un progetto. |

Ogni pagina di questa documentazione è disponibile anche in formato Markdown semplice, al suo indirizzo con `.md` al posto dell'ultimo slash, come [docs/getting-started.md](https://coveide.app/docs/getting-started.md). La pagina iniziale è [docs/index.md](https://coveide.app/docs/index.md).

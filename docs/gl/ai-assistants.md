# Usar con asistentes de IA

Os asistentes de IA como ChatGPT, Claude, Codex, Cursor e GitHub Copilot poden escribir scripts de Cove por ti en canto coñezan o Cove SDK. Cove publica o que precisan: unha skill, unha nota breve para o teu proxecto e toda a documentación nun só ficheiro.

## O xeito máis rápido: unha ligazón

Nun asistente de chat, comeza a túa petición coa ligazón a toda a documentación:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Se o asistente non pode abrir ligazóns, descarga o ficheiro e adxúntao ao chat.

## En Cove: un comando

Abre o teu proxecto en Cove e executa **Cove SDK: Add Instructions for AI to This Project** desde o menú Axuda ou desde a Paleta de comandos (a lista con busca de todos os comandos de Cove; ⇧⌘P nun teclado). Engade unha sección de Cove SDK ao `AGENTS.md` do proxecto e a skill `cove-sdk` a `.agents/skills/` e `.claude/skills/` (como copias, non ligazóns).

Os ficheiros viaxan co proxecto mediante iCloud Drive ou Git, así que a ferramenta de IA do teu ordenador atópaos e os scripts que escribe execútanse en Cove.

Cove AI, o chat propio de Cove coa túa clave da API, xa coñece o SDK e pode consultar os parámetros exactos dos métodos e exemplos baixo demanda. Non hai nada que configurar.

Cove tamén inclúe na barra lateral unha versión coa túa propia clave do axente de código aberto **Cline**. Executa o comando anterior no teu proxecto para que Cline lea tamén `AGENTS.md` e a skill `cove-sdk`.

## Á man: a skill

Unha skill é un cartafol de instrucións que unha ferramenta de IA le cando unha tarefa o precisa. A skill de Cove SDK ten unha guía breve (`SKILL.md`), unha lista de cada método (`INDEX.md`) e a referencia completa (`references/`).

1. Descarga [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) e descomprímeo. Obterás un cartafol chamado `cove-sdk`.
2. Pon ese cartafol onde a túa ferramenta busca as skills. Claude Code: `.claude/skills/cove-sdk` no teu proxecto ou `~/.claude/skills/cove-sdk` para todos os proxectos. Codex: `.agents/skills/cove-sdk` no teu proxecto ou `~/.agents/skills/cove-sdk`.
3. Pide o que queiras, como "un script de Cove que lea o texto dunha foto". A ferramenta abre a skill por si mesma cando a tarefa trata sobre Cove.

Cursor, GitHub Copilot e outras ferramentas que non len skills usan a nota de abaixo.

## Calquera ferramenta: a nota AGENTS.md

Moitas ferramentas de IA len un ficheiro chamado `AGENTS.md` na raíz do teu proxecto. Copia [a nota de Cove SDK](https://coveide.app/docs/skill/AGENTS.md) nel. É breve: as regras para Python, Node e o terminal, erros, permisos, ficheiros e onde atopar cada método.

O mesmo texto funciona en `CLAUDE.md` (Claude Code) e `.github/copilot-instructions.md` (GitHub Copilot).

## Consellos para bos resultados

- Indica onde se executa o script: "un script para Cove en iPhone", en Python, Node ou no terminal.
- Pídelle que xestione Cancelar (`None` en Python, `null` en Node) e os erros que poidas corrixir, como `permission-denied`.
- Executa o novo script unha vez en Cove coa app aberta, para que iOS poida pedir os permisos.
- Se un nome non existe, o script detense cun erro. Pídelle ao asistente que comprobe o nome en `INDEX.md`.

## Todos os ficheiros

| Ficheiro | Que é |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Unha lista das páxinas web e documentación de Cove, para ferramentas de IA. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Unha lista só das páxinas de documentación. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Toda a documentación nun só ficheiro Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | A skill, como un cartafol para descomprimir. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | A guía da skill, con [INDEX.md](https://coveide.app/docs/skill/INDEX.md) e `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | A nota para o `AGENTS.md` dun proxecto. |

Cada páxina desta documentación tamén está en Markdown plano, no seu enderezo con `.md` en lugar da última barra, como [docs/getting-started.md](https://coveide.app/docs/getting-started.md). A páxina de inicio é [docs/index.md](https://coveide.app/docs/index.md).

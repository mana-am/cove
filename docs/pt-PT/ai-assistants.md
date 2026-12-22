# Usar com assistentes de IA

Assistentes de IA como o ChatGPT, Claude, Codex, Cursor e GitHub Copilot podem escrever scripts do Cove por si, assim que conhecerem o Cove SDK. O Cove publica tudo o que precisam: uma skill, uma breve nota para o seu projeto e toda a documentação num só ficheiro.

## A forma mais rápida: uma ligação

Num assistente de chat, comece o seu pedido com a ligação para toda a documentação:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Se o assistente não conseguir abrir ligações, descarregue o ficheiro e anexe-o ao chat.

## No Cove: um comando

Abra o seu projeto no Cove e execute **Cove SDK: Add Instructions for AI to This Project** a partir do menu Ajuda ou da Paleta de Comandos (a lista pesquisável de todos os comandos do Cove; ⇧⌘P num teclado). Isto adiciona uma secção do Cove SDK ao ficheiro `AGENTS.md` do projeto e a skill `cove-sdk` a `.agents/skills/` e `.claude/skills/` (como cópias, não atalhos).

Os ficheiros acompanham o projeto através do iCloud Drive ou do Git, para que a ferramenta de IA no seu computador os encontre e os scripts que ela escreve funcionem no Cove.

A Cove AI, o chat próprio do Cove com a sua chave de API, já conhece o SDK e pode consultar parâmetros exatos de métodos e exemplos a pedido. Não há nada para configurar.

O Cove também inclui uma versão «traga a sua própria chave» do agente de código aberto **Cline** na barra lateral. Execute o comando acima no seu projeto para que o Cline também leia o `AGENTS.md` e a skill `cove-sdk`.

## Manualmente: a skill

Uma skill é uma pasta de instruções que uma ferramenta de IA lê quando uma tarefa precisa dela. A skill do Cove SDK tem um guia rápido (`SKILL.md`), uma lista de todos os métodos (`INDEX.md`) e a referência completa (`references/`).

1. Descarregue [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) e extraia-o. Irá obter uma pasta chamada `cove-sdk`.
2. Coloque essa pasta onde a sua ferramenta procura skills. Claude Code: `.claude/skills/cove-sdk` no seu projeto, ou `~/.claude/skills/cove-sdk` para todos os projetos. Codex: `.agents/skills/cove-sdk` no seu projeto, ou `~/.agents/skills/cove-sdk`.
3. Peça o que pretende, como «um script do Cove que lê o texto de uma fotografia». A ferramenta abre a skill por si só quando a tarefa é sobre o Cove.

O Cursor, o GitHub Copilot e outras ferramentas que não leem skills usam a nota abaixo.

## Qualquer ferramenta: a nota AGENTS.md

Muitas ferramentas de IA leem um ficheiro chamado `AGENTS.md` na raiz do seu projeto. Copie [a nota do Cove SDK](https://coveide.app/docs/skill/AGENTS.md) para dentro dele. É curta: as regras para Python, Node e o terminal, erros, permissões, ficheiros e onde encontrar cada método.

O mesmo texto funciona em `CLAUDE.md` (Claude Code) e `.github/copilot-instructions.md` (GitHub Copilot).

## Dicas para bons resultados

- Indique onde o script é executado: «um script para o Cove no iPhone», em Python, Node ou no terminal.
- Peça-lhe para tratar o cancelamento (`None` em Python, `null` em Node) e os erros que pode corrigir, como `permission-denied`.
- Execute o novo script uma vez no Cove com a app aberta, para que o iOS possa pedir permissões.
- Se um nome não existir, o script para com um erro. Peça ao assistente para verificar o nome em `INDEX.md`.

## Todos os ficheiros

| Ficheiro | O que é |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Uma lista das páginas web e documentação do Cove, para ferramentas de IA. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Uma lista apenas das páginas de documentação. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Toda a documentação num só ficheiro Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | A skill, como uma pasta para extrair. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | O guia da skill, com [INDEX.md](https://coveide.app/docs/skill/INDEX.md) e `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | A nota para o `AGENTS.md` de um projeto. |

Cada página desta documentação também está disponível em Markdown simples, no respetivo endereço com `.md` em vez da última barra, como [docs/getting-started.md](https://coveide.app/docs/getting-started.md). A página inicial é [docs/index.md](https://coveide.app/docs/index.md).

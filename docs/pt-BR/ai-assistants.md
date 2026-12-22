# Usar com assistentes de IA

Assistentes de IA como ChatGPT, Claude, Codex, Cursor e GitHub Copilot podem escrever scripts do Cove para você, assim que conhecerem o Cove SDK. O Cove publica o que eles precisam: uma skill, uma nota curta para o seu projeto e toda a documentação em um só arquivo.

## O jeito mais rápido: um link

Em um assistente de chat, comece o seu pedido com o link para toda a documentação:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

Se o assistente não conseguir abrir links, baixe o arquivo e anexe-o ao chat.

## No Cove: um comando

Abra o seu projeto no Cove e execute **Cove SDK: Add Instructions for AI to This Project** no menu Ajuda ou na Paleta de Comandos (a lista pesquisável de todos os comandos do Cove; ⇧⌘P no teclado). Isso adiciona uma seção do Cove SDK ao `AGENTS.md` do projeto e a skill `cove-sdk` em `.agents/skills/` e `.claude/skills/` (como cópias, não links).

Os arquivos viajam com o projeto pelo iCloud Drive ou Git, para que a ferramenta de IA no seu computador os encontre e os scripts que ela escrever rodem no Cove.

A Cove AI, o próprio chat do Cove com a sua chave de API, já conhece o SDK e pode consultar parâmetros exatos de métodos e exemplos sob demanda. Não há nada para configurar.

O Cove também inclui uma versão do agente de código aberto **Cline** na barra lateral para usar com a sua própria chave. Execute o comando acima no seu projeto para que o Cline também leia o `AGENTS.md` e a skill `cove-sdk`.

## Manualmente: a skill

Uma skill é uma pasta de instruções que uma ferramenta de IA lê quando uma tarefa precisa dela. A skill do Cove SDK tem um guia curto (`SKILL.md`), uma lista de todos os métodos (`INDEX.md`) e a referência completa (`references/`).

1. Baixe [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) e descompacte-o. Você terá uma pasta chamada `cove-sdk`.
2. Coloque essa pasta onde a sua ferramenta procura por skills. Claude Code: `.claude/skills/cove-sdk` no seu projeto, ou `~/.claude/skills/cove-sdk` para todos os projetos. Codex: `.agents/skills/cove-sdk` no seu projeto, ou `~/.agents/skills/cove-sdk`.
3. Peça o que você quer, como "um script do Cove que leia o texto em uma foto". A ferramenta abre a skill sozinha quando a tarefa é sobre o Cove.

O Cursor, o GitHub Copilot e outras ferramentas que não leem skills usam a nota abaixo.

## Qualquer ferramenta: a nota AGENTS.md

Muitas ferramentas de IA leem um arquivo chamado `AGENTS.md` na raiz do seu projeto. Copie [a nota do Cove SDK](https://coveide.app/docs/skill/AGENTS.md) para dentro dele. Ela é curta: as regras para Python, Node e o terminal, erros, permissões, arquivos e onde encontrar cada método.

O mesmo texto funciona em `CLAUDE.md` (Claude Code) e `.github/copilot-instructions.md` (GitHub Copilot).

## Dicas para bons resultados

- Diga onde o script roda: "um script para o Cove no iPhone", em Python, Node ou no terminal.
- Peça para ele lidar com Cancelar (`None` em Python, `null` em Node) e erros que você pode corrigir, como `permission-denied`.
- Rode o novo script uma vez no Cove com o app aberto, para que o iOS possa pedir permissões.
- Se um nome não existir, o script para com um erro. Peça ao assistente para conferir o nome em `INDEX.md`.

## Todos os arquivos

| Arquivo | O que é |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | Uma lista das páginas web e da documentação do Cove, para ferramentas de IA. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | Uma lista apenas das páginas da documentação. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | Toda a documentação em um só arquivo Markdown. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | A skill, como uma pasta para descompactar. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | O guia da skill, com [INDEX.md](https://coveide.app/docs/skill/INDEX.md) e `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | A nota para o `AGENTS.md` de um projeto. |

Cada página desta documentação também está em Markdown puro, no seu endereço com `.md` no lugar da última barra, como [docs/getting-started.md](https://coveide.app/docs/getting-started.md). A página inicial é [docs/index.md](https://coveide.app/docs/index.md).

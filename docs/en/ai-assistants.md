# Use with AI assistants

AI assistants such as ChatGPT, Claude, Codex, Cursor and GitHub Copilot can write Cove scripts for you, once they know the Cove SDK. Cove publishes what they need: a skill, a short note for your project, and the whole documentation in one file.

## The quickest way: one link

In a chat assistant, start your request with the link to the whole documentation:

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

If the assistant cannot open links, download the file and attach it to the chat instead.

## In Cove: one command

Open your project in Cove and run **Cove SDK: Add Instructions for AI to This Project** from the Help menu or the Command Palette (the searchable list of all of Cove's commands; ⇧⌘P on a keyboard). It adds a Cove SDK section to the project's `AGENTS.md`, and the `cove-sdk` skill to `.agents/skills/` and `.claude/skills/` (as copies, not links).

The files travel with the project through iCloud Drive or Git, so the AI tool on your computer finds them, and the scripts it writes run in Cove.

Cove AI, Cove's own chat with your API key, already knows the SDK and can look up exact method parameters and examples on demand. There is nothing to set up.

Cove also includes a bring-your-own-key build of the open-source **Cline** agent in the sidebar. Run the command above in your project so Cline reads `AGENTS.md` and the `cove-sdk` skill too.

## By hand: the skill

A skill is a folder of instructions that an AI tool reads when a task needs it. The Cove SDK skill has a short guide (`SKILL.md`), a list of every method (`INDEX.md`) and the full reference (`references/`).

1. Download [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) and unzip it. You get a folder called `cove-sdk`.
2. Put that folder where your tool looks for skills. Claude Code: `.claude/skills/cove-sdk` in your project, or `~/.claude/skills/cove-sdk` for every project. Codex: `.agents/skills/cove-sdk` in your project, or `~/.agents/skills/cove-sdk`.
3. Ask for what you want, such as "a Cove script that reads the text in a photo". The tool opens the skill by itself when the task is about Cove.

Cursor, GitHub Copilot and other tools that do not read skills use the note below.

## Any tool: the AGENTS.md note

Many AI tools read a file called `AGENTS.md` at the top of your project. Copy [the Cove SDK note](https://coveide.app/docs/skill/AGENTS.md) into it. It is short: the rules for Python, Node and the terminal, errors, permissions, files, and where to find every method.

The same text works in `CLAUDE.md` (Claude Code) and `.github/copilot-instructions.md` (GitHub Copilot).

## Tips for good results

- Say where the script runs: "a script for Cove on iPhone", in Python, Node or the terminal.
- Ask it to handle Cancel (`None` in Python, `null` in Node) and errors you can fix, such as `permission-denied`.
- Run the new script once in Cove with the app open, so iOS can ask for permissions.
- If a name does not exist, the script stops with an error. Ask the assistant to check the name in `INDEX.md`.

## Every file

| File | What it is |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | A list of Cove's web pages and docs, for AI tools. |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | A list of the documentation pages only. |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | The whole documentation in one Markdown file. |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | The skill, as a folder to unzip. |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | The skill's guide, with [INDEX.md](https://coveide.app/docs/skill/INDEX.md) and `references/<namespace>.md`. |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | The note for a project's `AGENTS.md`. |

Every page of these docs is also plain Markdown, at its address with `.md` in place of the last slash, such as [docs/getting-started.md](https://coveide.app/docs/getting-started.md). The start page is [docs/index.md](https://coveide.app/docs/index.md).

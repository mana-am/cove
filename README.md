# Cove

[![skills.sh](https://skills.sh/b/mana-am/cove)](https://skills.sh/mana-am/cove/cove-sdk)

> A code editor, Debian Linux terminal, and native Python / Node.js / Ruby / PHP runtimes for iPad and iPhone — running locally and offline.

- **Website**: https://coveide.app
- **Documentation**: https://coveide.app/docs/
- **Chinese Docs (中文文档)**: https://coveide.app/docs/zh-hans/
- **App Store**: https://apps.apple.com/app/id6841841274
- **Issues & Feedback**: https://github.com/mana-am/cove/issues

This repository is Cove's **public developer, AI-agent, and community repository**: official agent skills, Cove SDK documentation, runnable on-device examples, and the public issue tracker for bug reports and feature requests. The Cove iOS/iPadOS application itself is closed-source; this repository exists so developers and AI coding agents can discover Cove docs, install the official `cove-sdk` skill, and report issues in one predictable public location.

---

## Install the Official Agent Skill

Give Claude Code, Codex, Cursor, Cline, Windsurf, or Antigravity full knowledge of all 280+ Cove SDK device APIs (Home Screen TSX/Python widgets, Apple Health, Photos, Vision OCR, Calendar, Reminders, Shortcuts, Safari scripts, and on-device Apple Foundation Models):

```bash
npx skills add https://github.com/mana-am/cove --skill cove-sdk
```

Direct machine-readable endpoints on `coveide.app`:

- **Agent Skills Discovery**: https://coveide.app/.well-known/agent-skills/index.json
- **Skill Markdown**: https://coveide.app/docs/skill/SKILL.md (zip: https://coveide.app/docs/skill/cove-sdk.zip)
- **Project `AGENTS.md` snippet**: [`AGENTS.md`](./AGENTS.md)
- **LLM Context Index**: https://coveide.app/llms.txt · https://coveide.app/docs/llms-full.txt

---

## What's in This Repository

| Path | Description |
| --- | --- |
| [`SKILL.md`](./SKILL.md) & [`skills/cove-sdk/`](./skills/cove-sdk/) | Official `cove-sdk` AI agent skill, complete method index (`INDEX.md`), and per-namespace reference guides. |
| [`AGENTS.md`](./AGENTS.md) | Drop-in instructions for AI coding agents working on Cove scripts. |
| [`docs/`](./docs/) ([English](./docs/en/README.md), [简体中文](./docs/zh-Hans/README.md), [77 languages](./docs/README.md)) | Cove SDK guides, quickstarts, troubleshooting, Scriptable/Pythonista migration guides, and `apple_fm_sdk` docs. |
| [`examples/`](./examples/) | Ready-to-run Python, Node.js (`.mjs`), TSX widget (`water_widget.tsx`), Shortcuts (`.sh`), Safari, and Share Sheet scripts. |
| [Issues](https://github.com/mana-am/cove/issues) | Public bug reports, feature requests, and Open VSX / `.vsix` extension compatibility feedback. |

---

## Report a Bug or Request a Feature

Found a bug in the editor, Linux terminal, Python/Node runtime, Cove SDK, or an extension?

- **Submit an Issue**: https://github.com/mana-am/cove/issues/new/choose
  - **Bug Report**: include your iPad/iPhone model, iPadOS/iOS version, Cove version, and steps to reproduce.
  - **Feature Request**: tell us what workflow you want to run on iPad or iPhone.
  - **Extension Compatibility**: report Open VSX or `.vsix` extensions you tested in Cove.
- **Billing or private inquiries**: hi@mana.am

---

## License

The skill, docs and examples in this repository are under the [MIT License](./LICENSE). It covers only the files here: the Cove app and the Cove SDK's own code are not part of this repository.

---

## Trademark & Third-Party Notices

Cove is built on **Code - OSS**, the open-source project behind Visual Studio Code, and is **not affiliated with, endorsed by, or sponsored by Microsoft**. See [Open-Source Notices](https://coveide.app/source/) for third-party component licenses.

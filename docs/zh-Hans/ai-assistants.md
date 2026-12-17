# 配合 AI 助手使用

只要了解 Cove SDK，ChatGPT、Claude、Codex、Cursor 和 GitHub Copilot 等 AI 助手就能为你编写 Cove 脚本。Cove 提供了它们所需的一切：一个 skill、一份供项目使用的简短说明，以及整合在单个文件中的完整文档。

## 最快的方法：一个链接

在聊天助手中，以完整文档的链接开头发起请求：

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

如果助手无法打开链接，可以先下载该文件，再将其作为附件发送到对话中。

## 在 Cove 中：一条命令

在 Cove 中打开你的项目，然后从“帮助”菜单或命令面板（Cove 所有命令的可搜索列表；键盘快捷键 ⇧⌘P）运行 **Cove SDK: Add Instructions for AI to This Project**。它会在项目的 `AGENTS.md` 中添加 Cove SDK 部分，并将 `cove-sdk` skill 复制到 `.agents/skills/` 和 `.claude/skills/`（以副本形式，而非链接）。

这些文件会通过 iCloud Drive 或 Git 随项目一起同步，因此你电脑上的 AI 工具也能找到它们，写出的脚本也能在 Cove 中运行。

Cove AI（Cove 内置的使用你自己的 API 密钥的对话功能）已经了解该 SDK，并可按需查询准确的方法参数和示例，无需任何额外设置。

Cove 还在侧边栏内置了开源 **Cline** 智能体的自带密钥版本。在项目中运行上述命令后，Cline 同样可以读取 `AGENTS.md` 和 `cove-sdk` skill。

## 手动配置：skill

skill 是一个包含指令的文件夹，AI 工具会在任务需要时读取它。Cove SDK skill 包含简短指南（`SKILL.md`）、所有方法的列表（`INDEX.md`）以及完整参考文档（`references/`）。

1. 下载 [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) 并解压，你会得到一个名为 `cove-sdk` 的文件夹。
2. 将该文件夹放到你的工具查找 skill 的位置。Claude Code：项目中的 `.claude/skills/cove-sdk`，或适用于所有项目的 `~/.claude/skills/cove-sdk`。Codex：项目中的 `.agents/skills/cove-sdk`，或 `~/.agents/skills/cove-sdk`。
3. 提出你的需求，例如“写一个读取照片中文字的 Cove 脚本”。当任务与 Cove 相关时，工具会自动打开该 skill。

Cursor、GitHub Copilot 以及其他不读取 skill 的工具可以使用下方的说明文件。

## 任意工具：AGENTS.md 说明

许多 AI 工具会读取项目根目录下的 `AGENTS.md` 文件。将 [Cove SDK 说明](https://coveide.app/docs/skill/AGENTS.md) 复制进去即可。内容非常简短：涵盖 Python、Node 和终端的规则、错误处理、权限、文件操作，以及如何查找每个方法。

同样的内容也适用于 `CLAUDE.md`（Claude Code）和 `.github/copilot-instructions.md`（GitHub Copilot）。

## 提升效果的小技巧

- 说明脚本的运行环境：例如“一个在 iPhone 上的 Cove 中运行的脚本”，并指明使用 Python、Node 还是终端。
- 要求它处理取消操作（Python 中为 `None`，Node 中为 `null`）以及你可以修复的错误，例如 `permission-denied`。
- 在 Cove 打开的状态下先运行一次新脚本，以便 iOS 弹出权限请求。
- 如果某个名称不存在，脚本会报错并停止。请让助手在 `INDEX.md` 中核对名称。

## 所有文件

| 文件 | 说明 |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | 供 AI 工具使用的 Cove 网页与文档列表。 |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | 仅包含文档页面的列表。 |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | 整合在单个 Markdown 文件中的完整文档。 |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | 以文件夹形式提供的 skill 压缩包。 |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | skill 指南，附带 [INDEX.md](https://coveide.app/docs/skill/INDEX.md) 和 `references/<namespace>.md`。 |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | 供项目 `AGENTS.md` 使用的说明。 |

这些文档的每一页也都有纯 Markdown 版本，只需将网址末尾的斜杠替换为 `.md` 即可访问，例如 [docs/getting-started.md](https://coveide.app/docs/getting-started.md)。首页为 [docs/index.md](https://coveide.app/docs/index.md)。

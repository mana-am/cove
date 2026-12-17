# Cove 文档

在 iPhone 和 iPad 上用 Cove 开发的完整文档中心：包含 iPad/iPhone 实战编程指南、内置 Cove SDK（Python、Node.js 与终端通用）、现成示例和 AI Agent Skill，全部在设备本地离线运行。

## iPad 与 iPhone 编程指南

按场景整理的上手与工作流教程，覆盖常用语言、终端与远程开发：

- **[查看全部编程指南](/guides/)**：一站浏览所有 iPad 与 iPhone 编程实战文章。
- **[运行 Python 与 Jupyter 笔记本](/zh-Hans/guides/run-python-on-ipad/)**：原生 CPython 3.14、NumPy、Pandas、Matplotlib 与离线 `.ipynb`。
- **[Linux 终端与 Remote SSH](/guides/ssh-from-ipad/)**：Debian ARM64 终端、Bash、`apt`、OpenSSH 密钥与远程项目。
- **[Git、GitHub 与网页开发](/guides/clone-github-repo-on-ipad/)**：克隆仓库、审阅 PR、运行 Node.js 24 与 `localhost` 分屏预览。
- **[在 iPhone 上写代码](/zh-Hans/guides/coding-on-iphone/)**：紧凑布局、Esc/Tab/Ctrl 按键栏、折叠屏自适应与 iCloud 同步。

## Cove SDK：你可以做什么

下面每一项都是一个简短的实用示例，附带完整脚本，随时可以复制使用。

- **[带按钮的小组件](guides/water-widget.md)**：无需打开 Cove，直接在主屏幕上记录喝水杯数。
- **[一条通知汇总今日日程](guides/morning-agenda.md)**：每天早上推送你日历中的今日活动。
- **[提取照片中的文字](guides/photo-ocr.md)**：选取一张照片并复制其中的文字。
- **[总结你复制的内容](guides/summarize-clipboard.md)**：使用 Apple 的设备端 AI，免费且保护隐私。
- **[保存网页](guides/save-web-page.md)**：将任意文章保存为干净的 Markdown。
- **[Safari 与共享表单](guides/safari-and-share.md)**：在 Safari 中运行用户脚本，并将网页、文本或照片发送到 Cove。
- **[通过快捷指令或 Siri 运行](guides/shortcuts.md)**：传入输入并获取返回结果。
- **[我在哪里，以及天气如何](guides/location-weather.md)**：你的地址、天气预报和附近的咖啡店。
- **[现成示例](examples.md)**：已内置在你的设备上。打开一个即可点击运行。

## 你的第一个脚本

这只需不到一分钟。打开 Cove，新建一个名为 `hello.py`（Node.js 则为 `hello.mjs`）的文件，然后粘贴以下内容：

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

轻点编辑器右上角的 ▶（运行）。首次运行时，iOS 会询问是否允许 Cove 发送通知：轻点“允许”。随后会弹出一条通知，你的设备也会说出问候语。

SDK 调用就是这么简单：一个名称（例如 `notify`）和几个值（例如标题）。[快速上手](getting-started.md) 会带你更进一步，实现一问一答的交互。

## 它能做什么

- 通知、主屏幕小组件、实时活动和聚焦搜索。
- 你的日历、提醒事项和通讯录，你的位置、地图、闹钟和计时器，天气和健康。
- 照片和相机、识别文字和二维码、朗读与听写、播放和录制声音。
- 剪贴板、用于保存密码和密钥的钥匙串、文件选择器以及 iCloud 云盘。
- 在屏幕上显示弹窗、列表、日期选择器、文件预览和网页。
- 快捷指令与 Siri、可运行脚本的链接，以及 Apple 的设备端 AI 与翻译。

一切都在你的设备上运行。Cove 中间没有任何服务器：除非你自己的脚本主动发送，否则你的日历、照片和位置信息绝不会离开你的 iPhone 或 iPad。

## 你会遇到的术语

- **Method（方法）**：SDK 能完成的一项功能，例如 `pim.calendar.getEvents`（读取日历事件）。最后一个点号前面的部分表示所属分组：`pim` 代表个人数据，`media` 代表照片和声音，以此类推。
- **Parameter（参数）**：你传给方法的值，例如通知的 `title`。
- **Permission（权限）**：在 Cove 访问你的日历、照片、位置和其他隐私数据前，iOS 会向你请求一次许可。你之后可以在“设置 › App › Cove”中更改授权。
- **JSON**：一种用文本表示数据的简单格式，例如 `{"title": "Hi"}`。终端会使用它来传递参数和返回结果。
- **Promise 与 await**：在 Node.js 中，调用会返回一个 Promise，意思是“结果稍后会到”。在调用前加上 `await` 即可等待它完成。

## 接下来去哪里

- [快速上手](getting-started.md)：一步步编写你在 Python、Node.js 和终端中的首批脚本。
- [示例](examples.md)：现成脚本列表、各自的功能说明以及如何打开。
- [遇到问题时](troubleshooting.md)：用通俗的话解释每一种报错，以及该如何处理。
- [配合 AI 助手使用](ai-assistants.md)：让 ChatGPT、Claude、Codex 或 Cursor 为你编写 Cove 脚本。
- [核心概念](concepts.md)：了解调用、权限、后台运行和文件是如何工作的。
- [从 Scriptable 迁移](from-scriptable.md)：所有 Scriptable API 在 Cove 中的对应替代方案。
- [从 Pythonista 迁移](from-pythonista.md)：Pythonista 的模块在 Cove 中的支持情况，哪些可用、哪些不可用。
- [Apple 的 Python 包（apple_fm_sdk）](apple-foundation-models.md)：内置于 Cove 的 Apple 官方设备端模型包：支持对话、流式输出和工具调用，代码与 Mac 上完全一致。
- [参考文档](reference/index.md)：每个方法的完整说明，包含 Python、Node.js 和终端用法及示例。

## GitHub、Agent Skill 与问题反馈

- **[github.com/mana-am/cove](https://github.com/mana-am/cove)**：Cove 官方公开开发者仓库，包含 SDK 文档、`cove-sdk` Agent Skill（`npx skills add https://github.com/mana-am/cove --skill cove-sdk`）与可运行示例。
- **[提交 Bug 或功能建议（GitHub Issues）](https://github.com/mana-am/cove/issues)**：遇到编辑器、终端或插件兼容性问题，欢迎直接提 Issue 反馈。

要在 Cove 中打开这些文档，请从“帮助”菜单或命令面板（Cove 所有命令的可搜索列表；键盘快捷键为 ⇧⌘P）运行 **Cove SDK: Open Documentation**。它会在本网站上以你的语言打开文档。Cove 内置了一份英文副本，供你在离线时查阅。

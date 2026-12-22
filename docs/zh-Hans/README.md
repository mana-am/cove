# Cove 文档

使用 Cove 在 iPhone 和 iPad 上编程所需的一切：实用编程指南、内置 Cove SDK（Python、Node.js 和终端）、开箱即用的示例以及 AI 智能体技能。全部功能均在你的设备上本地离线运行。

## iPad 与 iPhone 编程指南

手把手的配置与工作流教程，助你在 iPad 和 iPhone 上高效完成实际工作：

- **[全部编程指南](/guides/)**：在一处浏览所有 iPad 和 iPhone 指南。
- **[运行 Python 与 Jupyter 笔记本](/guides/run-python-on-ipad/)**：CPython 3.14、NumPy、Pandas、Matplotlib 以及离线 `.ipynb` 笔记本。
- **[Linux 终端与远程 SSH](/guides/ssh-from-ipad/)**：Debian ARM64 shell、Bash、`apt`、OpenSSH 密钥和远程文件夹。
- **[Git、GitHub 与 Web 开发](/guides/clone-github-repo-on-ipad/)**：克隆仓库、审查 PR、运行 Node.js 24 并预览 `localhost`。
- **[在 iPhone 上编程](/guides/coding-on-iphone/)**：紧凑布局、Esc/Tab/Ctrl 按键栏、折叠屏 iPhone 以及 iCloud 同步。

## Cove SDK：你可以做什么

以下每一项都是一个简短的实用示例，附带完整脚本，可直接复制使用。

- **[交互式 React Web 应用](guides/web-apps.md)**：使用 `@mana-sdk/*` 离线运行 React 19 `.tsx` 应用、实时相机/AR 叠加层，并将其固定到主屏幕、小组件、Siri 或控制中心。
- **[带按钮的小组件](guides/water-widget.md)**：无需打开 Cove，直接在主屏幕上记录喝水杯数。
- **[一条通知掌握全天日程](guides/morning-agenda.md)**：每天早晨推送日历中的今日日程。
- **[识别照片中的文字](guides/photo-ocr.md)**：选择一张照片并复制其中的文字。
- **[总结你复制的内容](guides/summarize-clipboard.md)**：调用 Apple 的端侧 AI，免费且私密。
- **[保存网页](guides/save-web-page.md)**：将任意文章保存为整洁的 Markdown。
- **[Safari 与共享菜单](guides/safari-and-share.md)**：在 Safari 中运行用户脚本，并将网页、文字或照片发送到 Cove。
- **[通过快捷指令或 Siri 运行](guides/shortcuts.md)**：传入输入并获取返回结果。
- **[我在这里吗，以及天气如何](guides/location-weather.md)**：获取当前地址、天气预报和附近的咖啡店。
- **[现成示例](examples.md)**：已内置于你的设备中。打开任意示例并点击运行即可。

## 你的第一个脚本

只需不到一分钟。打开 Cove，新建一个名为 `hello.py`（Node 用户可命名为 `hello.mjs`）的文件，然后粘贴以下代码：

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

点击编辑器右上角的 ▶（运行）。首次运行时，iOS 会询问是否允许 Cove 发送通知：轻点“允许”。随后通知就会出现，你的设备也会向你打招呼。

这就是一个 SDK 调用的全部内容：一个名称（例如 `notify`）和几个值（例如标题）。[快速入门](getting-started.md)会更进一步，带你看一个一问一答的例子。

## 它能做什么

- 通知、主屏幕小组件、实时活动和聚焦搜索。
- 你的日历、提醒事项和通讯录，你的位置、地图、闹钟和计时器，天气以及健康。
- 照片和相机、识别文字与二维码、语音朗读与聆听、播放和录制音频。
- 剪贴板、用于保存密码和密钥的钥匙串、文件选择器以及 iCloud 云盘。
- 在屏幕上显示弹窗、列表、日期选择器、颜色选择器、文件预览、交互式 React 19 / HTML Web 应用（`ui.showWebApp`）以及一键添加到手机（`ui.showAddToPhone`）。
- 实时相机视觉效果、世界 AR、原生视频播放（`media.video.play`）、快捷指令、Siri、控制中心按钮、`cove://app` / `cove://run` 链接，以及 Apple 的端侧 AI 和翻译。

一切都在你的设备上运行。Cove 没有中间服务器：除非你自己的脚本主动发送，否则你的日历、照片和位置永远不会离开你的 iPhone 或 iPad。

## 常见术语

- **方法**：SDK 可以执行的一项操作，例如 `pim.calendar.getEvents`（读取日历日程）。最后一个点号之前的部分是它所属的分组：`pim` 表示个人数据，`media` 表示照片与声音，依此类推。
- **参数**：你传给方法的值，例如通知的 `title`。
- **权限**：在 Cove 使用你的日历、照片、位置及其他隐私信息之前，iOS 会询问你一次。你以后可以在“设置”› App › Cove 中随时更改选择。
- **JSON**：一种以文本形式表示数据的简单方式，例如 `{"title": "Hi"}`。终端使用它来传递参数和结果。
- **Promise 与 await**：在 Node 中，调用会返回一个 Promise，意思是“答案稍后会返回”。在调用前加上 `await` 即可等待结果。

## 下一步

- [快速入门](getting-started.md)：一步步编写你在 Python、Node 和终端中的第一个脚本。
- [示例](examples.md)：现成脚本列表，了解每个脚本的功能以及如何打开它。
- [遇到问题时](troubleshooting.md)：用通俗易懂的语言解释每一种错误及解决方法。
- [配合 AI 助手使用](ai-assistants.md)：让 ChatGPT、Claude、Codex 或 Cursor 为你编写 Cove 脚本。
- [核心概念](concepts.md)：了解调用、权限、后台运行和文件的工作原理。
- [从 Scriptable 迁移](from-scriptable.md)：对照所有 Scriptable API 以及在 Cove 中的替代方案。
- [从 Pythonista 迁移](from-pythonista.md)：Pythonista 模块在 Cove 中的支持情况，哪些可用、哪些不可用。
- [Apple 的 Python 包 (apple_fm_sdk)](apple-foundation-models.md)：内置于 Cove 的 Apple 官方端侧模型包：对话、流式输出和工具调用，代码与 Mac 上完全一致。
- [参考文档](reference/index.md)：每个方法的完整说明，包含 Python、Node 和终端用法及示例。

## GitHub、智能体技能与反馈

- **[github.com/mana-am/cove](https://github.com/mana-am/cove)**：Cove 文档、`cove-sdk` AI 智能体技能（`npx skills add https://github.com/mana-am/cove --skill cove-sdk`）及可运行示例的官方公开仓库。
- **[报告 Bug 或提出功能建议](https://github.com/mana-am/cove/issues)**：在 GitHub 上提交 issue，用于反馈问题、扩展兼容性或功能想法。

如需在 Cove 中打开这些文档，请从“帮助”菜单或命令面板（Cove 所有命令的可搜索列表，键盘快捷键 ⇧⌘P）运行 **Cove SDK: Open Documentation**。它会在本网站以你的语言打开文档。Cove 内部还附带了一份英文离线副本，方便你在无网络时查阅。

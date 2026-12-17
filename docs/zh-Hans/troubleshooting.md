# 遇到问题时

在下方查找你看到的错误信息。每部分都会用通俗的语言说明它的含义以及如何处理。

## 错误一览

当某个调用无法正常工作时，你的脚本会停止并返回一个带简短代码的错误。Python 和 Node 会显示 `CoveError`，而终端则会打印 `cove: <code>: <message>`。

| 代码 | 含义 | 处理方法 |
| --- | --- | --- |
| `permission-denied` | 你（或使用脚本的人）拒绝了某项权限。 | 在“设置”›“App”›“Cove”中开启该权限。[详情](#permission-denied) |
| `needs-foreground` | 该方法需要在屏幕上显示内容，但 Cove 当前未打开。 | 打开 Cove 并在其中运行。[详情](#needs-foreground) |
| `capability-unavailable` | 当前设备或 iOS 版本不支持该功能。 | 使用 `cove methods` 检查。[详情](#capability-unavailable) |
| `timeout` | 耗时过长，Cove 已将其停止。 | 重试，或为其设置更长的超时时间。[详情](#timeout) |
| `invalid-input` | 你提供的值缺失、拼写有误或类型不对。 | 对照参考文档中该方法的页面。[详情](#invalid-input) |
| `busy` | 当前有其他任务正在使用它。 | 稍等片刻后重试。 |
| `cancelled` | 程序停止了该调用：按下了 Ctrl+C，或程序提前结束了。 | 在 Node 中，请对每个调用使用 `await`。 |
| `unknown-method` | 当前版本的 Cove 没有这个方法。 | 检查拼写，或更新 Cove。 |
| `native-error` | iOS 报告了一个问题。 | 阅读错误信息：它会说明 iOS 返回的具体原因。 |
| `needs-app` | 脚本正在 Cove 之外运行。 | 在 Cove 中运行。[详情](#needs-app) |

在弹窗或选择器中轻点“取消”不算错误。该调用在 Python 中会返回 `None`，在 Node 中会返回 `null`，因此请做好判断。

<a id="permission-denied"></a>

## `permission-denied`：你拒绝了权限

在 Cove 使用隐私内容（如你的日历、提醒事项、通讯录、照片、位置、相机、麦克风等）之前，iOS 会询问一次。如果你轻点了“不允许”，之后每次调用都会失败并返回 `permission-denied`，且 iOS 不会再次询问。

要解决此问题，请打开“设置” App，前往 **App › Cove**，然后开启相应权限。接着重新运行脚本。

> 只有在 Cove 打开并显示在屏幕上时，系统才会请求权限。请先在 Cove 中运行一次新脚本并回答权限弹窗，然后再从小组件或快捷指令中启动它。

<a id="terminal-approval"></a>

## 终端询问“Allow terminal programs to use …?”

任何 Linux 程序都可以在 Cove 的终端中运行，包括你自己安装的程序。因此，当终端程序首次通过 `cove call` 读取某种隐私数据（例如你的日历）时，Cove 会询问你一次。你的选择会针对该类数据保存下来。

- Cove 中的 Python 和 Node 脚本（`python3`、`node`、“运行”按钮）不会询问。只有其他终端程序会询问。
- 查看你的回答：`cove call app.terminalAccess.list`。
- 改变主意：`cove call app.terminalAccess.reset` 会清除所有回答，下次将重新询问。`cove call app.terminalAccess.reset '{"kind":"calendar"}'` 仅清除其中一项。

如果你选择了拒绝，调用会失败并返回 `permission-denied`。

<a id="needs-foreground"></a>

## `needs-foreground`：Cove 未显示在屏幕上

有些方法会显示界面：警告框、列表、选择器、相机、共享表单。有些方法则因其他原因需要 Cove 处于屏幕前台，例如获取当前位置或读取剪贴板。它们只有在 Cove 打开时才能工作。

从小组件按钮、小组件刷新脚本或不会打开 Cove 的“快捷指令”操作启动的脚本，都是在无窗口状态下运行的。在这些情况下，上述方法会失败并返回 `needs-foreground`。

- 请改为在 Cove 中使用 ▶ 或在终端里运行脚本。
- 在“快捷指令”中，请使用 **Run Command in Cove**：它会先打开 Cove。
- 或者先做检查，再改用更安静的方式，例如发送通知。`app.capabilities.get` 会告诉你当前哪些功能可用。请参阅[前台与后台](concepts.md#foreground-and-background)。

<a id="capability-unavailable"></a>

## `capability-unavailable`：当前设备不支持

该方法存在，但当前设备或当前 iOS 版本无法执行。常见原因有：

- 设备缺少硬件：iPad 无法读取 NFC 标签或播放触感模式，模拟器也没有相机。
- iOS 版本过旧：端侧 AI（`ai.local`）、翻译（`ai.translate`）和闹钟（`pim.alarm`）需要 iOS 26 或更高版本。
- 某项设置未开启：端侧 AI 需要在“设置”中开启 Apple 智能。
- 没有网络连接：天气和地图需要联网。

在终端中输入 `cove methods`，即可查看所有方法以及它们当前在你的设备上是否可用。在脚本中，`app.capabilities.get` 会返回同样的列表及原因。[示例](examples.md)中会在功能不可用时跳过并给出简短提示，你可以直接参考它们的写法。

<a id="timeout"></a>

## `timeout`：耗时过长

每个方法都有时间限制，这样脚本才不会无限期等待下去。警告框和选择器最多会等你十分钟；大多数其他调用为 30 秒。参考文档中每个方法的页面都标明了它的时限。

- 重试一次：通常是因为网络较慢或设备正忙。
- 网页相关方法（`web.getHTML`、`web.evaluate`、`web.screenshot`）、`shortcuts.run` 和 iCloud 下载支持传入 `timeout` 参数：可以给它们多设置几秒。

<a id="invalid-input"></a>

## `invalid-input`：参数值有误

某个参数缺失、拼写错误或类型不对（例如该填数字的地方填了文本）。请先检查以下几点：

- 命名方式：Python 使用下划线（`start_date`），Node 在单个对象中使用驼峰命名（`{ startDate }`），终端使用与 Node 相同的名称，并以 JSON 格式传入。
- 日期应为文本格式，例如 `2026-12-15` 或 `2026-12-15T09:30`。
- 在终端中，请将 JSON 放在单引号内：`cove call ui.toast '{"text":"Hi"}'`。

错误信息中会写出具体的参数名。[参考文档](reference/index.md)中每个方法的页面都列出了它的参数。

## 通知没有显示

- Cove 的通知权限可能被关闭了。请检查“设置”›“App”›“Cove”›“通知”，或运行 `cove call extension.notification.getStatus`。
- 专注模式（例如“勿扰模式”或“睡眠”）可能会将其隐藏。
- 带有 `delay` 或 `date` 的通知会稍后送达。`extension.notification.getPending` 会列出仍在等待发送的通知。
- 使用相同的 `id` 再次发送会替换掉之前的通知，而不是新增一条。

<a id="files"></a>

## 我的文件在哪里？

SDK 为你生成的文件（例如你挑选的照片、扫描件、录音和网页截图）都会保存在终端主目录下名为 `Cove SDK` 的文件夹中：`~/Cove SDK/Photos`、`~/Cove SDK/Scans` 等。方法会返回每个文件的完整路径，该路径在 Python、Node 和终端中都通用。

“文件” App 不会显示这个文件夹。如果想保留某个文件，请将它移动到 Cove 的文件夹或某个项目中，或者使用 `data.fileExport.save` 让用户保存。不再需要的文件请及时删除。

向方法传入文件路径时，最稳妥的做法是使用完整路径。相对路径的说明见[文件与路径](concepts.md#files-and-paths)。

<a id="needs-app"></a>

## `needs-app`，或“No module named cove”

`cove` 模块只能在 iPhone 和 iPad 上的 Cove 内部使用。

- 在电脑上它无法工作：因为没有可通信的设备。请在电脑上编写脚本，然后放到 Cove 中运行。
- 不要运行 `pip install cove` 或 `npm install cove`。那些是其他人发布的同名包。Cove 自带的模块已经内置好了。
- 在 Cove 的终端中，Linux 版的 `node-linux` 没有该模块（`python3-linux` 有）。请使用 Cove 的 `python3` 或 `node`，或者在任何其他 Linux 程序中通过 `cove call` 调用。

## 还是卡住了？

- 运行 `cove methods` 和 `cove call app.capabilities.get`，看看它们对该方法是怎么说的。
- 试试对应的[示例](examples.md)。如果示例能跑通，就对照着检查你的脚本。
- 联系我们：[支持](https://coveide.app/support/)。

# 概念

本页介绍 Cove SDK 的工作方式：调用如何传递、可能出现哪些问题、需要哪些权限、哪些功能可在后台运行，以及文件存放在哪里。先通读一遍，后续的指南和参考文档都基于此展开。

## 调用的工作方式

每个方法都有一个完整名称，例如 `pim.calendar.getEvents`。Cove 维护着一张包含这些方法的总表。Python、Node 和终端都访问同一张表，因此同一个方法在任何地方的行为都一致。

- **Python**（Cove Python：Cove 终端中的 `python3`、“运行”按钮、笔记本、快捷指令操作）：`import cove`。调用会等待执行完成并返回结果。名称使用下划线格式（`cove.pim.calendar.get_events`），且每个参数均为命名参数（`start_date="2026-12-15"`）。在等待调用期间，其他 Python 线程仍会继续运行。
- **Node**（Cove Node：Cove 终端中的 `node` 和“运行”按钮）：`import { pim } from 'cove'` 或 `const { pim } = require('cove')`。调用返回一个 Promise。名称使用驼峰命名法，参数以单个对象传入（`{ startDate: '2026-12-15' }`）。
- **终端**：`cove call <method> '<json>'` 会将结果以 JSON 格式打印出来，方便配合 `jq` 使用；当结果为 null（例如用户取消、未找到内容）时不会输出任何内容，因此可以通过 `[ -z "$answer" ]` 来判断。它适用于任何编程语言和任何 Linux 程序。调用成功时退出码为 0，失败为 1，方法名或参数错误为 2，按下 Ctrl+C 后为 130。两个常用简短命令：`cove notify "Title" "Text"` 和 `cove methods`。

参数和结果均采用 JSON 格式，这是一种用文本表示数据的简单方式：文本、数字、true 和 false、列表以及对象。日期采用 ISO 8601 文本格式，例如 `2026-12-15` 或 `2026-12-15T09:30`（不带时区的本地时间）。

最常用的方法在 Python 和 Node 中都有简短名称：`cove.notify`、`cove.speak`、`cove.copy` 和 `cove.paste`。

`cove` 模块随 Cove 附带，并且始终与当前 App 版本匹配。请勿通过 `pip install` 或 `npm install` 安装名为 `cove` 的包；反正系统也会优先找到 Cove 自带的模块。如果你的 Cove 版本比模块中所需的方法更新，可以通过名称直接调用：在 Python 中使用 `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})`，在 Node 中使用 `call('pim.calendar.getEvents', { startDate: '2026-12-15' })`。

该模块仅在 iPhone 和 iPad 上的 Cove 内部（`python3`、`python3-linux` 和 Cove `node`）有效。在电脑上，或在 Linux 环境的 `node-linux` 中运行会抛出 `needs-app` 错误。其他 Linux 程序可以使用 `cove call`。

<a id="errors"></a>

## 错误

调用失败时，Python 中会抛出 `cove.CoveError`，Node 中会抛出 `CoveError`。在终端中，`cove call` 会打印 `cove: <code>: <message>`。错误对象包含 `code`、message 以及 `retryable`（表示稍后重试是否可能成功）。

| 错误码 | 发生原因 | 可重试 |
| --- | --- | --- |
| `permission-denied` | 用户未授予权限（系统权限或终端访问权限）。 | 否 |
| `needs-foreground` | 需要 Cove 在屏幕上打开，但当前未打开（例如小组件按钮或后台运行的快捷指令）。 | 是 |
| `capability-unavailable` | 当前设备或系统不支持：例如无相机、iOS 版本过旧、Apple 智能未开启或无网络。 | 否 |
| `invalid-input` | 缺少参数、参数类型错误，或传入了不允许的值。 | 否 |
| `busy` | 其他任务正在使用该资源。 | 是 |
| `timeout` | 耗时超过了方法允许的上限，Cove 已将其停止。 | 是 |
| `cancelled` | 程序主动停止了调用：例如按下 Ctrl+C，或程序提前结束。 | 否 |
| `unknown-method` | 当前版本的 Cove 中没有该方法。请更新 Cove 或检查方法名。 | 否 |
| `native-error` | iOS 报告了错误。具体原因见错误消息。 | 否 |
| `needs-app` | 该模块在 Cove 外部运行。 | 否 |

每种错误的通俗处理方式，请参见[出现问题时](troubleshooting.md)。

用户主动取消不算错误。当用户在弹窗中轻点“取消”、关闭选择器或共享表单时，调用在 Python 中返回 `None`，在 Node 中返回 `null`。请务必对此进行检查。

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## 使用 Ctrl+C 取消

在等待调用期间，如果在终端中按下 Ctrl+C，调用也会随之取消：已打开的弹窗会关闭，语音播报会停止，网页会停止加载。在 Python 中会收到常规的 `KeyboardInterrupt`。`cove call` 会以 130 退出。当 Node 程序结束时，其未完成的调用也会被取消。

每个方法都有时间限制。超时后，Cove 会取消该调用并以 `timeout` 失败。弹窗和选择器最多等待十分钟；大多数其他调用为 30 秒。参考文档中列出了每个方法的具体时限。

## 权限

读取个人数据或使用硬件的方法在首次调用时需要系统权限：日历、提醒事项、通讯录、定位服务、照片、相机、麦克风、语音识别、通知、运动与健身、蓝牙、健康和闹钟。参考文档会说明每个方法所需的权限。

- 首次调用会弹出系统权限提示。请确保首次调用时 Cove 在屏幕上打开，例如在编辑器中运行一次脚本。
- 如果用户拒绝授权，调用将以 `permission-denied` 失败。用户可以在“设置 › App › Cove”中更改权限。
- 部分领域提供了专门请求权限的方法，例如 `pim.calendar.requestAccess`。你通常不需要单独调用它：任何相关调用在需要时都会自动请求。

Cove 中的脚本归你所有，因此 Cove 不会针对每个脚本重复询问。iOS 会为整个 Cove 统一做出一次决定。

### 终端的一次性授权

任何 Linux 程序都可以在 Cove 的终端中运行，包括你自行安装的软件包。因此，当终端程序（`cove call` 或调用它的程序）首次读取某类个人数据（例如日历或位置）时，Cove 会询问你：“Allow terminal programs to use calendar?”。你的选择会被记住，适用于该类数据。

- Cove Python 和 Cove Node 中的程序（`python3`、`node`、“运行”按钮）不需要此授权；只有其他终端程序需要。
- 使用 `cove call app.terminalAccess.list` 查看你的授权记录。使用 `cove call app.terminalAccess.reset` 清除记录，以便重新询问。
- 如果你选择了拒绝，调用将以 `permission-denied` 失败。弹出该询问需要 Cove 在屏幕上打开；否则调用将以 `needs-foreground` 失败。

<a id="foreground-and-background"></a>

## 前台与后台

部分方法需要在屏幕上显示内容：弹窗、列表、选择器、共享表单、相机、文件预览。还有一些方法出于其他原因需要 Cove 在屏幕上打开，例如获取当前位置。它们仅在 Cove 于屏幕上打开时可用。

脚本也可以在没有窗口的情况下运行：例如通过不会打开 Cove 的快捷指令操作、主屏幕小组件上的按钮，或小组件的刷新脚本。在这些场景下，上述方法会以 `needs-foreground` 失败。其他所有功能均可正常工作：通知、日历（一旦授权）、剪贴板写入、钥匙串、文件、后台网页以及小组件。

在调用前进行检查。`app.capabilities.get` 会针对每个方法返回其当前是否可用以及不可用的原因：

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

原因包括 `device`（当前设备不支持）、`os`（需要更新的 iOS 版本）、`needs-foreground`（Cove 未在屏幕上打开）或 `entry`（当前运行方式无法使用该方法）。在终端中，`cove methods` 会显示相同的列表。

<a id="files-and-paths"></a>

## 文件与路径

SDK 为你生成的文件会存放在 `~/Cove SDK/<kind>`：即终端主目录（`~`）下的 Cove SDK 文件夹，无论编辑器当前打开了哪个文件夹，Linux 环境中始终存在该目录。由于它位于 App 内部，“文件”App 中不会显示它：如需保留文件，请将其移动到 Cove 的文件夹或某个项目中，或者通过 `data.fileExport.save` 让用户保存。例如：

- `Photos`：你挑选的照片，或照片图库中最新的照片。
- `Camera`：你拍摄的照片和视频。
- `Scans`：扫描的文档页面。
- `Imports`：通过系统文件选择器挑选的文件。
- `Clipboard`：来自剪贴板的图像。
- `Recordings`：你录制的音频。

网页截图（`web.screenshot`）也会在那里生成对应的文件夹。方法会返回每个文件的完整路径。无论你当前打开了哪个文件夹，同一路径在 Cove Python、Cove Node 和终端中均可使用。不再需要这些文件时，请及时移动或删除。

向方法传入文件路径时：

- 使用完整路径最稳妥：Python 中用 `os.path.abspath("notes.txt")`，Node 中用 `path.resolve('notes.txt')`。
- 参考文档中类型为 `path` 的参数会将相对路径视为相对于程序当前工作目录的路径（对于 `cove call` 而言，即终端的当前目录）。
- 其他文件参数会将相对路径视为相对于 Cove 文件夹（Documents）的路径，例如 `Scripts/water.py`。由小组件按钮、通知或 `cove://run` 链接指定的脚本也遵循相同规则。
- 在终端中，文件必须位于 Cove 已打开的文件夹内（例如 Cove 自身的文件夹或你打开的项目），而不能仅存在于 Linux 内部（例如 `/tmp`）。主目录 `~` 同样可用，上述生成的文件就存放在那里。

## 运行来源

你的脚本可以从编辑器外部启动：链接、主屏幕小组件的按钮、轻点通知，或快捷指令。脚本可以通过 `cove.context`（Python）或 `context`（Node）了解自己是如何启动的。该信息从环境变量 `COVE_CONTEXT` 中读取，因此其他语言的程序也可以读取它。当你手动运行脚本时，该字段为空。

| `source` | 启动方式 | 其他字段 |
| --- | --- | --- |
| `link` | `cove://run?script=...` 链接 | `url`、`input` |
| `x-callback-url` | 来自其他 App 的 `cove://x-callback-url/run?script=...` 链接 | `url`、`input` |
| `notification` | 轻点带有 `run` 参数发送的通知 | `notification`：`{ id, action }` |
| `widget` | 小组件的按钮或其刷新脚本 | `widget`、`action`（`button` 或 `refresh`） |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

链接：

- `cove://run?script=Scripts/report.py&arg=today` 会在新终端中运行脚本，方便你查看输出。重复使用 `arg` 可传入多个参数；它们会作为 `sys.argv[1:]` 或 `process.argv.slice(2)` 传入。
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` 会在无窗口模式下运行脚本，并在成功时打开 `x-success` 并附带 `result=<output>`（失败时打开 `x-error` 并附带 `errorMessage=`）。支持 x-callback-url 的 App 均可使用。
- 链接首次指定某个脚本时，Cove 会询问是否运行。选择“始终允许”后会记住该脚本。

在快捷指令中，Cove 的“运行 Shell 命令”、“运行 Python 代码”和“运行 Python 脚本”操作可以在不打开 Cove 的情况下启动你的脚本。脚本使用 `shortcuts.getInput` 读取快捷指令的输入，并使用 `shortcuts.setOutput` 设置操作的输出结果。详见[快捷指令指南](guides/shortcuts.md)。

## 检查可用功能

- 在终端中运行 `cove methods` 可列出所有方法及其当前是否可用。
- 在脚本中调用 `app.capabilities.get` 可获取相同信息，以及 SDK 版本和系统版本。
- 每个方法的参考文档条目都说明了其适用环境、所需权限、时间限制以及添加该方法的 Cove 版本。

对于参与 Cove 本身开发的人员：SDK 在 Cove 源代码的 `sdk/tests` 目录中提供了自检测试。它会在模拟器中通过 Python、Node 和终端运行所有可自动测试的方法，并列出只能由人工完成的检查项。

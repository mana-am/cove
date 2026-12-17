# 通过快捷指令和链接运行脚本

Cove 的快捷指令操作无需打开 Cove，即可运行 Python、Node 或 shell 脚本。用 `shortcuts.getInput` 和 `shortcuts.setOutput` 传入和返回文本，用 `shortcuts.run` 从脚本调用快捷指令，或通过 `cove://run` 链接从任意位置启动脚本。

## Cove 提供的快捷指令操作

| 操作 | 功能 |
| --- | --- |
| **运行 Python 代码** | 无需打开 Cove，即可在 Cove Python 中运行你输入的代码。参数传入 `sys.argv[1:]`，并返回代码打印的内容。 |
| **运行 Python 脚本** | 无需打开 Cove，即可运行 Cove 文件夹中的 `.py` 文件，例如 `Scripts/report.py`。参数传入 `sys.argv[1:]`。 |
| **运行 Shell 命令** | 无需打开 Cove，即可在 Cove 的 Linux 环境下从 Cove 文件夹运行命令。输入会传入标准输入。适用于 Node（`node Scripts/tool.mjs`）、Bash 和其他语言。 |
| **在 Cove 中运行命令** | 打开 Cove，在新的终端中运行命令并显示输出。 |

这些操作都可以用于个人自动化，也可以通过 Siri 运行。前三个操作可以开启“失败时停止”，脚本出错退出时，快捷指令也会停止。

## 输入和输出

`shortcuts.getInput()` 返回快捷指令为本次运行传入的文本，也就是**运行 Shell 命令**的“输入”。如果本次运行并非由快捷指令启动，则返回 `None`（Node 中为 `null`）。对于 Python 操作，请将文本作为“参数”传入，并读取 `sys.argv`。

`shortcuts.setOutput` 可以指定操作要返回的结果，替代脚本打印的全部内容。文本原样返回，列表和对象以 JSON 文本返回。如果本次运行并非由快捷指令启动，该方法返回 false。

以下是供**运行 Shell 命令**使用的 Python 脚本。命令填 `python3 Scripts/words.py`，“输入”填要处理的文本。

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

快捷指令会收到 `{"words": 12, "characters": 64}`。用“从输入中获取词典”读取其中的值。

Node 的写法如下，命令为 `node Scripts/words.mjs`。

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

在 Bash 中可以使用终端命令。

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## 无窗口时可用的功能

以上操作、小组件按钮和 x-callback-url 链接都可以在 Cove 未打开时运行脚本。

- 通知、日历、提醒事项、通讯录、文件、钥匙串、iCloud、`web.evaluate`、设备端模型和小组件等无需界面的方法可以使用。
- 需要显示界面或要求 Cove 在前台的方法会报 `needs-foreground`，包括 `ui.*`、选择器、相机、共享表单、读取剪贴板、获取当前位置、触感反馈和 `shortcuts.run`。
- 只有 Cove 打开时才会请求权限。设置自动化之前，先在 Cove 中运行一次脚本并处理权限提示。
- 后台 App 可用的内存较少。处理大型 NumPy 数组或 Pandas 表格等高负载脚本可能会被系统停止，请使用**在 Cove 中运行命令**。

运行前可以先检查。没有窗口时，`cove.app.capabilities.get()["methods"]["ui.alert"]` 会给出 `{"available": false, "reason": "needs-foreground"}`。

## 从脚本运行快捷指令

`shortcuts.run` 会打开“快捷指令”App，按完整名称运行指定的快捷指令，再回到 Cove，以文本形式返回快捷指令的输出。调用时 Cove 必须在前台。

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

快捷指令没有输出或被你停止时，返回 `None`（`null`）。如果“快捷指令”始终未返回，会在 `timeout` 秒后报 `timeout`，默认等待 300 秒。`shortcuts.open(name="Log Water")` 只会显示快捷指令。

## 通过链接启动脚本

任何 App、网页或快捷指令都能启动 Cove 文件夹中的脚本。在快捷指令中使用“打开 URL”操作即可。

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` 是相对于 Cove 文件夹的路径，也可以是绝对路径。支持 Python、Node（`.js`、`.mjs`、`.ts`）、PHP、Ruby 和 shell 脚本。
- 每个 `arg` 对应一个参数（`sys.argv[1:]`、`process.argv.slice(2)`）。
- `input=` 传入一段文本，脚本可以从 `cove.context["input"]` 读取。
- Cove 会打开并在新的终端中运行脚本。首次运行时，Cove 会让你选择“运行”“始终允许”或“取消”。任何网页都可以打开这种链接，因此只允许你信任的脚本以这种方式运行。

要在不打开终端的情况下运行脚本并取回输出，请使用 x-callback-url 格式。

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

脚本以状态码 0 结束时，Cove 会打开 `x-success` 并附上 `result=<what it printed>`。其他情况下会打开 `x-error` 并附上 `errorMessage` 和 `errorCode`。

## 查看脚本的启动来源

`cove.context`（Python）和 `context`（Node）会告诉脚本它是如何启动的。手动运行或通过快捷指令操作运行时，这两个值都是 `{}`。通过快捷指令传入的文本可用 `shortcuts.getInput()` 读取。

| `source` | 启动来源 | 上下文中的其他字段 |
| --- | --- | --- |
| `link` | `cove://run` 链接 | `url`、`input` |
| `x-callback-url` | `cove://x-callback-url/run` 链接 | `url`、`input` |
| `notification` | 轻点使用 `run` 发送的通知 | `notification`：`{id, action}`（`open` 或按钮的 ID） |
| `widget` | 小组件按钮或刷新脚本 | `widget`（小组件 ID）、`action`（`button` 或 `refresh`） |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

上下文以 JSON 形式存放在环境变量 `COVE_CONTEXT` 中，shell 脚本和其他语言也能读取。

## 常见问题

- 操作没有返回结果。脚本既没有打印内容，也没有调用 `setOutput`。在 Cove 的“最近运行”中查看详情，也可以通过同名小组件查看。
- `needs-foreground`：脚本调用了要求 Cove 在前台的方法。请参见上方列表。
- `permission-denied`：权限已被拒绝。请在“设置”›“App”›“Cove”中开启权限。
- 轻点链接没有反应。Cove 文件夹中不存在 `script` 指定的路径，或你轻点了“取消”。

## 接下来

- Cove 示例的 `cove-sdk` 文件夹中有可直接运行的脚本。`shortcuts_io.sh` 演示如何在“运行 Shell 命令”中传入和返回内容。`run_from_link.py` 演示如何通过 `cove://run` 链接或聚焦搜索项目启动脚本，以及如何查看 `cove.context`。
- 设置每天早上运行的自动化。[每天早上用一条通知查看日程](morning-agenda.md)
- 通过快捷指令在 Safari 的共享菜单中运行脚本。[将网页保存为 Markdown](save-web-page.md)
- 详细了解权限、后台运行和错误。[基本概念](../concepts.md)

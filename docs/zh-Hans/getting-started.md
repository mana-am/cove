# 入门

编写你的第一个 Cove SDK 脚本只需几分钟：它可以发送一条通知并大声说出问候语。你只需要 Cove，无需其他任何工具：`cove` 模块（供脚本调用的 Cove 内置接口）已经集成在应用中，无需安装任何内容。

## Python

在 Cove 中打开的任意文件夹里新建一个名为 `hello.py` 的文件：

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

点击编辑器右上角的 ▶（运行），或在 Cove 的终端中输入 `python3 hello.py`。首次运行时，iOS 会询问是否允许 Cove 发送通知：轻点“允许”。随后通知就会出现，你的设备也会说出“Hello from Cove”。

在 Python 中，每次调用都会等待执行完成并返回结果。名称使用下划线分隔，且每个参数（你传递给调用的值）都需要具名传入：`title="..."`。

### Cove Python 与 Linux Python

Cove 内置了两个 Python 环境，`cove` 模块在两者中均可使用：

- **Cove Python（`python3`、`pip`、▶ 运行按钮、Notebook 和快捷指令）**：原生运行在应用内的 Python 3.14。它可在毫秒级启动，支持离线使用内置的 NumPy、pandas、Matplotlib、SciPy、scikit-learn、Pillow、Plotly、SymPy、`scene`、`audio`、`photos`、`coreml`、`pygame` 和 `apple_fm_sdk`，并允许通过 `pip install` 安装纯 Python 包。
- **Linux Python（`python3-linux`、`pip-linux` 或 `COVE_PYTHON_DISABLE=1`）**：Cove 终端环境中的完整 Linux Python。当某个包需要原生 C/Rust 编译或 Linux 系统库，或者需要操作 Cove 文件夹以外的文件时，请使用它。

## JavaScript 和 TypeScript

新建一个名为 `hello.mjs` 的文件：

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

点击 ▶（运行），或在终端中输入 `node hello.mjs`。在 Node 中，每次调用都会返回一个 Promise：这是 JavaScript 表示“结果稍后返回”的方式。在调用前加上 `await` 即可等待其完成。参数作为一个对象传入，例如 `{ title: '...' }`。使用 `.mjs` 扩展名可以让你在文件顶层直接使用 `await`。在 `.js` 文件中，请在 `async` 函数内部使用 `const { notify } = require('cove')`。更喜欢 TypeScript？将文件命名为 `hello.ts`：Cove 可以直接运行它，而且编辑器能识别每个方法的类型。

## 终端

Cove 终端中的任何程序都可以通过 `cove call` 使用 SDK，因此它同样适用于 Bash、PHP、Ruby 和 Linux 程序：

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` 接收方法的完整名称以及 JSON 格式的参数（以文本形式书写的数据，例如 `{"text":"Hi"}`），并以 JSON 格式打印结果。当没有结果时（`null`，例如点击“取消”后），它不会输出任何内容。`cove methods` 会列出所有方法以及它们当前是否可用。

## 提问交互

对话框的使用方式也是如此。下面这个脚本会询问你的名字并向你问好：

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

当你轻点“取消”时，该调用在 Python 中返回 `None`，在 Node 中返回 `null`。这并不代表出错。

## 出错处理

调用失败时会抛出一个包含错误代码的异常，说明具体原因：

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

最常见的错误代码有：`permission-denied`（你拒绝了某项权限；请在“设置 › App › Cove”中更改）和 `needs-foreground`（该方法需要在屏幕上显示内容，因此 Cove 必须处于打开状态）。如需查看每个代码的通俗解释及处理方法，请参阅[出错处理](troubleshooting.md)。

## 可直接运行的示例

Cove 为 SDK 的每个部分都准备了简短的示例脚本。在 Cove 中选择 **File › Open Examples**（或长按 Cove 图标并选择 **Examples & Courses**），打开 `cove-sdk` 文件夹，打开任意文件并点击 ▶。[示例](examples.md)列出了所有示例，包括各自的功能以及可能需要请求的权限。

- `hello_device.py`：将上述脚本合二为一：获取设备信息、触发触感反馈并大声朗读一句话。
- `dialogs.py`：文本框、列表、日期选择器、警告框和横幅通知。
- `notifications.py`：带有按钮的通知，轻点后可再次运行脚本。
- `device_status.sh`：在 Bash 中使用 `cove call` 和 `jq` 实现相同功能。

每个示例都会用简短的提示信息处理设备不支持的功能（例如模拟器没有摄像头），因此你可以放心运行所有示例。

## 下一步

- 制作主屏幕小组件：[喝水小组件](guides/water-widget.md)。
- 每天早上获取今日日程：[早间日程](guides/morning-agenda.md)。
- 通过“快捷指令”或 Siri 运行脚本：[快捷指令](guides/shortcuts.md)。
- 使用 Apple 官方 Python 包调用设备端模型，代码与 Mac 上完全一致：[Apple Python 包（apple_fm_sdk）](apple-foundation-models.md)。
- 让 AI 助手为你编写脚本：从命令面板运行 **Cove SDK: Add Instructions for AI to This Project**，或参阅[配合 AI 助手使用](ai-assistants.md)。
- 在 Cove 中打开这些文档：从命令面板或“帮助”菜单运行 **Cove SDK: Open Documentation**。联网时会在网站上以你的语言打开文档；离线时则会打开 Cove 内置的英文副本。
- 查看所有方法：[API 参考](reference/index.md)。

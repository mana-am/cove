# 用设备端模型总结剪贴板内容

`ai.local.generate` 使用 Apple 的设备端模型回答提示。脚本可以读取你复制的内容，生成摘要，再把摘要放回剪贴板。整个过程都在设备上离线完成。

## 你将实现什么

复制一篇文章或一条长消息，然后运行脚本。弹窗会显示三句话的摘要。轻点“复制”，即可用摘要替换剪贴板中的内容。

## 准备工作

- 支持 Apple Intelligence 的设备，运行 iOS 或 iPadOS 26 或更高版本，并在“设置”中开启 Apple Intelligence。
- 让 Cove 保持在前台。读取剪贴板和显示弹窗都需要 Cove 在屏幕上。
- 无需联网或提供 API 密钥。所有内容都留在设备上。

这个小型模型擅长总结、改写和提取细节，回答依赖自身知识的事实性问题时能力有限。

## 检查模型是否可用

```python
import cove

print(cove.ai.local.get_status())
```

模型可用时，`available` 为 true。不可用时，`reason` 会指出原因，可能是 `os`（系统版本低于 26）或 `device`。`detail` 提供更具体的原因，例如 `appleIntelligenceNotEnabled` 或 `modelNotReady`（仍在下载）。`message` 是一条可直接显示的提示。

<a id="in-python"></a>

## Python 脚本

保存为 `Scripts/summarize.py`。

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` 和 `cove.copy()` 分别是 `cove.data.clipboard.read()` 和 `cove.data.clipboard.write()` 的简写。
- `ui.alert` 返回所点按钮的索引，0 对应“复制”。直接关闭弹窗会返回 `None`。
- 脚本只取文本的前 12,000 个字符。模型一次能处理的内容有限，文本过长会导致调用失败。

<a id="in-node"></a>

## Node 脚本

保存为 `Scripts/summarize.mjs`。

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## 运行脚本

复制一段文字，切换到 Cove，然后轻点“运行”，或在终端输入以下命令。

```sh
python3 Scripts/summarize.py
```

系统可能会询问是否允许 Cove 从其他 App 粘贴。轻点“允许粘贴”。

## 获取结构化回答

`ai.local.generate_object`（Node 中为 `ai.local.generateObject`）按 JSON Schema 返回结构化数据。例如，可以提取消息中的待办事项。

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

返回结果始终符合指定结构。各属性的 `description` 用于引导模型填写相应内容。

## 常见问题

- `capability-unavailable`：模型当前不可用。用 `ai.local.getStatus()` 查看原因。
- `needs-foreground`：剪贴板和弹窗都需要 Cove 在前台，因此无法通过小组件按钮或后台快捷指令运行此脚本。可以将文本作为快捷指令的输入，再通过通知发送摘要。
- `invalid-input`：提示和回答的总长度超出模型限制，或文本使用了模型不支持的语言。`status["languages"]` 列出了受支持的语言。

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## 接下来

- Cove 示例的 `cove-sdk` 文件夹中有可直接运行的脚本。`web_summary.mjs` 可总结网页或说明模型不可用的原因，`clipboard.mjs` 可整理复制的文本。
- 离线翻译摘要。[ai.translate.translate](../reference/ai.md#ai.translate.translate)
- 用 `cove.speak(text=summary)` 朗读摘要。
- 获取网页正文以便总结。[将网页保存为 Markdown](save-web-page.md)

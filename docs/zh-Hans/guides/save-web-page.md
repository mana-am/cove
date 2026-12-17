# 将网页保存为 Markdown

`web.evaluate` 会在后台加载网页并在其中运行你的 JavaScript；页面内的一小段脚本负责将正文转换为 Markdown，再由你的 Python 或 Node 脚本将其保存为文件。

## 你将构建的内容

运行 `save_page.py https://example.com/post` 会在 Cove 的文件夹中写入 `Clippings/<page title>.md`，内容包含网页标题、网址以及文章的标题、段落、列表、链接和代码。

如果想直接从 Safari 的扩展菜单或 iOS 的共享表单运行脚本，而无需使用快捷指令，请参阅[从 Safari 和共享表单运行脚本](safari-and-share.md)。下面介绍的是通过快捷指令在后台使用 `web.evaluate` 抓取链接的方法。

## 准备工作

- 在 iPhone 或 iPad 上安装 Cove，并保持网络连接。
- 无需额外权限。

## 页面脚本

`web.evaluate` 会将 JavaScript 作为异步函数体在已加载的页面中运行，并返回其 `return` 的结果。请将以下代码保存为 `Scripts/page-to-markdown.js`；Python 和 Node 脚本都会用到它。

```js
const root = document.querySelector('article') || document.querySelector('main') || document.body;
const skip = new Set(['SCRIPT', 'STYLE', 'NAV', 'FOOTER', 'HEADER', 'ASIDE', 'NOSCRIPT', 'FORM']);
const tick = String.fromCharCode(96);

function inline(node) {
  let out = '';
  for (const child of node.childNodes) {
    if (child.nodeType === Node.TEXT_NODE) { out += child.textContent.replace(/\s+/g, ' '); continue; }
    if (child.nodeType !== Node.ELEMENT_NODE || skip.has(child.tagName)) continue;
    const text = inline(child);
    if (child.tagName === 'A' && child.href) out += '[' + text.trim() + '](' + child.href + ')';
    else if (child.tagName === 'STRONG' || child.tagName === 'B') out += '**' + text + '**';
    else if (child.tagName === 'EM' || child.tagName === 'I') out += '*' + text + '*';
    else if (child.tagName === 'CODE') out += tick + child.textContent + tick;
    else if (child.tagName === 'BR') out += '\n';
    else out += text;
  }
  return out;
}

function block(node, lines) {
  for (const child of node.children) {
    const tag = child.tagName;
    if (skip.has(tag)) continue;
    if (/^H[1-6]$/.test(tag)) lines.push('#'.repeat(Number(tag[1])) + ' ' + inline(child).trim());
    else if (tag === 'P') lines.push(inline(child).trim());
    else if (tag === 'UL' || tag === 'OL') {
      [...child.children].forEach((li, i) => lines.push((tag === 'OL' ? (i + 1) + '. ' : '- ') + inline(li).trim()));
    } else if (tag === 'PRE') lines.push(tick.repeat(3) + '\n' + child.textContent.trimEnd() + '\n' + tick.repeat(3));
    else if (tag === 'IMG' && child.src) lines.push('![' + (child.alt || '') + '](' + child.src + ')');
    else block(child, lines);
  }
  return lines;
}

return { title: document.title, url: location.href, markdown: block(root, []).filter((l) => l.trim()).join('\n\n') };
```

这段脚本特意写得很简短。对于通过 JavaScript 动态构建内容的页面，可能需要设置 `wait_for`（Python）或 `waitFor`（Node），即在脚本运行前等待某个 CSS 选择器出现。

<a id="in-python"></a>

## Python 版脚本

将其保存为 `Scripts/save_page.py`。

```python
import re
import sys
from pathlib import Path

import cove

here = Path(__file__).parent
url = sys.argv[1] if len(sys.argv) > 1 else cove.shortcuts.get_input()
if not url:
    url = cove.ui.prompt(title="Save which page?", fields=[{"placeholder": "https://", "keyboard": "url"}])
if not url:
    sys.exit("No page given.")

page = cove.web.evaluate(url=url.strip(), script=(here / "page-to-markdown.js").read_text(), timeout=60)

name = re.sub(r"[^\w\- ]+", "", page["title"]).strip()[:80] or "page"
folder = here.parent / "Clippings"
folder.mkdir(exist_ok=True)
path = folder / f"{name}.md"
path.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['markdown']}\n")

print(path)
cove.shortcuts.set_output(value=str(path))
```

脚本按以下顺序获取网页地址：第一个命令行参数、快捷指令的输入，或屏幕上的弹窗提问。如果点击“取消”，`ui.prompt` 会返回 `None`。

如果你更喜欢使用 Python 自带的工具，可以使用 `cove.web.get_html(url=...)` 获取页面运行 JavaScript 后的 HTML，再用预装的 Beautiful Soup 进行解析。

<a id="in-node"></a>

## Node 版脚本

将其保存为 `Scripts/save-page.mjs`。

```js
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { shortcuts, ui, web } from 'cove';

const here = new URL('./', import.meta.url);
let url = process.argv[2] ?? (await shortcuts.getInput());
if (!url) url = await ui.prompt({ title: 'Save which page?', fields: [{ placeholder: 'https://', keyboard: 'url' }] });
if (!url) {
  console.error('No page given.');
  process.exit(1);
}

const script = readFileSync(new URL('page-to-markdown.js', here), 'utf8');
const page = await web.evaluate({ url: url.trim(), script, timeout: 60 });

const name = page.title.replace(/[^\w\- ]+/g, '').trim().slice(0, 80) || 'page';
const folder = new URL('../Clippings/', here);
mkdirSync(folder, { recursive: true });
const path = new URL(encodeURIComponent(name) + '.md', folder);
writeFileSync(path, `# ${page.title}\n\n<${page.url}>\n\n${page.markdown}\n`);

console.log(decodeURIComponent(path.pathname));
await shortcuts.setOutput({ value: decodeURIComponent(path.pathname) });
```

## 运行脚本

在 Cove 的终端中，于 Cove 文件夹下运行：

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

或者直接打开脚本并轻点“运行”，系统会提示你输入网址。

## 从 Safari 的共享菜单启动

你可以将一个快捷指令添加到共享菜单中，把当前页面传递给脚本：

1. 在“快捷指令”中新建一个快捷指令。在详细信息中打开**在共享表单中显示**，并允许其接收 URL。
2. 添加 Cove 的 **Run Shell Command** 操作。命令填 `python3 Scripts/save_page.py`，输入选“快捷指令输入”。
3. 可选：添加“显示结果”操作，以便查看保存的文件路径。

在 Safari 中轻点“共享”并选择该快捷指令，命令就会在 Cove 的文件夹中运行，无需打开 Cove。脚本通过 `shortcuts.getInput()` 读取网址，并通过 `shortcuts.set_output()` 返回文件路径。更多信息请参阅[从快捷指令运行脚本](shortcuts.md)。

从共享菜单运行时脚本没有界面窗口，因此如果调用 `ui.prompt` 会因 `needs-foreground` 而失败。不过只有在未传入任何网址时才会执行到这一步。

## 在其他位置保留副本

在 Cove 中运行时，你还可以选择导出该文件：

- `cove.data.file_export.save(path=str(path))` 可让你将副本保存到“文件”App 中的任意位置。
- `cove.device.share_sheet.share(paths=[str(path)])` 会打开共享表单（备忘录、邮件、隔空投送）。

这两个方法都需要在屏幕上打开 Cove 才能运行，关闭界面后会返回 `None`。

## 常见问题排查

- `timeout`：页面未在规定时间内加载完成。请调高 `timeout`（最高 290 秒）或检查网络连接。
- `busy`：同时加载的 `web.*` 页面超过四个。请稍等片刻再试。
- `invalid-input`：传入的地址不是 http 或 https 链接。
- 生成的 Markdown 为空或包含导航菜单：该页面的正文位于 `article` 和 `main` 之外。请将页面脚本的第一行修改为正确的 CSS 选择器。

## 下一步

- 更简短的示例：Cove 示例中 `cove-sdk` 文件夹内的 `web_summary.mjs` 使用 `web.evaluate` 获取网页标题和正文，并在设备端生成摘要。
- 改为截取网页图片：[web.screenshot](../reference/web.md#web.screenshot)。
- 在设备端总结已保存的文本：[总结剪贴板内容](summarize-clipboard.md)。

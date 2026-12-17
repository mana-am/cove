# 从 Safari 浏览器和共享表单运行脚本

Cove 内置两个 iOS 扩展：**Safari 浏览器扩展**（用于运行修改网页的用户脚本，以及处理当前页面的 Cove 脚本）和**共享扩展**（用于将任意 App 中的文本、链接、照片和文件发送到你的脚本）。

## 脚本存放位置

请将脚本放在 Cove 文件夹顶层的两个目录中（在“文件” App 中位于“我的 iPhone/iPad › Cove”）：

- `Safari Scripts`：用于 Safari 浏览器的脚本（`*.user.js` 页面脚本，以及 `.py`、`.mjs`、`.js`、`.ts`、`.sh` Cove 脚本）。
- `Share Scripts`：在 iOS 共享表单中提供的 Cove 脚本。

每当你离开 Cove 时，Cove 都会将脚本列表和 `*.user.js` 文件同步到其扩展中。你也可以立即同步 `Safari Scripts` 并检查扩展当前识别到的内容：

```python
import cove
print(cove.extension.safari.get_scripts())
```

```js
import { extension } from 'cove';
console.log(await extension.safari.getScripts());
```

```sh
cove call extension.safari.getScripts
```

## Safari 浏览器用户脚本 (`*.user.js`)

`Safari Scripts` 中的 `.user.js` 文件会使用标准浏览器 API 直接在 Safari 浏览器内运行。

- **在匹配的网站上自动运行**：添加带有 `@match` 或 `@include`（以及可选的 `@exclude`、`@exclude-match`、`@run-at`、`@inject-into`）的 `// ==UserScript==` 头部注释。
- **从菜单按需运行**：省略 `@match` 和 `@include`。脚本仅在你在 Safari 浏览器的扩展菜单中选择它时才会运行，其 `return` 的内容会显示在菜单中。
- **移交至 Cove 处理**：页面脚本无法直接调用设备 API，因此可调用 cove.run('script.py', data) 打开 Cove，并携带当前页面和你的额外 `data` 运行 `Safari Scripts` 中的 Cove 脚本。

将以下内容保存为 `Safari Scripts/reading_mode.user.js`：

```js
// ==UserScript==
// @name        Reading mode
// @description Easier-to-read Wikipedia articles
// @match       *://*.wikipedia.org/wiki/*
// @exclude     *://*.wikipedia.org/wiki/Special:*
// @run-at      document-end
// ==/UserScript==

const style = document.createElement('style');
style.textContent = '#mw-content-text { font-size: 1.08em; line-height: 1.7; max-width: 42em; }';
document.head.append(style);

const button = document.createElement('button');
button.textContent = 'Save in Cove';
button.style.cssText = 'position:fixed;right:12px;bottom:16px;z-index:2147483647;padding:8px 12px;border-radius:10px;border:0;background:#0a84ff;color:#fff;font:14px -apple-system,sans-serif';
button.addEventListener('click', () => cove.run('save_from_safari.py', { from: 'reading mode' }));
document.body.append(button);
```

前往**设置 › App › Safari 浏览器 › 扩展 › Cove** 开启一次扩展，并在你需要的网站上允许其运行。

## 在当前 Safari 浏览器页面上运行 Cove 脚本

`Safari Scripts` 中的任何 `.py`、`.mjs`、`.js`、`.ts` 或 `.sh` 脚本都会出现在 Safari 浏览器的页面菜单 › **Cove** 中。选择它会把页面的 URL、标题、选中文本、纯文本和 HTML（每项最多 1 MB）发送到 Cove 并运行该脚本。

使用 `extension.safari.getInput` 读取页面内容，并使用 `extension.safari.setResult` 发送摘要（以及返回 Safari 浏览器后在页面中运行的可选 JavaScript）：

```python
from pathlib import Path
import cove

page = cove.extension.safari.get_input()
if page is None:
    print("Pick this script from Safari's page menu › Cove.")
else:
    out = Path(__file__).resolve().parents[1] / "Web Clips" / "latest.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['text']}\n")
    note = f"Saved {len(page['text'].split())} words to Web Clips/latest.md"
    cove.extension.safari.set_result(value=note, js="alert(result);")
```

```js
import { mkdirSync, writeFileSync } from 'node:fs';
import { extension } from 'cove';

const page = await extension.safari.getInput();
if (!page) {
  console.log("Pick this script from Safari's page menu › Cove.");
} else {
  const dir = new URL('../Web Clips/', import.meta.url);
  mkdirSync(dir, { recursive: true });
  writeFileSync(new URL('latest.md', dir), `# ${page.title}\n\n<${page.url}>\n\n${page.text}\n`);
  const note = `Saved ${page.text.split(/\s+/).length} words to Web Clips/latest.md`;
  await extension.safari.setResult({ value: note, js: 'alert(result);' });
}
```

## 处理来自任意 App 的共享项目 (`Share Scripts`)

将脚本放入 Cove 文件夹顶层的 `Share Scripts` 中，然后离开一次 Cove，以便共享扩展识别到它。

1. 在“照片”、“Safari 浏览器”、“备忘录”或“文件”中，轻点**共享** › **Cove**（首次使用需在**更多**中查找）并选择你的脚本。
2. 共享表单会保存这些项目，并提示你打开 Cove（iOS 共享扩展无法自行切换 App）。
3. 打开 Cove：如果间隔不到 5 分钟，你的脚本会立即运行；如果在 5 分钟到 24 小时之间，Cove 会先询问你。

使用 `extension.share.getInput` 读取共享的项目。每个项目都包含 `type`（`"text"`、`"url"`、`"image"` 或 `"file"`）。图片和文件会被复制到 `~/Cove SDK/Shared`：

```python
import cove

items = cove.extension.share.get_input()
if items is None:
    print("Share text, links, photos or files to Cove and pick this script.")
else:
    for item in items:
        if item["type"] == "text":
            print("Text:", item["text"])
        elif item["type"] == "url":
            print("URL:", item["url"])
        else:
            print(item["type"], item["name"], "->", item["path"])
    cove.ui.toast(text=f"Received {len(items)} item(s)", style="success")
```

```js
import { extension, ui } from 'cove';

const items = await extension.share.getInput();
if (!items) {
  console.log('Share text, links, photos or files to Cove and pick this script.');
} else {
  for (const item of items) {
    if (item.type === 'text') console.log('Text:', item.text);
    else if (item.type === 'url') console.log('URL:', item.url);
    else console.log(item.type, item.name, '->', item.path);
  }
  await ui.toast({ text: `Received ${items.length} item(s)`, style: 'success' });
}
```

## 现成示例

Cove 在 **Examples › cove-sdk** 中附带了完整示例：

- `Safari Scripts/reading_mode.user.js`：重新排版维基百科文章并添加“Save”按钮。
- `Safari Scripts/word_count.user.js`：从 Safari 浏览器的扩展菜单按需统计字数。
- `Safari Scripts/page_to_markdown.py`：将当前 Safari 浏览器页面和选中内容保存为 Markdown，并在 Safari 浏览器中显示一条轻提示。
- `Share Scripts/share_inbox.py`：将共享的文本、链接、照片和文件追加到 `Share Inbox/Share Inbox.md` 中。

将这两个文件夹复制到 Cove 文件夹的顶层，然后离开一次 Cove 即可试用。完整详情请参阅 [extension.safari](../reference/extension.md#extension.safari.getInput) 和 [extension.share](../reference/extension.md#extension.share.getInput)。

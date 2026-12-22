# 將網頁儲存為 Markdown

`web.evaluate` 會在背景載入網頁並於其中執行你的 JavaScript；透過一小段指令碼將文章轉為 Markdown，再由你的 Python 或 Node 指令碼將其儲存為檔案。

## 你將建置的內容

執行 `save_page.py https://example.com/post` 會在 Cove 資料夾中寫入 `Clippings/<page title>.md`，內容包含標題、網址，以及文章的標題、段落、列表、連結和程式碼。

若想不透過捷徑、直接從 Safari 的延伸功能選單或 iOS 的分享表單執行指令碼，請參閱 [從 Safari 和分享表單執行指令碼](safari-and-share.md)。以下介紹的是透過捷徑，讓 `web.evaluate` 在背景擷取連結的做法。

## 事前準備

- iPhone 或 iPad 上的 Cove，以及網路連線。
- 無需額外權限。

## 網頁指令碼

`web.evaluate` 會將 JavaScript 作為非同步函式的主體在已載入的網頁中執行，並傳回其 `return` 的結果。請將以下內容儲存為 `Scripts/page-to-markdown.js`，Python 與 Node 指令碼都會使用到它。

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

這段程式碼刻意保持簡短。若網頁內容是由 JavaScript 動態建置，可能需要搭配 `wait_for`（Python）或 `waitFor`（Node），指定在指令碼執行前要等待的 CSS 選擇器。

<a id="in-python"></a>

## Python 指令碼

將以下內容儲存為 `Scripts/save_page.py`。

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

網址的取得順序依序為：第一個參數、捷徑的輸入，或螢幕上的輸入框。當你點選「取消」時，`ui.prompt` 會傳回 `None`。

如果你偏好使用 Python 自己的工具，`cove.web.get_html(url=...)` 會傳回網頁執行完 JavaScript 後的 HTML，並可使用預先安裝的 Beautiful Soup 進行解析。

<a id="in-node"></a>

## Node 指令碼

將以下內容儲存為 `Scripts/save-page.mjs`。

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

## 執行方式

在 Cove 的終端機中，從 Cove 資料夾執行：

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

或者打開指令碼並點選「執行」，它會詢問你要儲存的網址。

## 從 Safari 的分享選單執行

你可以將捷徑放到分享選單中，把網頁傳給你的指令碼：

1. 在「捷徑」中建立新捷徑。在詳細資訊裡開啟 **顯示於分享表單**，並設定為接收 URL。
2. 加入 Cove 的 **執行 Shell 指令** 動作。指令：`python3 Scripts/save_page.py`。輸入：捷徑輸入。
3. 你可以選擇性加入「顯示結果」，以查看儲存的檔案路徑。

在 Safari 中點選「分享」並選擇該捷徑。指令會在不開啟 Cove 的情況下，於 Cove 資料夾中執行。指令碼會透過 `shortcuts.getInput()` 讀取網址，並透過 `shortcuts.set_output()` 傳回路徑。更多說明請參閱 [從捷徑執行指令碼](shortcuts.md)。

從分享選單執行時，指令碼沒有視窗，因此呼叫 `ui.prompt` 會因 `needs-foreground` 而失敗。只有在沒有傳入任何網址時才會執行到該行。

## 在其他位置保留副本

在 Cove 中執行時，你也可以提供匯出或分享檔案的選項：

- `cove.data.file_export.save(path=str(path))` 可讓你將副本儲存到「檔案」App 的任何位置。
- `cove.device.share_sheet.share(paths=[str(path)])` 會開啟分享表單（備忘錄、郵件、AirDrop）。

這兩者都需要在螢幕上開啟 Cove，並在你關閉介面時傳回 `None`。

## 常見問題

- `timeout`：網頁未能在時間內載入。請調高 `timeout`（最高 290 秒）或檢查網路連線。
- `busy`：同時載入超過四個 `web.*` 網頁。請稍候再試。
- `invalid-input`：網址不是 http 或 https 連結。
- 產生的 Markdown 是空的或包含選單內容：該網頁將內文放在 `article` 和 `main` 之外。請將網頁指令碼的第一行修改為正確的 CSS 選擇器。

## 下一步

- 更簡短的範例：Cove 範例中的 `cove-sdk` 資料夾裡的 `web_summary.mjs` 會使用 `web.evaluate` 取得網頁標題與內文，並在裝置端進行摘要。
- 改為擷取網頁圖片：[web.screenshot](../reference/web.md#web.screenshot)。
- 在裝置端摘要已儲存的文字：[摘要剪貼簿內容](summarize-clipboard.md)。

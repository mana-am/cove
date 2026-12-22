# 從 Safari 與分享選單執行指令碼

Cove 隨附兩個 iOS 延伸功能：**Safari 延伸功能**（用於變更網頁的使用者指令碼，以及針對目前頁面運作的 Cove 指令碼）與**分享延伸功能**（用於從任何 App 將文字、連結、照片與檔案傳送至你的指令碼）。

## 指令碼存放位置

將你的指令碼放在 Cove 資料夾最上層的兩個資料夾中（在「檔案」App 中的 我的 iPhone/iPad › Cove）：

- `Safari Scripts`：適用於 Safari 的指令碼（`*.user.js` 頁面指令碼與 `.py`、`.mjs`、`.js`、`.ts`、`.sh` Cove 指令碼）。
- `Share Scripts`：在 iOS 分享選單中提供的 Cove 指令碼。

每當你離開 Cove 時，Cove 會將指令碼清單與 `*.user.js` 檔案複製到其延伸功能。你也可以立即同步 `Safari Scripts` 並檢查延伸功能所看到的內容：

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

## Safari 使用者指令碼（`*.user.js`）

`Safari Scripts` 中的 `.user.js` 檔案會使用標準瀏覽器 API 直接在 Safari 內執行。

- **在符合的網站上自動執行**：加入帶有 `@match` 或 `@include`（以及選用的 `@exclude`、`@exclude-match`、`@run-at`、`@inject-into`）的 `// ==UserScript==` 標頭。
- **從選單隨選執行**：省略 `@match` 與 `@include`。指令碼只會在你於 Safari 延伸功能選單中選取時執行，且其 `return` 的任何內容都會顯示在選單中。
- **交棒給 Cove**：頁面指令碼無法直接使用裝置 API，因此請呼叫 cove.run('script.py', data) 以開啟 Cove，並搭配目前頁面與你的額外 `data` 執行 `Safari Scripts` 中的 Cove 指令碼。

將此內容儲存為 `Safari Scripts/reading_mode.user.js`：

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

在 **設定 › App › Safari › 延伸功能 › Cove** 中開啟延伸功能一次，並在你想要的網站上允許使用。

## 在目前的 Safari 頁面上執行 Cove 指令碼

`Safari Scripts` 中的任何 `.py`、`.mjs`、`.js`、`.ts` 或 `.sh` 指令碼都會顯示在 Safari 的頁面選單 › **Cove** 中。選取它會將頁面的 URL、標題、選取文字、純文字與 HTML（每項上限 1 MB）傳送至 Cove 並執行指令碼。

使用 `extension.safari.getInput` 讀取頁面，並使用 `extension.safari.setResult` 傳回摘要（以及返回 Safari 時要在頁面中執行的選用 JavaScript）：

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

## 處理來自任何 App 的分享項目（`Share Scripts`）

將指令碼放在 Cove 資料夾最上層的 `Share Scripts` 中，然後離開 Cove 一次，讓分享延伸功能得知該指令碼。

1. 在「照片」、Safari、「備忘錄」或「檔案」中，點一下 **分享** › **Cove**（首次使用時位於 **更多** 下方）並選取你的指令碼。
2. 分享選單會儲存項目並提示開啟 Cove（iOS 分享延伸功能無法自行切換 App）。
3. 開啟 Cove：如果在 5 分鐘內，你的指令碼會立即執行；若介於 5 分鐘至 24 小時之間，Cove 會先詢問。

使用 `extension.share.getInput` 讀取分享的項目。每個項目都有 `type`（`"text"`、`"url"`、`"image"` 或 `"file"`）。圖片與檔案會複製到 `~/Cove SDK/Shared`：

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

## 現成範例

Cove 在 **Examples › cove-sdk** 中隨附完整範例：

- `Safari Scripts/reading_mode.user.js`：重新設定維基百科文章樣式並加入儲存按鈕。
- `Safari Scripts/word_count.user.js`：從 Safari 延伸功能選單隨選計算字數。
- `Safari Scripts/page_to_markdown.py`：將目前的 Safari 頁面與選取內容儲存為 Markdown，並在 Safari 中顯示提示訊息。
- `Share Scripts/share_inbox.py`：將分享的文字、連結、照片與檔案附加至 `Share Inbox/Share Inbox.md`。

將這兩個資料夾複製到 Cove 資料夾的最上層，並離開 Cove 一次即可試用。完整詳細資訊：[extension.safari](../reference/extension.md#extension.safari.getInput) 與 [extension.share](../reference/extension.md#extension.share.getInput)。

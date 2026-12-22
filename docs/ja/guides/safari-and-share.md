# Safariと共有シートからスクリプトを実行

Coveには2つのiOS機能拡張が搭載されています。Webページを変更するユーザースクリプトや現在のページを扱うCoveスクリプト用の**Safari機能拡張**と、あらゆるアプリからテキスト、リンク、写真、ファイルをスクリプトへ送信する**共有機能拡張**です。

## スクリプトの保存場所

スクリプトは、Coveフォルダの最上位（「ファイル」アプリの「このiPhone内/このiPad内 › Cove」）にある2つのフォルダに保存します。

- `Safari Scripts`: Safari用のスクリプト（`*.user.js` ページスクリプトおよび `.py`、`.mjs`、`.js`、`.ts`、`.sh` のCoveスクリプト）。
- `Share Scripts`: iOSの共有シートに表示されるCoveスクリプト。

Coveから離れるたびに、Coveはスクリプトの一覧と `*.user.js` ファイルを機能拡張にコピーします。また、`Safari Scripts` を即座に同期し、機能拡張が認識している内容を確認することもできます。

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

## Safariユーザースクリプト（`*.user.js`）

`Safari Scripts` 内の `.user.js` ファイルは、標準のブラウザAPIを使用してSafari内で直接実行されます。

- **一致するサイトで自動実行**: `// ==UserScript==` ヘッダーに `@match` または `@include`（さらにオプションで `@exclude`、`@exclude-match`、`@run-at`、`@inject-into`）を追加します。
- **メニューから手動実行**: `@match` と `@include` を省略します。スクリプトはSafariの機能拡張メニューから選択したときにのみ実行され、`return` した値がメニューに表示されます。
- **Coveへの引き継ぎ**: ページスクリプトはデバイスAPIを直接使用できないため、cove.run('script.py', data) を呼び出してCoveを開き、現在のページと追加の `data` を使って `Safari Scripts` 内のCoveスクリプトを実行します。

以下を `Safari Scripts/reading_mode.user.js` として保存します。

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

最初に一度だけ **設定 › アプリ › Safari › 機能拡張 › Cove** で機能拡張をオンにし、使用したいサイトで許可してください。

## 現在のSafariページでCoveスクリプトを実行する

`Safari Scripts` 内の `.py`、`.mjs`、`.js`、`.ts`、または `.sh` スクリプトは、Safariのページメニュー › **Cove** に表示されます。選択すると、ページのURL、タイトル、選択テキスト、プレーンテキスト、およびHTML（各最大1 MB）がCoveに送信され、スクリプトが実行されます。

`extension.safari.getInput` でページを読み取り、`extension.safari.setResult` で概要（およびSafariに戻ったときにページ内で実行するオプションのJavaScript）を送信します。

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

## あらゆるアプリから共有された項目を処理する（`Share Scripts`）

Coveフォルダの最上位にある `Share Scripts` にスクリプトを保存し、一度Coveから離れて共有機能拡張にスクリプトを認識させます。

1. 写真、Safari、メモ、またはファイルで **共有** › **Cove**（初回は **その他** の下にあります）をタップし、スクリプトを選択します。
2. 共有シートが項目を保存し、Coveを開くよう案内します（iOSの共有機能拡張は単独でアプリを切り替えることができません）。
3. Coveを開きます。5分以内であればスクリプトがすぐに実行され、5分から24時間の間であればCoveが実行前に確認します。

共有された項目は `extension.share.getInput` で読み取ります。各項目には `type`（`"text"`、`"url"`、`"image"`、または `"file"`）が含まれます。画像とファイルは `~/Cove SDK/Shared` にコピーされます。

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

## すぐに使えるサンプル

Coveには **Examples › cove-sdk** に完全なサンプルが同梱されています。

- `Safari Scripts/reading_mode.user.js`: Wikipediaの記事のスタイルを変更し、保存ボタンを追加します。
- `Safari Scripts/word_count.user.js`: Safariの機能拡張メニューから手動で単語数をカウントします。
- `Safari Scripts/page_to_markdown.py`: 現在のSafariページと選択範囲をMarkdownとして保存し、Safari上にトーストを表示します。
- `Share Scripts/share_inbox.py`: 共有されたテキスト、リンク、写真、ファイルを `Share Inbox/Share Inbox.md` に追記します。

これら2つのフォルダをCoveフォルダの最上位にコピーし、一度Coveから離れると試すことができます。詳細は [extension.safari](../reference/extension.md#extension.safari.getInput) および [extension.share](../reference/extension.md#extension.share.getInput) をご覧ください。

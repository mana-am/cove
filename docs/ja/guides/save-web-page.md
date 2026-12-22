# WebページをMarkdownとして保存

`web.evaluate` はページをバックグラウンドで読み込み、その中でJavaScriptを実行します。小さなスクリプトが記事をMarkdownに変換し、PythonまたはNodeのスクリプトがそれをファイルとして保存します。

## 作成するもの

`save_page.py https://example.com/post` を実行すると、Coveのフォルダ内に `Clippings/<page title>.md` が書き込まれます。内容にはタイトル、アドレス、および記事の見出し、段落、リスト、リンク、コードが含まれます。

ショートカットを使わずにSafariの機能拡張メニューやiOSの共有シートから直接スクリプトを実行したい場合は、[Safariと共有シートからスクリプトを実行](safari-and-share.md)をご覧ください。以下は、`web.evaluate` を使ってバックグラウンドでリンクを取得したい場合のショートカットを使った方法です。

## 必要なもの

- iPhoneまたはiPad上のCove、およびネットワーク接続。
- 権限は不要です。

## ページスクリプト

`web.evaluate` は読み込んだページ内で非同期関数の本体としてJavaScriptを実行し、その `return` 値を返します。これを `Scripts/page-to-markdown.js` として保存してください。PythonスクリプトとNodeスクリプトの両方で使用します。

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

このスクリプトはあえて短くしています。JavaScriptでコンテンツを生成するページでは、スクリプト実行前に待機するCSSセレクタとして `wait_for`（Python）または `waitFor`（Node）が必要になる場合があります。

<a id="in-python"></a>

## Python版スクリプト

`Scripts/save_page.py` として保存してください。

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

ページは、最初の引数、ショートカットの入力、画面上の入力プロンプトの順に取得されます。キャンセルをタップすると `ui.prompt` は `None` を返します。

Python独自のツールを使いたい場合は、`cove.web.get_html(url=...)` でJavaScript実行後のページのHTMLを取得でき、プリインストールされているBeautiful Soupで解析できます。

<a id="in-node"></a>

## Node版スクリプト

`Scripts/save-page.mjs` として保存してください。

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

## 実行する

Coveのターミナルで、Coveのフォルダから実行します：

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

またはスクリプトを開いて「実行」をタップすると、アドレスの入力を求められます。

## Safariの共有メニューから実行する

ショートカットを共有メニューに配置して、ページをスクリプトに渡すことができます：

1. ショートカットアプリで新しいショートカットを作成します。詳細設定で **共有シートに表示** をオンにし、URLを受け取れるようにします。
2. Coveの **Run Shell Command** アクションを追加します。Command: `python3 Scripts/save_page.py`、Input: ショートカットの入力。
3. 必要に応じて「結果を表示」を追加すると、保存されたファイルのパスを確認できます。

Safariで共有をタップし、作成したショートカットを選択します。Coveを開かずにCoveのフォルダ内でコマンドが実行されます。スクリプトは `shortcuts.getInput()` でアドレスを読み取り、`shortcuts.set_output()` でパスを返します。詳しくは[ショートカットからスクリプトを実行](shortcuts.md)をご覧ください。

共有メニューから実行する場合、スクリプトにはウィンドウがないため、`ui.prompt` は `needs-foreground` で失敗します。この処理はアドレスが渡されなかった場合にのみ到達します。

## 別の場所にコピーを保存する

Cove内で実行する場合は、ファイルを共有・書き出しすることもできます：

- `cove.data.file_export.save(path=str(path))` を使うと、ファイルアプリの任意の場所にコピーを保存できます。
- `cove.device.share_sheet.share(paths=[str(path)])` を使うと、共有シート（メモ、メール、AirDrop）を開きます。

どちらも画面上にCoveが開いている必要があり、閉じると `None` を返します。

## トラブルシューティング

- `timeout`: ページが時間内に読み込まれませんでした。`timeout` を増やす（最大290秒）か、ネットワーク接続を確認してください。
- `busy`: 同時に4つ以上の `web.*` ページを読み込んでいます。しばらく待ってから再試行してください。
- `invalid-input`: アドレスがhttpまたはhttpsのリンクではありません。
- Markdownが空、またはメニューが含まれている：ページが `article` や `main` の外にテキストを配置しています。ページスクリプトの1行目を適切なCSSセレクタに変更してください。

## 次のステップ

- より短い例：CoveのExamples内の `cove-sdk` フォルダにある `web_summary.mjs` は、`web.evaluate` でページのタイトルとテキストを取得し、デバイス上で要約します。
- 代わりにページのスクリーンショットを撮る：[web.screenshot](../reference/web.md#web.screenshot)。
- 保存したテキストをデバイス上で要約する：[クリップボードを要約](summarize-clipboard.md)。

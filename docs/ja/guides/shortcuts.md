# ショートカットやリンクからスクリプトを実行する

Cove のショートカットアクションでは、Cove を開かずに Python、Node、シェルのスクリプトを実行できます。`shortcuts.getInput` と `shortcuts.setOutput` でテキストを受け渡し、`shortcuts.run` でスクリプトからショートカットを呼び出せます。`cove://run` リンクなら、どこからでもスクリプトを起動できます。

## ショートカットで使える Cove のアクション

| アクション | 動作 |
| --- | --- |
| **Python コードを実行** | 入力したコードを Cove Python で実行します。Cove は開きません。引数は `sys.argv[1:]` に入り、コードが出力した内容が返ります。 |
| **Python スクリプトを実行** | `Scripts/report.py` など、Cove フォルダにある `.py` ファイルを Cove を開かずに実行します。引数は `sys.argv[1:]` に入ります。 |
| **シェルコマンドを実行** | Cove を開かずに、Cove の Linux 上で Cove フォルダを起点にコマンドを実行します。「入力」は標準入力に渡ります。Node（`node Scripts/tool.mjs`）、Bash、その他の言語に使えます。 |
| **Cove でコマンドを実行** | Cove を開いて新しいターミナルでコマンドを実行します。出力はそのターミナルに表示されます。 |

どのアクションも個人用オートメーションや Siri で使えます。最初の3つでは「失敗時に停止」をオンにすると、スクリプトがエラー終了した時点でショートカットも止まります。

## 入力と出力

`shortcuts.getInput()` は、今回の実行でショートカットから渡されたテキスト、つまり **シェルコマンドを実行** の「入力」を返します。ショートカット経由で実行されていない場合は `None`（Node では `null`）を返します。Python のアクションでは「引数」にテキストを渡し、`sys.argv` から読み取ります。

`shortcuts.setOutput` は、スクリプトの出力全体に代えて、アクションが返す値を設定します。テキストはそのまま、リストとオブジェクトは JSON 文字列として返します。ショートカット経由で実行されていない場合、このメソッドは false を返します。

**シェルコマンドを実行** でコマンドに `python3 Scripts/words.py` を指定し、「入力」にテキストを渡す例です。

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

ショートカットは `{"words": 12, "characters": 64}` を受け取ります。「入力から辞書を取得」を使うと値を読み取れます。

Node で同じ処理をする場合は、コマンドに `node Scripts/words.mjs` を指定します。

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

Bash でターミナルコマンドを使う例です。

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## ウインドウなしで使える機能

Cove を開かないアクション、ウィジェットのボタン、x-callback-url 形式のリンクでは、Cove を閉じたままスクリプトを実行します。そのときは次のように動作します。

- 通知、カレンダー、リマインダー、連絡先、ファイル、キーチェーン、iCloud、`web.evaluate`、オンデバイスモデル、ウィジェットなど、画面表示を伴わないメソッドは使えます。
- 画面に何かを表示するか、Cove が画面上にあることを必要とするメソッドは `needs-foreground` になります。`ui.*`、選択画面、カメラ、共有シート、クリップボードの読み取り、現在地、触覚フィードバック、`shortcuts.run` が該当します。
- 権限の許可は Cove を開いているときだけ求められます。自動化する前に Cove で一度実行して、確認に回答してください。
- バックグラウンドでは使えるメモリが少なくなります。大きな NumPy 配列や Pandas の大きな表を扱うスクリプトはシステムに停止されることがあるので、**Cove でコマンドを実行** を使います。

事前に確認するには、`cove.app.capabilities.get()["methods"]["ui.alert"]` を使います。ウインドウがない場合は `{"available": false, "reason": "needs-foreground"}` が返ります。

## スクリプトからショートカットを実行する

`shortcuts.run` は「ショートカット」アプリを開き、指定した名前と完全に一致するショートカットを実行します。実行後は Cove に戻り、ショートカットの出力をテキストとして返します。呼び出し時に Cove が画面に表示されている必要があります。

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

ショートカットが何も出力しなかった場合や途中で停止した場合は `None`（`null`）が返ります。`timeout` 秒（既定は300秒）待っても Cove に戻らなければ、`timeout` エラーになります。`shortcuts.open(name="Log Water")` はショートカットを表示するだけです。

## リンクからスクリプトを起動する

どのアプリや Web ページからでも、Cove フォルダにあるスクリプトを起動できます。ショートカットでは「URLを開く」を使います。

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` は Cove フォルダからの相対パスか絶対パスです。Python、Node（`.js`、`.mjs`、`.ts`）、PHP、Ruby、シェルのスクリプトに対応しています。
- `arg` ごとに1つの引数が渡されます（`sys.argv[1:]`、`process.argv.slice(2)`）。
- `input=` で渡したテキストは、スクリプト内で `cove.context["input"]` から取得できます。
- Cove が開き、新しいターミナルでスクリプトを実行します。初回は「実行」「常に許可」「キャンセル」から選びます。どの Web ページからでもこのリンクを開けるので、この方法での実行は信頼できるスクリプトにだけ許可してください。

ターミナルを開かずにスクリプトを実行し、出力を受け取るには、x-callback-url 形式を使います。

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

スクリプトの終了ステータスが0なら、Cove は `result=<what it printed>` を添えて `x-success` を開きます。それ以外の場合は、`errorMessage` と `errorCode` を添えて `x-error` を開きます。

## スクリプトの起動元を調べる

`cove.context`（Python）と `context`（Node）で、スクリプトがどこから起動されたかを確認できます。手動実行時とショートカットアクションからの実行時は `{}` です。ショートカットからの入力は `shortcuts.getInput()` で取得します。

| `source` | 起動元 | コンテキストに含まれる追加情報 |
| --- | --- | --- |
| `link` | `cove://run` リンク | `url`、`input` |
| `x-callback-url` | `cove://x-callback-url/run` リンク | `url`、`input` |
| `notification` | `run` を指定して送った通知のタップ | `notification`（`{id, action}`、`open` またはボタンの ID） |
| `widget` | ウィジェットのボタンまたは更新スクリプト | `widget`（ID）、`action`（`button` または `refresh`） |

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

コンテキストは環境変数 `COVE_CONTEXT` に JSON として入るので、シェルスクリプトやほかの言語からも読み取れます。

## うまくいかないとき

- アクションが何も返さない場合、スクリプトが何も出力せず、`setOutput` も呼んでいません。Cove の「最近の実行」（ウィジェットでも表示可能）で実行内容を確認してください。
- `needs-foreground`：Cove が画面に表示されている必要があるメソッドを使っています。上の一覧を確認してください。
- `permission-denied`：権限が許可されていません。「設定」›「アプリ」›「Cove」でオンにしてください。
- リンクを開いても何も起きない場合、`script` が指すパスが Cove フォルダ内にないか、「キャンセル」がタップされています。

## 次に試すこと

- Cove のサンプルにある `cove-sdk` フォルダには、そのまま実行できる `shortcuts_io.sh`（「シェルコマンドを実行」の入出力）と `run_from_link.py`（`cove://run` リンクと Spotlight 項目からの起動、および `cove.context` の内容確認）があります。
- [今日の予定を朝の通知にまとめる](morning-agenda.md)では、オートメーションで毎朝実行します。
- [Web ページを Markdown として保存する](save-web-page.md)では、Safari の共有メニューからショートカット経由で実行します。
- 権限、バックグラウンド実行、エラーの詳細は[基本概念](../concepts.md)を参照してください。

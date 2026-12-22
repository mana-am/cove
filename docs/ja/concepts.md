# 基本概念

このページでは、Cove SDKの仕組みを解説します。呼び出しの流れ、エラー発生時の挙動、必要な権限、バックグラウンドで動作する機能、ファイルの保存先について説明します。ガイドやリファレンスはこの内容をもとに構成されていますので、まずは一通りお読みください。

## 呼び出しの仕組み

すべてのメソッドには、`pim.calendar.getEvents` のような1つの正式名称があります。Coveはこれらのメソッドを1つのテーブルで管理しています。Python、Node、ターミナルのいずれも同じテーブルを参照するため、どの環境でも同じメソッドは同じように動作します。

- **Python**（Cove Python：Coveのターミナル内の `python3`、実行ボタン、ノートブック、ショートカットアクション）：`import cove` を使います。呼び出しは完了するまで待機し、結果を返します。メソッド名にはアンダースコアを使い（`cove.pim.calendar.get_events`）、すべてのパラメーターは名前付きで指定します（`start_date="2026-12-15"`）。呼び出しの待機中も、他のPythonスレッドは動作を続けます。
- **Node**（Cove Node：Coveのターミナルおよび実行ボタン内の `node`）：`import { pim } from 'cove'` または `const { pim } = require('cove')` を使います。呼び出しはPromiseを返します。メソッド名にはキャメルケースを使い、パラメーターは1つのオブジェクトとして渡します（`{ startDate: '2026-12-15' }`）。
- **ターミナル**：`cove call <method> '<json>'` は、`jq` でそのまま扱えるJSON形式で結果を出力します。結果がnull（キャンセル、または該当なし）の場合は何も出力しないため、`[ -z "$answer" ]` で判定できます。あらゆる言語やLinuxプログラムから利用可能です。成功時は終了コード0、失敗時は1、メソッド名またはパラメーターの誤りは2、Ctrl+Cによる中断時は130を返します。短縮コマンドとして `cove notify "Title" "Text"` と `cove methods` も用意されています。

パラメーターと戻り値はJSON形式です。テキスト、数値、true/false、リスト、オブジェクトなど、データをテキストとしてシンプルに記述できます。日付は `2026-12-15` や `2026-12-15T09:30` のようなISO 8601形式のテキスト（タイムゾーンなしのローカル時刻）です。

よく使われるメソッドには、PythonとNodeで短縮名が用意されています：`cove.notify`、`cove.speak`、`cove.copy`、`cove.paste`。

`cove` モジュールはCoveに同梱されており、常にアプリ本体のバージョンと一致しています。`pip install` や `npm install` で `cove` というパッケージをインストールしないでください（いずれにせよCove同梱のものが優先されます）。お使いのCoveが新しく、モジュール内のメソッドが追いついていない場合は、名前を指定して直接呼び出せます：Pythonでは `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})`、Nodeでは `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` です。

このモジュールはiPhoneおよびiPad上のCove内（`python3`、`python3-linux`、Coveの `node`）でのみ動作します。コンピューター上やLinuxの `node-linux` で実行すると、`needs-app` エラーが発生します。その他のLinuxプログラムでは `cove call` を使用してください。

<a id="errors"></a>

## エラー

呼び出しが失敗すると、Pythonでは `cove.CoveError`、Nodeでは `CoveError` が送出されます。ターミナルでは、`cove call` が `cove: <code>: <message>` と出力します。エラーには `code`、メッセージ、および後で再試行すれば成功する可能性があるかを示す `retryable` が含まれます。

| コード | 原因 | 再試行可能 |
| --- | --- | --- |
| `permission-denied` | ユーザーが許可しませんでした（システム権限またはターミナルアクセス）。 | いいえ |
| `needs-foreground` | Coveが画面に表示されている必要がありますが、表示されていません（ウィジェットのボタンやバックグラウンドでのショートカット実行など）。 | はい |
| `capability-unavailable` | このデバイスまたはシステムでは実行できません（カメラがない、iOSが古い、Apple Intelligenceがオフ、ネットワーク未接続など）。 | いいえ |
| `invalid-input` | パラメーターが不足している、型が間違っている、または指定できない値です。 | いいえ |
| `busy` | 他の処理が現在使用中です。 | はい |
| `timeout` | メソッドの制限時間を超えたため、Coveが停止しました。 | はい |
| `cancelled` | プログラムによって停止されました（Ctrl+C、またはプログラムが先に終了した）。 | いいえ |
| `unknown-method` | このCoveには該当するメソッドがありません。Coveをアップデートするか、メソッド名を確認してください。 | いいえ |
| `native-error` | iOSがエラーを返しました。詳細はメッセージを確認してください。 | いいえ |
| `needs-app` | モジュールがCoveの外部で実行されています。 | いいえ |

それぞれの対処法については、[うまくいかないときは](troubleshooting.md)をご覧ください。

ユーザーによるキャンセルはエラーではありません。ダイアログで「キャンセル」をタップしたり、ピッカーや共有シートを閉じたりした場合、呼び出しはPythonでは `None`、Nodeでは `null` を返します。必ずこの戻り値を確認してください。

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## Ctrl+Cによるキャンセル

呼び出しの待機中にターミナルでCtrl+Cを押すと、その呼び出しもキャンセルされます。開いているダイアログは閉じ、音声読み上げは停止し、Webページの読み込みも中断されます。Pythonでは通常の `KeyboardInterrupt` が発生し、`cove call` は終了コード130で終了します。Nodeプログラムが終了すると、未完了の呼び出しはすべてキャンセルされます。

すべてのメソッドには制限時間もあります。制限時間を過ぎるとCoveが呼び出しをキャンセルし、`timeout` エラーで失敗します。ダイアログやピッカーは最大10分間、その他のほとんどの呼び出しは30秒間待機します。各メソッドの制限時間はリファレンスに記載されています。

## 権限

個人データを読み取るメソッドやハードウェアを使用するメソッドは、初回実行時にシステムの権限が必要です（カレンダー、リマインダー、連絡先、位置情報、写真、カメラ、マイク、音声認識、通知、モーションとフィットネス、Bluetooth、ヘルスケア、アラーム）。どのメソッドにどの権限が必要かはリファレンスに記載されています。

- 初回呼び出し時にシステムのアラートが表示されます。エディターから一度スクリプトを実行するなど、Coveを画面に表示した状態で初回呼び出しを行ってください。
- ユーザーが許可しなかった場合、呼び出しは `permission-denied` で失敗します。設定を変更するには、「設定」›「アプリ」›「Cove」を開きます。
- 一部の機能には `pim.calendar.requestAccess` のように許可を求めるだけのメソッドがありますが、通常は不要です。必要なときにどの呼び出しからでも自動的に許可が求められます。

Cove内のスクリプトはすべてユーザー自身のものなので、スクリプトごとに毎回許可を求められることはありません。iOSはCove全体に対して一度だけ許可を判断します。

### ターミナルでの初回承認

Coveのターミナルでは、ユーザーがインストールしたパッケージを含め、あらゆるLinuxプログラムを実行できます。そのため、ターミナルプログラム（`cove call` またはそれを実行するプログラム）が初めてカレンダーや位置情報などの個人データを読み取る際、Coveは「ターミナルプログラムにカレンダーの使用を許可しますか？」と確認します。回答はそのデータの種類ごとに保存されます。

- Cove PythonおよびCove Nodeのプログラム（`python3`、`node`、実行ボタン）ではこの確認は不要です。その他のターミナルプログラムのみが対象です。
- 回答の一覧は `cove call app.terminalAccess.list` で確認できます。`cove call app.terminalAccess.reset` で回答をリセットし、再度確認を表示させることもできます。
- 「許可しない」を選択した場合、呼び出しは `permission-denied` で失敗します。確認アラートを表示するにはCoveが画面に表示されている必要があり、表示されていない場合は `needs-foreground` で失敗します。

<a id="foreground-and-background"></a>

## フォアグラウンドとバックグラウンド

ダイアログ、リスト、ピッカー、共有シート、カメラ、ファイルプレビューなど、画面に何かを表示するメソッドがあります。また、現在地の取得など、他の理由でCoveが画面に表示されている必要があるメソッドもあります。これらはCoveが画面に開いている間のみ動作します。

スクリプトはウィンドウなしで実行することもできます（Coveを開かないショートカットアクション、ホーム画面ウィジェットのボタン、ウィジェットの更新スクリプトなど）。その場合、上記のメソッドは `needs-foreground` で失敗します。それ以外の機能はすべて動作します（通知、許可済みのカレンダー、クリップボードへの書き込み、キーチェーン、ファイル、非表示でのWebページ処理、ウィジェットなど）。

呼び出す前に確認できます。`app.capabilities.get` は、すべてのメソッドについて今ここで使用できるかどうか、および使用できない場合の理由を返します。

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

理由には `device`（このデバイスには機能がない）、`os`（より新しいiOSが必要）、`needs-foreground`（Coveが画面に表示されていない）、または `entry`（この実行方法では使用できない）があります。ターミナルからは `cove methods` で同じ一覧を確認できます。

<a id="files-and-paths"></a>

## ファイルとパス

SDKが生成するファイルは `~/Cove SDK/<kind>` に保存されます。これはターミナルのホームフォルダー（`~`）内にあるCove SDKフォルダーで、エディターでどのフォルダーを開いていてもLinux環境から常にアクセスできます。アプリ内部に保存されるため、ファイルアプリには表示されません。ファイルを残したい場合は、Coveのフォルダーやプロジェクトに移動するか、`data.fileExport.save` を使ってユーザーが保存できるようにしてください。フォルダーの種類は以下の通りです。

- `Photos`：選択した写真、またはライブラリから取得した最新の写真。
- `Camera`：撮影した写真やビデオ。
- `Scans`：スキャンした書類のページ。
- `Imports`：システムのファイルピッカーで選択したファイル。
- `Clipboard`：クリップボードから取得した画像。
- `Recordings`：録音した音声。

Webページのスクリーンショット（`web.screenshot`）にも専用のフォルダーが作成されます。メソッドは各ファイルのフルパスを返します。開いているフォルダーに関わらず、Cove Python、Cove Node、ターミナルのすべてで同じパスが使えます。不要になったファイルは移動または削除してください。

メソッドにファイルパスを渡す際の注意点：

- フルパスを指定するのが最も確実です：Pythonでは `os.path.abspath("notes.txt")`、Nodeでは `path.resolve('notes.txt')`。
- リファレンスで型が `path` となっているパラメーターは、相対パスをプログラムの現在の作業フォルダー（`cove call` の場合はターミナルの現在のフォルダー）からの相対パスとして扱います。
- その他のファイルパラメーターは、`Scripts/water.py` のように相対パスをCoveのフォルダー（Documents）からの相対パスとして扱います。ウィジェットのボタン、通知、または `cove://run` リンクで指定されたスクリプトも同様です。
- ターミナルから指定する場合、ファイルはLinux内部のみ（`/tmp` など）ではなく、Coveが開いているフォルダー（Cove自身のフォルダーや開いているプロジェクトなど）にある必要があります。上記のファイルが保存されるホームフォルダー `~` も使用できます。

## 実行元のコンテキスト

スクリプトはエディターの外から起動することもできます（リンク、ホーム画面ウィジェットのボタン、通知のタップ、ショートカットなど）。スクリプトは `cove.context`（Python）または `context`（Node）で起動元を確認できます。これは環境変数 `COVE_CONTEXT` から読み取られるため、他の言語のプログラムからも参照できます。手動でスクリプトを実行した場合、この値は空になります。

| `source` | 起動元 | その他のフィールド |
| --- | --- | --- |
| `link` | `cove://run?script=...` リンク | `url`, `input` |
| `x-callback-url` | 他のアプリからの `cove://x-callback-url/run?script=...` リンク | `url`, `input` |
| `notification` | `run` 付きで送信された通知のタップ | `notification`: `{ id, action }` |
| `widget` | ウィジェットのボタン、または更新スクリプト | `widget`, `action`（`button` または `refresh`） |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

リンクの仕様：

- `cove://run?script=Scripts/report.py&arg=today` は新しいターミナルでスクリプトを実行するため、出力を確認できます。引数を追加するには `arg` を繰り返します。引数は `sys.argv[1:]` または `process.argv.slice(2)` として渡されます。
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` はウィンドウなしで実行し、成功時は `result=<output>` を付けて `x-success` を開きます（失敗時は `errorMessage=` を付けて `x-error` を開きます）。x-callback-urlに対応したアプリから利用できます。
- リンクから初めてスクリプトを実行するとき、Coveは実行してよいか確認します。「常に許可」を選ぶと、そのスクリプトが記憶されます。

ショートカットからは、Coveの「シェルコマンドを実行」「Pythonコードを実行」「Pythonスクリプトを実行」アクションを使って、Coveを開かずにスクリプトを起動できます。スクリプトは `shortcuts.getInput` でショートカットの入力を読み取り、`shortcuts.setOutput` でアクションの結果を設定します。詳しくは[ショートカットガイド](guides/shortcuts.md)をご覧ください。

## 動作の確認方法

- ターミナルで `cove methods` を実行すると、すべてのメソッドと現在使用できるかどうかが一覧表示されます。
- スクリプト内では `app.capabilities.get` を使うと、SDKのバージョンやシステムのバージョンとともに同じ情報を取得できます。
- 各メソッドのリファレンス項目には、動作する環境、必要な権限、制限時間、追加されたCoveのバージョンが記載されています。

Cove本体の開発者向け情報：Coveのソースコードの `sdk/tests` にSDKのセルフテストが含まれています。シミュレーター上でPython、Node、ターミナルから実行可能なすべてのメソッドをテストし、人間による確認が必要な項目をリストアップします。

# はじめに

最初の Cove SDK スクリプトは数分で書けます。通知を送信し、声に出してあいさつするだけのシンプルなものです。必要なのは Cove だけ。スクリプトがやり取りする `cove` モジュールはアプリに組み込まれているため、インストール作業は不要です。

## Python

Cove で開いている任意のフォルダに `hello.py` というファイルを作成します。

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

エディタ右上の ▶（実行）を押すか、Cove のターミナルで `python3 hello.py` と入力します。初回実行時は、Cove に通知の送信を許可するかどうか iOS が確認してくるので「許可」をタップしてください。すると通知が表示され、デバイスが「Hello from Cove」と読み上げます。

Python では、すべての呼び出しが完了まで待機し、結果を返します。メソッド名にはアンダースコアが使われ、すべてのパラメータ（呼び出しに渡す値）は `title="..."` のように名前付きで指定します。

### Cove Python と Linux Python

Cove には 2 つの Python 環境が含まれており、`cove` モジュールはどちらでも動作します。

- **Cove Python（`python3`、`pip`、▶ 実行ボタン、ノートブック、ショートカット）**: アプリ内でネイティブに動作する Python 3.14 です。ミリ秒単位で起動し、NumPy、pandas、Matplotlib、SciPy、scikit-learn、Pillow、Plotly、SymPy、`scene`、`audio`、`photos`、`coreml`、`pygame`、`apple_fm_sdk` が組み込まれているためオフラインでも動作します。また、`pip install` で純粋な Python パッケージをインストールできます。
- **Linux Python（`python3-linux`、`pip-linux`、または `COVE_PYTHON_DISABLE=1`）**: Cove のターミナル環境内で動作するフル機能の Linux Python です。C や Rust のネイティブコンパイルや Linux システムライブラリが必要なパッケージを使う場合や、Cove のフォルダ外にあるファイルを扱う場合に使用します。

## JavaScript と TypeScript

`hello.mjs` というファイルを作成します。

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

▶（実行）を押すか、ターミナルで `node hello.mjs` と入力します。Node.js では、すべての呼び出しが Promise（「結果は少し後で返る」ことを表す JavaScript の仕組み）を返します。呼び出しの前に `await` を付けると、完了を待機できます。パラメータは `{ title: '...' }` のように 1 つのオブジェクトで渡します。拡張子を `.mjs` にすると、ファイルのトップレベルで `await` が使えます。`.js` ファイルの場合は、`async` 関数の中で `const { notify } = require('cove')` を使用してください。TypeScript を使いたい場合は、ファイル名を `hello.ts` にします。Cove はそのまま実行でき、エディタもすべてのメソッドの型を認識します。

## ターミナル

Cove のターミナル上のどのプログラムからでも `cove call` を使って SDK を利用できるため、Bash、PHP、Ruby、Linux プログラムからも動作します。

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` はメソッドの完全な名前とパラメータを JSON（`{"text":"Hi"}` のようなテキスト形式のデータ）で受け取り、結果を JSON として出力します。結果がない場合（キャンセル後の `null` など）は何も出力しません。`cove methods` はすべてのメソッドと、それらが今すぐ使用できるかどうかを一覧表示します。

## 質問ダイアログを表示する

ダイアログも同じように動作します。次のスクリプトは名前を尋ねてあいさつします。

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

「キャンセル」をタップすると、Python では `None`、Node.js では `null` が返ります。これはエラーではありません。

## うまくいかないとき

呼び出しに失敗すると、理由を示すコード付きのエラーが発生します。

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

よくあるコードは `permission-denied`（権限を拒否した場合。「設定」›「アプリ」›「Cove」で変更できます）と `needs-foreground`（画面に何かを表示するメソッドのため、Cove を開いている必要があります）です。すべてのコードのわかりやすい説明と対処法は、[トラブルシューティング](troubleshooting.md)をご覧ください。

## すぐに実行できるサンプル

Cove には SDK の各機能に対応した短いサンプルスクリプトが付属しています。Cove で **File › Open Examples** を選ぶ（または Cove のアイコンを長押しして **Examples & Courses** を選ぶ）と開く `cove-sdk` フォルダからファイルを開き、▶ を押してみてください。[サンプル一覧](examples.md)では、各サンプルの動作と必要になる権限を確認できます。

- `hello_device.py`: 上記のスクリプトを 1 つにまとめたもの。デバイス情報、触覚フィードバック、音声読み上げを実行します。
- `dialogs.py`: テキストフィールド、リスト、日付、アラート、バナーを表示します。
- `notifications.py`: ボタン付きの通知を送信し、タップするとスクリプトを再度実行します。
- `device_status.sh`: `cove call` と `jq` を使って同じことを Bash から行います。

各サンプルは、デバイスに機能がない場合（シミュレータにカメラがない場合など）も短いメッセージで処理するため、すべてそのまま実行できます。

## 次のステップ

- ホーム画面ウィジェットを作る: [水分補給ウィジェット](guides/water-widget.md)
- 毎朝その日の予定を取得する: [朝の予定表](guides/morning-agenda.md)
- ショートカットや Siri からスクリプトを実行する: [ショートカット](guides/shortcuts.md)
- Mac と同じコードで Apple のオンデバイスモデルとやり取りする: [Apple の Python パッケージ（apple_fm_sdk）](apple-foundation-models.md)
- AI アシスタントにスクリプトを書いてもらう: コマンドパレットから **Cove SDK: Add Instructions for AI to This Project** を実行するか、[AI アシスタントと使う](ai-assistants.md)をご覧ください。
- Cove からこのドキュメントを開く: コマンドパレットまたはヘルプメニューから **Cove SDK: Open Documentation** を実行します。オンライン時はお使いの言語のウェブサイトを、オフライン時は Cove に内蔵された英語版を開きます。
- すべてのメソッドを確認する: [リファレンス](reference/index.md)

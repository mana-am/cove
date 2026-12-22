# Cove SDK

数行のコードで、iPhone や iPad にさまざまなことをさせられます。毎朝のリマインダー、ボタン付きのウィジェット、写真の中のテキスト読み取りなど。Cove SDK は Cove に組み込まれているため、インストールは不要で、オフラインでも動作し、Python、Node、ターミナルのどれでも同じように使えます。

## 作れるもの

どれもそのままコピーして使える短いレシピで、スクリプト全体が載っています。

- **[ボタン付きウィジェット](guides/water-widget.md)**: Cove を開かずに、ホーム画面から飲んだ水のグラス数をカウントします。
- **[1つの通知で今日の予定を確認](guides/morning-agenda.md)**: カレンダーから今日のイベントを毎朝通知します。
- **[写真からテキストを抽出](guides/photo-ocr.md)**: 写真を選んで、写っているテキストをコピーします。
- **[コピーした内容を要約](guides/summarize-clipboard.md)**: Apple のオンデバイス AI を無料で、プライバシーを守りながら使います。
- **[Web ページを保存](guides/save-web-page.md)**: 記事をきれいな Markdown として保存します。
- **[Safari と共有シート](guides/safari-and-share.md)**: Safari でユーザースクリプトを実行したり、ページ、テキスト、写真を Cove に送ったりします。
- **[ショートカットや Siri から実行](guides/shortcuts.md)**: 入力を渡して結果を受け取ります。
- **[現在地と天気](guides/location-weather.md)**: 現在の住所、天気予報、近くのカフェを調べます。
- **[すぐに使えるサンプル](examples.md)**: デバイスに最初から入っています。開いて「実行」を押すだけです。

## 最初のスクリプト

1分もかかりません。Cove を開いて `hello.py`（Node の場合は `hello.mjs`）という新しいファイルを作成し、以下を貼り付けてください。

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
```

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
```

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
```

エディタ右上の ▶（実行）を押します。初回のみ、Cove が通知を送信してよいか iOS が尋ねてくるので「許可」をタップしてください。通知が表示され、デバイスが挨拶を読み上げます。

SDK の呼び出しはこれだけです。`notify` のような名前と、タイトルなどのいくつかの値を指定します。[はじめに](getting-started.md)では、さらに一歩進んで、質問と回答をやり取りする方法を紹介します。

## できること

- 通知、ホーム画面ウィジェット、ライブアクティビティ、Spotlight 検索。
- カレンダー、リマインダー、連絡先、現在地、マップ、アラームとタイマー、天気、ヘルスケア。
- 写真とカメラ、テキストや QR コードの読み取り、音声の読み上げと聞き取り、サウンドの再生と録音。
- クリップボード、パスワードや鍵を扱うキーチェーン、ファイルピッカー、iCloud Drive。
- 画面上へのアラート、リスト、日付ピッカー、ファイルプレビュー、Web ページの表示。
- ショートカットと Siri、スクリプトを実行するリンク、Apple のオンデバイス AI と翻訳。

すべてお使いのデバイス上で実行されます。Cove は間にサーバーを挟まないため、ご自身のスクリプトがどこかに送信しない限り、カレンダー、写真、現在地が iPhone や iPad の外に出ることはありません。

## よく出てくる用語

- **メソッド（Method）**: `pim.calendar.getEvents`（カレンダーのイベントを読み取る）のように、SDK が実行できる1つの機能です。最後のドットより前の部分はグループを表します（`pim` は個人データ、`media` は写真や音声など）。
- **パラメータ（Parameter）**: 通知の `title` のように、メソッドに渡す値です。
- **アクセス許可（Permission）**: Cove がカレンダー、写真、現在地などのプライバシーに関わる情報を使う前に、iOS が一度だけ確認を求めます。回答は後から「設定」›「アプリ」›「Cove」で変更できます。
- **JSON**: `{"title": "Hi"}` のように、データをテキストとしてシンプルに記述する方法です。ターミナルではパラメータや結果のやり取りに使います。
- **Promise と await**: Node では、呼び出しの返り値として Promise（「結果は少し後で返ってきます」という意味）が返ります。結果が返るのを待つには、呼び出しの前に `await` を書きます。

## 次のステップ

- [はじめに](getting-started.md): Python、Node、ターミナルでの最初のスクリプトを順を追って解説します。
- [サンプル](examples.md): すぐに使えるスクリプトの一覧、それぞれの動作と開き方です。
- [困ったときは](troubleshooting.md): すべてのエラーをわかりやすい言葉で解説し、対処法をまとめています。
- [AI アシスタントと一緒に使う](ai-assistants.md): ChatGPT、Claude、Codex、Cursor に Cove スクリプトを書いてもらう方法です。
- [基本概念](concepts.md): 呼び出し、アクセス許可、バックグラウンド動作、ファイルの仕組みです。
- [Scriptable からの移行](from-scriptable.md): Scriptable の各 API に対応する Cove での書き方です。
- [Pythonista からの移行](from-pythonista.md): Cove における Pythonista のモジュールの対応状況です。
- [Apple の Python パッケージ（apple_fm_sdk）](apple-foundation-models.md): Cove に組み込まれている Apple 公式のオンデバイスモデル用パッケージです。Mac と同じコードで会話、ストリーミング、ツールが利用できます。
- [リファレンス](reference/index.md): すべてのメソッドについて、Python、Node、ターミナルでの使い方と例を掲載しています。

Cove からこのドキュメントを開くには、ヘルプメニューまたはコマンドパレット（Cove のすべてのコマンドを検索できる一覧。キーボードでは ⇧⌘P）から **Cove SDK: Open Documentation** を実行してください。この Web サイトがあなたの言語で開きます。オフライン時用に英語版も Cove に内蔵されています。

# 写真の文字をコピーする

`media.photoPicker.pickSingle` で写真を選び、`media.scan.text` でデバイス上で文字を読み取ります。10行ほどのスクリプトで、本のページや看板、レシートの写真から文字をコピーできます。

## 作るもの

スクリプトを実行して写真を選ぶと、読み取った文字が出力され、クリップボードにコピーされます。

## 用意するもの

- iPhone または iPad で Cove を開いておきます。写真を選ぶ画面を表示するためです。
- 権限の許可は不要です。システムの写真選択画面から共有されるのは選んだ写真だけです。文字はデバイス上で読み取るので、ネット接続も不要です。

<a id="in-python"></a>

## Python のスクリプト

`Scripts/photo_text.py` として保存します。

```python
import sys

import cove

photo = cove.media.photo_picker.pick_single(type="image")
if photo is None:
    sys.exit("No photo picked.")

result = cove.media.scan.text(path=photo["path"])
if not result["text"]:
    sys.exit("No text found in the photo.")

print(result["text"])
cove.copy(text=result["text"])
cove.ui.toast(text=f"Copied {len(result['lines'])} lines", style="success")
```

- `pick_single` は写真を `~/Cove SDK/Photos` にコピーし、`{path, type, width, height, ...}` を返します。キャンセルすると `None` を返します。
- `scan.text` は `{text, lines}` を返します。各行には `text`、`confidence`（0〜1）、画像の左上を基準に位置を比率で表した `box` が含まれます。
- 写真によく使われる HEIC にも対応しています。`scan.text` は HEIC、JPEG、PNG を読み取れます。

<a id="in-node"></a>

## Node のスクリプト

`Scripts/photo-text.mjs` として保存します。

```js
import { data, media, ui } from 'cove';

const photo = await media.photoPicker.pickSingle({ type: 'image' });
if (!photo) {
  console.error('No photo picked.');
  process.exit(1);
}

const result = await media.scan.text({ path: photo.path });
if (!result.text) {
  console.error('No text found in the photo.');
  process.exit(1);
}

console.log(result.text);
await data.clipboard.write({ text: result.text });
await ui.toast({ text: `Copied ${result.lines.length} lines`, style: 'success' });
```

## 実行する

スクリプトをエディタで開いて「実行」をタップするか、ターミナルで次のように入力します。

```sh
python3 Scripts/photo_text.py
```

Cove フォルダにある画像なら、ターミナルから直接読み取ることもできます。

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

パスには絶対パスか、Cove フォルダ（「ファイル」アプリの「このiPhone内」›「Cove」）からの相対パスを指定します。

## 認識精度を上げる

- 言語が分かっている場合は、`languages=["en-US", "zh-Hans"]` のように優先順に指定します。既定では自動検出されます。
- 大きくはっきりした文字には `level="fast"` が高速です。小さな印字には既定の `accurate` が適しています。
- 認識の信頼度が高い行だけを残すには、`[l["text"] for l in result["lines"] if l["confidence"] > 0.5]` を使います。

## 画像を取得するほかの方法

- 複数の写真を一度に選ぶには、`cove.media.photo_picker.pick(limit=0)` を使います。写真のリストが返ります（0は上限なし）。
- 新しく撮影するには、`cove.media.camera.take_photo()` を使います。初回にカメラへのアクセスを求められます。
- 書類をスキャンするには、`cove.media.scan.document()` を使います。システムの書類スキャナが開き、各ページの傾きを補正して画像のパスをページ順に返します。各パスを `scan.text` に渡します。
- 最新のスクリーンショットを取得するには、`cove.media.photo_library.get_latest(limit=1)` を使います。選択画面を開かずに最新の写真やスクリーンショットを取得できます。写真ライブラリ全体へのアクセスが必要で、初回にシステムが確認します。
- QRコードやバーコードは、`cove.media.scan.barcode_in_image(path=...)` で画像から読み取れます。

## うまくいかないとき

- `needs-foreground`：写真の選択には Cove を画面に表示する必要があります。バックグラウンドで動くショートカットではファイルを渡し、ウインドウが不要な `scan.text` だけを呼び出します。
- `invalid-input`：パスがファイルを指していません。絶対パスか、Cove フォルダからの相対パスを指定します。
- `permission-denied`：カメラ、書類スキャナ、`photo_library.get_latest` のいずれかでアクセスがオフになっています。「設定」›「アプリ」›「Cove」でオンにします。

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## 次に試すこと

- Cove のサンプルにある `cove-sdk` フォルダの `photo_text.py` はそのまま実行できます。同じフォルダの `camera_and_photos.py` は、写真の撮影や「写真」アプリへの画像の保存、最新のスクリーンショットの取得を行います。
- 読み取った文字を要約または翻訳するには、[クリップボードのテキストを要約する](summarize-clipboard.md)と [ai.translate.translate](../reference/ai.md#ai.translate.translate) を参照してください。
- 結果をリマインダーとして保存するには、[pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder) を使います。
- スキャン用メソッドの一覧は [media リファレンス](../reference/media.md#media.scan.text)を参照してください。

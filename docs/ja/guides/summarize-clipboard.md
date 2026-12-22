# オンデバイスモデルでクリップボードのテキストを要約する

`ai.local.generate` は Apple のオンデバイスモデルでプロンプトに応答します。コピーした文章の読み取りから、要約、クリップボードへの書き戻しまで、すべてデバイス上でオフラインで行えます。

## 作るもの

記事や長いメッセージをコピーしてスクリプトを実行すると、3文の要約がアラートに表示されます。「Copy」をタップすると、クリップボードの内容が要約に置き換わります。

## 用意するもの

- iOS または iPadOS 26 以降で、Apple Intelligence に対応するデバイス。「設定」で Apple Intelligence をオンにしておきます。
- Cove を画面に表示しておきます。クリップボードの読み取りとアラートの表示に必要です。
- ネット接続も API キーも不要です。データはデバイスの外に出ません。

小規模なモデルで、与えた文章の要約、書き換え、情報の抽出に向いています。文章に含まれない事実を答える用途には向いていません。

## モデルが利用できるか確認する

```python
import cove

print(cove.ai.local.get_status())
```

利用できるときは `available` が true になります。利用できない理由は `reason` に入り、`os`（OS のバージョンが26未満）や `device` が返ります。`detail` には `appleIntelligenceNotEnabled` や `modelNotReady`（ダウンロード中）などの詳細が入り、`message` には画面に表示できる文章が入ります。

<a id="in-python"></a>

## Python のスクリプト

`Scripts/summarize.py` として保存します。

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` と `cove.copy()` は、それぞれ `cove.data.clipboard.read()` と `cove.data.clipboard.write()` の短縮名です。
- `ui.alert` はタップされたボタンのインデックスを返します。0は「Copy」です。ボタンを選ばずにアラートを閉じると `None` を返します。
- テキストは先頭12,000文字に切り詰めます。モデルが一度に読める量には上限があり、長すぎるテキストはエラーになります。

<a id="in-node"></a>

## Node のスクリプト

`Scripts/summarize.mjs` として保存します。

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## 実行する

テキストをコピーして Cove に切り替え、「実行」をタップするか、ターミナルで次のように入力します。

```sh
python3 Scripts/summarize.py
```

別のアプリからのペーストを Cove に許可するか、システムが確認することがあります。「ペーストを許可」をタップします。

## 構造化された結果を受け取る

`ai.local.generate_object`（Node では `ai.local.generateObject`）は、JSON Schema で指定した構造のデータを返します。たとえば、メッセージからやるべきことを取り出せます。

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

結果は常に指定した構造になります。各プロパティの `description` で、モデルに何を返すかを伝えます。

## うまくいかないとき

- `capability-unavailable`：この環境ではモデルを利用できません。`ai.local.getStatus()` で理由を確認できます。
- `needs-foreground`：クリップボードの読み取りとアラートの表示には Cove が画面上にある必要があります。ウィジェットのボタンやバックグラウンドのショートカットで使う場合は、テキストをショートカットの入力として渡し、要約を通知で送ります。
- `invalid-input`：プロンプトと回答がモデルの上限を超えているか、テキストの言語が未対応です。対応言語は `status["languages"]` で確認できます。

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## 次に試すこと

- Cove のサンプルにある `cove-sdk` フォルダには、そのまま実行できる `web_summary.mjs`（Web ページの要約、またはモデルを利用できない理由の表示）と `clipboard.mjs`（コピーした文章の整形）があります。
- 要約をオフラインで翻訳するには、[ai.translate.translate](../reference/ai.md#ai.translate.translate) を使います。
- 要約を読み上げるには、`cove.speak(text=summary)` を使います。
- Web ページの要約については、[Web ページを Markdown として保存する](save-web-page.md)を参照してください。

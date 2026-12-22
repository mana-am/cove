# AppleのPythonパッケージ（apple_fm_sdk）

`apple_fm_sdk`は、Apple Intelligenceを支えるオンデバイスモデル向けのApple公式Pythonパッケージです。Macでは`pip install apple-fm-sdk`でインストールしますが、iPhoneとiPadで動作するのはCoveだけです。あらかじめ組み込まれているため、何もインストールせずに`import apple_fm_sdk`が使え、Macで書いたスクリプトをCoveでそのまま実行できます。

これは[`cove.ai.local`](reference/ai.md#ai.local.generate)と同じモデルを使っています。ちょっとした質問を1つするだけなら、`cove.ai.local.generate`の方が短く書け、Python、Node、ターミナルのすべてで動作します。会話の継続、生成途中の逐次表示、モデルが呼び出せるツール、型付きの回答、Macと共有するコードには`apple_fm_sdk`を使ってください。

## 必要なもの

- Apple Intelligenceに対応したiPhoneまたはiPad（iOS 26以降）。
- 「設定」›「Apple IntelligenceとSiri」でApple Intelligenceがオンになっており、モデルがダウンロード済みであること（オンにするとダウンロードが始まります）。
- 実機であること。シミュレータにはモデルが含まれていません。
- `token_count`にはiOS 26.4以降が必要です。

権限の許可は不要です。すべてデバイス上で、オフラインかつ無料で動作します。

Coveには2つのPythonがあり、どちらにもこのパッケージが入っています。コードはどちらでも同じです：

- ターミナルの`python3`とエディタの実行ボタンは、Cove Python（アプリ内のCPython 3.14）を使用します。Appleのパッケージがそのまま入っています。
- `python3-linux`はCoveのLinux内にあるDebianのPythonです。同じ名前、引数、結果、エラーを備えたCove版のパッケージが入っています。いくつか異なる点があります。[Macとの違い](#differences-from-the-mac)をご覧ください。

## 質問と回答

```python
import asyncio
import apple_fm_sdk as fm


async def main():
    model = fm.SystemLanguageModel()
    available, reason = model.is_available()
    if not available:
        print("The on-device model is not available here:", reason)
        return

    session = fm.LanguageModelSession(instructions="Answer in one or two short sentences.")
    print(await session.respond("What is a haiku?"))


asyncio.run(main())
```

Appleのパッケージと同様に、`respond`、`stream_response`、およびツールの`call`は`async`です。`asyncio.run`で実行してください。

モデルの出力方法を変更するには、オプションを渡します：

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)`でユースケース（`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`）や緩やかなガードレール（`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`）を選択できます。そのモデルを`fm.LanguageModelSession(model=model)`でセッションに渡します。

## 生成しながら回答を表示する

`stream_response`はモデルが生成している最中の回答を返します。返される各値は新しい部分だけではなく、それまでの回答全体です：

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

ストリーミングではテキストのみが返されます。停止するにはCtrl+Cを押します。アプリ側のモデルも停止します。

## @generableによる型付きの回答

回答をクラスとして記述すると、モデルがその内容を埋めてくれます。`fm.guide`で各フィールドの説明や値の範囲を指定します：

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide`は`anyOf`、`constant`、`count`、`element`、`max_items`、`maximum`、`min_items`、`minimum`、`regex`も受け取ります。クラスを使わない場合は、`schema=`（`fm.GenerationSchema`）または`json_schema=`（辞書）を渡します。その場合は`fm.GeneratedContent`が返されるので、`content.value(str, for_property="name")`のようにフィールドを読み取ります。

## モデルが呼び出せるツール

ツールは、モデルが回答中に知り得ない情報を取得するために呼び出す、スクリプト内の関数です：

```python
@fm.generable("Which city")
class CityArguments:
    city: str = fm.guide("The city's name")


class LocalTime(fm.Tool):
    name = "local_time"
    description = "The current time in a city"

    @property
    def arguments_schema(self) -> fm.GenerationSchema:
        return CityArguments.generation_schema()

    async def call(self, args: fm.GeneratedContent) -> str:
        city = args.value(str, for_property="city")
        times = {"tokyo": "21:30", "paris": "13:30"}
        return f"It is {times.get(city.lower(), '12:00')} in {city}."


session = fm.LanguageModelSession(tools=[LocalTime()])
print(await session.respond("What time is it in Tokyo right now?"))
```

`call`が例外を発生させた場合、モデルには「Tool error: 」とメッセージが渡され、処理が続行されます。

## 会話

セッションはこれまでのやり取りを記憶しているため、前の質問を踏まえて次の質問ができます：

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

1つのセッションが一度に処理できるリクエストは1つだけです。2つ目のリクエストは1つ目が終わるまで待機します。会話ごとにセッションを分けて使ってください。

## 会話を保存して後から続ける

`session.transcript`には会話全体が保持されています。JSONとして保存し、後からそれを読み込んで新しいセッションを始められます：

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Macで保存したトランスクリプトもそのまま使え、逆も可能です。

## 全体のサンプル

Coveにはすぐに実行できるサンプルスクリプトが付属しています。**ファイル › サンプルを開く**を選び、`cove-sdk`フォルダ内の`apple_foundation_models.py`を開いてください。質問、回答のストリーミング、型付きの回答の作成、ツールの呼び出し、会話の保存を一通り行います。[サンプル](examples.md)をご覧ください。

## Macとの違い

| | `python3`（Cove Python） | `python3-linux` | Mac |
| --- | --- | --- | --- |
| インストール | 組み込み済み | 組み込み済み。`pip install apple-fm-sdk`はインストール済みと表示 | `pip install apple-fm-sdk`でAppleのSwiftライブラリをビルド |
| 画像（`fm.ImageAttachment`） | iOS 27で動作 | `python3`を使うよう案内する`fm.ImagePromptError`（`NotImplementedError`でもある）を送出 | macOS 27で動作 |
| `model.variant` | iOS 27で利用可 | 常に`None` | Appleのドキュメント通り |
| `token_count` | iOS 26.4以降 | iOS 26.4以降 | Appleのドキュメント通り |
| その他すべて | 動作する | 動作する | 動作する |

「その他すべて」には、`is_available`、`context_size`、`token_count`を備えた`SystemLanguageModel`、`respond`（テキスト、`generating=`、`schema=`、`json_schema=`、`options=`）と`stream_response`を備えた`LanguageModelSession`、トランスクリプト、ツール、`@fm.generable`と`fm.guide`、およびすべてのエラークラスが含まれます。Coveで対応できない処理は、その旨を示すエラーを送出します。動くふりをすることはありません。

`python3-linux`では、10分間使われていないセッションはアプリによって閉じられ、同時に開けるセッションは最大16個までです。Coveの外部でCove版をインポートすると`ImportError`が発生し、Macでは`pip install apple-fm-sdk`を実行するよう案内されます。

## エラー

どちらのPythonでも、エラーはAppleのものと同じです。すべて`fm.FoundationModelsError`であり、モデルが回答中に発生したエラーは`fm.GenerationError`でもあります：

```python
try:
    print(await session.respond("Summarize this chapter: ..."))
except fm.ExceededContextWindowSizeError:
    print("The conversation is too long. Start a new session.")
except fm.GuardrailViolationError:
    print("The model will not answer this.")
except fm.FoundationModelsError as error:
    print("The model failed:", error)
```

その他のエラー：`fm.AssetsUnavailableError`、`fm.RateLimitedError`、`fm.ConcurrentRequestsError`、`fm.RefusalError`、`fm.UnsupportedLanguageOrLocaleError`、`fm.UnsupportedGuideError`、`fm.DecodingFailureError`、`fm.InvalidGenerationSchemaError`。

1つのセッションは`model.context_size`トークンまで保持できます。`await model.token_count(prompt)`でプロンプトが消費するトークン数を確認できます。`instructions=`、スキーマ、ツール一覧、トランスクリプトのトークン数も数えられます。

## Nodeやターミナルから使う

`apple_fm_sdk`はPython専用です。Nodeと`cove call`では、Cove版の基盤となっているセッションメソッドから同じ機能を利用できます：[ai.local.session.create](reference/ai.md#ai.local.session.create)、[respond](reference/ai.md#ai.local.session.respond)、[next](reference/ai.md#ai.local.session.next)、[toolResult](reference/ai.md#ai.local.session.toolResult)、[cancel](reference/ai.md#ai.local.session.cancel)、[getTranscript](reference/ai.md#ai.local.session.getTranscript)、[close](reference/ai.md#ai.local.session.close)、およびトークン数確認用の[ai.local.countTokens](reference/ai.md#ai.local.countTokens)です。[ai.local.getStatus](reference/ai.md#ai.local.getStatus)では`contextSize`も取得できます。

```js
import { ai } from 'cove';

const { id } = await ai.local.session.create({ instructions: 'Answer in one sentence.' });
const { requestId } = await ai.local.session.respond({ id, prompt: 'What is a haiku?' });
let event;
do {
  event = await ai.local.session.next({ id, requestId });
} while (event?.type !== 'done');
console.log(event.content);
await ai.local.session.close({ id });
```

質問を1つするだけなら、[ai.local.generate](reference/ai.md#ai.local.generate)の方がシンプルです。

## うまくいかないとき

- **`is_available()`が`(False, reason)`を返す。** `APPLE_INTELLIGENCE_NOT_ENABLED`：「設定」›「Apple IntelligenceとSiri」でApple Intelligenceをオンにしてください。`MODEL_NOT_READY`：モデルをまだダウンロード中です。デバイスをWi-Fiと電源に接続したままにして、後でもう一度お試しください。`DEVICE_NOT_ELIGIBLE`：このデバイスではモデルを実行できないか、iOSが26より古いバージョンです。
- **シミュレータで動かしている。** シミュレータにはモデルがありません。iPhoneまたはiPadの実機をお使いください。
- **`token_count`が失敗する。** iOS 26.4以降が必要です。iOSをアップデートしてください。
- **`python3-linux`で`ImagePromptError`が出る。** iOS 27で画像を扱える`python3`を使ってスクリプトを実行してください。
- **Macで`ImportError`が出る。** Cove版はCove内でのみ動作します。Macでは`pip install apple-fm-sdk`を実行してAppleのパッケージを取得してください。

その他のエラーの分かりやすい解説はこちら：[うまくいかないとき](troubleshooting.md)。

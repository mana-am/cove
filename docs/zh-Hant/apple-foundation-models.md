# Apple 的 Python 套件（apple_fm_sdk）

`apple_fm_sdk` 是 Apple 官方為其裝置端模型（也就是 Apple Intelligence 背後的模型）推出的 Python 套件。在 Mac 上，你需要透過 `pip install apple-fm-sdk` 安裝它。Cove 是 iPhone 與 iPad 上唯一能執行此套件的地方。它已內建於 App 中，因此無須安裝任何項目即可直接使用 `import apple_fm_sdk`，你在 Mac 上寫的指令碼也能在 Cove 中原封不動地執行。

它使用與 [`cove.ai.local`](reference/ai.md#ai.local.generate) 相同的模型。若只是想快速詢問單一問題，`cove.ai.local.generate` 會更簡短，且在 Python、Node 與終端機中皆可使用。若需要進行對話、即時顯示生成中的回答、讓模型呼叫工具、取得指定型別的回答，或是與 Mac 共用程式碼，請使用 `apple_fm_sdk`。

## 系統需求

- iOS 26 或以上版本，且須在支援 Apple Intelligence 的 iPhone 或 iPad 上執行。
- 已在「設定」›「Apple Intelligence 與 Siri」中開啟 Apple Intelligence，並完成模型下載（開啟時即會開始下載）。
- 實體裝置。模擬器並未包含此模型。
- `token_count` 需要 iOS 26.4 或以上版本。

無須要求任何權限。所有運算皆在裝置端離線執行，且完全免費。

Cove 內建了兩個 Python 環境，兩者皆包含此套件，你的程式碼在兩者中皆可通用：

- 終端機中的 `python3` 與編輯器的「執行」按鈕會使用 Cove Python（App 內建的 CPython 3.14），其中包含未經修改的 Apple 原生套件。
- `python3-linux` 是 Cove 的 Linux 環境中 Debian 所提供的 Python，其中包含 Cove 的套件版本，具有相同的名稱、引數、回傳結果與錯誤。部分細節有所差異，請參閱[與 Mac 版的差異](#differences-from-the-mac)。

## 問答範例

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

與 Apple 的套件相同，`respond`、`stream_response` 以及工具的 `call` 皆為 `async` 非同步函式，請使用 `asyncio.run` 來執行它們。

若要調整模型的生成方式，可傳入選項：

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` 可用來指定使用情境（`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`）或較寬鬆的安全防護（`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`）。接著透過 `fm.LanguageModelSession(model=model)` 將模型傳入工作階段即可。

## 即時顯示生成中的回答

`stream_response` 會在模型撰寫回答的同時即時回傳內容。每次回傳的值都是截至目前為止的完整回答，而不僅是新增的部分：

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

串流僅提供純文字。按下 Ctrl+C 即可停止：App 內的模型也會隨之停止。

## 使用 @generable 取得指定型別的回答

將回答描述為一個類別，模型便會填入對應內容。`fm.guide` 用於說明每個欄位的意義並限制其數值範圍：

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` 亦支援 `anyOf`、`constant`、`count`、`element`、`max_items`、`maximum`、`min_items`、`minimum` 與 `regex`。若不使用類別，也可傳入 `schema=`（`fm.GenerationSchema`）或 `json_schema=`（dict）。此時你會收到一個 `fm.GeneratedContent`，並可透過 `content.value(str, for_property="name")` 讀取欄位值。

## 模型可呼叫的工具

工具是你指令碼中的函式，當模型在回答過程中遇到無法得知的資訊時，便可呼叫該工具：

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

若 `call` 拋出例外狀況，模型會收到「Tool error: 」加上錯誤訊息，並繼續進行後續處理。

## 進行對話

工作階段會記住先前的對話內容，因此下一個問題可以延續上一個問題的脈絡：

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

每個工作階段一次僅能處理一個請求。第二個請求會等待第一個請求完成後才執行。請為每段獨立對話使用各自的工作階段。

## 儲存對話並於稍後繼續

`session.transcript` 保存了完整的對話紀錄。將其儲存為 JSON，稍後即可從中啟動新的工作階段：

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

在 Mac 上儲存的對話紀錄同樣適用，反之亦然。

## 完整範例

Cove 內建了此範例的可執行指令碼：請選擇 **File › Open Examples**，開啟 `cove-sdk` 資料夾後選擇 `apple_foundation_models.py`。它會示範提問、串流回答、產生指定型別的回答、呼叫工具以及儲存對話。詳情請參閱[範例](examples.md)。

## 與 Mac 版的差異

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| 安裝 | 內建 | 內建。執行 `pip install apple-fm-sdk` 會顯示已安裝 | 執行 `pip install apple-fm-sdk`，將建置 Apple 的 Swift 函式庫 |
| 圖片（`fm.ImageAttachment`） | 支援 iOS 27 | 拋出 `fm.ImagePromptError`（亦為 `NotImplementedError`），提示改用 `python3` | 支援 macOS 27 |
| `model.variant` | 支援 iOS 27 | 固定為 `None` | 同 Apple 官方文件 |
| `token_count` | iOS 26.4 或以上版本 | iOS 26.4 或以上版本 | 同 Apple 官方文件 |
| 其他所有功能 | 正常運作 | 正常運作 | 正常運作 |

「其他所有功能」包含：具備 `is_available`、`context_size` 與 `token_count` 的 `SystemLanguageModel`；具備 `respond`（純文字、`generating=`、`schema=`、`json_schema=`、`options=`）與 `stream_response` 的 `LanguageModelSession`；對話紀錄（transcripts）；工具（tools）；`@fm.generable` 與 `fm.guide`；以及所有錯誤類別。若遇到 Cove 無法支援的功能，系統會明確拋出錯誤說明，絕不會假裝運作。

在 `python3-linux` 中，App 會關閉閒置超過 10 分鐘的工作階段，且同時最多只能開啟 16 個工作階段。若在 Cove 以外的環境匯入 Cove 的套件版本，將會拋出 `ImportError`，並提示在 Mac 上執行 `pip install apple-fm-sdk`。

## 錯誤處理

兩個 Python 環境中的錯誤類別皆與 Apple 一致。所有錯誤皆繼承自 `fm.FoundationModelsError`；模型回答過程中發生的錯誤則同時屬於 `fm.GenerationError`：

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

其他錯誤類別包含：`fm.AssetsUnavailableError`、`fm.RateLimitedError`、`fm.ConcurrentRequestsError`、`fm.RefusalError`、`fm.UnsupportedLanguageOrLocaleError`、`fm.UnsupportedGuideError`、`fm.DecodingFailureError` 與 `fm.InvalidGenerationSchemaError`。

每個工作階段可容納 `model.context_size` 個 token。`await model.token_count(prompt)` 可計算提示詞所佔用的 token 數量，同時也支援計算 `instructions=`、schema、工具列表或對話紀錄的 token 數。

## 從 Node 與終端機使用

`apple_fm_sdk` 僅支援 Python。Node 與 `cove call` 則可透過 Cove 套件底層所採用的工作階段方法來使用相同功能：[ai.local.session.create](reference/ai.md#ai.local.session.create)、[respond](reference/ai.md#ai.local.session.respond)、[next](reference/ai.md#ai.local.session.next)、[toolResult](reference/ai.md#ai.local.session.toolResult)、[cancel](reference/ai.md#ai.local.session.cancel)、[getTranscript](reference/ai.md#ai.local.session.getTranscript) 與 [close](reference/ai.md#ai.local.session.close)，並可搭配 [ai.local.countTokens](reference/ai.md#ai.local.countTokens) 計算 token 數。[ai.local.getStatus](reference/ai.md#ai.local.getStatus) 亦會回傳 `contextSize`。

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

若只需詢問單一問題，使用 [ai.local.generate](reference/ai.md#ai.local.generate) 會更簡單。

## 疑難排解

- **`is_available()` 回傳 `(False, reason)`。** `APPLE_INTELLIGENCE_NOT_ENABLED`：請在「設定」›「Apple Intelligence 與 Siri」中開啟 Apple Intelligence。`MODEL_NOT_READY`：模型仍在下載中，請將裝置連接 Wi-Fi 與電源，稍後再試。`DEVICE_NOT_ELIGIBLE`：此裝置不支援執行該模型，或 iOS 版本低於 26。
- **在模擬器中執行。** 模擬器不包含此模型，請改用實體 iPhone 或 iPad。
- **`token_count` 失敗。** 此功能需要 iOS 26.4 或以上版本，請更新 iOS。
- **在 `python3-linux` 中出現 `ImagePromptError`。** 請改用 `python3` 執行指令碼，其在 iOS 27 上支援圖片輸入。
- **在 Mac 上出現 `ImportError`。** Cove 的套件版本僅限於 Cove 內使用。在 Mac 上請執行 `pip install apple-fm-sdk` 以安裝 Apple 的官方套件。

更多常見問題的簡明說明，請參閱[疑難排解](troubleshooting.md)。

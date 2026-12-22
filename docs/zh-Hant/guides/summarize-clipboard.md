# 用裝置端模型摘要剪貼板上的文字

`ai.local.generate` 會用 Apple 的裝置端模型回答提示。指令碼可以讀取你複製的文字、產生摘要，再把摘要複製回剪貼板。整個過程都在裝置上離線完成。

## 完成後的效果

複製一篇文章或一則長訊息，再執行指令碼，提示框就會顯示三句摘要。點一下「複製」，摘要就會取代剪貼板上的內容。

## 你需要準備什麼

- 使用 iOS 或 iPadOS 26 或以上版本，且裝置支援 Apple Intelligence。請在「設定」中開啟 Apple Intelligence。
- 讓 Cove 顯示在螢幕上，這樣才能讀取剪貼板並顯示提示框。
- 無須網路或 API 金鑰。所有資料都留在裝置上。

這是個小型模型，擅長摘要、改寫和擷取細節。需要依賴背景知識回答的問題超出它的專長。

## 確認模型是否可用

```python
import cove

print(cove.ai.local.get_status())
```

模型可用時，`available` 為 true。無法使用時，`reason` 會說明原因，可能是 `os`（系統版本低於 26）或 `device`。`detail` 提供更詳細的資訊，例如 `appleIntelligenceNotEnabled` 或 `modelNotReady`（仍在下載）。`message` 是可以顯示給使用者看的訊息。

<a id="in-python"></a>

## Python 指令碼

儲存為 `Scripts/summarize.py`。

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

- `cove.paste()` 和 `cove.copy()` 分別是 `cove.data.clipboard.read()` 和 `cove.data.clipboard.write()` 的簡寫。
- `ui.alert` 會回傳點選按鈕的索引，因此 0 代表「複製」。如果沒有選擇就關閉提示框，會回傳 `None`。
- 文字只會保留前 12,000 個字元。模型一次能讀取的內容有限，文字太長會導致呼叫失敗。

<a id="in-node"></a>

## Node 指令碼

儲存為 `Scripts/summarize.mjs`。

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

## 執行指令碼

複製一段文字，切換到 Cove，然後點一下「執行」，或在終端機輸入以下指令。

```sh
python3 Scripts/summarize.py
```

系統可能會詢問是否允許 Cove 從其他 App 貼上。請點一下「允許貼上」。

## 取得結構化回答

`ai.local.generate_object`（Node 為 `ai.local.generateObject`）會依照 JSON Schema 回傳結構化資料，例如找出訊息中需要採取的行動。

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

回答一律符合指定的結構，模型會參考每個屬性的 `description`。

## 常見問題

- `capability-unavailable`：目前無法使用模型。`ai.local.getStatus()` 會說明原因。
- `needs-foreground`：讀取剪貼板和顯示提示框都需要 Cove 顯示在螢幕上，因此這段指令碼無法透過小工具按鈕或背景捷徑執行。可以把文字當作捷徑的輸入，再以通知傳送摘要。
- `invalid-input`：提示和回答的長度超出模型限制，或文字使用了模型不支援的語言（`status["languages"]` 會列出支援的語言）。

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## 接下來可以做什麼

- Cove 範例的 `cove-sdk` 資料夾中有可直接執行的範例。`web_summary.mjs` 會摘要網頁，或說明模型無法使用的原因。`clipboard.mjs` 則會整理你複製的文字。
- 用 [ai.translate.translate](../reference/ai.md#ai.translate.translate) 離線翻譯摘要。
- 朗讀摘要可用 `cove.speak(text=summary)`。
- 若要摘要網頁，請參閱[將網頁儲存為 Markdown](save-web-page.md)。

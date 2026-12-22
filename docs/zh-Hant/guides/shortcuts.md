# 從「捷徑」和連結執行指令碼

Cove 的「捷徑」動作可以直接執行 Python、Node 或 Shell 指令碼，無須開啟 Cove。`shortcuts.getInput` 和 `shortcuts.setOutput` 可傳入和傳出文字，`shortcuts.run` 可從指令碼呼叫捷徑，`cove://run` 連結則能從任何地方啟動指令碼。

## Cove 在「捷徑」中的動作

| 動作 | 用途 |
| --- | --- |
| **執行 Python 程式碼** | 用 Cove Python 執行你輸入的程式碼，無須開啟 Cove。引數會放在 `sys.argv[1:]`，並回傳程式碼印出的內容。 |
| **執行 Python 指令碼** | 執行 Cove 資料夾中的 `.py` 檔案，例如 `Scripts/report.py`，無須開啟 Cove。引數會放在 `sys.argv[1:]`。 |
| **執行 Shell 指令** | 在 Cove 的 Linux 環境中，從 Cove 的資料夾執行指令，無須開啟 Cove。輸入會成為標準輸入。適用於 Node（`node Scripts/tool.mjs`）、Bash 和其他語言。 |
| **在 Cove 中執行指令** | 開啟 Cove，在新的終端機中執行指令並顯示輸出。 |

這些動作都可搭配個人自動化操作和 Siri 使用。前三個動作可以開啟「失敗時停止」，讓捷徑在指令碼因錯誤而結束時停止。

## 輸入與輸出

`shortcuts.getInput()` 會回傳捷徑這次傳入的文字，也就是 **執行 Shell 指令** 動作的「輸入」。如果這次執行並非由「捷徑」啟動，會回傳 `None`（Node 為 `null`）。使用 Python 動作時，請將文字放在「引數」中，再讀取 `sys.argv`。

`shortcuts.setOutput` 可指定動作的回傳值，取代指令碼印出的全部內容。文字會原樣回傳，列表和物件則會轉成 JSON 文字。如果這次執行並非由「捷徑」啟動，就會回傳 false。

在 **執行 Shell 指令** 中將指令設為 `python3 Scripts/words.py`，並給一段文字作為輸入，即可執行以下 Python 指令碼。

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

捷徑會收到 `{"words": 12, "characters": 64}`。用「從輸入取得辭典」讀取這些值。

Node 的做法如下，使用指令 `node Scripts/words.mjs`。

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

在 Bash 中，可以使用終端機指令。

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## 無須視窗即可使用的功能

上述動作、小工具按鈕和 x-callback-url 連結都可在 Cove 未開啟時執行指令碼。此時請留意以下事項。

- 可在背景使用的功能包括通知、行事曆、提醒事項、聯絡人、檔案、鑰匙圈、iCloud、`web.evaluate`、裝置端模型和小工具。
- 需要顯示介面或讓 Cove 顯示在螢幕上的方法會發生 `needs-foreground` 錯誤，包括 `ui.*`、選擇器、相機、分享表單、讀取剪貼板、取得目前位置、觸覺回饋和 `shortcuts.run`。
- 只有 Cove 開啟時才會詢問權限。先在 Cove 執行一次指令碼並回應權限提示，再設定自動化操作。
- 背景 App 可用的記憶體較少。系統可能會停止用量較大的指令碼，例如使用大型 NumPy 陣列或 Pandas 表格的指令碼。這類指令碼請用 **在 Cove 中執行指令**。

執行前可以先檢查。`cove.app.capabilities.get()["methods"]["ui.alert"]` 在沒有視窗時會顯示 `{"available": false, "reason": "needs-foreground"}`。

## 從指令碼執行捷徑

`shortcuts.run` 會開啟「捷徑」App，依照完整名稱執行你的捷徑，接著回到 Cove，並以文字回傳捷徑的輸出。Cove 必須顯示在螢幕上。

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

捷徑沒有輸出或被你停止時，會回傳 `None`（`null`）。如果「捷徑」在 `timeout` 秒內未返回（預設 300 秒），就會發生 `timeout` 錯誤。`shortcuts.open(name="Log Water")` 只會顯示捷徑。

## 用連結啟動指令碼

任何 App、網頁或捷徑（透過「打開 URL」動作）都可以啟動 Cove 資料夾中的指令碼。

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` 可以是相對於 Cove 資料夾的路徑，也可以是絕對路徑。支援 Python、Node（`.js`、`.mjs`、`.ts`）、PHP、Ruby 和 Shell 指令碼。
- 每個 `arg` 都會成為一個引數（`sys.argv[1:]`、`process.argv.slice(2)`）。
- `input=` 會加入一段文字，指令碼可從 `cove.context["input"]` 讀取。
- Cove 會開啟並在新的終端機中執行指令碼。第一次會詢問要「執行」、「一律允許」還是「取消」。任何網頁都可以打開這類連結，因此只允許你信任的指令碼以此方式執行。

要在無須開啟終端機的情況下執行指令碼並取得輸出，請使用 x-callback-url 格式。

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

指令碼以狀態碼 0 結束時，Cove 會開啟 `x-success` 並附上 `result=<what it printed>`。其他情況則會開啟 `x-error` 並附上 `errorMessage` 和 `errorCode`。

## 查看指令碼的啟動來源

指令碼可用 `cove.context`（Python）或 `context`（Node）查看啟動來源。手動執行或透過「捷徑」動作執行時，值為 `{}`。在「捷徑」動作中可改用 `shortcuts.getInput()` 取得輸入。

| `source` | 啟動來源 | 其他欄位 |
| --- | --- | --- |
| `link` | `cove://run` 連結 | `url`、`input` |
| `x-callback-url` | `cove://x-callback-url/run` 連結 | `url`、`input` |
| `notification` | 點一下用 `run` 傳送的通知 | `notification`：`{id, action}`（`open` 或按鈕 ID） |
| `widget` | 小工具的按鈕或重新整理指令碼 | `widget`（小工具 ID）、`action`（`button` 或 `refresh`） |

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

啟動資訊會以 JSON 儲存在環境變數 `COVE_CONTEXT`，Shell 指令碼和其他語言也能讀取。

## 常見問題

- 動作沒有回傳結果。指令碼沒有印出內容，也沒有呼叫 `setOutput`。請查看 Cove 的「最近執行」來了解狀況，也可以用同名小工具查看。
- `needs-foreground`：指令碼使用的方法需要 Cove 顯示在螢幕上。請參閱上方的列表。
- `permission-denied`：權限遭拒。請前往「設定」›「App」›「Cove」開啟權限。
- 點連結沒有反應。Cove 的資料夾中沒有 `script` 指定的路徑，或是你點了「取消」。

## 接下來可以做什麼

- Cove 範例的 `cove-sdk` 資料夾中有可直接執行的範例。`shortcuts_io.sh` 示範如何用「執行 Shell 指令」傳入和傳出資料。`run_from_link.py` 示範如何用 `cove://run` 連結和 Spotlight 項目啟動指令碼，以及如何查看 `cove.context`。
- [每天早上用一則通知掌握當天行程](morning-agenda.md)示範如何透過自動化操作在每天早上執行。
- [將網頁儲存為 Markdown](save-web-page.md)示範如何透過捷徑從 Safari 的分享選單執行。
- [基本概念](../concepts.md)詳細介紹權限、背景執行和錯誤。

# 概念

本頁說明 Cove SDK 的運作方式：呼叫如何傳遞、可能發生什麼問題、需要哪些權限、哪些功能可在背景執行，以及檔案儲存在哪裡。建議先讀過一次，後續的指南與參考文件都會以此為基礎。

## 呼叫如何運作

每個方法都有一個完整名稱，例如 `pim.calendar.getEvents`。Cove 維護一張包含這些方法的對照表。Python、Node 與終端機都存取同一張表，因此同一個方法在任何環境下的行為都一致。

- **Python**（Cove Python：Cove 終端機中的 `python3`、「執行」按鈕、筆記本、捷徑動作）：`import cove`。呼叫會等待完成後回傳結果。名稱使用底線分隔（`cove.pim.calendar.get_events`），且每個參數都使用具名參數（`start_date="2026-12-15"`）。呼叫等待期間，其他 Python 執行緒仍會繼續運作。
- **Node**（Cove Node：Cove 終端機中的 `node` 與「執行」按鈕）：`import { pim } from 'cove'` 或 `const { pim } = require('cove')`。呼叫會回傳 Promise。名稱使用駝峰式命名（camelCase），參數則以單一物件傳入（`{ startDate: '2026-12-15' }`）。
- **終端機**：`cove call <method> '<json>'` 會以 JSON 格式印出結果，方便搭配 `jq` 使用；當結果為 null（例如取消操作或找不到資料）時不會印出任何內容，因此可用 `[ -z "$answer" ]` 判斷。它適用於任何語言與任何 Linux 程式。呼叫成功時結束代碼為 0，失敗為 1，方法名稱或參數錯誤為 2，按下 Ctrl+C 中斷則為 130。另有兩個簡短指令：`cove notify "Title" "Text"` 與 `cove methods`。

參數與結果皆為 JSON，這是一種以純文字表示資料的簡單格式：包含文字、數字、true 與 false、陣列與物件。日期則採用 ISO 8601 格式文字，例如 `2026-12-15` 或 `2026-12-15T09:30`（不含時區的本地時間）。

最常用的方法在 Python 與 Node 中都有簡短名稱：`cove.notify`、`cove.speak`、`cove.copy` 與 `cove.paste`。

`cove` 模組隨附於 Cove 中，且版本永遠與 App 一致。請勿使用 `pip install` 或 `npm install` 安裝名為 `cove` 的套件；系統仍會優先載入 Cove 內建的模組。如果您的 Cove 版本比模組中某個所需方法更新，請改以名稱呼叫：在 Python 中使用 `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})`，在 Node 中使用 `call('pim.calendar.getEvents', { startDate: '2026-12-15' })`。

此模組僅能在 iPhone 與 iPad 上的 Cove 內運作（`python3`、`python3-linux` 與 Cove 的 `node`）。在電腦上或 Linux 的 `node-linux` 中使用時，會引發 `needs-app` 錯誤。其他 Linux 程式可以使用 `cove call`。

<a id="errors"></a>

## 錯誤

呼叫失敗時，在 Python 中會引發 `cove.CoveError`，在 Node 中則會引發 `CoveError`。在終端機中，`cove call` 會印出 `cove: <code>: <message>`。錯誤物件包含錯誤代碼 `code`、訊息，以及表示稍後重試是否可能成功的 `retryable`。

| 代碼 | 發生原因 | 可重試 |
| --- | --- | --- |
| `permission-denied` | 使用者未允許（系統權限或終端機存取權限）。 | 否 |
| `needs-foreground` | 需要 Cove 開啟於螢幕上，但目前並非如此（例如小工具按鈕、在背景執行的捷徑）。 | 是 |
| `capability-unavailable` | 此裝置或系統不支援該功能：沒有相機、iOS 版本過舊、Apple Intelligence 已關閉、無網路連線。 | 否 |
| `invalid-input` | 缺少必要參數、參數型別錯誤，或傳入了不支援的值。 | 否 |
| `busy` | 目前有其他程式正在使用該資源。 | 是 |
| `timeout` | 執行時間超過該方法允許的上限，Cove 已將其中止。 | 是 |
| `cancelled` | 程式中止了呼叫：按下 Ctrl+C，或程式先行結束。 | 否 |
| `unknown-method` | 此版本的 Cove 沒有這個方法。請更新 Cove，或檢查名稱是否正確。 | 否 |
| `native-error` | iOS 回報了錯誤。錯誤訊息會說明具體原因。 | 否 |
| `needs-app` | 模組在 Cove 外部執行。 | 否 |

關於每種錯誤的簡明處理方式，請參閱[當發生問題時](troubleshooting.md)。

使用者取消操作並不算錯誤。當使用者在對話框中點選「取消」、關閉選擇器或分享表單時，呼叫在 Python 中會回傳 `None`，在 Node 中會回傳 `null`。請務必檢查此情況。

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

## 使用 Ctrl+C 取消

在呼叫等待期間於終端機按下 Ctrl+C，該呼叫也會隨之取消：開啟的對話框會關閉、語音朗讀會停止、網頁會停止載入。在 Python 中會收到常見的 `KeyboardInterrupt`。`cove call` 會以 130 結束。當 Node 程式結束時，所有尚未完成的呼叫都會被取消。

每個方法也都有時間上限。時間一到，Cove 會取消呼叫並回傳 `timeout` 錯誤。對話框與選擇器最多可等待十分鐘；其他多數呼叫則為 30 秒。參考文件會列出每個方法的時間上限。

## 權限

讀取個人資料或使用硬體的方法，在首次呼叫時需要取得系統權限：行事曆、提醒事項、聯絡人、定位、照片、相機、麥克風、語音辨識、通知、體能與健身、藍牙、健康與鬧鐘。參考文件會說明每個方法所需的權限。

- 首次呼叫時會跳出系統提示。請在 Cove 開啟於螢幕上時進行首次呼叫，例如先從編輯器執行一次指令碼。
- 如果使用者選擇拒絕，呼叫將會失敗並回傳 `permission-denied`。使用者可在「設定 › App › Cove」中變更權限。
- 部分領域提供僅用於請求權限的方法，例如 `pim.calendar.requestAccess`。您不需要特地呼叫它：任何方法在需要時都會自動請求權限。

Cove 中的指令碼皆為您個人所有，因此 Cove 不會針對每個指令碼重複詢問。iOS 只會為整個 Cove 決定一次權限。

### 終端機的一次性核准

任何 Linux 程式都能在 Cove 的終端機中執行，包含您自行安裝的套件。因此當終端機程式（`cove call` 或呼叫它的程式）首次讀取某類個人資料（例如您的行事曆或位置）時，Cove 會詢問您：「Allow terminal programs to use calendar?」。您的回答將會針對該類資料保留下來。

- Cove Python 與 Cove Node 中的程式（`python3`、`node`、「執行」按鈕）不需要此步驟；僅其他終端機程式需要。
- 可透過 `cove call app.terminalAccess.list` 查看您已做出的決定。使用 `cove call app.terminalAccess.reset` 可清除記錄，讓系統重新詢問。
- 若您先前選擇拒絕，呼叫將會失敗並回傳 `permission-denied`。詢問視窗需要 Cove 開啟於螢幕上；若未開啟，呼叫會失敗並回傳 `needs-foreground`。

<a id="foreground-and-background"></a>

## 前景與背景

有些方法會在螢幕上顯示介面：對話框、列表、選擇器、分享表單、相機、檔案預覽。有些方法則因其他原因需要 Cove 位於螢幕上，例如取得目前位置。這些方法僅在 Cove 開啟於螢幕上時才能運作。

指令碼也可以在沒有視窗的情況下執行：例如透過不會開啟 Cove 的「捷徑」動作、主畫面小工具的按鈕，或是小工具的重新整理指令碼。在這些情況下，上述方法會失敗並回傳 `needs-foreground`。其餘功能皆可正常運作：通知、行事曆（一旦獲得允許）、寫入剪貼簿、鑰匙圈、檔案、背景網頁操作與小工具。

呼叫前可先檢查。`app.capabilities.get` 會針對每個方法回傳目前是否可用，以及不可用的原因：

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

原因可能是 `device`（此裝置不支援）、`os`（需要較新的 iOS）、`needs-foreground`（Cove 未顯示於螢幕上）或 `entry`（目前的執行方式無法使用）。在終端機中，執行 `cove methods` 也會顯示相同的清單。

<a id="files-and-paths"></a>

## 檔案與路徑

SDK 為您建立的檔案會存放在 `~/Cove SDK/<kind>`：也就是終端機家目錄（`~`）下的 Cove SDK 資料夾，無論編輯器目前開啟哪個資料夾，Linux 環境中永遠都有這個目錄。它位於 App 內部，因此「檔案」App 不會顯示它：若要保留檔案，請將其移至 Cove 的資料夾或專案中，或透過 `data.fileExport.save` 讓使用者儲存。例如：

- `Photos`：您選取的照片，或圖庫中最新的照片。
- `Camera`：您拍攝的照片與影片。
- `Scans`：掃描的文件頁面。
- `Imports`：透過系統檔案選擇器選取的檔案。
- `Clipboard`：來自剪貼簿的圖片。
- `Recordings`：您錄製的聲音。

網頁截圖（`web.screenshot`）也會在該處建立資料夾。方法會回傳每個檔案的完整路徑。無論您目前開啟哪個資料夾，同一組路徑在 Cove Python、Cove Node 與終端機中皆可使用。不再需要這些檔案時，請將其移動或刪除。

當您將檔案路徑傳給方法時：

- 使用完整路徑最安全：在 Python 中使用 `os.path.abspath("notes.txt")`，在 Node 中使用 `path.resolve('notes.txt')`。
- 參考文件中型別標記為 `path` 的參數，會將相對路徑視為相對於程式的目前資料夾（對 `cove call` 而言即為終端機的目前資料夾）。
- 其他檔案參數則會將相對路徑視為相對於 Cove 的資料夾（Documents），例如 `Scripts/water.py`。由小工具按鈕、通知或 `cove://run` 連結指定的指令碼也是如此。
- 從終端機呼叫時，檔案必須位於 Cove 已開啟的資料夾中（例如 Cove 自己的資料夾或您開啟的專案），不能僅位於 Linux 內部目錄（例如 `/tmp`）。家目錄 `~` 也可以，上述 SDK 建立的檔案就是存放在那裡。

## 執行來源

您的指令碼可以從編輯器外部啟動：透過連結、主畫面小工具的按鈕、點按通知或「捷徑」。指令碼可透過 `cove.context`（Python）或 `context`（Node）得知自己是如何啟動的。此資訊讀取自環境變數 `COVE_CONTEXT`，因此其他語言的程式也能讀取。手動執行指令碼時，該值為空。

| `source` | 啟動方式 | 其他欄位 |
| --- | --- | --- |
| `link` | `cove://run?script=...` 連結 | `url`, `input` |
| `x-callback-url` | 來自其他 App 的 `cove://x-callback-url/run?script=...` 連結 | `url`, `input` |
| `notification` | 點按透過 `run` 發送的通知 | `notification`: `{ id, action }` |
| `widget` | 小工具的按鈕，或其重新整理指令碼 | `widget`, `action`（`button` 或 `refresh`） |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

連結：

- `cove://run?script=Scripts/report.py&arg=today` 會在新的終端機中執行指令碼，讓您看見輸出結果。重複加上 `arg` 可傳入多個引數；它們會出現在 `sys.argv[1:]` 或 `process.argv.slice(2)` 中。
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` 會在沒有視窗的情況下執行指令碼，並在完成時開啟 `x-success` 並帶上 `result=<output>`（失敗時則開啟 `x-error` 並帶上 `errorMessage=`）。支援 x-callback-url 的 App 皆可使用。
- 連結首次指定某個指令碼時，Cove 會詢問是否執行。選擇「Always Allow」即可記住該指令碼。

在「捷徑」中，Cove 的「Run Shell Command」、「Run Python Code」與「Run Python Script」動作無需開啟 Cove 即可啟動您的指令碼。指令碼可使用 `shortcuts.getInput` 讀取捷徑的輸入，並使用 `shortcuts.setOutput` 設定動作的回傳結果。請參閱[捷徑指南](guides/shortcuts.md)。

## 檢查可用功能

- 在終端機執行 `cove methods`，可列出每個方法以及目前是否可用。
- 在指令碼中使用 `app.capabilities.get` 可取得相同資訊，並包含 SDK 版本與系統版本。
- 每個方法的參考條目都會說明其適用環境、所需權限、時間上限，以及加入該方法時的 Cove 版本。

給 Cove 開發者的補充：SDK 在 Cove 原始碼的 `sdk/tests` 中附有自我測試。它會在模擬器中以 Python、Node 與終端機執行所有能測試的方法，並列出僅能由人工檢查的項目。

# 當發生錯誤時

在下方尋找你看到的訊息。每個部分都會以白話說明其含義以及該如何處理。

## 錯誤一覽

當呼叫無法正常運作時，你的指令碼會停止並顯示帶有簡短代碼的錯誤。Python 和 Node 會顯示 `CoveError`，而終端機則會印出 `cove: <code>: <message>`。

| 代碼 | 含義 | 處理方式 |
| --- | --- | --- |
| `permission-denied` | 你（或使用該指令碼的人）拒絕了一項權限。 | 在「設定」›「App」›「Cove」中開啟它。[更多說明](#permission-denied) |
| `needs-foreground` | 該方法需要在螢幕上顯示內容，但 Cove 目前未開啟。 | 開啟 Cove 並在其中執行。[更多說明](#needs-foreground) |
| `capability-unavailable` | 此裝置或 iOS 版本無法執行此操作。 | 使用 `cove methods` 檢查。[更多說明](#capability-unavailable) |
| `timeout` | 執行時間過長，因此 Cove 將其停止。 | 請再試一次，或給予更多時間。[更多說明](#timeout) |
| `invalid-input` | 你提供的值遺漏、拼寫錯誤或類型不正確。 | 請對照參考文件中該方法的頁面。[更多說明](#invalid-input) |
| `busy` | 目前有其他項目正在使用它。 | 請稍候片刻再試一次。 |
| `cancelled` | 程式停止了該呼叫：按下了 Ctrl+C，或是程式先結束了。 | 在 Node 中，請對每個呼叫加上 `await`。 |
| `unknown-method` | 此版本的 Cove 沒有該方法。 | 請檢查拼寫，或更新 Cove。 |
| `native-error` | iOS 回報了一個問題。 | 請閱讀錯誤訊息：裡面說明了 iOS 回報的內容。 |
| `needs-app` | 該指令碼在 Cove 外部執行。 | 請在 Cove 中執行。[更多說明](#needs-app) |

在對話框或選擇器中點一下「取消」並不算錯誤。該呼叫在 Python 中會傳回 `None`，在 Node 中會傳回 `null`，因此請記得檢查傳回值。

<a id="permission-denied"></a>

## `permission-denied`：你拒絕了權限

在 Cove 使用私密資料（例如你的行事曆、提醒事項、聯絡人、照片、位置、相機、麥克風等）之前，iOS 會詢問一次。如果你點了「不允許」，之後的每次呼叫都會以 `permission-denied` 失敗，且 iOS 不會再次詢問。

若要修正此問題，請打開「設定」App，前往 **App › Cove**，然後開啟該權限。接著再重新執行指令碼。

> 只有在 Cove 開啟於螢幕上時才會詢問權限。請先在 Cove 中執行一次新的指令碼並回答權限問題，之後再從小工具或「捷徑」啟動它。

<a id="terminal-approval"></a>

## 終端機詢問「要允許終端機程式使用 … 嗎？」

任何 Linux 程式都能在 Cove 的終端機中執行，包括你自己安裝的程式。因此，當終端機程式第一次透過 `cove call` 讀取某種私密資料（例如你的行事曆）時，Cove 會詢問你一次。你的回答會針對該類資料保留下來。

- Cove 中的 Python 和 Node 指令碼（`python3`、`node`、「執行」按鈕）不會詢問。只有其他終端機程式會。
- 查看你的回答：`cove call app.terminalAccess.list`。
- 改變心意：`cove call app.terminalAccess.reset` 會忘記所有回答，所以下次會重新詢問。`cove call app.terminalAccess.reset '{"kind":"calendar"}'` 則只會忘記其中一項。

如果你選擇了拒絕，該呼叫就會以 `permission-denied` 失敗。

<a id="needs-foreground"></a>

## `needs-foreground`：Cove 未在螢幕上開啟

某些方法會顯示畫面：提示框、列表、選擇器、相機、分享表單。有些方法則因其他原因需要 Cove 在螢幕上開啟，例如取得你目前的位置或讀取剪貼簿。這些方法只有在 Cove 開啟時才能運作。

從小工具按鈕、小工具的重新整理指令碼，或是不會開啟 Cove 的「捷徑」動作所啟動的指令碼，都會在沒有視窗的情況下執行。在這些情況下，這類方法就會以 `needs-foreground` 失敗。

- 改為在 Cove 中執行該指令碼，使用 ▶ 或在終端機中執行。
- 在「捷徑」中，請使用 **在 Cove 中執行指令**：它會先開啟 Cove。
- 或者先進行檢查，並改用較不干擾的方式（例如傳送通知）。`app.capabilities.get` 會告訴你目前有哪些功能可用。請參閱[前景與背景](concepts.md#foreground-and-background)。

<a id="capability-unavailable"></a>

## `capability-unavailable`：此裝置無法執行此操作

該方法存在，但此裝置或此 iOS 版本無法執行。常見原因如下：

- 裝置缺少硬體：iPad 無法讀取 NFC 標籤或播放觸覺回饋模式，而模擬器則沒有相機。
- iOS 版本過舊：裝置端 AI（`ai.local`）、翻譯（`ai.translate`）和鬧鐘（`pim.alarm`）需要 iOS 26 或以上版本。
- 設定未開啟：裝置端 AI 需要在「設定」中開啟 Apple Intelligence。
- 沒有網路連線：天氣和地圖功能需要網路。

在終端機中輸入 `cove methods` 即可查看每個方法以及它目前是否能在這台裝置上運作。在指令碼中，`app.capabilities.get` 會提供相同的清單並附上原因。[範例](examples.md)中會以簡短訊息略過缺少的功能，你可以參考它們的寫法。

<a id="timeout"></a>

## `timeout`：執行時間過長

每個方法都有時間限制，因此指令碼永遠不會無止盡地等待。提示框和選擇器最多會等待你十分鐘；其他大多數呼叫則是 30 秒。參考文件中每個方法的頁面都會說明其限制。

- 再試一次：網路速度慢或裝置忙碌通常是原因所在。
- 網頁（`web.getHTML`、`web.evaluate`、`web.screenshot`）、`shortcuts.run` 和 iCloud 下載都接受 `timeout` 參數：你可以給予更多秒數。

<a id="invalid-input"></a>

## `invalid-input`：數值有誤

參數遺漏、拼寫錯誤或類型不正確（例如該填數字的地方填了文字）。請先檢查這些項目：

- 名稱：Python 使用底線（`start_date`），Node 在單一物件中使用駝峰式命名（`{ startDate }`），而終端機則在 JSON 中使用與 Node 相同的名稱。
- 日期為文字格式，例如 `2026-12-15` 或 `2026-12-15T09:30`。
- 在終端機中，請將 JSON 放在單引號內：`cove call ui.toast '{"text":"Hi"}'`。

錯誤訊息會指出參數名稱。[參考文件](reference/index.md)中每個方法的頁面都列出了其參數。

## 通知沒有顯示

- Cove 的通知可能已關閉。請檢查「設定」›「App」›「Cove」›「通知」，或執行 `cove call extension.notification.getStatus`。
- 「專注模式」（例如「勿擾模式」或「睡眠」）可能會將通知隱藏。
- 帶有 `delay` 或 `date` 的通知會稍後才送達。`extension.notification.getPending` 會列出仍在等待中的通知。
- 使用相同的 `id` 再次傳送會取代先前的通知，而不是新增另一則。

<a id="files"></a>

## 我的檔案在哪裡？

SDK 為你建立的檔案（例如你選取的照片、掃描檔、錄音和網頁截圖）會存放在終端機主資料夾中名為 `Cove SDK` 的資料夾裡：`~/Cove SDK/Photos`、`~/Cove SDK/Scans` 等。方法會傳回每個檔案的完整路徑，該路徑在 Python、Node 和終端機中皆可使用。

「檔案」App 不會顯示這個資料夾。若要保留檔案，請將它移至 Cove 的資料夾或專案中，或讓使用者透過 `data.fileExport.save` 儲存。請刪除不再需要的檔案。

當你將檔案路徑傳給方法時，使用完整路徑最安全。相對路徑的說明請參閱[檔案與路徑](concepts.md#files-and-paths)。

<a id="needs-app"></a>

## `needs-app`，或「No module named cove」

`cove` 模組只能在 iPhone 和 iPad 上的 Cove 內部運作。

- 在電腦上無法運作：因為沒有可以溝通的裝置。請在電腦上撰寫指令碼，然後在 Cove 中執行。
- 請勿執行 `pip install cove` 或 `npm install cove`。那些是別人同名的套件。Cove 自己的模組已經內建在裡面了。
- 在 Cove 的終端機中，Linux 的 `node-linux` 沒有這個模組（`python3-linux` 有）。請使用 Cove 的 `python3` 或 `node`，或是從任何其他 Linux 程式使用 `cove call`。

## 還是無法解決嗎？

- 執行 `cove methods` 和 `cove call app.capabilities.get`，看看它們對該方法的說明。
- 試試看對應的[範例](examples.md)。如果可以正常運作，請將它與你的指令碼進行比較。
- 向我們詢問：[支援](https://coveide.app/support/)。

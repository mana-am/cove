# 快速入門

只需幾分鐘，就能寫出你的第一個 Cove SDK 指令碼：傳送一則通知，並大聲說聲哈囉。你只需要 Cove，不需要其他工具：`cove` 模組（指令碼用來與 Cove 溝通的部分）已內建其中，無須額外安裝。

## Python

在 Cove 中開啟的任一資料夾建立名為 `hello.py` 的檔案：

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

點擊編輯器右上角的 ▶（執行），或在 Cove 的終端機輸入 `python3 hello.py`。第一次執行時，iOS 會詢問是否允許 Cove 傳送通知：請點一下「允許」。接著通知就會出現，你的裝置也會說出「Hello from Cove」。

在 Python 中，每次呼叫都會等待執行完成並回傳結果。名稱使用底線分隔，而且每個參數（你傳入呼叫的值）都必須具名：`title="..."`。

### Cove Python 與 Linux Python

Cove 內含兩種 Python 環境，`cove` 模組在兩者中皆可使用：

- **Cove Python（`python3`、`pip`、▶ 執行按鈕、筆記本與「捷徑」）**：在 App 內原生執行的 Python 3.14。啟動只需幾毫秒，離線也能使用已內建的 NumPy、Pandas、Matplotlib、SciPy、scikit-learn、Pillow、Plotly、SymPy、`scene`、`audio`、`photos`、`coreml`、`pygame` 與 `apple_fm_sdk`，並支援以 `pip install` 安裝純 Python 套件。
- **Linux Python（`python3-linux`、`pip-linux` 或 `COVE_PYTHON_DISABLE=1`）**：Cove 終端機環境內的完整 Linux Python。當套件需要原生 C/Rust 編譯或 Linux 系統函式庫，或需要處理 Cove 資料夾以外的檔案時使用。

## JavaScript 與 TypeScript

建立名為 `hello.mjs` 的檔案：

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

點擊 ▶（執行），或在終端機輸入 `node hello.mjs`。在 Node 中，每次呼叫都會回傳一個 Promise：這是 JavaScript 表示「結果稍後才會回來」的方式。在呼叫前加上 `await` 即可等待結果。參數是一個物件，例如 `{ title: '...' }`。使用 `.mjs` 副檔名可讓你在檔案頂層直接使用 `await`。若在 `.js` 檔案中，請在 `async` 函式內使用 `const { notify } = require('cove')`。偏好 TypeScript？將檔案命名為 `hello.ts` 即可：Cove 會直接執行，且編輯器能辨識每個方法的型別。

## 終端機

Cove 終端機中的任何程式都能透過 `cove call` 使用 SDK，因此也適用於 Bash、PHP、Ruby 與 Linux 程式：

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` 接受方法的完整名稱以及 JSON 格式的參數（以文字表示的資料，例如 `{"text":"Hi"}`），並將結果印出為 JSON。若沒有結果（`null`，例如點選「取消」後），則不會印出任何內容。`cove methods` 會列出所有方法以及目前是否可用。

## 提出問題

對話框的用法也一樣。這個指令碼會詢問你的名字並向你問好：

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

當你點選「取消」時，呼叫在 Python 中會回傳 `None`，在 Node 中會回傳 `null`。這並非錯誤。

## 發生錯誤時

當呼叫無法執行時，會拋出帶有錯誤代碼的錯誤，說明原因：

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

最常見的代碼包括：`permission-denied`（你拒絕了某項權限；請前往「設定 › App › Cove」更改）以及 `needs-foreground`（該方法需要在螢幕上顯示內容，因此 Cove 必須保持開啟）。若要以白話了解每個代碼與處理方式，請參閱：[發生錯誤時](troubleshooting.md)。

## 立即可用的範例

Cove 為 SDK 的每個部分都附上了簡短的範例指令碼。在 Cove 中選擇 **檔案 › 開啟範例**（或按住 Cove 圖示並選擇 **範例與課程**），開啟 `cove-sdk` 資料夾，打開任一檔案並點擊 ▶。[範例](examples.md) 列出了所有範例，包含各自的功能與可能會請求的權限。

- `hello_device.py`：將上述指令碼整合在單一檔案中：裝置資訊、觸覺回饋輕點，以及大聲朗讀句子。
- `dialogs.py`：文字欄位、列表、日期、提示框與橫幅。
- `notifications.py`：帶有按鈕的通知，點選後會再次執行指令碼。
- `device_status.sh`：在 Bash 中使用 `cove call` 與 `jq` 達成相同效果。

每個範例都會針對裝置不支援的功能（例如模擬器沒有相機）顯示簡短訊息，因此你可以放心執行所有範例。

## 下一步

- 製作主畫面小工具：[喝水小工具](guides/water-widget.md)。
- 每天早上取得今日行程：[晨間行程](guides/morning-agenda.md)。
- 從「捷徑」或 Siri 執行指令碼：[捷徑](guides/shortcuts.md)。
- 使用 Apple 自家的 Python 套件與裝置端模型對話，程式碼與 Mac 上完全相同：[Apple 的 Python 套件 (apple_fm_sdk)](apple-foundation-models.md)。
- 讓 AI 助理為你撰寫指令碼：從命令面板執行 **Cove SDK: Add Instructions for AI to This Project**，或參閱 [搭配 AI 助理使用](ai-assistants.md)。
- 從 Cove 開啟這些文件：從命令面板或「說明」選單執行 **Cove SDK: Open Documentation**。系統會以你的語言在網站上開啟文件；若處於離線狀態，則會開啟 Cove 內建的英文版本。
- 查看所有方法：[參考文件](reference/index.md)。

# Cove SDK

只需幾行程式碼，就能讓你的 iPhone 或 iPad 自動完成各種任務：每天早上的提醒、帶有按鈕的小工具，或是擷取照片中的文字。Cove SDK 內建於 Cove 中，無需安裝任何套件、支援離線運作，而且在 Python、Node 和終端機中的用法完全相同。

## 你可以製作什麼

以下每個範例都是簡短的食譜，包含完整腳本，複製即可使用。

- **[帶有按鈕的小工具](guides/water-widget.md)**：不必打開 Cove，直接從主畫面記錄喝水杯數。
- **[一則通知掌握今日行程](guides/morning-agenda.md)**：每天早上自動彙整行事曆上的今日活動。
- **[從照片擷取文字](guides/photo-ocr.md)**：選取一張照片並複製其中的文字。
- **[摘要你複製的內容](guides/summarize-clipboard.md)**：使用 Apple 的裝置端 AI，免費且兼顧隱私。
- **[儲存網頁](guides/save-web-page.md)**：將任何文章保存為乾淨的 Markdown。
- **[Safari 與分享表單](guides/safari-and-share.md)**：在 Safari 中執行使用者腳本，並將網頁、文字或照片傳送給 Cove。
- **[從捷徑或 Siri 執行](guides/shortcuts.md)**：傳入輸入資料並取得回傳結果。
- **[我在哪裡，以及天氣如何](guides/location-weather.md)**：取得你的地址、天氣預報與附近的咖啡廳。
- **[現成範例](examples.md)**：已內建在你的裝置上。打開任一個並按下執行即可。

## 你的第一個腳本

這只需要不到一分鐘。打開 Cove，建立一個名為 `hello.py`（若使用 Node 則為 `hello.mjs`）的新檔案，並貼上以下內容：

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

按下編輯器右上角的 ▶（執行）。第一次執行時，iOS 會詢問是否允許 Cove 傳送通知：點一下「允許」。接著就會出現一則通知，你的裝置也會說出問候語。

SDK 呼叫就是這麼簡單：一個名稱（例如 `notify`）加上幾個數值（例如標題）。[入門指南](getting-started.md)會帶你更進一步，實作一個問答互動。

## 它能做什麼

- 通知、主畫面小工具、即時動態與 Spotlight 搜尋。
- 你的行事曆、提醒事項與聯絡人、位置、地圖、鬧鐘與計時器、天氣與健康資料。
- 照片與相機、辨識文字與 QR 碼、語音朗讀與聽寫、播放與錄製聲音。
- 剪貼簿、用於儲存密碼與金鑰的鑰匙圈、檔案選擇器與 iCloud Drive。
- 在畫面上顯示提示框、列表、日期選擇器、檔案預覽與網頁。
- 捷徑與 Siri、可執行腳本的連結，以及 Apple 的裝置端 AI 與翻譯功能。

所有功能都在你的裝置上執行。Cove 中間沒有任何伺服器：除非你的腳本主動傳送，否則你的行事曆、照片和位置資料永遠不會離開你的 iPhone 或 iPad。

## 常見詞彙

- **Method（方法）**：SDK 可以執行的單一功能，例如 `pim.calendar.getEvents`（讀取行事曆活動）。最後一個點前面的部分代表所屬群組：`pim` 代表個人資料，`media` 代表照片與聲音，以此類推。
- **Parameter（參數）**：你傳遞給方法的數值，例如通知的 `title`。
- **Permission（權限）**：在 Cove 使用你的行事曆、照片、位置等私密資料前，iOS 會先向你詢問一次。你之後隨時可以在「設定 › App › Cove」中更改選擇。
- **JSON**：一種以純文字表示資料的簡單格式，例如 `{"title": "Hi"}`。終端機使用它來傳遞參數與回傳結果。
- **Promise 與 await**：在 Node 中，呼叫會回傳一個 Promise，意思是「結果稍後才會準備好」。在呼叫前面加上 `await` 即可等待結果回傳。

## 接下來看什麼

- [入門指南](getting-started.md)：一步步帶你寫出 Python、Node 與終端機的第一個腳本。
- [範例](examples.md)：所有現成腳本的介紹、各自的功能與開啟方式。
- [疑難排解](troubleshooting.md)：用白話解釋各種錯誤訊息與解決方法。
- [搭配 AI 助理使用](ai-assistants.md)：讓 ChatGPT、Claude、Codex 或 Cursor 幫你撰寫 Cove 腳本。
- [核心概念](concepts.md)：了解呼叫、權限、背景執行與檔案的運作方式。
- [從 Scriptable 轉移](from-scriptable.md)：每個 Scriptable API 在 Cove 中的對應寫法。
- [從 Pythonista 轉移](from-pythonista.md)：Pythonista 的模組在 Cove 中的支援情況，哪些可用、哪些不支援。
- [Apple 的 Python 套件（apple_fm_sdk）](apple-foundation-models.md)：Cove 內建 Apple 官方的裝置端模型套件，支援對話、串流與工具呼叫，程式碼與 Mac 上完全相容。
- [參考文件](reference/index.md)：完整列出每個方法，包含 Python、Node 與終端機的用法及範例。

若要從 Cove 中開啟這些文件，請從「說明」選單或命令面板（Cove 所有指令的可搜尋列表；鍵盤快速鍵為 ⇧⌘P）執行 **Cove SDK: Open Documentation**。它會在這個網站上以你的語言開啟文件；Cove 內也附有一份英文版，方便你在離線時查閱。

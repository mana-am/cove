# 搭配 AI 助理使用

只要讓 AI 助理（例如 ChatGPT、Claude、Codex、Cursor 和 GitHub Copilot）了解 Cove SDK，它們就能為你撰寫 Cove 腳本。Cove 提供了它們所需的資源：一個 skill、一份專案簡短說明，以及整份文件的單一檔案版本。

## 最快的方式：一個連結

在聊天助理中，以整份文件的連結作為請求的開頭：

```text
Read https://coveide.app/docs/llms-full.txt, then write a Cove Python script
that sends me a notification with today's first calendar event.
```

如果助理無法開啟連結，請改為下載該檔案並附加到對話中。

## 在 Cove 中：一個指令

在 Cove 中開啟你的專案，然後從「輔助說明」選單或命令面板（Cove 所有指令的可搜尋清單；鍵盤快捷鍵為 ⇧⌘P）執行 **Cove SDK: Add Instructions for AI to This Project**。這會在專案的 `AGENTS.md` 中加入 Cove SDK 區段，並將 `cove-sdk` skill 複製到 `.agents/skills/` 和 `.claude/skills/`（以複本形式，而非連結）。

這些檔案會透過 iCloud 雲碟或 Git 隨著專案同步，因此你電腦上的 AI 工具也能找到它們，而且它寫出來的腳本可以直接在 Cove 中執行。

Cove AI 是 Cove 內建、使用你自己的 API 金鑰的聊天功能，它已經內建 SDK 知識，可依需求查詢確切的方法參數與範例，無需任何設定。

Cove 也在側邊欄內建了開源 **Cline** 代理程式的自備金鑰版本。在你的專案中執行上述指令，讓 Cline 也能讀取 `AGENTS.md` 和 `cove-sdk` skill。

## 手動安裝：skill

skill 是一個包含說明文件的資料夾，AI 工具會在任務需要時讀取它。Cove SDK skill 包含簡短指南（`SKILL.md`）、所有方法的清單（`INDEX.md`）以及完整參考文件（`references/`）。

1. 下載 [cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) 並解壓縮，你會得到一個名為 `cove-sdk` 的資料夾。
2. 將該資料夾放到你的工具尋找 skill 的位置。Claude Code：專案內的 `.claude/skills/cove-sdk`，或適用於所有專案的 `~/.claude/skills/cove-sdk`。Codex：專案內的 `.agents/skills/cove-sdk`，或 `~/.agents/skills/cove-sdk`。
3. 直接提出你的需求，例如「寫一個讀取照片中文字的 Cove 腳本」。當任務與 Cove 相關時，工具會自行開啟該 skill。

Cursor、GitHub Copilot 以及其他不讀取 skill 的工具，請使用下方的說明檔。

## 任何工具皆適用：AGENTS.md 說明

許多 AI 工具會讀取專案最上層名為 `AGENTS.md` 的檔案。請將[Cove SDK 說明](https://coveide.app/docs/skill/AGENTS.md)複製到其中。內容很精簡：包含 Python、Node 與終端機的規則、錯誤處理、權限、檔案存取，以及查詢每個方法的位置。

相同的文字也適用於 `CLAUDE.md`（Claude Code）與 `.github/copilot-instructions.md`（GitHub Copilot）。

## 獲得理想結果的技巧

- 說明腳本的執行環境：「一個在 iPhone 上執行的 Cove 腳本」，並指定使用 Python、Node 或終端機。
- 要求它處理取消操作（Python 中為 `None`，Node 中為 `null`）以及你可以修正的錯誤，例如 `permission-denied`。
- 在開啟 Cove App 的情況下先執行一次新腳本，讓 iOS 能夠跳出權限要求提示。
- 如果某個名稱不存在，腳本會停止並顯示錯誤。請讓助理在 `INDEX.md` 中確認該名稱。

## 所有檔案

| 檔案 | 說明 |
| --- | --- |
| [llms.txt](https://coveide.app/llms.txt) | 供 AI 工具使用的 Cove 網頁與文件清單。 |
| [docs/llms.txt](https://coveide.app/docs/llms.txt) | 僅包含文件頁面的清單。 |
| [docs/llms-full.txt](https://coveide.app/docs/llms-full.txt) | 整份文件合併為單一 Markdown 檔案。 |
| [docs/skill/cove-sdk.zip](https://coveide.app/docs/skill/cove-sdk.zip) | 以資料夾形式提供的 skill，下載後解壓縮即可使用。 |
| [docs/skill/SKILL.md](https://coveide.app/docs/skill/SKILL.md) | skill 的指南，附帶 [INDEX.md](https://coveide.app/docs/skill/INDEX.md) 與 `references/<namespace>.md`。 |
| [docs/skill/AGENTS.md](https://coveide.app/docs/skill/AGENTS.md) | 供專案 `AGENTS.md` 使用的說明。 |

這些文件的每一頁也都有純 Markdown 版本，只要將網址最後的斜線換成 `.md` 即可，例如 [docs/getting-started.md](https://coveide.app/docs/getting-started.md)。首頁為 [docs/index.md](https://coveide.app/docs/index.md)。

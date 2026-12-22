# 拷貝照片中的文字

用 `media.photoPicker.pickSingle` 選一張照片，再用 `media.scan.text` 在裝置上辨識文字。只要十行指令稿，就能從書頁、招牌或收據的照片中擷取可拷貝的文字。

## 執行結果

執行指令稿並選取一張照片，程式會輸出辨識出的文字，並將文字拷貝到剪貼板。

## 準備工作

- 在 iPhone 或 iPad 上打開 Cove 並保持在前景，因為照片選擇器需要顯示視窗。
- 無需授權，系統照片選擇器只會分享你選取的照片。文字辨識在裝置上完成，無需連線。

<a id="in-python"></a>

## Python 指令稿

儲存為 `Scripts/photo_text.py`。

```python
import sys

import cove

photo = cove.media.photo_picker.pick_single(type="image")
if photo is None:
    sys.exit("No photo picked.")

result = cove.media.scan.text(path=photo["path"])
if not result["text"]:
    sys.exit("No text found in the photo.")

print(result["text"])
cove.copy(text=result["text"])
cove.ui.toast(text=f"Copied {len(result['lines'])} lines", style="success")
```

- `pick_single` 將照片拷貝到 `~/Cove SDK/Photos`，並傳回 `{path, type, width, height, ...}`。取消時傳回 `None`。
- `scan.text` 傳回 `{text, lines}`。每行包含 `text`、`confidence`（0 到 1）和 `box`（以圖片左上角為原點，用相對比例表示位置）。
- 照片通常是 HEIC 格式。`scan.text` 支援 HEIC、JPEG 和 PNG。

<a id="in-node"></a>

## Node 指令稿

儲存為 `Scripts/photo-text.mjs`。

```js
import { data, media, ui } from 'cove';

const photo = await media.photoPicker.pickSingle({ type: 'image' });
if (!photo) {
  console.error('No photo picked.');
  process.exit(1);
}

const result = await media.scan.text({ path: photo.path });
if (!result.text) {
  console.error('No text found in the photo.');
  process.exit(1);
}

console.log(result.text);
await data.clipboard.write({ text: result.text });
await ui.toast({ text: `Copied ${result.lines.length} lines`, style: 'success' });
```

## 執行指令稿

在指令稿編輯器中點一下「執行」，或在終端機中輸入：

```sh
python3 Scripts/photo_text.py
```

如果圖片已在 Cove 的資料夾中，也可以直接從終端機辨識：

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

可以使用絕對路徑，也可以使用相對於 Cove 資料夾的路徑。這個資料夾位於「檔案」App 的「我的 iPhone › Cove」下。

## 改善辨識結果

- 知道文字使用哪些語言時，可以依偏好順序指定，例如 `languages=["en-US", "zh-Hans"]`。預設會自動偵測語言。
- 對於清楚的大字，`level="fast"` 辨識較快。對於小字，預設的 `accurate` 效果較好。
- 只保留模型較有把握的行：`[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`。

## 取得圖片的其他方式

- 一次選取多張照片。`cove.media.photo_picker.pick(limit=0)` 會傳回一份列表（0 表示不限張數）。
- 拍一張新照片。`cove.media.camera.take_photo()` 第一次呼叫時會要求取用相機。
- 掃描文件。`cove.media.scan.document()` 會打開系統文件掃描器，校正各頁，並依序傳回每頁圖片的路徑。將各路徑傳給 `scan.text` 即可。
- 取得最新截圖。`cove.media.photo_library.get_latest(limit=1)` 可直接取得最新照片和截圖，無需打開照片選擇器。這需要取用整個照片圖庫，首次呼叫時系統會要求授權。
- 辨識 QR Code 和條碼。`cove.media.scan.barcode_in_image(path=...)` 可以從圖片中讀取。

## 可能遇到的問題

- `needs-foreground`：照片選擇器需要 Cove 在前景。若從背景捷徑執行，可傳入檔案，只呼叫無需開啟視窗的 `scan.text`。
- `invalid-input`：路徑未指向檔案。請使用絕對路徑或相對於 Cove 資料夾的路徑。
- `permission-denied`：只有相機、文件掃描器或 `photo_library.get_latest` 的取用權限關閉時才會出現。請在「設定 › App › Cove」中開啟權限。

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## 接下來

- 可直接執行的範例見 Cove 範例的 `cove-sdk` 資料夾中的 `photo_text.py`。同一資料夾的 `camera_and_photos.py` 會拍照、將圖片儲存到「照片」，並找出最新截圖。
- 摘要或翻譯辨識出的文字：[摘要剪貼板內容](summarize-clipboard.md)和 [ai.translate.translate](../reference/ai.md#ai.translate.translate)。
- 將結果儲存為提醒事項：[pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder)。
- 查看所有掃描方法：[媒體參考文件](../reference/media.md#media.scan.text)。

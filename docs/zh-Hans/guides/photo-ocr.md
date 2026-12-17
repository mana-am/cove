# 复制照片里的文字

用 `media.photoPicker.pickSingle` 选一张照片，再用 `media.scan.text` 在设备上识别文字。只需十行脚本，就能从书页、标牌或收据的照片中提取可复制的文字。

## 脚本的效果

运行脚本并选择一张照片，脚本会输出识别出的文字，并将其复制到剪贴板。

## 准备工作

- 在 iPhone 或 iPad 上打开 Cove 并保持在前台，因为照片选择器需要显示窗口。
- 无需授权，系统照片选择器只会共享你选中的照片。文字识别在设备上进行，无需联网。

<a id="in-python"></a>

## Python 脚本

保存为 `Scripts/photo_text.py`。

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

- `pick_single` 将照片复制到 `~/Cove SDK/Photos`，并返回 `{path, type, width, height, ...}`。取消时返回 `None`。
- `scan.text` 返回 `{text, lines}`。每行包含 `text`、`confidence`（0 到 1）和 `box`（以图片左上角为原点，用相对比例表示位置）。
- 照片通常是 HEIC 格式。`scan.text` 支持 HEIC、JPEG 和 PNG。

<a id="in-node"></a>

## Node 脚本

保存为 `Scripts/photo-text.mjs`。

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

## 运行脚本

在脚本编辑器中轻点“运行”，或在终端中输入：

```sh
python3 Scripts/photo_text.py
```

如果图片已存放在 Cove 的文件夹中，也可以直接在终端中识别：

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

可以使用绝对路径，也可以使用相对于 Cove 文件夹的路径。该文件夹位于“文件”App 的“我的 iPhone › Cove”下。

## 提高识别效果

- 知道文字使用哪些语言时，可以按优先顺序指定，例如 `languages=["en-US", "zh-Hans"]`。默认会自动检测语言。
- 对于清晰的大字，`level="fast"` 识别更快。对于小字，默认的 `accurate` 效果更好。
- 只保留模型较有把握的行：`[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`。

## 获取图片的其他方式

- 一次选择多张照片。`cove.media.photo_picker.pick(limit=0)` 返回一个列表（0 表示不限制数量）。
- 拍一张新照片。`cove.media.camera.take_photo()` 首次调用时会请求摄像头权限。
- 扫描文稿。`cove.media.scan.document()` 打开系统文稿扫描器，校正每一页，并按顺序返回各页图片的路径。把每个路径传给 `scan.text` 即可。
- 获取最新截屏。`cove.media.photo_library.get_latest(limit=1)` 直接获取最新的照片和截屏，无需打开选择器。它需要访问整个照片图库，因此首次调用时系统会请求授权。
- 识别二维码和条形码。`cove.media.scan.barcode_in_image(path=...)` 可以从图片中读取它们。

## 可能遇到的问题

- `needs-foreground`：照片选择器要求 Cove 处于前台。快捷指令在后台运行时，可以传入文件，只调用无需窗口的 `scan.text`。
- `invalid-input`：路径未指向文件。请使用绝对路径或相对于 Cove 文件夹的路径。
- `permission-denied`：只有摄像头、文稿扫描器或 `photo_library.get_latest` 的访问权限关闭时才会出现。请在“设置 › App › Cove”中开启权限。

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## 接下来

- 可直接运行的示例见 Cove 示例的 `cove-sdk` 文件夹中的 `photo_text.py`。同一文件夹中的 `camera_and_photos.py` 会拍摄照片、将图片存入“照片”并查找最新截屏。
- 总结或翻译识别出的文字：[总结剪贴板内容](summarize-clipboard.md)和 [ai.translate.translate](../reference/ai.md#ai.translate.translate)。
- 将结果存为提醒事项：[pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder)。
- 查看所有扫描方法：[媒体参考文档](../reference/media.md#media.scan.text)。

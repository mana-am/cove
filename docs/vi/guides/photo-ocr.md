# Sao chép chữ từ ảnh

`media.photoPicker.pickSingle` cho phép bạn chọn ảnh, còn `media.scan.text` đọc chữ trong ảnh ngay trên thiết bị. Với khoảng mười dòng mã, bạn có thể lấy văn bản để sao chép từ ảnh chụp một trang giấy, biển hiệu hoặc biên lai.

## Bạn sẽ tạo gì

Chạy script rồi chọn ảnh. Script in văn bản trong ảnh và sao chép vào bảng nhớ tạm.

## Bạn cần gì

- Cove trên iPhone hoặc iPad, đang hiển thị trên màn hình để mở cửa sổ chọn ảnh.
- Trình chọn ảnh của hệ thống chỉ chia sẻ ảnh bạn chọn, nên không cần cấp quyền. Thiết bị tự đọc chữ trong ảnh mà không cần mạng.

<a id="in-python"></a>

## Script bằng Python

Lưu script thành `Scripts/photo_text.py`.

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

- `pick_single` chép ảnh vào `~/Cove SDK/Photos` và trả về `{path, type, width, height, ...}`. Nếu bạn hủy, phương thức trả về `None`.
- `scan.text` trả về `{text, lines}`. Mỗi dòng có `text`, `confidence` (từ 0 đến 1) và `box`, biểu thị vị trí trong ảnh theo tỷ lệ tính từ góc trên bên trái.
- Ảnh thường có định dạng HEIC. `scan.text` đọc được cả HEIC, JPEG và PNG.

<a id="in-node"></a>

## Script bằng Node

Lưu script thành `Scripts/photo-text.mjs`.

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

## Chạy script

Chạm vào Chạy trong trình soạn thảo hoặc nhập lệnh sau trong terminal.

```sh
python3 Scripts/photo_text.py
```

Bạn cũng có thể dùng terminal để đọc ảnh đã có trong thư mục Cove.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Dùng đường dẫn tuyệt đối hoặc đường dẫn tương đối tính từ thư mục Cove (Trên iPhone của tôi › Cove trong ứng dụng Tệp).

## Cải thiện kết quả

- Nếu biết ngôn ngữ trong ảnh, hãy truyền `languages=["en-US", "zh-Hans"]` theo thứ tự ưu tiên. Theo mặc định, hệ thống tự nhận diện ngôn ngữ.
- `level="fast"` nhanh hơn với chữ to, rõ. Mức mặc định `accurate` phù hợp hơn với chữ in nhỏ.
- Chỉ giữ những dòng có độ tin cậy đủ cao bằng `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Các cách khác để lấy ảnh

- Để chọn nhiều ảnh cùng lúc, dùng `cove.media.photo_picker.pick(limit=0)`. Phương thức trả về một danh sách (0 nghĩa là không giới hạn).
- Để chụp ảnh mới, dùng `cove.media.camera.take_photo()`. Cove sẽ xin quyền dùng camera ở lần đầu.
- Để quét tài liệu, dùng `cove.media.scan.document()`. Phương thức mở trình quét tài liệu của hệ thống, căn thẳng từng trang và trả về đường dẫn ảnh của các trang theo thứ tự. Truyền từng đường dẫn vào `scan.text`.
- Để lấy ảnh chụp màn hình mới nhất, dùng `cove.media.photo_library.get_latest(limit=1)`. Phương thức trả về ảnh và ảnh chụp màn hình mới nhất mà không mở trình chọn ảnh. Hệ thống sẽ hỏi quyền truy cập toàn bộ thư viện ảnh ở lần đầu.
- Để đọc mã QR hoặc mã vạch trong ảnh, dùng `cove.media.scan.barcode_in_image(path=...)`.

## Lỗi thường gặp

- `needs-foreground` xuất hiện khi trình chọn ảnh cần Cove hiển thị trên màn hình. Với phím tắt chạy nền, hãy truyền tệp và chỉ gọi `scan.text`, vì phương thức này chạy được khi không có cửa sổ.
- `invalid-input` cho biết đường dẫn không trỏ đến tệp. Dùng đường dẫn tuyệt đối hoặc tương đối tính từ thư mục Cove.
- `permission-denied` chỉ xuất hiện với camera, trình quét tài liệu hoặc `photo_library.get_latest` khi quyền truy cập bị tắt. Bật lại trong Cài đặt › Ứng dụng › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Bước tiếp theo

- Chạy thử `photo_text.py` trong thư mục `cove-sdk` ở mục Ví dụ của Cove. Trong cùng thư mục, `camera_and_photos.py` chụp ảnh, lưu ảnh vào ứng dụng Ảnh và tìm ảnh chụp màn hình mới nhất.
- Để tóm tắt hoặc dịch văn bản, xem [Tóm tắt nội dung bảng nhớ tạm](summarize-clipboard.md) và [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Lưu kết quả thành lời nhắc với [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Xem tất cả phương thức quét trong [tài liệu tham chiếu media](../reference/media.md#media.scan.text).

# Chạy tập lệnh từ Safari và Bảng chia sẻ

Cove đi kèm hai phần mở rộng iOS: **phần mở rộng Safari** (dành cho tập lệnh người dùng thay đổi trang web và tập lệnh Cove hoạt động trên trang hiện tại) và **phần mở rộng Chia sẻ** (dành cho việc gửi văn bản, liên kết, ảnh và tệp từ bất kỳ ứng dụng nào sang tập lệnh của bạn).

## Nơi lưu tập lệnh

Đặt tập lệnh của bạn vào hai thư mục ở cấp cao nhất trong thư mục của Cove (Trên iPhone/iPad của tôi › Cove trong ứng dụng Tệp):

- `Safari Scripts`: tập lệnh cho Safari (tập lệnh trang `*.user.js` và tập lệnh Cove `.py`, `.mjs`, `.js`, `.ts`, `.sh`).
- `Share Scripts`: tập lệnh Cove hiển thị trong bảng chia sẻ iOS.

Mỗi khi bạn rời khỏi Cove, Cove sẽ sao chép danh sách tập lệnh và các tệp `*.user.js` sang các phần mở rộng của mình. Bạn cũng có thể đồng bộ `Safari Scripts` ngay lập tức và kiểm tra xem phần mở rộng nhìn thấy gì:

```python
import cove
print(cove.extension.safari.get_scripts())
```

```js
import { extension } from 'cove';
console.log(await extension.safari.getScripts());
```

```sh
cove call extension.safari.getScripts
```

## Tập lệnh người dùng Safari (`*.user.js`)

Tệp `.user.js` trong `Safari Scripts` chạy trực tiếp bên trong Safari với các API trình duyệt tiêu chuẩn.

- **Tự động trên các trang khớp điều kiện**: thêm phần đầu `// ==UserScript==` với `@match` hoặc `@include` (cùng các tùy chọn `@exclude`, `@exclude-match`, `@run-at`, `@inject-into`).
- **Chạy theo yêu cầu từ menu**: bỏ qua `@match` và `@include`. Tập lệnh chỉ chạy khi bạn chọn nó trong menu phần mở rộng của Safari, và bất cứ thứ gì nó `return` sẽ được hiển thị trong menu.
- **Chuyển tiếp sang Cove**: tập lệnh trang không thể sử dụng trực tiếp API thiết bị, vì vậy hãy gọi cove.run('script.py', data) để mở Cove và chạy một tập lệnh Cove trong `Safari Scripts` với trang hiện tại cùng `data` bổ sung của bạn.

Lưu đoạn mã sau thành `Safari Scripts/reading_mode.user.js`:

```js
// ==UserScript==
// @name        Reading mode
// @description Easier-to-read Wikipedia articles
// @match       *://*.wikipedia.org/wiki/*
// @exclude     *://*.wikipedia.org/wiki/Special:*
// @run-at      document-end
// ==/UserScript==

const style = document.createElement('style');
style.textContent = '#mw-content-text { font-size: 1.08em; line-height: 1.7; max-width: 42em; }';
document.head.append(style);

const button = document.createElement('button');
button.textContent = 'Save in Cove';
button.style.cssText = 'position:fixed;right:12px;bottom:16px;z-index:2147483647;padding:8px 12px;border-radius:10px;border:0;background:#0a84ff;color:#fff;font:14px -apple-system,sans-serif';
button.addEventListener('click', () => cove.run('save_from_safari.py', { from: 'reading mode' }));
document.body.append(button);
```

Bật phần mở rộng một lần trong **Cài đặt › Ứng dụng › Safari › Phần mở rộng › Cove**, và cho phép nó hoạt động trên các trang web bạn muốn.

## Chạy tập lệnh Cove trên trang Safari hiện tại

Bất kỳ tập lệnh `.py`, `.mjs`, `.js`, `.ts` hoặc `.sh` nào trong `Safari Scripts` đều xuất hiện trong menu trang của Safari › **Cove**. Khi bạn chọn, URL, tiêu đề, văn bản đã chọn, văn bản thuần túy và HTML của trang (tối đa 1 MB mỗi loại) sẽ được gửi đến Cove và tập lệnh sẽ chạy.

Đọc trang bằng `extension.safari.getInput` và gửi bản tóm tắt (cùng JavaScript tùy chọn để chạy lại trên trang khi bạn quay về Safari) bằng `extension.safari.setResult`:

```python
from pathlib import Path
import cove

page = cove.extension.safari.get_input()
if page is None:
    print("Pick this script from Safari's page menu › Cove.")
else:
    out = Path(__file__).resolve().parents[1] / "Web Clips" / "latest.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['text']}\n")
    note = f"Saved {len(page['text'].split())} words to Web Clips/latest.md"
    cove.extension.safari.set_result(value=note, js="alert(result);")
```

```js
import { mkdirSync, writeFileSync } from 'node:fs';
import { extension } from 'cove';

const page = await extension.safari.getInput();
if (!page) {
  console.log("Pick this script from Safari's page menu › Cove.");
} else {
  const dir = new URL('../Web Clips/', import.meta.url);
  mkdirSync(dir, { recursive: true });
  writeFileSync(new URL('latest.md', dir), `# ${page.title}\n\n<${page.url}>\n\n${page.text}\n`);
  const note = `Saved ${page.text.split(/\s+/).length} words to Web Clips/latest.md`;
  await extension.safari.setResult({ value: note, js: 'alert(result);' });
}
```

## Xử lý mục được chia sẻ từ bất kỳ ứng dụng nào (`Share Scripts`)

Đặt một tập lệnh vào `Share Scripts` ở cấp cao nhất trong thư mục của Cove, sau đó rời khỏi Cove một lần để phần mở rộng chia sẻ nhận biết được nó.

1. Trong Ảnh, Safari, Ghi chú hoặc Tệp, chạm vào **Chia sẻ** › **Cove** (nằm trong mục **Thêm** ở lần đầu tiên) và chọn tập lệnh của bạn.
2. Bảng chia sẻ sẽ lưu các mục và nhắc bạn mở Cove (phần mở rộng chia sẻ iOS không thể tự chuyển ứng dụng).
3. Mở Cove: nếu chưa quá 5 phút, tập lệnh của bạn sẽ chạy ngay lập tức; từ 5 phút đến 24 giờ, Cove sẽ hỏi trước khi chạy.

Đọc các mục được chia sẻ bằng `extension.share.getInput`. Mỗi mục có `type` (`"text"`, `"url"`, `"image"` hoặc `"file"`). Ảnh và tệp được sao chép vào `~/Cove SDK/Shared`:

```python
import cove

items = cove.extension.share.get_input()
if items is None:
    print("Share text, links, photos or files to Cove and pick this script.")
else:
    for item in items:
        if item["type"] == "text":
            print("Text:", item["text"])
        elif item["type"] == "url":
            print("URL:", item["url"])
        else:
            print(item["type"], item["name"], "->", item["path"])
    cove.ui.toast(text=f"Received {len(items)} item(s)", style="success")
```

```js
import { extension, ui } from 'cove';

const items = await extension.share.getInput();
if (!items) {
  console.log('Share text, links, photos or files to Cove and pick this script.');
} else {
  for (const item of items) {
    if (item.type === 'text') console.log('Text:', item.text);
    else if (item.type === 'url') console.log('URL:', item.url);
    else console.log(item.type, item.name, '->', item.path);
  }
  await ui.toast({ text: `Received ${items.length} item(s)`, style: 'success' });
}
```

## Ví dụ có sẵn

Cove đi kèm các ví dụ hoàn chỉnh trong **Examples › cove-sdk**:

- `Safari Scripts/reading_mode.user.js`: định dạng lại bài viết Wikipedia và thêm nút Lưu.
- `Safari Scripts/word_count.user.js`: đếm từ theo yêu cầu từ menu phần mở rộng của Safari.
- `Safari Scripts/page_to_markdown.py`: lưu trang Safari hiện tại và vùng chọn dưới dạng Markdown rồi hiển thị thông báo ngắn ngay trong Safari.
- `Share Scripts/share_inbox.py`: nối thêm văn bản, liên kết, ảnh và tệp được chia sẻ vào `Share Inbox/Share Inbox.md`.

Sao chép hai thư mục đó lên cấp cao nhất trong thư mục của Cove và rời khỏi Cove một lần để dùng thử. Chi tiết đầy đủ: [extension.safari](../reference/extension.md#extension.safari.getInput) và [extension.share](../reference/extension.md#extension.share.getInput).

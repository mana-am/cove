# Lưu trang web thành Markdown

`web.evaluate` tải một trang web ẩn và chạy JavaScript của bạn trên đó; một đoạn script nhỏ sẽ chuyển bài viết thành Markdown, rồi script Python hoặc Node của bạn sẽ lưu nội dung đó thành tệp.

## Thành quả của bạn

`save_page.py https://example.com/post` sẽ tạo tệp `Clippings/<page title>.md` trong thư mục của Cove, gồm tiêu đề, địa chỉ trang cùng các đề mục, đoạn văn, danh sách, liên kết và mã nguồn của bài viết.

Để chạy script trực tiếp từ menu tiện ích mở rộng của Safari hoặc bảng chia sẻ của iOS mà không cần phím tắt, hãy xem [Chạy script từ Safari và Bảng chia sẻ](safari-and-share.md). Dưới đây là cách dùng phím tắt khi bạn muốn `web.evaluate` tải liên kết ở chế độ nền.

## Những gì bạn cần

- Cove trên iPhone hoặc iPad và kết nối mạng.
- Không cần cấp quyền nào.

## Script trên trang

`web.evaluate` chạy JavaScript như phần thân của một hàm async bên trong trang đã tải và trả về giá trị mà nó `return`. Hãy lưu đoạn mã này thành `Scripts/page-to-markdown.js`; cả hai script Python và Node đều dùng tệp này.

```js
const root = document.querySelector('article') || document.querySelector('main') || document.body;
const skip = new Set(['SCRIPT', 'STYLE', 'NAV', 'FOOTER', 'HEADER', 'ASIDE', 'NOSCRIPT', 'FORM']);
const tick = String.fromCharCode(96);

function inline(node) {
  let out = '';
  for (const child of node.childNodes) {
    if (child.nodeType === Node.TEXT_NODE) { out += child.textContent.replace(/\s+/g, ' '); continue; }
    if (child.nodeType !== Node.ELEMENT_NODE || skip.has(child.tagName)) continue;
    const text = inline(child);
    if (child.tagName === 'A' && child.href) out += '[' + text.trim() + '](' + child.href + ')';
    else if (child.tagName === 'STRONG' || child.tagName === 'B') out += '**' + text + '**';
    else if (child.tagName === 'EM' || child.tagName === 'I') out += '*' + text + '*';
    else if (child.tagName === 'CODE') out += tick + child.textContent + tick;
    else if (child.tagName === 'BR') out += '\n';
    else out += text;
  }
  return out;
}

function block(node, lines) {
  for (const child of node.children) {
    const tag = child.tagName;
    if (skip.has(tag)) continue;
    if (/^H[1-6]$/.test(tag)) lines.push('#'.repeat(Number(tag[1])) + ' ' + inline(child).trim());
    else if (tag === 'P') lines.push(inline(child).trim());
    else if (tag === 'UL' || tag === 'OL') {
      [...child.children].forEach((li, i) => lines.push((tag === 'OL' ? (i + 1) + '. ' : '- ') + inline(li).trim()));
    } else if (tag === 'PRE') lines.push(tick.repeat(3) + '\n' + child.textContent.trimEnd() + '\n' + tick.repeat(3));
    else if (tag === 'IMG' && child.src) lines.push('![' + (child.alt || '') + '](' + child.src + ')');
    else block(child, lines);
  }
  return lines;
}

return { title: document.title, url: location.href, markdown: block(root, []).filter((l) => l.trim()).join('\n\n') };
```

Đoạn script này được viết ngắn gọn có chủ đích. Các trang tự dựng nội dung bằng JavaScript có thể cần `wait_for` (Python) hoặc `waitFor` (Node): một bộ chọn CSS để chờ trước khi script chạy.

<a id="in-python"></a>

## Script bằng Python

Lưu tệp với tên `Scripts/save_page.py`.

```python
import re
import sys
from pathlib import Path

import cove

here = Path(__file__).parent
url = sys.argv[1] if len(sys.argv) > 1 else cove.shortcuts.get_input()
if not url:
    url = cove.ui.prompt(title="Save which page?", fields=[{"placeholder": "https://", "keyboard": "url"}])
if not url:
    sys.exit("No page given.")

page = cove.web.evaluate(url=url.strip(), script=(here / "page-to-markdown.js").read_text(), timeout=60)

name = re.sub(r"[^\w\- ]+", "", page["title"]).strip()[:80] or "page"
folder = here.parent / "Clippings"
folder.mkdir(exist_ok=True)
path = folder / f"{name}.md"
path.write_text(f"# {page['title']}\n\n<{page['url']}>\n\n{page['markdown']}\n")

print(path)
cove.shortcuts.set_output(value=str(path))
```

Trang cần lưu được lấy theo thứ tự: đối số đầu tiên, dữ liệu đầu vào của phím tắt, hoặc hộp thoại hỏi trên màn hình. `ui.prompt` trả về `None` khi bạn chạm vào Hủy.

Nếu bạn thích dùng công cụ riêng của Python, `cove.web.get_html(url=...)` sẽ trả về HTML của trang sau khi JavaScript đã chạy, và Beautiful Soup (được cài sẵn) có thể phân tích cấu trúc HTML đó.

<a id="in-node"></a>

## Script bằng Node

Lưu tệp với tên `Scripts/save-page.mjs`.

```js
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { shortcuts, ui, web } from 'cove';

const here = new URL('./', import.meta.url);
let url = process.argv[2] ?? (await shortcuts.getInput());
if (!url) url = await ui.prompt({ title: 'Save which page?', fields: [{ placeholder: 'https://', keyboard: 'url' }] });
if (!url) {
  console.error('No page given.');
  process.exit(1);
}

const script = readFileSync(new URL('page-to-markdown.js', here), 'utf8');
const page = await web.evaluate({ url: url.trim(), script, timeout: 60 });

const name = page.title.replace(/[^\w\- ]+/g, '').trim().slice(0, 80) || 'page';
const folder = new URL('../Clippings/', here);
mkdirSync(folder, { recursive: true });
const path = new URL(encodeURIComponent(name) + '.md', folder);
writeFileSync(path, `# ${page.title}\n\n<${page.url}>\n\n${page.markdown}\n`);

console.log(decodeURIComponent(path.pathname));
await shortcuts.setOutput({ value: decodeURIComponent(path.pathname) });
```

## Chạy script

Trong terminal của Cove, tại thư mục của Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

Hoặc mở script và chạm vào Chạy: script sẽ hỏi địa chỉ trang web.

## Từ menu chia sẻ của Safari

Bạn có thể đặt một phím tắt trong menu chia sẻ để chuyển trang web cho script:

1. Trong ứng dụng Phím tắt, tạo một phím tắt mới. Trong phần chi tiết, bật **Hiển thị trong Bảng chia sẻ** và cho phép phím tắt nhận URL.
2. Thêm tác vụ **Run Shell Command** của Cove. Lệnh: `python3 Scripts/save_page.py`. Đầu vào: Đầu vào phím tắt.
3. Bạn có thể thêm tác vụ Hiển thị kết quả nếu muốn xem đường dẫn tệp đã lưu.

Trong Safari, chạm vào Chia sẻ và chọn phím tắt đó. Lệnh sẽ chạy trong thư mục của Cove mà không cần mở Cove. Script đọc địa chỉ bằng `shortcuts.getInput()` và trả về đường dẫn bằng `shortcuts.set_output()`. Xem thêm tại [Chạy script từ Phím tắt](shortcuts.md).

Khi chạy từ menu chia sẻ, script không có cửa sổ hiển thị nên `ui.prompt` sẽ báo lỗi `needs-foreground`. Hàm này chỉ chạy khi không có địa chỉ nào được truyền vào.

## Lưu thêm một bản sao ở nơi khác

Khi chạy script trong Cove, bạn cũng có thể chia sẻ hoặc xuất tệp:

- `cove.data.file_export.save(path=str(path))` cho phép bạn lưu một bản sao ở bất kỳ đâu trong ứng dụng Tệp.
- `cove.device.share_sheet.share(paths=[str(path)])` mở bảng chia sẻ (Ghi chú, Mail, AirDrop).

Cả hai đều yêu cầu Cove đang mở trên màn hình và trả về `None` khi bạn đóng chúng.

## Các lỗi có thể gặp

- `timeout`: trang không tải kịp thời gian quy định. Hãy tăng `timeout` (tối đa 290 giây) hoặc kiểm tra kết nối mạng.
- `busy`: có hơn bốn trang `web.*` đang tải cùng lúc. Hãy đợi một lát rồi thử lại.
- `invalid-input`: địa chỉ không phải là liên kết http hoặc https.
- Nội dung Markdown bị trống hoặc dính cả menu: trang web đặt văn bản bên ngoài thẻ `article` và `main`. Hãy đổi dòng đầu tiên của script trên trang sang bộ chọn CSS phù hợp.

## Bước tiếp theo

- Một ví dụ ngắn gọn hơn: `web_summary.mjs` trong thư mục `cove-sdk` thuộc phần Ví dụ của Cove lấy tiêu đề và nội dung trang bằng `web.evaluate` rồi tóm tắt ngay trên thiết bị.
- Chụp ảnh trang web thay vì lưu văn bản: [web.screenshot](../reference/web.md#web.screenshot).
- Tóm tắt văn bản đã lưu ngay trên thiết bị: [Tóm tắt bảng nhớ tạm](summarize-clipboard.md).

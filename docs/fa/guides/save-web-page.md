# ذخیره یک صفحه وب به صورت Markdown

`web.evaluate` صفحه‌ای را دور از دید بارگیری می‌کند و JavaScript شما را در آن اجرا می‌کند؛ یک اسکریپت کوچک در آنجا مقاله را به Markdown تبدیل می‌کند و اسکریپت Python یا Node شما آن را به عنوان یک فایل ذخیره می‌کند.

## آنچه می‌سازید

`save_page.py https://example.com/post` فایل `Clippings/<page title>.md` را در پوشه Cove می‌نویسد: عنوان، نشانی و سرفصل‌ها، پاراگراف‌ها، فهرست‌ها، پیوندها و کدهای مقاله.

برای اجرای مستقیم یک اسکریپت از منوی افزونه‌های Safari یا برگه اشتراک‌گذاری iOS بدون میانبر، [اجرای اسکریپت‌ها از Safari و برگه اشتراک‌گذاری](safari-and-share.md) را ببینید. در ادامه روش میانبر آمده است که برای مواقعی است که می‌خواهید `web.evaluate` پیوندی را در پس‌زمینه دریافت کند.

## آنچه نیاز دارید

- Cove روی iPhone یا iPad و اتصال شبکه.
- بدون نیاز به مجوز.

## اسکریپت صفحه

`web.evaluate` کد JavaScript را به عنوان بدنه یک تابع async در داخل صفحه بارگیری‌شده اجرا می‌کند و آنچه را که `return` می‌کند برمی‌گرداند. این را به نام `Scripts/page-to-markdown.js` ذخیره کنید؛ هر دو اسکریپت Python و Node از آن استفاده می‌کنند.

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

این کد عمداً کوتاه است. صفحاتی که خودشان را با JavaScript می‌سازند ممکن است به `wait_for` (در Python) یا `waitFor` (در Node) نیاز داشته باشند: یک انتخابگر CSS که پیش از اجرای اسکریپت منتظرش بمانید.

<a id="in-python"></a>

## اسکریپت به زبان Python

آن را به نام `Scripts/save_page.py` ذخیره کنید.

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

صفحه به ترتیب از این منابع می‌آید: اولین آرگومان، ورودی یک میانبر یا یک پرسش روی صفحه. `ui.prompt` وقتی Cancel را می‌زنید `None` برمی‌گرداند.

اگر ابزارهای خود Python را ترجیح می‌دهید، `cove.web.get_html(url=...)` کد HTML صفحه را پس از اجرای JavaScript برمی‌گرداند و Beautiful Soup (از پیش نصب‌شده) می‌تواند آن را تجزیه کند.

<a id="in-node"></a>

## اسکریپت به زبان Node

آن را به نام `Scripts/save-page.mjs` ذخیره کنید.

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

## اجرای آن

در ترمینال Cove، از پوشه Cove:

```sh
python3 Scripts/save_page.py https://example.com
node Scripts/save-page.mjs https://example.com
```

یا اسکریپت را باز کنید و Run را بزنید: نشانی را می‌پرسد.

## از منوی اشتراک‌گذاری Safari

یک میانبر می‌تواند در منوی اشتراک‌گذاری قرار بگیرد و صفحه را به اسکریپت شما بدهد:

1. در Shortcuts، یک میانبر جدید بسازید. در جزئیات آن، **Show in Share Sheet** را روشن کنید و اجازه دهید URLها را دریافت کند.
2. اکشن **Run Shell Command** مربوط به Cove را اضافه کنید. دستور: `python3 Scripts/save_page.py`. ورودی: Shortcut Input.
3. در صورت تمایل Show Result را اضافه کنید تا مسیر فایل ذخیره‌شده را ببینید.

در Safari، Share را بزنید و میانبر را انتخاب کنید. دستور بدون باز کردن Cove در پوشه Cove اجرا می‌شود. اسکریپت نشانی را با `shortcuts.getInput()` می‌خواند و مسیر را با `shortcuts.set_output()` برمی‌گرداند. اطلاعات بیشتر در [اجرای اسکریپت‌ها از Shortcuts](shortcuts.md).

از منوی اشتراک‌گذاری اسکریپت پنجره‌ای ندارد، بنابراین `ui.prompt` با خطای `needs-foreground` شکست می‌خورد. این بخش فقط زمانی اجرا می‌شود که هیچ نشانی وارد نشده باشد.

## نگه داشتن یک نسخه در جای دیگر

وقتی آن را در Cove اجرا می‌کنید، می‌توانید فایل را هم ارائه دهید:

- `cove.data.file_export.save(path=str(path))` به شما اجازه می‌دهد یک نسخه را در هر جایی در برنامه Files ذخیره کنید.
- `cove.device.share_sheet.share(paths=[str(path)])` برگه اشتراک‌گذاری (Notes، Mail، AirDrop) را باز می‌کند.

هر دو نیاز دارند Cove روی صفحه باز باشد و وقتی آن‌ها را می‌بندید `None` برمی‌گردانند.

## چه چیزهایی ممکن است اشتباه پیش برود

- `timeout`: صفحه در زمان مقرر بارگیری نشد. `timeout` را افزایش دهید (تا ۲۹۰ ثانیه) یا شبکه را بررسی کنید.
- `busy`: بیش از چهار صفحه `web.*` هم‌زمان در حال بارگیری هستند. صبر کنید و دوباره امتحان کنید.
- `invalid-input`: نشانی یک پیوند http یا https نیست.
- خروجی Markdown خالی است یا منوها در آن هستند: صفحه متن خود را خارج از `article` و `main` نگه می‌دارد. خط اول اسکریپت صفحه را به انتخابگر CSS درست تغییر دهید.

## گام‌های بعدی

- یک مثال کوتاه‌تر: `web_summary.mjs` در پوشه `cove-sdk` از Examples در Cove عنوان و متن یک صفحه را با `web.evaluate` می‌گیرد و روی دستگاه خلاصه می‌کند.
- به جای آن از یک صفحه عکس بگیرید: [web.screenshot](../reference/web.md#web.screenshot).
- متن ذخیره‌شده را روی دستگاه خلاصه کنید: [خلاصه کردن کلیپ‌بورد](summarize-clipboard.md).

# اجرای اسکریپت‌ها از Safari و برگه اشتراک‌گذاری

Cove دو افزونه iOS ارائه می‌دهد: یک **افزونه Safari** (برای اسکریپت‌های کاربری که صفحات وب را تغییر می‌دهند و اسکریپت‌های Cove که روی صفحه فعلی کار می‌کنند) و یک **افزونه اشتراک‌گذاری** (برای ارسال متن، لینک، عکس و فایل از هر برنامه‌ای به اسکریپت‌های شما).

## محل قرارگیری اسکریپت‌ها

اسکریپت‌های خود را در دو پوشه در بالاترین سطح پوشه Cove (در برنامه Files، مسیر On My iPhone/iPad › Cove) قرار دهید:

- `Safari Scripts`: اسکریپت‌های مربوط به Safari (اسکریپت‌های صفحه `*.user.js` و اسکریپت‌های Cove با پسوندهای `.py`، `.mjs`، `.js`، `.ts`، `.sh`).
- `Share Scripts`: اسکریپت‌های Cove که در برگه اشتراک‌گذاری iOS نمایش داده می‌شوند.

هر بار که از Cove خارج می‌شوید، Cove فهرست اسکریپت‌ها و فایل‌های `*.user.js` را در افزونه‌های خود کپی می‌کند. همچنین می‌توانید `Safari Scripts` را بلافاصله همگام‌سازی کنید و ببینید افزونه چه چیزی را مشاهده می‌کند:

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

## اسکریپت‌های کاربری Safari (`*.user.js`)

یک فایل `.user.js` در `Safari Scripts` مستقیماً داخل Safari و با APIهای استاندارد مرورگر اجرا می‌شود.

- **اجرای خودکار در سایت‌های منطبق**: یک هدر `// ==UserScript==` با `@match` یا `@include` (به همراه `@exclude`، `@exclude-match`، `@run-at`، `@inject-into` اختیاری) اضافه کنید.
- **اجرای درخواستی از منو**: `@match` و `@include` را حذف کنید. اسکریپت فقط زمانی اجرا می‌شود که آن را از منوی افزونه Safari انتخاب کنید و هر چه را `return` کند در منو نمایش داده می‌شود.
- **تحویل به Cove**: اسکریپت صفحه نمی‌تواند مستقیماً از APIهای دستگاه استفاده کند، بنابراین برای باز کردن Cove و اجرای یک اسکریپت Cove در `Safari Scripts` با صفحه فعلی و `data` اضافی خود، cove.run('script.py', data) را فراخوانی کنید.

این کد را با نام `Safari Scripts/reading_mode.user.js` ذخیره کنید:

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

افزونه را یک بار در **Settings › Apps › Safari › Extensions › Cove** روشن کنید و دسترسی آن را در سایت‌های مورد نظر خود مجاز نمایید.

## اجرای اسکریپت Cove روی صفحه فعلی Safari

هر اسکریپت `.py`، `.mjs`، `.js`، `.ts` یا `.sh` در `Safari Scripts` در منوی صفحه Safari › **Cove** ظاهر می‌شود. با انتخاب آن، URL صفحه، عنوان، متن انتخاب‌شده، متن ساده و HTML (هر کدام تا ۱ مگابایت) به Cove ارسال شده و اسکریپت اجرا می‌شود.

صفحه را با `extension.safari.getInput` بخوانید و یک خلاصه (به همراه کد JavaScript اختیاری برای اجرا در صفحه هنگام بازگشت به Safari) را با `extension.safari.setResult` ارسال کنید:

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

## مدیریت موارد اشتراک‌گذاری‌شده از هر برنامه (`Share Scripts`)

یک اسکریپت را در `Share Scripts` در بالاترین سطح پوشه Cove قرار دهید، سپس یک بار از Cove خارج شوید تا افزونه اشتراک‌گذاری از وجود آن مطلع شود.

1. در Photos، Safari، Notes یا Files، روی **Share** › **Cove** (برای بار اول زیر **More**) ضربه بزنید و اسکریپت خود را انتخاب کنید.
2. برگه اشتراک‌گذاری موارد را ذخیره می‌کند و می‌گوید Cove را باز کنید (افزونه‌های اشتراک‌گذاری iOS نمی‌توانند به‌تنهایی بین برنامه‌ها جابه‌جا شوند).
3. Cove را باز کنید: اگر کمتر از ۵ دقیقه گذشته باشد، اسکریپت شما بلافاصله اجرا می‌شود؛ بین ۵ دقیقه تا ۲۴ ساعت، Cove ابتدا از شما می‌پرسد.

موارد اشتراک‌گذاری‌شده را با `extension.share.getInput` بخوانید. هر مورد دارای `type` (`"text"`، `"url"`، `"image"` یا `"file"`) است. تصاویر و فایل‌ها در `~/Cove SDK/Shared` کپی می‌شوند:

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

## نمونه‌های آماده

Cove نمونه‌های کاملی را در **Examples › cove-sdk** ارائه می‌دهد:

- `Safari Scripts/reading_mode.user.js`: ظاهر مقالات ویکی‌پدیا را تغییر می‌دهد و دکمه Save اضافه می‌کند.
- `Safari Scripts/word_count.user.js`: کلمات را به‌صورت درخواستی از منوی افزونه Safari می‌شمارد.
- `Safari Scripts/page_to_markdown.py`: صفحه فعلی Safari و متن انتخاب‌شده را به‌عنوان Markdown ذخیره می‌کند و یک اعلان (toast) در Safari نشان می‌دهد.
- `Share Scripts/share_inbox.py`: متن، لینک، عکس و فایل‌های اشتراک‌گذاری‌شده را به `Share Inbox/Share Inbox.md` اضافه می‌کند.

آن دو پوشه را در بالاترین سطح پوشه Cove کپی کنید و یک بار از Cove خارج شوید تا آن‌ها را امتحان کنید. جزئیات کامل: [extension.safari](../reference/extension.md#extension.safari.getInput) و [extension.share](../reference/extension.md#extension.share.getInput).

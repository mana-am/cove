# خلاصه کردن متن کلیپ‌بورد با مدل روی دستگاه

`ai.local.generate` با مدل Apple روی دستگاه به درخواست پاسخ می‌دهد. اسکریپت می‌تواند متن کپی‌شده را بخواند، خلاصه کند و خلاصه را دوباره در کلیپ‌بورد بگذارد. همهٔ این کارها روی دستگاه و آفلاین انجام می‌شود.

## چه می‌سازید

مقاله یا پیام بلندی را کپی کنید و اسکریپت را اجرا کنید تا خلاصه‌ای سه‌جمله‌ای در پنجره‌ای نمایش داده شود. روی Copy بزنید تا خلاصه جای متن قبلی کلیپ‌بورد را بگیرد.

## چه نیاز دارید

- iOS یا iPadOS نسخهٔ ۲۶ یا جدیدتر و دستگاهی که از Apple Intelligence پشتیبانی کند. Apple Intelligence باید در Settings فعال باشد.
- Cove روی صفحه باز باشد تا اسکریپت بتواند کلیپ‌بورد را بخواند و پنجرهٔ هشدار را نمایش دهد.
- پردازش بدون اتصال به شبکه یا کلید API انجام می‌شود. همهٔ داده‌ها روی دستگاه می‌مانند.

این مدل کوچک برای خلاصه کردن، بازنویسی و استخراج جزئیات مناسب است. برای پاسخ به پرسش‌هایی که به دانسته‌های بیرون از متن نیاز دارند، قابل اتکا نیست.

## بررسی دسترسی به مدل

```python
import cove

print(cove.ai.local.get_status())
```

اگر مدل قابل استفاده باشد، `available` برابر true است. در غیر این صورت `reason` دلیل را نشان می‌دهد، مثل `os` (نسخهٔ سیستم از ۲۶ قدیمی‌تر است) یا `device`. `detail` جزئیات بیشتری می‌دهد، مثل `appleIntelligenceNotEnabled` یا `modelNotReady` (دانلود هنوز تمام نشده است). `message` جمله‌ای است که می‌توانید نمایش دهید.

<a id="in-python"></a>

## اسکریپت Python

فایل را با نام `Scripts/summarize.py` ذخیره کنید.

```python
import sys

import cove

status = cove.ai.local.get_status()
if not status["available"]:
    sys.exit(status["message"])

text = cove.paste()
if not text or not text.strip():
    sys.exit("The clipboard has no text.")

summary = cove.ai.local.generate(
    prompt=text[:12000],
    instructions="Summarize the text in at most three short sentences. Answer in the language of the text.",
    temperature=0,
)

choice = cove.ui.alert(title="Summary", message=summary, actions=["Copy", "Close"])
if choice == 0:
    cove.copy(text=summary)
    cove.ui.toast(text="Summary copied", style="success")
```

- `cove.paste()` و `cove.copy()` نام‌های کوتاه `cove.data.clipboard.read()` و `cove.data.clipboard.write()` هستند.
- `ui.alert` شمارهٔ دکمهٔ لمس‌شده را برمی‌گرداند. ۰ یعنی Copy. اگر پنجره بدون انتخاب بسته شود، `None` برمی‌گرداند.
- فقط ۱۲٬۰۰۰ نویسهٔ اول متن استفاده می‌شود. مدل در هر بار فقط مقدار محدودی می‌خواند و متن خیلی بلند باعث خطا می‌شود.

<a id="in-node"></a>

## اسکریپت Node

فایل را با نام `Scripts/summarize.mjs` ذخیره کنید.

```js
import { ai, data, ui } from 'cove';

const status = await ai.local.getStatus();
if (!status.available) {
  console.error(status.message);
  process.exit(1);
}

const text = await data.clipboard.read();
if (!text?.trim()) {
  console.error('The clipboard has no text.');
  process.exit(1);
}

const summary = await ai.local.generate({
  prompt: text.slice(0, 12000),
  instructions: 'Summarize the text in at most three short sentences. Answer in the language of the text.',
  temperature: 0,
});

const choice = await ui.alert({ title: 'Summary', message: summary, actions: ['Copy', 'Close'] });
if (choice === 0) {
  await data.clipboard.write({ text: summary });
  await ui.toast({ text: 'Summary copied', style: 'success' });
}
```

## اجرا

متنی کپی کنید، به Cove بروید و روی Run بزنید یا این فرمان را در ترمینال وارد کنید.

```sh
python3 Scripts/summarize.py
```

ممکن است سیستم برای جای‌گذاری متن از برنامه‌ای دیگر اجازه بخواهد. روی Allow Paste بزنید.

## پاسخ‌های ساختاریافته

`ai.local.generate_object` (در Node، `ai.local.generateObject`) داده‌ها را به شکل تعریف‌شده در JSON Schema برمی‌گرداند. برای نمونه می‌توانید فهرست کارهای خواسته‌شده در یک پیام را بگیرید.

```python
todo = cove.ai.local.generate_object(
    prompt=cove.paste(),
    schema={
        "type": "object",
        "properties": {
            "summary": {"type": "string", "description": "One sentence."},
            "actions": {"type": "array", "items": {"type": "string"}, "description": "Things someone has to do."},
        },
    },
)
for item in todo["actions"]:
    print("-", item)
```

پاسخ همیشه همین ساختار را دارد. `description` هر ویژگی مدل را راهنمایی می‌کند.

## مشکلات احتمالی

- `capability-unavailable` یعنی مدل در دسترس نیست. `ai.local.getStatus()` دلیل را نشان می‌دهد.
- `needs-foreground` یعنی خواندن کلیپ‌بورد و نمایش هشدار به Cove روی صفحه نیاز دارند. برای اجرای اسکریپت از میان‌بر پس‌زمینه، متن را به‌عنوان ورودی میان‌بر بدهید و خلاصه را در اعلان بفرستید. دکمهٔ ویجت نیز اسکریپت فعلی را اجرا نمی‌کند.
- `invalid-input` یعنی درخواست و پاسخ برای مدل بیش از حد طولانی‌اند یا زبان متن پشتیبانی نمی‌شود (`status["languages"]` فهرست زبان‌های پشتیبانی‌شده را می‌دهد).

```python
try:
    summary = cove.ai.local.generate(prompt=text)
except cove.CoveError as e:
    print(e.code, e)
```

## گام‌های بعدی

- نمونه‌های آماده در پوشهٔ `cove-sdk` بخش نمونه‌های Cove شامل `web_summary.mjs` (خلاصه کردن صفحهٔ وب یا توضیح دلیل در دسترس نبودن مدل) و `clipboard.mjs` (مرتب کردن متن کپی‌شده) هستند.
- خلاصه را آفلاین ترجمه کنید. [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- آن را با `cove.speak(text=summary)` بلند بخوانید.
- صفحه‌های وب را خلاصه کنید. [ذخیرهٔ صفحهٔ وب به‌صورت Markdown](save-web-page.md).

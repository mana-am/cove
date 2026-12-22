# متن عکس را کپی کنید

با `media.photoPicker.pickSingle` عکس را انتخاب می‌کنید و `media.scan.text` متن آن را روی دستگاه می‌خواند. با یک اسکریپت ده‌خطی می‌توانید متن عکس یک صفحه، تابلو یا رسید را کپی کنید.

## چه می‌سازید

اسکریپت را اجرا کنید و عکسی را انتخاب کنید. متن عکس چاپ و در کلیپ‌بورد کپی می‌شود.

## چه نیاز دارید

- Cove روی iPhone یا iPad که روی صفحه باز باشد، چون انتخاب‌گر عکس در یک پنجره نمایش داده می‌شود.
- انتخاب‌گر عکس سیستم فقط همان عکس انتخابی را در اختیار اسکریپت می‌گذارد و به مجوز نیاز ندارد. خواندن متن روی دستگاه انجام می‌شود و به شبکه هم نیازی نیست.

<a id="in-python"></a>

## اسکریپت Python

فایل را با نام `Scripts/photo_text.py` ذخیره کنید.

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

- `pick_single` عکس را در `~/Cove SDK/Photos` کپی می‌کند و `{path, type, width, height, ...}` را برمی‌گرداند. اگر انتخاب را لغو کنید، `None` برمی‌گرداند.
- `scan.text` مقدار `{text, lines}` را برمی‌گرداند. هر سطر شامل `text`، `confidence` (از ۰ تا ۱) و `box` است که جای سطر را به‌صورت نسبتی از ابعاد تصویر، از گوشهٔ بالا سمت چپ، مشخص می‌کند.
- عکس‌ها اغلب HEIC هستند. `scan.text` از HEIC، JPEG و PNG پشتیبانی می‌کند.

<a id="in-node"></a>

## اسکریپت Node

فایل را با نام `Scripts/photo-text.mjs` ذخیره کنید.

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

## اجرا

در ویرایشگر اسکریپت روی Run بزنید یا این فرمان را در ترمینال وارد کنید.

```sh
python3 Scripts/photo_text.py
```

اگر تصویر از قبل در پوشهٔ Cove باشد، می‌توانید از ترمینال هم متنش را بخوانید.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

مسیرها می‌توانند مطلق یا نسبت به پوشهٔ Cove (On My iPhone › Cove در برنامهٔ Files) باشند.

## نتیجهٔ بهتر

- اگر زبان‌ها را می‌دانید، آن‌ها را به‌ترتیب اولویت مشخص کنید، مثل `languages=["en-US", "zh-Hans"]`. در حالت پیش‌فرض، زبان‌ها خودکار تشخیص داده می‌شوند.
- `level="fast"` برای متن درشت و خوانا سریع‌تر است. حالت پیش‌فرض `accurate` برای نوشته‌های ریز نتیجهٔ بهتری می‌دهد.
- فقط سطرهایی را نگه دارید که مدل به آن‌ها اطمینان دارد. `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## راه‌های دیگر گرفتن تصویر

- برای انتخاب هم‌زمان چند عکس، `cove.media.photo_picker.pick(limit=0)` فهرستی برمی‌گرداند (۰ یعنی بدون محدودیت).
- برای گرفتن عکس تازه، از `cove.media.camera.take_photo()` استفاده کنید. بار اول برای استفاده از دوربین مجوز می‌خواهد.
- برای اسکن سند، `cove.media.scan.document()` اسکنر اسناد سیستم را باز می‌کند، کجی هر صفحه را اصلاح می‌کند و مسیر تصاویر صفحه‌ها را به‌ترتیب برمی‌گرداند. هر مسیر را به `scan.text` بدهید.
- برای پیدا کردن تازه‌ترین اسکرین‌شات، `cove.media.photo_library.get_latest(limit=1)` تازه‌ترین عکس‌ها و اسکرین‌شات‌ها را بدون انتخاب‌گر برمی‌گرداند. به دسترسی به کل کتابخانهٔ عکس نیاز دارد و سیستم بار اول مجوز می‌خواهد.
- برای خواندن کدهای QR و بارکد از تصویر، از `cove.media.scan.barcode_in_image(path=...)` استفاده کنید.

## مشکلات احتمالی

- `needs-foreground` یعنی انتخاب‌گر به Cove روی صفحه نیاز دارد. در میان‌بر پس‌زمینه، فایلی را بفرستید و فقط `scan.text` را فراخوانی کنید، چون به پنجره نیاز ندارد.
- `invalid-input` یعنی مسیر به فایلی اشاره نمی‌کند. مسیر باید مطلق یا نسبت به پوشهٔ Cove باشد.
- `permission-denied` فقط برای دوربین، اسکنر سند یا `photo_library.get_latest` رخ می‌دهد، آن هم وقتی دسترسی خاموش باشد. آن را در Settings › Apps › Cove فعال کنید.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## گام‌های بعدی

- نسخهٔ آمادهٔ اجرا، `photo_text.py`، در پوشهٔ `cove-sdk` بخش نمونه‌های Cove است. فایل `camera_and_photos.py` در همان پوشه عکس می‌گیرد، تصویری را در Photos ذخیره می‌کند و تازه‌ترین اسکرین‌شات را پیدا می‌کند.
- متن را خلاصه یا ترجمه کنید. [خلاصه کردن متن کلیپ‌بورد](summarize-clipboard.md) و [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- نتیجه را به‌عنوان یادآور ذخیره کنید. [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- همهٔ متدهای اسکن را ببینید. [مرجع media](../reference/media.md#media.scan.text).

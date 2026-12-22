# شروع به کار

ساخت اولین اسکریپت Cove SDK تنها چند دقیقه زمان می‌برد: یک اعلان ارسال می‌کند و با صدای بلند سلام می‌کند. تنها چیزی که نیاز دارید خود Cove است: ماژول `cove` (بخشی از Cove که اسکریپت‌های شما با آن ارتباط برقرار می‌کنند) به‌صورت پیش‌فرض داخل برنامه وجود دارد، بنابراین نیازی به نصب هیچ چیزی نیست.

## Python

یک فایل با نام `hello.py` در هر پوشه‌ای که در Cove باز کرده‌اید بسازید:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

دکمه ▶ (اجرا) را در گوشه بالا سمت راست ویرایشگر بزنید، یا در ترمینال Cove دستور `python3 hello.py` را وارد کنید. بار اول، iOS می‌پرسد که آیا Cove اجازه ارسال اعلان دارد یا خیر: روی Allow ضربه بزنید. سپس اعلان نمایش داده می‌شود و دستگاه شما عبارت «Hello from Cove» را بیان می‌کند.

در Python هر فراخوانی تا زمان اتمام کار صبر می‌کند و نتیجه را برمی‌گرداند. نام‌ها با خط زیرین (underscore) نوشته می‌شوند و هر پارامتر (مقداری که به فراخوانی می‌دهید) دارای نام است: `title="..."`.

### Cove Python و Linux Python

برنامه Cove شامل دو محیط Python است و ماژول `cove` در هر دو کار می‌کند:

- **Cove Python (`python3`، `pip`، دکمه ▶ Run، نوت‌بوک‌ها و Shortcuts)**: نسخه Python 3.14 که به‌صورت بومی داخل برنامه اجرا می‌شود. در چند میلی‌ثانیه شروع به کار می‌کند، به‌صورت آفلاین با NumPy، pandas، Matplotlib، SciPy، scikit-learn، Pillow، Plotly، SymPy، `scene`، `audio`، `photos`، `coreml`، `pygame` و `apple_fm_sdk` که از قبل نصب شده‌اند کار می‌کند و به شما امکان می‌دهد بسته‌های خالص Python را با `pip install` نصب کنید.
- **Linux Python (`python3-linux`، `pip-linux` یا `COVE_PYTHON_DISABLE=1`)**: محیط کامل Linux Python در ترمینال Cove. زمانی از آن استفاده کنید که یک بسته به کامپایل بومی C/Rust یا کتابخانه‌های سیستمی Linux نیاز دارد، یا زمانی که با فایل‌هایی خارج از پوشه‌های Cove کار می‌کنید.

## JavaScript و TypeScript

یک فایل با نام `hello.mjs` بسازید:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

دکمه ▶ (اجرا) را بزنید یا در ترمینال دستور `node hello.mjs` را وارد کنید. در Node هر فراخوانی یک Promise برمی‌گرداند: روش JavaScript برای گفتن اینکه «پاسخ کمی بعد می‌آید». برای منتظر ماندن، پیش از فراخوانی عبارت `await` را بنویسید. پارامترها در قالب یک آبجکت هستند: `{ title: '...' }`. پسوند `.mjs` به شما امکان می‌دهد در سطح بالای فایل از `await` استفاده کنید. در فایل `.js`، از `const { notify } = require('cove')` داخل یک تابع `async` استفاده کنید. TypeScript را ترجیح می‌دهید؟ نام فایل را `hello.ts` بگذارید: Cove آن را همان‌طور که هست اجرا می‌کند و ویرایشگر نوع تمام متدها را می‌شناسد.

## ترمینال

هر برنامه‌ای در ترمینال Cove می‌تواند با استفاده از `cove call` از SDK بهره ببرد؛ بنابراین در Bash، PHP، Ruby و برنامه‌های Linux نیز کار می‌کند:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

دستور `cove call` نام کامل متد و پارامترهای آن را به‌صورت JSON (داده‌های نوشته‌شده به شکل متن، مانند `{"text":"Hi"}`) دریافت می‌کند و نتیجه را به‌صورت JSON چاپ می‌کند. زمانی که نتیجه‌ای وجود ندارد (`null`، مثلاً پس از زدن Cancel)، چیزی چاپ نمی‌کند. دستور `cove methods` تمام متدها و اینکه آیا در حال حاضر قابل استفاده هستند یا خیر را فهرست می‌کند.

## پرسیدن یک سؤال

پنجره‌های گفتگو (Dialogs) به همین روش کار می‌کنند. این اسکریپت نام شما را می‌پرسد و به شما خوش‌آمد می‌گوید:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

وقتی روی Cancel ضربه می‌زنید، فراخوانی در Python مقدار `None` و در Node مقدار `null` را برمی‌گرداند. این موضوع خطا محسوب نمی‌شود.

## وقتی مشکلی پیش می‌آید

فراخوانی‌ای که کار نکند، خطایی همراه با یک کد که دلیل آن را توضیح می‌دهد ایجاد می‌کند:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

رایج‌ترین کدها: `permission-denied` (به یک مجوز پاسخ منفی داده‌اید؛ آن را در Settings › Apps › Cove تغییر دهید) و `needs-foreground` (متد چیزی را روی صفحه نمایش می‌دهد، بنابراین Cove باید باز باشد). تمام کدها به زبان ساده و همراه با راه‌حل: [وقتی مشکلی پیش می‌آید](troubleshooting.md).

## مثال‌های آماده اجرا

برنامه Cove دارای اسکریپت‌های نمونه کوتاه برای تمام بخش‌های SDK است. در Cove گزینه **File › Open Examples** را انتخاب کنید (یا آیکون Cove را لمس کرده و نگه دارید و **Examples & Courses** را انتخاب کنید)، پوشه `cove-sdk` را باز کنید، یک فایل را انتخاب کرده و ▶ را بزنید. صفحه [مثال‌ها](examples.md) همه آن‌ها را همراه با کاری که هرکدام انجام می‌دهد و مجوزی که ممکن است درخواست کند، فهرست کرده است.

- `hello_device.py`: اسکریپت‌های بالا در یک فایل: اطلاعات دستگاه، یک لرزش قابل لمس، و خواندن یک جمله با صدای بلند.
- `dialogs.py`: فیلدهای متنی، فهرست‌ها، تاریخ‌ها، هشدارها و بنرها.
- `notifications.py`: یک اعلان با دکمه‌هایی که با ضربه زدن روی آن، اسکریپت را دوباره اجرا می‌کند.
- `device_status.sh`: همان کار از طریق bash، با `cove call` و `jq`.

هر مثال، قابلیتی را که دستگاه ندارد (مثلاً شبیه‌ساز دوربین ندارد) با یک پیام کوتاه مدیریت می‌کند، بنابراین می‌توانید همه آن‌ها را اجرا کنید.

## مراحل بعدی

- ساخت یک ویجت صفحه اصلی: [ویجت آب](guides/water-widget.md).
- دریافت رویدادهای امروز در هر صبح: [برنامه صبحگاهی](guides/morning-agenda.md).
- اجرای یک اسکریپت از طریق Shortcuts یا Siri: [Shortcuts](guides/shortcuts.md).
- گفتگو با مدل روی دستگاه اپل با بسته Python خود اپل، با همان کدهای روی Mac: [بسته Python اپل (apple_fm_sdk)](apple-foundation-models.md).
- اجازه دهید یک دستیار هوش مصنوعی برایتان اسکریپت بنویسد: دستور **Cove SDK: Add Instructions for AI to This Project** را از Command Palette اجرا کنید، یا [استفاده با دستیارهای هوش مصنوعی](ai-assistants.md) را ببینید.
- باز کردن این مستندات از داخل Cove: دستور **Cove SDK: Open Documentation** را از Command Palette یا منوی Help اجرا کنید. این کار مستندات را به زبان شما در وب‌سایت باز می‌کند، یا در صورت آفلاین بودن، نسخه انگلیسی داخلی Cove را نمایش می‌دهد.
- مشاهده تمام متدها: [مرجع](reference/index.md).

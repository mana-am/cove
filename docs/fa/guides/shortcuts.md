# اجرای اسکریپت از Shortcuts و پیوندها

عمل‌های Cove در Shortcuts اسکریپت‌های Python، Node یا شل را بدون باز کردن Cove اجرا می‌کنند. `shortcuts.getInput` و `shortcuts.setOutput` متن ورودی و خروجی را ردوبدل می‌کنند، `shortcuts.run` از داخل اسکریپت میان‌بری را فراخوانی می‌کند و پیوندهای `cove://run` از هرجا اسکریپت را اجرا می‌کنند.

## عمل‌های Cove در Shortcuts

| عمل | کاربرد |
| --- | --- |
| **Run Python Code** | کدی را که وارد می‌کنید در Cove Python، بدون باز کردن Cove، اجرا می‌کند. آرگومان‌ها در `sys.argv[1:]` قرار می‌گیرند. متن چاپ‌شده را برمی‌گرداند. |
| **Run Python Script** | فایلی با پسوند `.py`، مثل `Scripts/report.py`، را از پوشهٔ Cove و بدون باز کردن برنامه اجرا می‌کند. آرگومان‌ها در `sys.argv[1:]` قرار می‌گیرند. |
| **Run Shell Command** | فرمانی را در محیط Linux برنامه، از پوشهٔ Cove و بدون باز کردن برنامه اجرا می‌کند. ورودی به ورودی استاندارد فرستاده می‌شود. برای Node (`node Scripts/tool.mjs`)، Bash و زبان‌های دیگر از آن استفاده کنید. |
| **Run Command in Cove** | Cove را باز می‌کند و فرمان را در ترمینالی تازه اجرا می‌کند تا خروجی آن را ببینید. |

همهٔ این عمل‌ها در خودکارسازی‌های شخصی و با Siri کار می‌کنند. برای سه عمل اول می‌توانید Stop if It Fails را فعال کنید تا اگر اسکریپت با خطا پایان یافت، میان‌بر متوقف شود.

## ورودی و خروجی

`shortcuts.getInput()` متنی را برمی‌گرداند که میان‌بر برای این اجرا در قسمت Input عمل **Run Shell Command** داده است. اگر اجرا از Shortcuts آغاز نشده باشد، `None` (در Node، `null`) برمی‌گرداند. برای عمل‌های Python، متن را در Arguments بدهید و آن را از `sys.argv` بخوانید.

`shortcuts.setOutput` خروجی عمل را مشخص می‌کند و جای تمام متن چاپ‌شده را می‌گیرد. متن به همان شکل و فهرست‌ها و اشیا به‌صورت متن JSON برمی‌گردند. اگر اجرا از Shortcuts آغاز نشده باشد، این متد false برمی‌گرداند.

نمونهٔ Python برای **Run Shell Command** با فرمان `python3 Scripts/words.py` و متنی در بخش Input در ادامه آمده است.

```python
import cove

text = cove.shortcuts.get_input() or ""
words = len(text.split())
print(f"Counting {words} words")  # shows in Cove's Recent Runs, not in the result
cove.shortcuts.set_output(value={"words": words, "characters": len(text)})
```

میان‌بر `{"words": 12, "characters": 64}` را دریافت می‌کند. برای خواندن مقادیر از Get Dictionary from Input استفاده کنید.

همین نمونه در Node با فرمان `node Scripts/words.mjs` اجرا می‌شود.

```js
import { shortcuts } from 'cove';

const text = (await shortcuts.getInput()) ?? '';
const words = text.split(/\s+/).filter(Boolean).length;
await shortcuts.setOutput({ value: { words, characters: text.length } });
```

همین کار در Bash با فرمان ترمینال انجام می‌شود.

```sh
text=$(cove call shortcuts.getInput | jq -r '. // ""')
cove call shortcuts.setOutput "$(jq -cn --arg v "${text^^}" '{value: $v}')"
```

## چه کارهایی بدون پنجره انجام می‌شوند

عمل‌های بالا، دکمه‌های ویجت و پیوندهای x-callback-url اسکریپت را بدون باز کردن Cove اجرا می‌کنند. در این حالت این نکته‌ها را در نظر بگیرید.

- متدهای بدون رابط کاربری کار می‌کنند، از جمله اعلان، تقویم، یادآورها، مخاطبان، فایل‌ها، Keychain، iCloud، `web.evaluate`، مدل روی دستگاه و ویجت‌ها.
- متدهایی که چیزی نمایش می‌دهند یا به حضور Cove روی صفحه نیاز دارند با `needs-foreground` خطا می‌دهند. این موارد شامل `ui.*`، انتخاب‌گرها، دوربین، پنل اشتراک‌گذاری، خواندن کلیپ‌بورد، موقعیت فعلی، بازخورد لمسی و `shortcuts.run` هستند.
- مجوزها فقط وقتی درخواست می‌شوند که Cove باز باشد. پیش از خودکارسازی، یک بار اسکریپت را در Cove اجرا کنید و به درخواست‌ها پاسخ دهید.
- برنامه‌های پس‌زمینه حافظهٔ کمتری دارند. سیستم ممکن است اسکریپت‌های سنگین (با آرایه‌های بزرگ NumPy یا جدول‌های حجیم Pandas) را متوقف کند. برای این موارد از **Run Command in Cove** استفاده کنید.

پیش از اجرا می‌توانید وضعیت را بررسی کنید. وقتی پنجره‌ای باز نیست، `cove.app.capabilities.get()["methods"]["ui.alert"]` مقدار `{"available": false, "reason": "needs-foreground"}` را نشان می‌دهد.

## اجرای میان‌بر از داخل اسکریپت

`shortcuts.run` برنامهٔ Shortcuts را باز می‌کند، میان‌بر را با نام دقیقش اجرا می‌کند، به Cove برمی‌گردد و خروجی میان‌بر را به‌صورت متن می‌دهد. Cove باید روی صفحه باز باشد.

```python
import cove

result = cove.shortcuts.run(name="Log Water", input="1 glass")
print(result)
```

```js
import { shortcuts } from 'cove';

console.log(await shortcuts.run({ name: 'Log Water', input: '1 glass' }));
```

اگر میان‌بر خروجی نداشته باشد یا آن را متوقف کنید، `None` (`null`) برمی‌گردد. اگر Shortcuts به Cove برنگردد، خطای `timeout` پس از `timeout` ثانیه (پیش‌فرض ۳۰۰) رخ می‌دهد. `shortcuts.open(name="Log Water")` فقط میان‌بر را نشان می‌دهد.

## اجرای اسکریپت با پیوند

هر برنامه، صفحهٔ وب یا میان‌بر (با Open URLs) می‌تواند اسکریپتی را در پوشهٔ Cove اجرا کند.

`cove://run?script=Scripts/report.py&arg=weekly&arg=pdf`

- `script` مسیر مطلق یا نسبی به پوشهٔ Cove است. اسکریپت‌های Python، Node (`.js`، `.mjs`، `.ts`)، PHP، Ruby و شل پشتیبانی می‌شوند.
- هر `arg` به یک آرگومان تبدیل می‌شود (`sys.argv[1:]`، `process.argv.slice(2)`).
- `input=` متنی اضافه می‌کند که اسکریپت آن را در `cove.context["input"]` پیدا می‌کند.
- Cove باز می‌شود و اسکریپت را در ترمینالی تازه اجرا می‌کند. بار اول یکی از گزینه‌های Run، Always Allow یا Cancel را از شما می‌پرسد. هر صفحهٔ وب می‌تواند چنین پیوندی را باز کند، پس فقط اجازهٔ اجرای اسکریپت‌های مورد اعتمادتان را بدهید.

برای اجرای اسکریپت بدون باز کردن ترمینال و دریافت خروجی، از قالب x-callback-url استفاده کنید.

`cove://x-callback-url/run?script=Scripts/words.py&input=Hello%20there&x-success=shortcuts://`

وقتی اسکریپت با وضعیت ۰ پایان می‌یابد، Cove نشانی `x-success` را با `result=<what it printed>` باز می‌کند. در غیر این صورت `x-error` را با `errorMessage` و `errorCode` باز می‌کند.

## اسکریپت از کجا اجرا شده است

`cove.context` در Python و `context` در Node به اسکریپت می‌گویند اجرا چطور آغاز شده است. در اجرای دستی و هنگام استفاده از عمل‌های Shortcuts مقدارشان `{}` است. برای حالت دوم از `shortcuts.getInput()` استفاده کنید.

| `source` | آغازکنندهٔ اجرا | داده‌های دیگر در زمینهٔ اجرا |
| --- | --- | --- |
| `link` | پیوند `cove://run` | `url`، `input` |
| `x-callback-url` | پیوند `cove://x-callback-url/run` | `url`، `input` |
| `notification` | لمس اعلانی که با `run` فرستاده شده | `notification` شامل `{id, action}` (`open` یا شناسهٔ دکمه) |
| `widget` | دکمه یا اسکریپت به‌روزرسانی ویجت | `widget` (شناسهٔ ویجت)، `action` (`button` یا `refresh`) |

```python
import cove

context = cove.context
if context.get("source") == "widget":
    print("Started by the widget", context["widget"])
```

```js
import { context } from 'cove';

if (context.source === 'notification') console.log('Tapped:', context.notification.action);
```

زمینهٔ اجرا به‌صورت JSON در متغیر محیطی `COVE_CONTEXT` قرار دارد تا اسکریپت‌های شل و زبان‌های دیگر هم بتوانند آن را بخوانند.

## مشکلات احتمالی

- اگر عمل خروجی ندارد، اسکریپت چیزی چاپ نکرده و `setOutput` را هم فراخوانی نکرده است. برای دیدن نتیجهٔ اجرا، Recent Runs را در Cove بررسی کنید. این بخش ویجت هم دارد.
- `needs-foreground` یعنی اسکریپت متدی را به کار برده که به Cove روی صفحه نیاز دارد. فهرست بالا را ببینید.
- `permission-denied` یعنی مجوزی رد شده است. آن را در Settings › Apps › Cove فعال کنید.
- اگر پیوند کاری نمی‌کند، مسیر `script` در پوشهٔ Cove وجود ندارد یا روی Cancel زده‌اید.

## گام‌های بعدی

- نمونه‌های آماده در پوشهٔ `cove-sdk` بخش نمونه‌های Cove شامل `shortcuts_io.sh` (ورودی و خروجی با Run Shell Command) و `run_from_link.py` (اجرای اسکریپت با پیوند `cove://run` یا موردی در Spotlight و بررسی `cove.context`) هستند.
- [برنامهٔ روزتان در یک اعلان صبحگاهی](morning-agenda.md) هر صبح با یک خودکارسازی اجرا می‌شود.
- [ذخیرهٔ صفحهٔ وب به‌صورت Markdown](save-web-page.md) از منوی اشتراک‌گذاری Safari و با یک میان‌بر اجرا می‌شود.
- جزئیات مجوزها، اجرای پس‌زمینه و خطاها را ببینید. [مفاهیم](../concepts.md).

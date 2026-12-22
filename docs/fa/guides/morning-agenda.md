# برنامهٔ روزتان در یک اعلان صبحگاهی

اسکریپتی حدوداً ۲۰ خطی رویدادهای امروز را از برنامهٔ Calendar می‌خواند و همه را در یک اعلان می‌فرستد. یک خودکارسازی در Shortcuts هر صبح آن را بدون باز کردن Cove اجرا می‌کند.

## چه می‌سازید

ساعت ۷:۰۰ اعلانی با عنوان «۳ رویداد امروز» می‌آید و هر رویداد را در یک خط نشان می‌دهد («۰۹:۳۰ جلسهٔ روزانه»، «۱۳:۰۰ ناهار با سم»). اگر برنامه‌ای نداشته باشید، اعلان همین را می‌گوید.

## چه نیاز دارید

- Cove روی iPhone یا iPad، همراه با پوشهٔ Cove در برنامهٔ Files (On My iPhone › Cove).
- دسترسی به تقویم‌ها و مجوز نمایش اعلان. هر دو مجوز بار اول درخواست می‌شوند، پس پیش از خودکارسازی یک بار اسکریپت را در Cove اجرا کنید.
- برنامهٔ Shortcuts برای اجرای روزانه.

<a id="in-python"></a>

## اسکریپت Python

فایل را با نام `Scripts/agenda.py` در پوشهٔ Cove ذخیره کنید.

```python
from datetime import date, datetime, timedelta

import cove

today = date.today()
events = cove.pim.calendar.get_events(
    start_date=today.isoformat(),
    end_date=(today + timedelta(days=1)).isoformat(),
)

lines = []
for event in events:
    if event["allDay"]:
        lines.append(f"All day  {event['title']}")
    else:
        start = datetime.fromisoformat(event["startDate"]).astimezone()
        lines.append(f"{start:%H:%M}  {event['title']}")

if lines:
    title = f"{len(lines)} event{'s' if len(lines) > 1 else ''} today"
    body = "\n".join(lines)
else:
    title, body = "Nothing planned today", "Enjoy the free day."

cove.notify(title=title, body=body, id="morning-agenda")
print(title)
print(body)
```

`get_events` همهٔ رویدادهای بین دو تاریخ را به‌ترتیب زمان برمی‌گرداند. رویدادهای تکرارشونده در هر روزی که برگزار می‌شوند یک بار می‌آیند. تاریخ‌ها به‌صورت متن ISO 8601 برمی‌گردند و `astimezone()` آن‌ها را به وقت محلی شما تبدیل می‌کند.

با این `id`، اعلان تازه جای اعلان دیروز را می‌گیرد و فقط یک اعلان در مرکز اعلان‌ها می‌ماند.

<a id="in-node"></a>

## اسکریپت Node

فایل را با نام `Scripts/agenda.mjs` ذخیره کنید.

```js
import { pim, extension } from 'cove';

const today = new Date();
const day = (d) => d.toLocaleDateString('en-CA'); // YYYY-MM-DD, local time
const tomorrow = new Date(today.getTime() + 24 * 60 * 60 * 1000);

const events = await pim.calendar.getEvents({ startDate: day(today), endDate: day(tomorrow) });

const lines = events.map((e) => {
  if (e.allDay) return `All day  ${e.title}`;
  const time = new Date(e.startDate).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  return `${time}  ${e.title}`;
});

const title = lines.length ? `${lines.length} event${lines.length > 1 ? 's' : ''} today` : 'Nothing planned today';
const body = lines.length ? lines.join('\n') : 'Enjoy the free day.';

await extension.notification.send({ title, body, id: 'morning-agenda' });
console.log(title);
console.log(body);
```

## یک بار در Cove اجرا کنید

فایل را باز کنید و روی Run بزنید یا این فرمان را در ترمینال وارد کنید.

```sh
python3 Scripts/agenda.py
```

Cove ابتدا برای دسترسی به تقویم‌ها و بعد برای نمایش اعلان‌ها اجازه می‌خواهد. هر دو بار Allow را بزنید. اعلان همان لحظه می‌آید، حتی اگر Cove باز باشد.

می‌توانید بخش‌های اسکریپت را جداگانه از ترمینال هم امتحان کنید.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

اولین بار که برنامه‌ای در ترمینال تقویم را می‌خواند، Cove یک بار برای دسترسی برنامه‌های ترمینال اجازه می‌خواهد.

## هر صبح اجرا کنید

1. برنامهٔ Shortcuts را باز کنید و روی Automation بزنید.
2. دکمهٔ + را بزنید، Time of Day را انتخاب کنید، ساعت را روی ۷:۰۰ و تکرار را روی Daily بگذارید و Run Immediately را انتخاب کنید.
3. عمل **Run Python Script** را از Cove اضافه کنید. مقدار Script را روی `Scripts/agenda.py` بگذارید.
4. برای نسخهٔ Node، به‌جای آن عمل **Run Shell Command** را با فرمان `node Scripts/agenda.mjs` اضافه کنید.

این عمل اسکریپت را بدون باز کردن Cove اجرا می‌کند و متن چاپ‌شده را برمی‌گرداند. فراخوانی‌های تقویم و اعلان به پنجره نیاز ندارند و در این حالت اجرا می‌شوند. پنجرهٔ گفت‌وگو در این حالت کار نمی‌کند. [مفاهیم](../concepts.md).

## مشکلات احتمالی

- `permission-denied` یعنی دسترسی به تقویم یا اعلان‌ها خاموش است. آن‌ها را در Settings › Apps › Cove فعال کنید.
- `needs-foreground` یعنی هنوز به درخواست مجوز پاسخ نداده‌اید. یک بار اسکریپت را در Cove اجرا کنید.
- اگر اعلان نمایش داده نمی‌شود، حالت‌های Focus و Settings › Notifications › Cove را بررسی کنید.

برای مدیریت خطاها در اسکریپت، از این الگو استفاده کنید.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## گام‌های بعدی

- نمونه‌های آماده در پوشهٔ `cove-sdk` بخش نمونه‌های Cove شامل `calendar_today.mjs` (رویدادهای امروز) و `notifications.py` (اعلان دکمه‌دار برای اجرای اسکریپت) هستند.
- یادآورهای امروز را با [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) و `due_before` اضافه کنید.
- آب‌وهوا را با [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) اضافه کنید. [موقعیت و آب‌وهوا](location-weather.md).
- برای زمان‌بندی اعلان از خود Cove، از `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` استفاده کنید. این فراخوانی متن ثابتی را تکرار می‌کند و خودکارسازی بالا هر روز متن تازه‌ای می‌سازد.

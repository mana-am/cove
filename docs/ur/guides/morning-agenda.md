# اپنے دن کی تفصیل صبح کے ایک نوٹیفکیشن میں

تقریباً 20 سطروں کی اسکرپٹ Calendar ایپ سے آج کے ایونٹس پڑھ کر ایک نوٹیفکیشن میں بھیجتی ہے۔ Shortcuts کی آٹومیشن اسے ہر صبح Cove کھولے بغیر چلاتی ہے۔

## آپ کیا بنائیں گے

صبح 7:00 بجے ایک نوٹیفکیشن دکھائی دیتا ہے، مثلاً ”آج 3 ایونٹس ہیں“۔ ہر ایونٹ کی الگ سطر ہوتی ہے، جیسے ”09:30 ٹیم میٹنگ“ یا ”13:00 سیم کے ساتھ دوپہر کا کھانا“۔ جس دن کچھ طے نہ ہو، نوٹیفکیشن یہ بھی بتاتا ہے۔

## آپ کو کیا چاہیے

- iPhone یا iPad پر Cove اور Files ایپ میں Cove کا فولڈر (On My iPhone › Cove)۔
- کیلنڈرز تک رسائی اور نوٹیفکیشن دکھانے کی اجازت۔ دونوں اجازتیں پہلی بار مانگی جاتی ہیں، اس لیے آٹومیشن بنانے سے پہلے اسکرپٹ ایک بار Cove میں چلائیں۔
- اسکرپٹ روزانہ چلانے کے لیے Shortcuts ایپ۔

<a id="in-python"></a>

## Python میں اسکرپٹ

اسے Cove کے فولڈر میں `Scripts/agenda.py` کے نام سے محفوظ کریں۔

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

`get_events` دونوں تاریخوں کے درمیان تمام ایونٹس وقت کی ترتیب سے دیتا ہے۔ دہرایا جانے والا ایونٹ ہر اس دن ایک بار دکھائی دیتا ہے جس دن وہ ہوتا ہے۔ تاریخیں ISO 8601 متن میں ملتی ہیں اور `astimezone()` انہیں آپ کے مقامی وقت میں بدلتا ہے۔

`id` کی وجہ سے نیا نوٹیفکیشن کل والے کی جگہ لیتا ہے، اس لیے Notification Center میں صرف ایک رہتا ہے۔

<a id="in-node"></a>

## Node میں اسکرپٹ

اسے `Scripts/agenda.mjs` کے نام سے محفوظ کریں۔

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

## ایک بار Cove میں چلائیں

فائل کھول کر Run پر ٹیپ کریں یا ٹرمینل میں یہ لکھیں۔

```sh
python3 Scripts/agenda.py
```

Cove پہلے کیلنڈرز تک رسائی اور پھر نوٹیفکیشن دکھانے کی اجازت مانگتا ہے۔ دونوں بار Allow پر ٹیپ کریں۔ Cove کھلا ہو تب بھی نوٹیفکیشن فوراً دکھائی دیتا ہے۔

آپ ٹرمینل میں دونوں کام الگ الگ بھی آزما سکتے ہیں۔

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

جب کوئی ٹرمینل پروگرام پہلی بار آپ کا کیلنڈر پڑھتا ہے تو Cove ایک بار پوچھتا ہے کہ کیا ٹرمینل پروگرام ایسا کر سکتے ہیں۔

## ہر صبح چلائیں

1. Shortcuts ایپ کھولیں اور Automation پر ٹیپ کریں۔
2. پلس بٹن پر ٹیپ کریں، Time of Day منتخب کریں، 7:00 اور Daily سیٹ کریں، پھر Run Immediately منتخب کریں۔
3. Cove کا **Run Python Script** ایکشن شامل کریں۔ Script میں `Scripts/agenda.py` دیں۔
4. Node ورژن کے لیے **Run Shell Command** شامل کریں اور کمانڈ `node Scripts/agenda.mjs` دیں۔

ایکشن Cove کھولے بغیر اسکرپٹ چلاتا ہے اور اس کا پرنٹ کیا ہوا متن واپس دیتا ہے۔ کیلنڈر اور نوٹیفکیشن کی کالز ونڈو کے بغیر کام کرتی ہیں۔ ڈائیلاگ کے لیے ونڈو چاہیے۔ [بنیادی تصورات](../concepts.md) دیکھیں۔

## ممکنہ مسائل

- `permission-denied` کا مطلب ہے کیلنڈر تک رسائی یا نوٹیفکیشن بند ہیں۔ انہیں Settings › Apps › Cove میں آن کریں۔
- `needs-foreground` کا مطلب ہے اجازت کے سوال کا ابھی جواب نہیں دیا گیا۔ اسکرپٹ ایک بار Cove میں چلائیں۔
- نوٹیفکیشن دکھائی نہ دے تو Focus موڈز اور Settings › Notifications › Cove دیکھیں۔

خرابی کو اسکرپٹ میں خود سنبھالنے کے لیے یہ طریقہ استعمال کریں۔

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## اگلے مرحلے

- Cove کے Examples میں `cove-sdk` فولڈر سے `calendar_today.mjs` (آج کے ایونٹس) اور `notifications.py` (اسکرپٹ چلانے والے بٹنوں کا نوٹیفکیشن) براہ راست چلائیں۔
- [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) اور `due_before` سے آج کی یاد دہانیاں شامل کریں۔
- [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) سے موسم شامل کریں۔ [مقام اور موسم](location-weather.md) دیکھیں۔
- Cove سے براہ راست نوٹیفکیشن شیڈول کرنے کے لیے `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` استعمال کریں۔ یہ روز وہی متن بھیجتا ہے۔ اوپر دی گئی آٹومیشن روز نیا متن بناتی ہے۔

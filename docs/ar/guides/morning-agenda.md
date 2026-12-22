# يومك في إشعار صباحي واحد

يقرأ سكربت من نحو 20 سطرًا أحداث اليوم من تطبيق التقويم ويجمعها في إشعار واحد. وتشغّله أتمتة في تطبيق الاختصارات كل صباح دون فتح Cove.

## ما ستنشئه

عند الساعة 7:00 يظهر إشعار بعنوان «3 أحداث اليوم»، وفيه سطر لكل حدث، مثل «09:30 اجتماع الفريق اليومي» و«13:00 غداء مع سام». وإذا كان جدولك خاليًا، يخبرك بذلك.

## ما تحتاج إليه

- تطبيق Cove على iPhone أو iPad، ومجلد Cove في تطبيق الملفات (على الـ iPhone الخاص بي › Cove).
- إذن الوصول إلى تقاويمك وإذن عرض الإشعارات. يطلب Cove الإذنين في المرة الأولى، لذا شغّل السكربت فيه مرة قبل إعداد الأتمتة.
- تطبيق الاختصارات للتشغيل اليومي.

<a id="in-python"></a>

## السكربت بلغة Python

احفظه باسم `Scripts/agenda.py` في مجلد Cove.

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

تعيد `get_events` كل الأحداث بين التاريخين، بدءًا بالأبكر. يظهر الحدث المتكرر مرة واحدة في كل يوم يقع فيه. وتأتي التواريخ على هيئة نص بتنسيق ISO 8601، وتحولها `astimezone()` إلى توقيتك المحلي.

يتيح `id` للإشعار الجديد أن يحل محل إشعار الأمس، فيحتفظ مركز الإشعارات بإشعار واحد فقط.

<a id="in-node"></a>

## السكربت في Node

احفظه باسم `Scripts/agenda.mjs`.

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

## شغّله مرة في Cove

افتح الملف واضغط على «تشغيل»، أو اكتب في الوحدة الطرفية:

```sh
python3 Scripts/agenda.py
```

يطلب Cove الوصول إلى تقاويمك ثم إذن عرض الإشعارات. اضغط على «السماح» في المرتين. يظهر الإشعار فورًا، حتى إذا كان Cove مفتوحًا.

يمكنك أيضًا تجربة استدعاء التقويم وإرسال الإشعار من الوحدة الطرفية:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

عندما يقرأ برنامج في الوحدة الطرفية تقويمك للمرة الأولى، يسألك Cove مرة واحدة عما إذا كنت تسمح لبرامج الوحدة الطرفية بذلك.

## شغّله كل صباح

1. افتح تطبيق الاختصارات واضغط على «الأتمتة».
2. اضغط على زر الإضافة، واختر «وقت من اليوم»، واضبط الوقت على 7:00 والتكرار على «يوميًا»، ثم اختر «تشغيل فورًا».
3. أضف إجراء **تشغيل سكربت Python** من Cove. اضبط حقل السكربت على `Scripts/agenda.py`.
4. لتشغيل نسخة Node، أضف إجراء **تشغيل أمر Shell** واستخدم الأمر `node Scripts/agenda.mjs`.

يشغّل الإجراء السكربت دون فتح Cove ويعيد ما طبعه. تعمل استدعاءات التقويم والإشعارات هنا لأنها لا تحتاج إلى نافذة. وتحتاج مربعات الحوار إلى نافذة، كما يوضح قسم [المفاهيم](../concepts.md).

## المشكلات المحتملة

- `permission-denied` يعني أن الوصول إلى التقويم أو عرض الإشعارات معطّل. فعّل الإذن من الإعدادات › التطبيقات › Cove.
- `needs-foreground` يعني أنك لم تجب بعد عن طلب الإذن. شغّل السكربت مرة في Cove.
- إذا لم يظهر الإشعار، فتحقق من أوضاع التركيز ومن الإعدادات › الإشعارات › Cove.

لمعالجة الأخطاء في السكربت:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## الخطوات التالية

- في مجلد `cove-sdk` ضمن أمثلة Cove، تجد `calendar_today.mjs` لعرض أحداث اليوم و`notifications.py` لعرض إشعار بأزرار تشغّل سكربتًا.
- أضف تذكيرات اليوم باستخدام [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) و`due_before`.
- أضف حالة الطقس باستخدام [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). راجع [الموقع والطقس](location-weather.md).
- يمكنك جدولة الإشعار من Cove باستخدام `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` لتكرار نص ثابت. أما الأتمتة أعلاه فتنشئ نصًا جديدًا كل يوم.

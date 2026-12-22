# כל היום בעדכון בוקר אחד

סקריפט בן כ-20 שורות קורא את אירועי היום מהיישום ״לוח שנה״ ושולח אותם בעדכון אחד. אוטומציה ב״קיצורים״ מריצה אותו בכל בוקר בלי לפתוח את Cove.

## מה בונים

בשעה 7:00 מופיע עדכון עם הכותרת ״3 אירועים היום״ ושורה לכל אירוע (״09:30 ישיבת צוות״, ״13:00 ארוחת צהריים עם סם״). כשאין תוכניות לאותו יום, העדכון מציין זאת.

## מה צריך

- Cove ב-iPhone או ב-iPad, עם התיקייה של Cove ביישום ״קבצים״ (ב-iPhone שלי › Cove).
- גישה ללוחות השנה והרשאה להציג עדכונים. Cove מבקשת את שתיהן בפעם הראשונה, אז הריצו את הסקריפט פעם אחת ב-Cove לפני הגדרת האוטומציה.
- היישום ״קיצורים״ להפעלה היומית.

<a id="in-python"></a>

## הסקריפט ב-Python

שמרו אותו בשם `Scripts/agenda.py` בתיקייה של Cove.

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

`get_events` מחזירה את כל האירועים בין שני התאריכים, לפי סדר כרונולוגי. אירועים חוזרים מופיעים פעם אחת בכל יום שבו הם מתקיימים. התאריכים מוחזרים כטקסט בפורמט ISO 8601, ו-`astimezone()` ממירה אותם לשעה המקומית.

הערך של `id` גורם לעדכון החדש להחליף את העדכון מאתמול, כך שבמרכז העדכונים נשאר רק עדכון אחד.

<a id="in-node"></a>

## הסקריפט ב-Node

שמרו אותו בשם `Scripts/agenda.mjs`.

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

## הרצה ראשונה ב-Cove

פתחו את הקובץ והקישו על ״הפעלה״, או הקלידו במסוף את הפקודה הבאה.

```sh
python3 Scripts/agenda.py
```

Cove מבקשת גישה ללוחות השנה ואז הרשאה להציג עדכונים. הקישו על ״אפשר״ בשתי הפעמים. העדכון מופיע מיד, גם כש-Cove פתוחה.

אפשר גם לבדוק כל חלק בנפרד מהמסוף.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

כשתוכנית מסוף מנסה לקרוא את לוח השנה בפעם הראשונה, Cove מבקשת אישור חד-פעמי לאפשר זאת לתוכניות מסוף.

## הפעלה בכל בוקר

1. פתחו את היישום ״קיצורים״ והקישו על ״אוטומציה״.
2. הקישו על כפתור הפלוס, בחרו ״שעה ביום״, הגדירו 7:00 ו״מדי יום״ ובחרו ״הפעלה מיידית״.
3. הוסיפו את הפעולה **הרצת סקריפט Python** של Cove. בשדה ״סקריפט״ בחרו `Scripts/agenda.py`.
4. לגרסת Node, הוסיפו במקומה את הפעולה **הרצת פקודת מעטפת** עם הפקודה `node Scripts/agenda.mjs`.

הפעולה מריצה את הסקריפט בלי לפתוח את Cove ומחזירה את מה שהוא הדפיס. פעולות בלוח השנה ושליחת עדכונים אינן דורשות חלון, ולכן הן זמינות כאן. תיבות דו-שיח דורשות חלון. פרטים נוספים ב[מושגי יסוד](../concepts.md).

## מה עלול להשתבש

- `permission-denied` מציינת שהגישה ללוח השנה או הצגת העדכונים כובתה. הפעילו את ההרשאה דרך הגדרות › יישומים › Cove.
- `needs-foreground` מציינת שעדיין לא נענתה בקשת ההרשאה. הריצו את הסקריפט פעם אחת ב-Cove.
- אם העדכון אינו מופיע, בדקו את מצבי ״ריכוז״ ואת הגדרות › עדכונים › Cove.

כך תוכלו לטפל בשגיאות בסקריפט.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## לאן ממשיכים

- בתיקייה `cove-sdk` בדוגמאות של Cove יש קבצים מוכנים להרצה. `calendar_today.mjs` מציג את אירועי היום, ו-`notifications.py` מציג עדכון עם כפתורים שמריצים סקריפט.
- הוסיפו את התזכורות להיום בעזרת [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) ו-`due_before`.
- הוסיפו את מזג האוויר בעזרת [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (ראו [מיקום ומזג אוויר](location-weather.md)).
- אפשר גם לתזמן את העדכון ישירות מ-Cove. הקריאה `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` שולחת טקסט קבוע שוב ושוב. האוטומציה שבמדריך מרכיבה טקסט חדש בכל יום.

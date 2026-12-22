# Өдрийн хуваарь нэг мэдэгдлээр

20 орчим мөртэй скрипт Calendar аппаас өнөөдрийн үйл явдлуудыг уншиж, нэг мэдэгдлээр илгээнэ. Shortcuts-ийн автоматжуулалт үүнийг өглөө бүр Cove-г нээхгүйгээр ажиллуулна.

## Юу хийх вэ

7:00 цагт «Өнөөдөр 3 үйл явдалтай» гэсэн мэдэгдэл гарч, үйл явдал бүрийг нэг мөрөөр харуулна («09:30 Багийн уулзалт», «13:00 Сэмтэй өдрийн хоол»). Төлөвлөсөн зүйлгүй өдөр үүнийг мөн мэдэгдэнэ.

## Юу хэрэгтэй вэ

- iPhone эсвэл iPad дээр Cove, мөн Files апп дотор Cove-ийн хавтас (On My iPhone › Cove).
- Хуанли унших болон мэдэгдэл харуулах зөвшөөрөл. Эхний удаа хоёуланг нь асуух тул автоматжуулахаасаа өмнө скриптийг Cove-д нэг удаа ажиллуулаарай.
- Өдөр бүр ажиллуулахад Shortcuts апп хэрэгтэй.

<a id="in-python"></a>

## Python скрипт

Cove-ийн хавтаст `Scripts/agenda.py` нэрээр хадгалаарай.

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

`get_events` хоёр огнооны хоорондох бүх үйл явдлыг эхлэх цагаар нь эрэмбэлж буцаана. Давтагддаг үйл явдал болох өдөр бүрдээ нэг удаа гарна. Огноо ISO 8601 текстээр ирэх бөгөөд `astimezone()` таны орон нутгийн цагт хөрвүүлнэ.

Ижил `id` өгснөөр шинэ мэдэгдэл өчигдрийнхийг орлож, мэдэгдлийн төвд ганцхан мэдэгдэл үлдэнэ.

<a id="in-node"></a>

## Node скрипт

`Scripts/agenda.mjs` нэрээр хадгалаарай.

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

## Cove-д нэг удаа ажиллуулах

Файлаа нээгээд Run товчийг дарна уу. Эсвэл терминалд дараах командыг бичээрэй.

```sh
python3 Scripts/agenda.py
```

Cove эхлээд хуанлид хандах, дараа нь мэдэгдэл харуулах зөвшөөрөл асууна. Хоёр удаа Allow товчийг дараарай. Cove нээлттэй байсан ч мэдэгдэл шууд гарна.

Хоёр үйлдлийг терминалаас тусад нь туршиж болно.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Терминалын програм хуанлийг анх уншихад Cove терминалын програмуудад үүнийг зөвшөөрөх эсэхийг нэг удаа асууна.

## Өглөө бүр ажиллуулах

1. Shortcuts аппыг нээгээд Automation дээр товшино.
2. Нэмэх товчийг дарж Time of Day-ийг сонгоод 7:00, Daily, Run Immediately гэж тохируулна.
3. Cove-ийн **Run Python Script** үйлдлийг нэмнэ. Script талбарт `Scripts/agenda.py`-г сонгоно.
4. Node хувилбарт **Run Shell Command** үйлдлийг нэмж, `node Scripts/agenda.mjs` командыг оруулна.

Үйлдэл Cove-г нээлгүйгээр скриптийг ажиллуулж, хэвлэсэн үр дүнг нь буцаана. Хуанли унших, мэдэгдэл илгээхэд цонх хэрэггүй тул энд ажиллана. Харилцах цонх харуулахад Cove дэлгэцэд нээлттэй байх шаардлагатай. [Үндсэн ойлголтууд](../concepts.md)

## Алдаа гарвал

- `permission-denied` — хуанлийн хандалт эсвэл мэдэгдлийг унтраасан байна. Settings › Apps › Cove хэсгээс асаагаарай.
- `needs-foreground` — зөвшөөрөл асуухад хариулаагүй байна. Скриптийг Cove-д нэг удаа ажиллуулаарай.
- Мэдэгдэл гарахгүй байвал Focus горимууд болон Settings › Notifications › Cove хэсгийг шалгаарай.

Алдааг скрипт дотроо ингэж зохицуулж болно.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Дараагийн алхам

- Cove-ийн Examples доторх `cove-sdk` хавтаст шууд ажиллуулах `calendar_today.mjs` (өнөөдрийн үйл явдлууд) болон `notifications.py` (скрипт ажиллуулдаг товчтой мэдэгдэл) жишээнүүд бий.
- Өнөөдрийн сануулгуудыг `due_before` параметрээр нэмээрэй. [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders)
- Өнөөдрийн цаг агаарыг нэмээрэй. [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent), [Байршил, цаг агаар](location-weather.md)
- Cove-оос мэдэгдэл товлохдоо `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` ашиглавал ижил текстийг давтан илгээнэ. Дээрх автоматжуулалт өдөр бүр шинэ текст үүсгэнэ.

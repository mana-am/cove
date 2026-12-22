# Бүгінгі жоспарыңыз бір таңғы хабарландыруда

Жиырма шақты жолдан тұратын скрипт «Күнтізбе» қолданбасынан бүгінгі іс-шараларды оқып, бір хабарландырумен жібереді. «Пәрмендер» автоматтандыруы оны күн сайын таңертең Cove-ты ашпай іске қосады.

## Не жасайсыз

Сағат 7:00-де «Бүгін 3 іс-шара» деген хабарландыру шығады. Әр іс-шара жеке жолда көрсетіледі («09:30 Таңғы жиналыс», «13:00 Сэммен түскі ас»). Жоспарсыз күндері хабарландыру соны айтады.

## Не қажет

- iPhone немесе iPad-та Cove және «Файлдар» қолданбасында Cove қалтасы («Менің iPhone құрылғымда › Cove»).
- Күнтізбелерді оқуға және хабарландыру көрсетуге рұқсат. Екеуі де алғаш рет сұралады, сондықтан автоматтандырмас бұрын скриптті Cove-та бір рет іске қосыңыз.
- Күн сайын іске қосу үшін «Пәрмендер» қолданбасы.

<a id="in-python"></a>

## Python скрипті

Cove қалтасына `Scripts/agenda.py` деп сақтаңыз.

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

`get_events` екі күннің арасындағы барлық іс-шараны уақыт ретімен қайтарады. Қайталанатын іс-шара өтетін әр күні бір рет көрсетіледі. Күндер ISO 8601 пішіміндегі мәтін түрінде келеді. `astimezone()` оларды жергілікті уақытқа ауыстырады.

`id` арқылы жаңа хабарландыру кешегісінің орнын басады. Хабарландырулар орталығында біреуі ғана қалады.

<a id="in-node"></a>

## Node скрипті

`Scripts/agenda.mjs` деп сақтаңыз.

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

## Cove-та бір рет іске қосу

Файлды ашып, «Іске қосу» түймесін түртіңіз немесе терминалға мына пәрменді енгізіңіз:

```sh
python3 Scripts/agenda.py
```

Cove алдымен күнтізбелерді оқуға, содан кейін хабарландыру көрсетуге рұқсат сұрайды. Екі жолы да «Рұқсат ету» түймесін түртіңіз. Хабарландыру бірден шығады, Cove ашық тұрса да көрінеді.

Әр әрекетті терминалдан жеке тексеруге болады:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Терминал бағдарламасы күнтізбені алғаш оқығанда, Cove терминал бағдарламаларына бұған рұқсат беруді бір рет сұрайды.

## Күн сайын таңертең іске қосу

1. «Пәрмендер» қолданбасын ашып, «Автоматтандыру» бөлімін түртіңіз.
2. Плюс түймесін басып, «Тәулік уақыты» тармағын таңдаңыз. 7:00 уақытын және «Күн сайын» жиілігін қойып, «Бірден іске қосу» пәрменін таңдаңыз.
3. Cove ұсынған **Python скриптін іске қосу** әрекетін қосыңыз. «Скрипт» өрісіне `Scripts/agenda.py` жолын қойыңыз.
4. Node нұсқасы үшін **Қабықша пәрменін іске қосу** әрекетін қосып, `node Scripts/agenda.mjs` пәрменін беріңіз.

Әрекет скриптті Cove-ты ашпай орындап, оның шығарған мәтінін қайтарады. Күнтізбе мен хабарландыру әдістеріне терезе қажет емес, сондықтан олар осы режимде жұмыс істейді. Диалогқа терезе қажет. [Негізгі ұғымдар](../concepts.md).

## Қате шықса

- `permission-denied` — күнтізбеге қол жеткізу немесе хабарландыру көрсету өшірілген. Оларды «Реттеулер › Қолданбалар › Cove» бөлімінен қосыңыз.
- `needs-foreground` — рұқсат сұрағына әлі жауап берілмеген. Скриптті Cove-та бір рет іске қосыңыз.
- Хабарландыру көрінбесе, «Фокус» режимдерін және «Реттеулер › Хабарландырулар › Cove» бөлімін тексеріңіз.

Қатені скрипт ішінде өңдеу мысалы:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Келесі қадамдар

- Cove мысалдарының `cove-sdk` қалтасынан `calendar_today.mjs` (бүгінгі іс-шаралар) және `notifications.py` (скрипт іске қосатын түймелері бар хабарландыру) файлдарын табасыз.
- Бүгінгі еске салғыштарды қосу үшін [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) әдісі мен `due_before` параметрін қолданыңыз.
- Ауа райын [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) арқылы қосыңыз. [Орын және ауа райы](location-weather.md).
- Хабарландыруды Cove ішінен де жоспарлауға болады. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` бір мәтінді күн сайын қайталайды. Жоғарыдағы автоматтандыру күн сайын жаңа мәтін құрастырады.

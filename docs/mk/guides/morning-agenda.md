# Вашиот ден во едно утринско известување

Скрипта од околу 20 реда ги чита денешните настани од Calendar и ги испраќа во едно известување. Автоматизација во Shortcuts ја стартува секое утро без да го отвори Cove.

## Што ќе направите

Во 7:00 се појавува известување „3 настани денес“, со по еден ред за секој настан („09:30 Утрински состанок“, „13:00 Ручек со Сем“). Ако денот е слободен, ќе добиете порака дека немате ништо планирано.

## Што ви треба

- Cove на iPhone или iPad, со папка на Cove во Files (On My iPhone › Cove).
- Пристап до календарите и дозвола за известувања. Двете се бараат при првото извршување, па стартувајте ја скриптата еднаш во Cove пред да ја автоматизирате.
- Апликацијата Shortcuts за секојдневно извршување.

<a id="in-python"></a>

## Скриптата во Python

Зачувајте ја како `Scripts/agenda.py` во папката на Cove.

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

`get_events` ги враќа сите настани меѓу двата датума, почнувајќи од најраниот. Настаните што се повторуваат се појавуваат еднаш за секој ден кога се одржуваат. Датумите се враќаат како текст во формат ISO 8601, а `astimezone()` ги претвора во вашето локално време.

Со `id`, новото известување го заменува вчерашното, па во Notification Center останува само едно.

<a id="in-node"></a>

## Скриптата во Node

Зачувајте ја како `Scripts/agenda.mjs`.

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

## Стартувајте ја еднаш во Cove

Отворете ја датотеката и допрете Run или внесете ја командата во терминалот.

```sh
python3 Scripts/agenda.py
```

Cove прво бара пристап до календарите, а потоа дозвола за известувања. Допрете Allow и двата пати. Известувањето се појавува веднаш, дури и додека Cove е отворен.

Од терминалот можете одделно да ги пробате читањето настани и испраќањето известување.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Првиот пат кога терминалска програма го чита календарот, Cove еднократно бара дозвола за пристап од терминалските програми.

## Стартувајте ја секое утро

1. Отворете ја апликацијата Shortcuts и допрете Automation.
2. Допрете го копчето со плус, изберете Time of Day, поставете 7:00 и Daily, па изберете Run Immediately.
3. Додајте го дејството **Run Python Script** од Cove. Во Script внесете `Scripts/agenda.py`.
4. За верзијата во Node додајте **Run Shell Command** со командата `node Scripts/agenda.mjs`.

Дејството ја стартува скриптата без да го отвори Cove и го враќа испечатениот текст. Календарот и известувањата работат и без прозорец. За дијалозите, пак, потребен е отворен прозорец. Видете [Основни поими](../concepts.md).

## Што може да тргне наопаку

- `permission-denied`. Исклучен е пристапот до календарот или до известувањата. Вклучете го во Settings › Apps › Cove.
- `needs-foreground`. Барањето за дозвола сè уште нема одговор. Стартувајте ја скриптата еднаш во Cove.
- Известувањето не се појавува. Проверете ги режимите Focus и Settings › Notifications › Cove.

Грешките можете да ги обработите во скриптата.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Следни чекори

- Во папката `cove-sdk` во Examples во Cove има готови примери, `calendar_today.mjs` (денешните настани) и `notifications.py` (известување со копчиња што стартува скрипта).
- Додајте ги денешните потсетници со [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) и `due_before`.
- Додајте временска прогноза со [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (видете [Локација и временска прогноза](location-weather.md)).
- Можете да го закажете известувањето и од Cove. Со `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` се повторува истиот текст, а автоматизацијата погоре составува нов текст секој ден.

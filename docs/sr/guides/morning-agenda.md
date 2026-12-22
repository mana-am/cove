# Ваш дан у једном јутарњем обавештењу

Скрипта од двадесетак редова чита данашње догађаје из апликације Календар и шаље их у једном обавештењу. Аутоматизација у апликацији Пречице покреће је сваког јутра без отварања апликације Cove.

## Шта ћете направити

У 7:00 појавиће се обавештење „Данас имате 3 догађаја“, с по једним редом за сваки догађај („09:30 Јутарњи састанак“, „13:00 Ручак са Семом“). Ако за тај дан нема планова, обавештење ће вам то рећи.

## Шта вам је потребно

- Cove на уређају iPhone или iPad, са фасциклом апликације Cove у апликацији Датотеке (На мом iPhone-у › Cove).
- Дозволе за приступ календарима и приказ обавештења. Cove тражи обе при првом покретању, па скрипту једном покрените у апликацији пре него што је аутоматизујете.
- Апликација Пречице за свакодневно покретање.

<a id="in-python"></a>

## Скрипта у Python-у

Сачувајте је као `Scripts/agenda.py` у фасцикли апликације Cove.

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

Метода `get_events` враћа све догађаје између два датума, од најранијег. Догађаји који се понављају појављују се једном за сваки дан кад се одржавају. Датуми стижу као текст у формату ISO 8601, а `astimezone()` их претвара у локално време.

Захваљујући параметру `id`, ново обавештење замењује јучерашње, па у Центру за обавештења остаје само једно.

<a id="in-node"></a>

## Скрипта у Node-у

Сачувајте је као `Scripts/agenda.mjs`.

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

## Покрените скрипту једном у апликацији Cove

Отворите датотеку и додирните „Покрени“ или унесите у терминал:

```sh
python3 Scripts/agenda.py
```

Cove прво тражи приступ календарима, па дозволу за приказ обавештења. Оба пута додирните „Дозволи“. Обавештење се појављује одмах, чак и док је Cove отворен.

Појединачне позиве можете да испробате и из терминала:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Кад терминалски програм први пут чита календар, Cove једном пита да ли терминалски програми смеју то да раде.

## Покрећите скрипту сваког јутра

1. Отворите апликацију Пречице и додирните „Аутоматизација“.
2. Додирните плус, изаберите „Доба дана“, подесите 7:00 и „Свакодневно“, па изаберите „Покрени одмах“.
3. Додајте Cove радњу **Run Python Script**. У поље Script унесите `Scripts/agenda.py`.
4. За верзију у Node-у додајте **Run Shell Command** са командом `node Scripts/agenda.mjs`.

Радња покреће скрипту без отварања апликације Cove и враћа њен испис. Позиви за календар и обавештења раде и без прозора. Дијалози захтевају видљив прозор. Погледајте [Основне појмове](../concepts.md).

## Шта може да пође по злу

- `permission-denied`: приступ календару или обавештења су искључени. Укључите их у Подешавања › Апликације › Cove.
- `needs-foreground`: још нисте одговорили на упит за дозволу. Покрените скрипту једном у апликацији Cove.
- Ако се обавештење не појави, проверите режиме фокуса и Подешавања › Обавештења › Cove.

Грешке можете да обрадите и у скрипти:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Следећи кораци

- У фасцикли `cove-sdk` међу Cove примерима налазе се готове скрипте `calendar_today.mjs` (данашњи догађаји) и `notifications.py` (обавештење са дугмадима које покреће скрипту).
- Додајте данашње подсетнике помоћу [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) и `due_before`.
- Додајте временску прогнозу помоћу [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Погледајте [Локација и време](location-weather.md).
- Ако желите сваког дана исту поруку, закажите је из апликације Cove помоћу `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")`. Аутоматизација из овог водича свакодневно саставља нову поруку.

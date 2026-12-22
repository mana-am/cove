# Ваш день в одному ранковому сповіщенні

Скрипт приблизно на 20 рядків читає сьогоднішні події з програми «Календар» і надсилає їх одним сповіщенням. Автоматизація в програмі «Швидкі команди» запускає його щоранку у фоновому режимі.

## Що ви створите

О 7:00 з’явиться сповіщення «3 події сьогодні» з окремим рядком для кожної події («09:30 Щоденна нарада», «13:00 Обід із Семом»). Якщо планів на день немає, сповіщення повідомить про це.

## Що знадобиться

- Cove на iPhone або iPad із папкою Cove у програмі «Файли» («На моєму iPhone › Cove»).
- Доступ до календарів і дозвіл показувати сповіщення. Cove запитує обидва дозволи під час першого запуску, тож запустіть скрипт один раз у Cove, перш ніж його автоматизувати.
- Програма «Швидкі команди» для щоденного запуску.

<a id="in-python"></a>

## Скрипт на Python

Збережіть його як `Scripts/agenda.py` у папці Cove.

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

Метод `get_events` повертає всі події між двома датами, від найранішої. Повторювані події з’являються по одному разу за кожен день, на який припадають. Дати повертаються як текст у форматі ISO 8601, а `astimezone()` переводить їх у місцевий час.

Завдяки `id` нове сповіщення замінює вчорашнє, тож у Центрі сповіщень залишається лише одне.

<a id="in-node"></a>

## Скрипт на Node

Збережіть його як `Scripts/agenda.mjs`.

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

## Запустіть скрипт один раз у Cove

Відкрийте файл і торкніть «Запустити» або введіть команду в терміналі.

```sh
python3 Scripts/agenda.py
```

Cove запитає доступ до календарів, а потім дозвіл показувати сповіщення. Обидва рази торкніть «Дозволити». Сповіщення з’явиться одразу, навіть коли Cove відкрито.

Окремі дії також можна перевірити в терміналі.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Коли програма в терміналі вперше звернеться до календаря, Cove один раз запитає, чи дозволяєте ви це програмам термінала.

## Запускайте скрипт щоранку

1. Відкрийте програму «Швидкі команди» й торкніть «Автоматизація».
2. Торкніть кнопку «+», виберіть «Час доби», установіть 7:00 і «Щодня», а потім виберіть «Запускати негайно».
3. Додайте дію **Run Python Script** від Cove. У полі Script укажіть `Scripts/agenda.py`.
4. Для версії на Node виберіть дію **Run Shell Command** і введіть команду `node Scripts/agenda.mjs`.

Дія запускає скрипт у фоновому режимі й повертає виведений ним текст. Для викликів календаря та сповіщень вікно не потрібне, тож вони працюють і тут. Для діалогового вікна Cove має бути відкрито. [Основні поняття](../concepts.md).

## Що може піти не так

- `permission-denied` означає, що вимкнено доступ до календаря або сповіщення. Увімкніть їх у меню «Параметри › Програми › Cove».
- `needs-foreground` означає, що ви ще не відповіли на запит дозволу. Запустіть скрипт один раз у Cove.
- Якщо сповіщення не з’являється, перевірте режими зосередження та меню «Параметри › Сповіщення › Cove».

Обробити помилки можна в самому скрипті.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Що далі

- У папці `cove-sdk` у прикладах Cove є готові скрипти `calendar_today.mjs` (сьогоднішні події) і `notifications.py` (сповіщення з кнопками, яке запускає скрипт).
- Додайте сьогоднішні нагадування за допомогою [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) і `due_before`.
- Додайте прогноз за допомогою [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). [Геопозиція й погода](location-weather.md).
- Заплануйте сповіщення безпосередньо в Cove. Виклик `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` повторює той самий текст, а автоматизація вище щодня формує новий.

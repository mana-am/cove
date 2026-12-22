# Ваш день в одном утреннем уведомлении

Скрипт примерно из 20 строк читает события на сегодня из приложения «Календарь» и присылает их одним уведомлением. Автоматизация в «Командах» запускает его каждое утро без открытия Cove.

## Что получится

В 7:00 появится уведомление «Сегодня 3 события» с отдельной строкой для каждого события («09:30 Планёрка», «13:00 Обед с Сэмом»). Если на сегодня ничего не запланировано, уведомление так и скажет.

## Что понадобится

- Cove на iPhone или iPad и папка Cove в приложении «Файлы» (На iPhone › Cove).
- Доступ к календарям и разрешение на показ уведомлений. Cove запрашивает и то и другое при первом запуске, поэтому запустите скрипт в Cove один раз перед настройкой автоматизации.
- Приложение «Команды» для ежедневного запуска.

<a id="in-python"></a>

## Скрипт на Python

Сохраните его как `Scripts/agenda.py` в папке Cove.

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

`get_events` возвращает все события между двумя датами в хронологическом порядке. Повторяющееся событие появляется один раз за каждый день, на который оно запланировано. Даты возвращаются в виде текста в формате ISO 8601, а `astimezone()` переводит их в местное время.

Благодаря `id` новое уведомление заменяет вчерашнее, и в Центре уведомлений остаётся только одно.

<a id="in-node"></a>

## Скрипт на Node

Сохраните его как `Scripts/agenda.mjs`.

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

## Первый запуск в Cove

Откройте файл и нажмите «Запустить» или введите в терминале:

```sh
python3 Scripts/agenda.py
```

Cove запросит доступ к календарям, а затем разрешение на показ уведомлений. Оба раза нажмите «Разрешить». Уведомление появится сразу, даже если Cove открыт.

Отдельные операции можно проверить в терминале:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Когда программа в терминале впервые обратится к календарю, Cove один раз спросит, разрешено ли программам в терминале читать календарь.

## Запуск каждое утро

1. Откройте приложение «Команды» и нажмите «Автоматизация».
2. Нажмите кнопку с плюсом, выберите «Время суток», задайте 7:00 и «Ежедневно», затем выберите «Запускать немедленно».
3. Добавьте действие Cove **Запустить скрипт Python**. В поле «Скрипт» укажите `Scripts/agenda.py`.
4. Для версии на Node добавьте действие **Выполнить команду оболочки** с командой `node Scripts/agenda.mjs`.

Действие запускает скрипт без открытия Cove и возвращает его вывод. Для работы с календарём и отправки уведомлений окно не требуется. Диалоговому окну нужен открытый Cove. Подробнее в разделе [Основные понятия](../concepts.md).

## Возможные проблемы

- `permission-denied` — доступ к календарю или показ уведомлений отключён. Включите нужное разрешение в разделе «Настройки › Приложения › Cove».
- `needs-foreground` — запрос разрешения ещё не обработан. Запустите скрипт один раз в Cove.
- Уведомление не появляется. Проверьте режимы фокусирования и раздел «Настройки › Уведомления › Cove».

Ошибки можно обработать в самом скрипте:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Что дальше

- Готовые скрипты в папке `cove-sdk` в примерах Cove: `calendar_today.mjs` (события на сегодня) и `notifications.py` (уведомление с кнопками для запуска скрипта).
- Добавьте напоминания на сегодня с помощью [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) и `due_before`.
- Добавьте погоду с помощью [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). См. [Геопозиция и погода](location-weather.md).
- Уведомление можно запланировать прямо в Cove. Вызов `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` повторяет один и тот же текст, а автоматизация выше составляет новый текст каждый день.

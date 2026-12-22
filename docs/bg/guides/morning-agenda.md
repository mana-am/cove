# Денят ви в едно сутрешно известие

Скрипт от около 20 реда чете днешните събития от приложението „Календар“ и ги изпраща в едно известие. Автоматизация в Команди го стартира всяка сутрин, без да отваря Cove.

## Какво ще направите

В 7:00 получавате известие „3 събития днес“ с по един ред за всяко събитие („09:30 Сутрешна среща“, „13:00 Обяд със Сам“). Ако за деня няма нищо планирано, известието ви казва и това.

## Какво ви трябва

- Cove на iPhone или iPad, с папка на Cove в приложението „Файлове“ (На моя iPhone › Cove).
- Достъп до календарите и разрешение за показване на известия. Cove иска и двете при първото изпълнение. Стартирайте скрипта веднъж в Cove, преди да го автоматизирате.
- Приложението „Команди“ за ежедневното изпълнение.

<a id="in-python"></a>

## Скриптът в Python

Запазете го като `Scripts/agenda.py` в папката на Cove.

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

`get_events` връща всички събития между двете дати, като започва от най-ранното. Повтарящите се събития се показват по веднъж за всеки ден, в който се провеждат. Датите се връщат като текст във формат ISO 8601, а `astimezone()` ги преобразува в местното ви време.

С `id` новото известие заменя вчерашното, така че в Центъра за известия остава само едно.

<a id="in-node"></a>

## Скриптът в Node

Запазете го като `Scripts/agenda.mjs`.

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

## Изпълнете скрипта веднъж в Cove

Отворете файла и докоснете Run или въведете в терминала следната команда.

```sh
python3 Scripts/agenda.py
```

Cove първо иска достъп до календарите ви, а след това разрешение да показва известия. Докоснете „Разреши“ и двата пъти. Известието се показва веднага, включително докато Cove е отворен.

Можете да изпробвате отделните действия и от терминала.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Първия път, когато терминална програма чете календара ви, Cove пита веднъж дали терминалните програми имат право на достъп.

## Стартирайте скрипта всяка сутрин

1. Отворете приложението „Команди“ и докоснете „Автоматизация“.
2. Докоснете бутона плюс, изберете „Час от деня“, задайте 7:00 и „Всеки ден“, след което изберете „Изпълни веднага“.
3. Добавете действието **Run Python Script** от Cove. В Script задайте `Scripts/agenda.py`.
4. За версията с Node използвайте **Run Shell Command** с командата `node Scripts/agenda.mjs`.

Действието изпълнява скрипта, без да отваря Cove, и връща изведения от него текст. Извикванията за календар и известия работят във фонов режим. Диалоговите прозорци изискват Cove да е на екрана. Вижте [Основни понятия](../concepts.md).

## Какво може да се обърка

- `permission-denied` — достъпът до календара или известията са изключени. Включете ги в Настройки › Приложения › Cove.
- `needs-foreground` — въпросът за разрешение още няма отговор. Изпълнете скрипта веднъж в Cove.
- Известието не се показва. Проверете режимите „Фокус“ и Настройки › Известия › Cove.

Можете сами да обработите грешките така.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Следващи стъпки

- В папката `cove-sdk` на примерите в Cove има готови скриптове за отделните действия — `calendar_today.mjs` (днешните събития) и `notifications.py` (известие с бутони, което стартира скрипт).
- Добавете днешните напомняния с [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) и `due_before`.
- Добавете прогнозата с [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (вижте [Местоположение и прогноза](location-weather.md)).
- Можете да насрочите известието направо в Cove. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` повтаря един и същ текст, а автоматизацията по-горе създава нов текст всеки ден.

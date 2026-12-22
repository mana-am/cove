# Ваш дзень у адным ранішнім апавяшчэнні

Скрыпт прыкладна з 20 радкоў чытае падзеі на сёння з праграмы «Каляндар» і дасылае іх адным апавяшчэннем. Аўтаматызацыя ў «Камандах» запускае яго кожную раніцу без адкрыцця Cove.

## Што атрымаецца

А 7:00 з’явіцца апавяшчэнне «3 падзеі сёння» з асобным радком для кожнай падзеі («09:30 Планёрка», «13:00 Абед з Сэмам»). Калі планаў няма, апавяшчэнне так і скажа.

## Што спатрэбіцца

- Cove на iPhone або iPad і папка Cove у праграме «Файлы» («На маім iPhone › Cove»).
- Доступ да календароў і дазвол на паказ апавяшчэнняў. Абодва дазволы запытваюцца пры першым запуску. Запусціце скрыпт у Cove адзін раз, перш чым наладзіць аўтаматызацыю.
- Праграма «Каманды» для штодзённага запуску.

<a id="in-python"></a>

## Скрыпт на Python

Захавайце яго як `Scripts/agenda.py` у папцы Cove.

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

`get_events` вяртае ўсе падзеі паміж дзвюма датамі ў храналагічным парадку. Паўторная падзея з’яўляецца па адным разе на кожны дзень, на які яна запланавана. Даты вяртаюцца тэкстам у фармаце ISO 8601. `astimezone()` пераводзіць іх у мясцовы час.

Дзякуючы `id` новае апавяшчэнне замяняе ўчарашняе, і ў Цэнтры апавяшчэнняў застаецца толькі адно.

<a id="in-node"></a>

## Скрыпт на Node

Захавайце яго як `Scripts/agenda.mjs`.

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

## Першы запуск у Cove

Адкрыйце файл і націсніце Run або ўвядзіце ў тэрмінале:

```sh
python3 Scripts/agenda.py
```

Cove запытае доступ да календароў, а потым дазвол на паказ апавяшчэнняў. Абодва разы націсніце «Дазволіць». Апавяшчэнне з’явіцца адразу, нават калі Cove адкрыты.

Асобныя дзеянні можна праверыць у тэрмінале:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Калі праграма з тэрмінала ўпершыню чытае каляндар, Cove адзін раз запытвае дазвол на такі доступ для праграм тэрмінала.

## Запуск кожную раніцу

1. Адкрыйце праграму «Каманды» і націсніце «Аўтаматызацыя».
2. Націсніце кнопку з плюсам, выберыце «Час сутак», задайце 7:00 і «Штодня», потым выберыце «Запускаць адразу».
3. Дадайце дзеянне Cove **Run Python Script**. У полі Script укажыце `Scripts/agenda.py`.
4. Для версіі на Node выберыце **Run Shell Command** і ўвядзіце каманду `node Scripts/agenda.mjs`.

Дзеянне запускае скрыпт без адкрыцця Cove і вяртае выведзены ім тэкст. Каляндар і апавяшчэнні працуюць без акна. Для дыялогаў акно патрэбнае. Падрабязнасці ў раздзеле [Асноўныя паняцці](../concepts.md).

## Што можа пайсці не так

- `permission-denied` — адключаны доступ да календара або апавяшчэнні. Уключыце іх у раздзеле «Налады › Праграмы › Cove».
- `needs-foreground` — вы яшчэ не адказалі на запыт дазволу. Запусціце скрыпт адзін раз у Cove.
- Калі апавяшчэння няма, праверце рэжымы факусавання і «Налады › Апавяшчэнні › Cove».

Каб апрацаваць памылкі ў скрыпце:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Што далей

- У папцы `cove-sdk` у прыкладах Cove ёсць гатовыя скрыпты `calendar_today.mjs` (падзеі на сёння) і `notifications.py` (апавяшчэнне з кнопкамі для запуску скрыпта).
- Дадайце напаміны на сёння з дапамогай [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) і `due_before`.
- Дадайце надвор’е з дапамогай [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (гл. [Геапазіцыя і надвор’е](location-weather.md)).
- Заплануйце апавяшчэнне ў Cove камандай `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")`. Яна кожны дзень паўтарае адзін тэкст, а аўтаматызацыя вышэй штодня складае новы.

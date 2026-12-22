# Бүгүнкү күн тартиби бир таңкы билдирмеде

Жыйырма саптай скрипт Calendar колдонмосунан бүгүнкү иш-чараларды окуп, бир билдирме менен жөнөтөт. Shortcuts автоматташтыруусу аны күн сайын эртең менен Cove'ду ачпай иштетет.

## Эмне жасайсыз

Саат 7:00дө «Бүгүн 3 иш-чара бар» деген билдирме чыгат. Ар бир иш-чара өзүнчө сапта көрсөтүлөт («09:30 Кыска жыйын», «13:00 Сэм менен түшкү тамак»). Эч нерсе пландалбаган күнү билдирме ошону айтат.

## Эмне керек

- iPhone же iPad'да Cove жана Files колдонмосунда анын папкасы (On My iPhone › Cove).
- Календарларды окууга жана билдирмелерди көрсөтүүгө уруксат. Экөө тең биринчи жолу суралат, ошондуктан автоматташтыруудан мурун скриптти Cove ичинде бир жолу иштетиңиз.
- Скриптти күн сайын иштетүү үчүн Shortcuts колдонмосу.

<a id="in-python"></a>

## Python скрипти

Cove папкасына `Scripts/agenda.py` деген ат менен сактаңыз.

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

`get_events` эки датанын ортосундагы бардык иш-чараларды убактысы боюнча иреттеп кайтарат. Кайталануучу иш-чара өткөн ар бир күн үчүн бир жолу көрүнөт. Даталар ISO 8601 форматындагы текст катары келет. `astimezone()` аларды жергиликтүү убакытка өткөрөт.

`id` аркылуу жаңы билдирме кечээгисин алмаштырат. Ошентип, билдирмелер борборунда бирөө гана калат.

<a id="in-node"></a>

## Node скрипти

`Scripts/agenda.mjs` деген ат менен сактаңыз.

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

## Cove ичинде бир жолу иштетүү

Файлды ачып, Run баскычын басыңыз же терминалга төмөнкүнү жазыңыз:

```sh
python3 Scripts/agenda.py
```

Cove адегенде календарларыңызды окууга, андан кийин билдирмелерди көрсөтүүгө уруксат сурайт. Эки жолу тең Allow баскычын басыңыз. Билдирме дароо, Cove ачык турганда да чыгат.

Айрым бөлүктөрүн терминалдан өзүнчө сынасаңыз да болот:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Терминалдагы программа календарды биринчи жолу окуганда, Cove терминал программаларына бул аракетке уруксат бересизби деп бир жолу сурайт.

## Күн сайын эртең менен иштетүү

1. Shortcuts колдонмосун ачып, Automation бөлүмүн басыңыз.
2. Кошуу баскычын басып, Time of Day пунктун тандаңыз. 7:00 убактысын жана Daily жыштыгын коюп, Run Immediately пунктун тандаңыз.
3. Cove'дун **Run Python Script** аракетин кошуңуз. Script талаасына `Scripts/agenda.py` коюңуз.
4. Node нускасы үчүн **Run Shell Command** аракетин кошуп, `node Scripts/agenda.mjs` буйругун бериңиз.

Аракет Cove'ду ачпай скриптти иштетет жана скрипт чыгарган текстти кайтарат. Календар менен билдирме методдору терезесиз иштейт. Диалог терезеси экранда Cove ачык турганда гана иштейт. [Негизги түшүнүктөр](../concepts.md).

## Кандай көйгөйлөр чыгышы мүмкүн

- `permission-denied` — календарга кирүү же билдирмелер өчүрүлгөн. Аларды Settings › Apps › Cove бөлүмүнөн күйгүзүңүз.
- `needs-foreground` — уруксат суроосуна жооп бериле элек. Скриптти Cove ичинде бир жолу иштетиңиз.
- Билдирме чыкпаса, Focus режимдерин жана Settings › Notifications › Cove бөлүмүн текшериңиз.

Каталарды өзүңүз иштетиңиз:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Кийинки кадамдар

- Cove'дун мисалдарындагы `cove-sdk` папкасынан даяр скрипттерди табасыз. `calendar_today.mjs` бүгүнкү иш-чараларды көрсөтөт, `notifications.py` скрипт иштете турган баскычтары бар билдирме түзөт.
- Бүгүнкү эскертмелерди [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) жана `due_before` менен кошуңуз.
- Аба ырайын [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) менен кошуңуз ([Жайгашкан жер жана аба ырайы](location-weather.md)).
- Билдирмени түз эле Cove ичинде пландасаңыз болот. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` бир эле текстти кайталайт. Жогорудагы автоматташтыруу күн сайын жаңы текст түзөт.

# Ձեր օրվա ամփոփումը մեկ առավոտյան ծանուցմամբ

Մոտ 20 տողանոց սկրիպտը Calendar հավելվածից կարդում է այսօրվա իրադարձությունները և ուղարկում մեկ ծանուցմամբ։ Shortcuts-ի ավտոմատացումն ամեն առավոտ գործարկում է այն՝ առանց Cove-ը բացելու։

## Ինչ եք ստեղծելու

Ժամը 7:00-ին հայտնվում է «Այսօր 3 իրադարձություն կա» ծանուցումը՝ յուրաքանչյուր իրադարձության համար մեկ տողով («09:30 Թիմի կարճ հանդիպում», «13:00 Ճաշ Սեմի հետ»)։ Եթե օրվա համար պլաններ չկան, ծանուցումը հայտնում է այդ մասին։

## Ինչ է անհրաժեշտ

- Cove-ը՝ iPhone-ում կամ iPad-ում, իսկ Cove-ի պանակը՝ Files հավելվածում (On My iPhone › Cove)։
- Օրացույցների հասանելիության և ծանուցումներ ցուցադրելու թույլտվություններ։ Երկուսն էլ պահանջվում են առաջին անգամ, այնպես որ նախքան ավտոմատացնելը մեկ անգամ գործարկեք սկրիպտը Cove-ում։
- Shortcuts հավելվածը՝ ամեն օր գործարկելու համար։

<a id="in-python"></a>

## Սկրիպտը Python-ով

Պահեք որպես `Scripts/agenda.py` Cove-ի պանակում։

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

`get_events`-ը վերադարձնում է երկու ամսաթվերի միջև եղած բոլոր իրադարձությունները՝ ամենավաղից սկսած։ Կրկնվող իրադարձությունը հայտնվում է մեկ անգամ ամեն օր, երբ այն տեղի է ունենում։ Ամսաթվերը վերադարձվում են ISO 8601 տեքստով, իսկ `astimezone()`-ը դրանք փոխարկում է տեղական ժամանակի։

Նույն `id`-ով նոր ծանուցումը փոխարինում է երեկվանին, և ծանուցումների կենտրոնում մնում է միայն մեկը։

<a id="in-node"></a>

## Սկրիպտը Node-ով

Պահեք որպես `Scripts/agenda.mjs`։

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

## Մեկ անգամ գործարկեք Cove-ում

Բացեք ֆայլը և հպեք «Գործարկել» կոճակին կամ տերմինալում մուտքագրեք՝

```sh
python3 Scripts/agenda.py
```

Cove-ը նախ խնդրում է օրացույցների հասանելիության, ապա ծանուցումներ ցուցադրելու թույլտվություն։ Երկու անգամ էլ հպեք «Թույլատրել»։ Ծանուցումը հայտնվում է անմիջապես, նույնիսկ երբ Cove-ը բաց է։

Կարող եք նաև առանձին փորձել երկու գործողությունները տերմինալից։

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Երբ տերմինալի ծրագիրն առաջին անգամ կարդում է օրացույցը, Cove-ը մեկ անգամ հարցնում է՝ թույլատրո՞ւմ եք դա տերմինալի ծրագրերին։

## Գործարկեք ամեն առավոտ

1. Բացեք Shortcuts հավելվածը և հպեք «Ավտոմատացում» բաժնին։
2. Հպեք գումարման նշանին, ընտրեք «Օրվա ժամը», սահմանեք 7:00 և «Ամեն օր», ապա ընտրեք «Գործարկել անմիջապես»։
3. Ավելացրեք Cove-ի **Գործարկել Python սկրիպտը** գործողությունը։ Որպես սկրիպտ նշեք `Scripts/agenda.py`։
4. Node տարբերակի համար օգտագործեք **Գործարկել հրամանային վահանակի հրամանը** գործողությունը՝ `node Scripts/agenda.mjs` հրամանով։

Գործողությունը սկրիպտը գործարկում է առանց Cove-ը բացելու և վերադարձնում է դրա տպածը։ Օրացույցն ու ծանուցումներն աշխատում են նաև առանց պատուհանի։ Երկխոսության պատուհան ցուցադրելու համար Cove-ը պետք է բաց լինի։ Մանրամասները՝ [Հիմնական հասկացություններում](../concepts.md)։

## Հնարավոր խնդիրներ

- `permission-denied` — օրացույցի հասանելիությունը կամ ծանուցումներն անջատված են։ Միացրեք «Կարգավորումներ › Հավելվածներ › Cove» բաժնում։
- `needs-foreground` — թույլտվության հարցին դեռ չեք պատասխանել։ Մեկ անգամ գործարկեք սկրիպտը Cove-ում։
- Եթե ծանուցումը չի երևում, ստուգեք կենտրոնացման ռեժիմներն ու «Կարգավորումներ › Ծանուցումներ › Cove» բաժինը։

Սխալներն ինքնուրույն մշակելու համար օգտագործեք այս օրինակը։

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Հաջորդ քայլերը

- Պատրաստի օրինակներ Cove-ի օրինակների `cove-sdk` պանակում՝ `calendar_today.mjs` (այսօրվա իրադարձությունները) և `notifications.py` (կոճակներով ծանուցում, որը սկրիպտ է գործարկում)։
- Ավելացրեք այսօրվա հիշեցումները՝ [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) մեթոդով և `due_before` պարամետրով։
- Ավելացրեք եղանակը [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) մեթոդով (տե՛ս [Տեղադրություն և եղանակ](location-weather.md))։
- Կարող եք ծանուցումը պլանավորել հենց Cove-ից։ `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")`-ն ամեն օր կրկնում է նույն տեքստը։ Վերևի ավտոմատացումն ամեն օր նոր տեքստ է կազմում։

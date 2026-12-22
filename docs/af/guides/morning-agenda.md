# Jou dag in een oggendkennisgewing

’n Skrip van sowat 20 reëls lees vandag se inskrywings in Calendar en stuur dit in een kennisgewing. ’n Outomatisering in Shortcuts laat die skrip elke oggend loop sonder om Cove oop te maak.

## Wat jy bou

Om 7:00 verskyn ’n kennisgewing met byvoorbeeld “3 afsprake vandag” en een reël per afspraak (“09:30 Spanvergadering”, “13:00 Middagete saam met Sam”). Op ’n dag sonder planne sê die kennisgewing dit ook.

## Wat jy nodig het

- Cove op iPhone of iPad, met Cove se vouer in Files (On My iPhone › Cove).
- Toegang tot jou kalenders en toestemming om kennisgewings te wys. Cove vra die eerste keer vir albei, so laat die skrip een keer in Cove loop voordat jy dit outomatiseer.
- Die Shortcuts-app om die skrip daagliks te laat loop.

<a id="in-python"></a>

## Die skrip in Python

Stoor dit as `Scripts/agenda.py` in Cove se vouer.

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

`get_events` gee elke kalenderinskrywing tussen die twee datums terug, met die vroegste eerste. Herhalende inskrywings verskyn een keer op elke dag waarop hulle plaasvind. Datums kom as teks in ISO 8601-formaat terug. `astimezone()` skakel hulle na jou plaaslike tyd om.

Die `id` laat die nuwe kennisgewing gister s’n vervang, sodat net een in Notification Center bly.

<a id="in-node"></a>

## Die skrip in Node

Stoor dit as `Scripts/agenda.mjs`.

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

## Laat dit een keer in Cove loop

Maak die lêer oop en tik Run, of tik dié opdrag in die terminaal.

```sh
python3 Scripts/agenda.py
```

Cove vra eers toegang tot jou kalenders en dan toestemming om kennisgewings te wys. Tik albei kere Allow. Die kennisgewing verskyn dadelik, selfs terwyl Cove oop is.

Jy kan die dele ook afsonderlik vanuit die terminaal probeer.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Die eerste keer dat ’n terminaalprogram jou kalender lees, vra Cove een keer of terminaalprogramme dit mag doen.

## Laat dit elke oggend loop

1. Maak Shortcuts oop en tik Automation.
2. Tik die plusknoppie, kies Time of Day, stel die tyd op 7:00, kies Daily en kies Run Immediately.
3. Voeg Cove se **Run Python Script**-aksie by. Stel Script op `Scripts/agenda.py`.
4. Voeg vir die Node-weergawe eerder **Run Shell Command** by met die opdrag `node Scripts/agenda.mjs`.

Die aksie laat die skrip loop sonder om Cove oop te maak en gee die uitvoer van die skrip terug. Kalender- en kennisgewingaanroepe werk hier sonder ’n venster. ’n Dialoog het Cove op die skerm nodig. Sien [Konsepte](../concepts.md).

## Wat verkeerd kan loop

- `permission-denied` beteken kalendertoegang of kennisgewings is afgeskakel. Skakel dit onder Settings › Apps › Cove aan.
- `needs-foreground` beteken die toestemmingsvraag is nog nooit beantwoord nie. Laat die skrip een keer in Cove loop.
- As die kennisgewing nie verskyn nie, gaan jou Focus-modusse en Settings › Notifications › Cove na.

Só kan jy foute self hanteer.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Volgende stappe

- Kry klaargemaakte voorbeelde in die `cove-sdk`-vouer van Cove se voorbeelde: `calendar_today.mjs` vir vandag se kalenderinskrywings en `notifications.py` vir ’n kennisgewing met knoppies wat ’n skrip laat loop.
- Voeg vandag se herinnerings by met [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) en `due_before`.
- Voeg die weer by met [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Sien [Ligging en weer](location-weather.md).
- Jy kan ook die kennisgewing vanuit Cove skeduleer. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` herhaal dieselfde teks. Die outomatisering hier bo skep elke dag nuwe teks.

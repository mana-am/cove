# Få koll på dagen med en morgonnotis

Ett skript på ungefär 20 rader hämtar dagens händelser från appen Kalender och skickar dem i en enda notis. En automatisering i Genvägar kör skriptet varje morgon utan att öppna Cove.

## Det här bygger du

Klockan 07.00 får du en notis som kan säga ”3 händelser idag”, med en rad per händelse (”09:30 Morgonmöte”, ”13:00 Lunch med Sam”). När dagen är tom står det i notisen.

## Det här behöver du

- Cove på iPhone eller iPad, med Coves mapp i appen Filer (På min iPhone › Cove).
- Tillgång till dina kalendrar och behörighet att visa notiser. Cove ber om båda första gången, så kör skriptet en gång i appen innan du automatiserar det.
- Appen Genvägar för att köra skriptet varje dag.

<a id="in-python"></a>

## Skriptet i Python

Spara det som `Scripts/agenda.py` i Coves mapp.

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

`get_events` returnerar alla händelser mellan de två datumen, med de tidigaste först. Återkommande händelser visas en gång för varje dag de inträffar. Datum returneras som text i ISO 8601-format, och `astimezone()` räknar om dem till lokal tid.

Med samma `id` ersätter den nya notisen gårdagens, så att bara en visas i Notiscenter.

<a id="in-node"></a>

## Skriptet i Node

Spara det som `Scripts/agenda.mjs`.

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

## Kör skriptet en gång i Cove

Öppna filen och tryck på Kör eller skriv följande i terminalen:

```sh
python3 Scripts/agenda.py
```

Cove ber först om tillgång till dina kalendrar och sedan om behörighet att visa notiser. Tryck på Tillåt båda gångerna. Notisen visas direkt, även när Cove är öppet.

Du kan även prova delarna var för sig i terminalen:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Första gången ett terminalprogram läser kalendern frågar Cove om terminalprogram får göra det. Frågan visas bara en gång.

## Kör skriptet varje morgon

1. Öppna appen Genvägar och tryck på Automatisering.
2. Tryck på plusknappen, välj Tid på dagen, ställ in 07.00 och Varje dag och välj Kör direkt.
3. Lägg till åtgärden **Run Python Script** från Cove. Ange `Scripts/agenda.py` i fältet Skript.
4. För Node-versionen använder du åtgärden **Run Shell Command** med kommandot `node Scripts/agenda.mjs`.

Åtgärden kör skriptet utan att öppna Cove och returnerar det som skriptet skrev ut. Kalender- och notisanrop fungerar här eftersom de kan köras utan fönster. Dialogrutor kräver att Cove är öppet på skärmen. Läs mer i [Begrepp](../concepts.md).

## När något går fel

- `permission-denied` betyder att kalenderåtkomst eller notiser har stängts av. Slå på behörigheten i Inställningar › Appar › Cove.
- `needs-foreground` betyder att du behöver svara på behörighetsfrågan. Kör skriptet en gång i Cove.
- Om notisen uteblir, kontrollera dina fokuslägen och Inställningar › Notiser › Cove.

Så här kan du hantera fel i skriptet:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Nästa steg

- Kör exemplen i mappen `cove-sdk` i Cove. `calendar_today.mjs` hämtar dagens händelser och `notifications.py` skickar en notis med knappar som kör ett skript.
- Lägg till dagens påminnelser med [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) och `due_before`.
- Lägg till vädret med [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (se [Plats och väder](location-weather.md)).
- Schemalägg notisen direkt i Cove med `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` om du vill visa samma text varje dag. Automatiseringen ovan skapar en ny text varje morgon.

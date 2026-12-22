# Din dag i én morgennotifikation

Et script på omkring 20 linjer læser dagens begivenheder fra appen Kalender og samler dem i én notifikation. En automatisering i Genveje kører scriptet hver morgen, mens Cove er lukket.

## Det laver du

Klokken 7.00 får du en notifikation som »3 begivenheder i dag« med én linje pr. begivenhed, f.eks. »09:30 Morgenmøde« eller »13:00 Frokost med Sam«. På dage uden aftaler fortæller notifikationen det.

## Det skal du bruge

- Cove på iPhone eller iPad med Coves mappe i appen Arkiver (På min iPhone › Cove).
- Adgang til dine kalendere og tilladelse til at vise notifikationer. Cove beder om begge dele første gang, så kør scriptet én gang i Cove, før du automatiserer det.
- Appen Genveje til den daglige kørsel.

<a id="in-python"></a>

## Scriptet i Python

Gem det som `Scripts/agenda.py` i Coves mappe.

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

`get_events` returnerer alle begivenheder mellem de to datoer med de tidligste først. Gentagne begivenheder vises én gang for hver dag, de finder sted. Datoer returneres som ISO 8601-tekst. `astimezone()` omregner til din lokale tid.

Med samme `id` erstatter den nye notifikation gårsdagens, så der kun ligger én i Notifikationscenter.

<a id="in-node"></a>

## Scriptet i Node

Gem det som `Scripts/agenda.mjs`.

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

## Kør scriptet én gang i Cove

Åbn filen, og tryk på Kør, eller skriv følgende i terminalen.

```sh
python3 Scripts/agenda.py
```

Cove beder om adgang til dine kalendere og derefter om tilladelse til at vise notifikationer. Tryk på Tillad begge gange. Notifikationen vises med det samme, også mens Cove er åben.

Du kan også afprøve de enkelte dele fra terminalen.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Første gang et terminalprogram læser din kalender, spørger Cove én gang, om terminalprogrammer må gøre det.

## Kør scriptet hver morgen

1. Åbn appen Genveje, og tryk på Automatisering.
2. Tryk på plusknappen, vælg Tidspunkt på dagen, indstil klokken til 7.00, vælg Dagligt, og vælg Kør med det samme.
3. Tilføj Coves handling **Run Python Script**. Sæt feltet Script til `Scripts/agenda.py`.
4. Til Node-versionen skal du bruge **Run Shell Command** med kommandoen `node Scripts/agenda.mjs`.

Handlingen kører scriptet uden at åbne Cove og returnerer den tekst, scriptet skrev. Kalender og notifikationer virker i baggrunden. En dialogboks kræver, at Cove er synlig. [Begreber](../concepts.md).

## Hvad kan gå galt?

- `permission-denied`: Kalenderadgang eller notifikationer er slået fra. Slå dem til under Indstillinger › Apps › Cove.
- `needs-foreground`: Du mangler at svare på spørgsmålet om tilladelse. Kør scriptet én gang i Cove.
- Hvis notifikationen udebliver, kan du tjekke dine fokusfunktioner og Indstillinger › Notifikationer › Cove.

Du kan selv håndtere fejl i scriptet.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Næste skridt

- Prøv `calendar_today.mjs` (dagens begivenheder) og `notifications.py` (en notifikation med knapper, der kører et script) i mappen `cove-sdk` under Coves eksempler.
- Tilføj dagens påmindelser med `due_before` og [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders).
- Tilføj vejret med [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Se [Lokalitet og vejr](location-weather.md).
- Planlæg en notifikation direkte fra Cove med `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")`. Den gentager en fast tekst hver dag. Automatiseringen ovenfor sammensætter en ny tekst hver dag.

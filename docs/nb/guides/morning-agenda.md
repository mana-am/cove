# Dagen din i ett morgenvarsel

Et skript på rundt 20 linjer leser dagens hendelser fra Kalender-appen og samler dem i ett varsel. En automatisering i Snarveier kjører skriptet hver morgen uten å åpne Cove.

## Dette skal du lage

Klokken 07.00 får du varselet «3 hendelser i dag», med én linje per hendelse («09.30 Morgenmøte», «13.00 Lunsj med Sam»). Hvis kalenderen er tom, sier varselet fra om det.

## Dette trenger du

- Cove på iPhone eller iPad, med Coves mappe i Filer-appen (På min iPhone › Cove).
- Tilgang til kalenderne dine og tillatelse til å vise varsler. Cove ber om begge deler første gang, så kjør skriptet én gang i Cove før du automatiserer det.
- Snarveier-appen til den daglige kjøringen.

<a id="in-python"></a>

## Skriptet i Python

Lagre det som `Scripts/agenda.py` i Coves mappe.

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

`get_events` returnerer alle hendelsene mellom de to datoene, med de tidligste først. Gjentakende hendelser vises én gang per dag de finner sted. Datoene returneres som ISO 8601-tekst, og `astimezone()` konverterer dem til lokal tid.

Med samme `id` erstatter det nye varselet gårsdagens, slik at Varslingssenter bare beholder ett.

<a id="in-node"></a>

## Skriptet i Node

Lagre det som `Scripts/agenda.mjs`.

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

## Kjør skriptet én gang i Cove

Åpne filen og trykk på Kjør, eller skriv følgende i terminalen.

```sh
python3 Scripts/agenda.py
```

Cove ber først om tilgang til kalenderne dine og deretter om tillatelse til å vise varsler. Trykk på Tillat begge ganger. Varselet vises med en gang, også mens Cove er åpen.

Du kan også prøve delene hver for seg i terminalen.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Første gang et terminalprogram leser kalenderen din, spør Cove én gang om terminalprogrammer kan gjøre det.

## Kjør skriptet hver morgen

1. Åpne Snarveier-appen og trykk på Automatisering.
2. Trykk på plussknappen, velg Tidspunkt, angi 07.00 og Daglig, og velg Kjør umiddelbart.
3. Legg til Cove-handlingen **Run Python Script**. Sett Script til `Scripts/agenda.py`.
4. For Node-versjonen legger du til **Run Shell Command** med kommandoen `node Scripts/agenda.mjs`.

Handlingen kjører skriptet uten å åpne Cove og returnerer det skriptet skrev ut. Kalender- og varslingskall fungerer uten et vindu, så de kan brukes her. En dialog krever at Cove er åpen på skjermen. Se [Begreper](../concepts.md).

## Hva kan gå galt?

- `permission-denied` – kalendertilgang eller varslinger er slått av. Slå dem på under Innstillinger › Apper › Cove.
- `needs-foreground` – forespørselen om tillatelse er ubesvart. Kjør skriptet én gang i Cove.
- Varselet vises ikke. Sjekk Fokus-moduser og Innstillinger › Varslinger › Cove.

Du kan håndtere feil selv, som her.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Neste steg

- Prøv de ferdige skriptene i mappen `cove-sdk` i Coves eksempelsamling, `calendar_today.mjs` (dagens hendelser) og `notifications.py` (et varsel med knapper som kjører et skript).
- Legg til dagens påminnelser med [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) og `due_before`.
- Legg til været med [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (se [Posisjon og vær](location-weather.md)).
- Planlegg varselet direkte i Cove med `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` for å gjenta en fast tekst. Automatiseringen ovenfor lager en ny tekst hver dag.

# Je dag in één ochtendmelding

Een script van ongeveer twintig regels leest de afspraken van vandaag uit de Agenda-app en stuurt ze in één melding. Een automatisering in Opdrachten voert het elke ochtend uit zonder Cove te openen.

## Wat je maakt

Om 07:00 verschijnt een melding met bijvoorbeeld ‘3 afspraken vandaag’ en één regel per afspraak (‘09:30 Stand-up’, ‘13:00 Lunch met Sam’). Op een dag zonder afspraken staat dat in de melding.

## Wat je nodig hebt

- Cove op iPhone of iPad, met de Cove-map in de Bestanden-app (Op mijn iPhone › Cove).
- Toegang tot je agenda’s en toestemming om meldingen te tonen. Cove vraagt beide de eerste keer, dus voer het script één keer in Cove uit voordat je het automatiseert.
- De Opdrachten-app om het script dagelijks uit te voeren.

<a id="in-python"></a>

## Het script in Python

Sla het op als `Scripts/agenda.py` in de Cove-map.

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

`get_events` geeft alle afspraken tussen de twee datums terug, met de vroegste bovenaan. Terugkerende afspraken verschijnen één keer per dag waarop ze plaatsvinden. Datums komen terug als ISO 8601-tekst. `astimezone()` zet ze om naar je lokale tijd.

Dankzij de `id` vervangt een nieuwe melding die van gisteren. Zo blijft er in het meldingencentrum maar één staan.

<a id="in-node"></a>

## Het script in Node

Sla het op als `Scripts/agenda.mjs`.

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

## Voer het één keer uit in Cove

Open het bestand en tik op Uitvoeren of typ dit in de terminal:

```sh
python3 Scripts/agenda.py
```

Cove vraagt toegang tot je agenda’s en daarna toestemming om meldingen te tonen. Tik beide keren op Sta toe. De melding verschijnt meteen, ook als Cove open is.

Je kunt de onderdelen ook los uitproberen in de terminal:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

De eerste keer dat een terminalprogramma je agenda leest, vraagt Cove eenmalig of terminalprogramma’s dat mogen.

## Voer het elke ochtend uit

1. Open de Opdrachten-app en tik op Automatisering.
2. Tik op de plusknop, kies Tijdstip, stel 07:00 en Dagelijks in en kies Voer onmiddellijk uit.
3. Voeg de Cove-actie **Run Python Script** toe. Stel Script in op `Scripts/agenda.py`.
4. Voeg voor de Node-versie **Run Shell Command** toe met het commando `node Scripts/agenda.mjs`.

De actie voert het script uit zonder Cove te openen en geeft terug wat het script heeft afgedrukt. Agenda-aanroepen en meldingen werken zonder venster. Voor dialoogvensters heeft Cove een geopend venster nodig. Zie [Concepten](../concepts.md).

## Wat kan er misgaan?

- Bij `permission-denied` is toegang tot je agenda’s of meldingen uitgeschakeld. Zet die aan via Instellingen › Apps › Cove.
- Bij `needs-foreground` is de vraag om toestemming nog onbeantwoord. Voer het script één keer in Cove uit.
- Verschijnt de melding niet? Controleer je focusinstellingen en Instellingen › Meldingen › Cove.

Zo vang je zelf fouten op:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Volgende stappen

- Probeer `calendar_today.mjs` (afspraken van vandaag) en `notifications.py` (een melding met knoppen die een script uitvoert). Beide staan in de map `cove-sdk` in de voorbeelden van Cove.
- Voeg de herinneringen van vandaag toe met [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) en `due_before`.
- Voeg het weer toe met [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (zie [Locatie en weer](location-weather.md)).
- Plan de melding rechtstreeks vanuit Cove. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` herhaalt een vaste tekst. De automatisering hierboven stelt elke dag een nieuwe tekst samen.

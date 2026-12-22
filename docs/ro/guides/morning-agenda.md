# Agenda zilei într-o notificare de dimineață

Un script de aproximativ 20 de linii citește evenimentele de azi din aplicația Calendar și le trimite într-o singură notificare. O automatizare din Scurtături îl rulează în fiecare dimineață, fără să deschidă Cove.

## Ce vei construi

La 7:00 apare notificarea „3 evenimente azi”, cu câte un rând pentru fiecare eveniment („09:30 Ședință de echipă”, „13:00 Prânz cu Sam”). Dacă nu ai nimic în program, notificarea îți spune asta.

## De ce ai nevoie

- Cove pe iPhone sau iPad, cu dosarul Cove în aplicația Fișiere (Pe iPhone-ul meu › Cove).
- Acces la calendare și permisiunea de a afișa notificări. Cove le cere la prima rulare, așa că rulează scriptul o dată în Cove înainte de a-l automatiza.
- Aplicația Scurtături, pentru rularea zilnică.

<a id="in-python"></a>

## Scriptul în Python

Salvează-l ca `Scripts/agenda.py` în dosarul Cove.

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

`get_events` returnează toate evenimentele dintre cele două date, în ordine cronologică. Evenimentele recurente apar o dată pentru fiecare zi în care au loc. Datele sunt returnate ca text în format ISO 8601, iar `astimezone()` le convertește la ora locală.

Parametrul `id` face ca notificarea nouă să o înlocuiască pe cea de ieri, astfel încât în Centrul de notificări să rămână una singură.

<a id="in-node"></a>

## Scriptul în Node

Salvează-l ca `Scripts/agenda.mjs`.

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

## Rulează-l o dată în Cove

Deschide fișierul și atinge Rulează sau tastează în terminal:

```sh
python3 Scripts/agenda.py
```

Cove cere mai întâi acces la calendare, apoi permisiunea de a afișa notificări. Atinge Permite de fiecare dată. Notificarea apare imediat, chiar și când Cove e deschis.

Poți testa separat cele două funcții direct din terminal:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Prima dată când un program din terminal îți citește calendarul, Cove te întreabă dacă permiți accesul programelor din terminal.

## Rulează-l în fiecare dimineață

1. Deschide aplicația Scurtături și atinge Automatizare.
2. Atinge butonul plus, alege Ora din zi, setează ora 7:00 și frecvența Zilnic, apoi alege Rulează imediat.
3. Adaugă acțiunea **Rulează script Python** din Cove. În câmpul Script, introdu `Scripts/agenda.py`.
4. Pentru versiunea Node, adaugă în schimb **Rulează comandă shell** cu comanda `node Scripts/agenda.mjs`.

Acțiunea rulează scriptul fără să deschidă Cove și returnează ce a afișat acesta. Apelurile pentru calendar și notificări funcționează aici deoarece nu au nevoie de o fereastră. Pentru metodele care deschid un dialog, vezi [Concepte](../concepts.md).

## Ce poate merge prost

- `permission-denied`: accesul la calendare sau notificările sunt dezactivate. Activează-le în Configurări › Aplicații › Cove.
- `needs-foreground`: solicitarea de permisiune nu a primit încă un răspuns. Rulează scriptul o dată în Cove.
- Notificarea nu apare. Verifică modurile de concentrare și Configurări › Notificări › Cove.

Poți trata erorile direct în script:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Pașii următori

- În dosarul `cove-sdk` din exemplele Cove găsești două scripturi gata de rulat, `calendar_today.mjs` (evenimentele de azi) și `notifications.py` (o notificare cu butoane care rulează un script).
- Adaugă mementourile de azi cu [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) și `due_before`.
- Adaugă prognoza meteo cu [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (vezi [Localizare și vreme](location-weather.md)).
- Poți programa notificarea și direct din Cove. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` repetă același text. Automatizarea de mai sus compune un text nou în fiecare zi.

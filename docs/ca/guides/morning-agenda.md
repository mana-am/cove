# El teu dia en una notificació al matí

Un script d’unes 20 línies llegeix els esdeveniments d’avui a l’app Calendari i te’ls envia en una sola notificació. Una automatització de Dreceres l’executa cada matí sense obrir Cove.

## Què faràs

A les 7:00 apareix una notificació que diu «3 esdeveniments avui», amb una línia per esdeveniment («09:30 Reunió d’equip», «13:00 Dinar amb en Sam»). Si tens el dia lliure, també t’ho indica.

## Què necessites

- Cove a l’iPhone o l’iPad, amb la carpeta de Cove a l’app Fitxers (Al meu iPhone › Cove).
- Accés als calendaris i permís per mostrar notificacions. Cove te’ls demana la primera vegada, així que executa l’script una vegada a Cove abans d’automatitzar-lo.
- L’app Dreceres per executar-lo cada dia.

<a id="in-python"></a>

## L’script en Python

Desa’l com a `Scripts/agenda.py` a la carpeta de Cove.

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

`get_events` retorna tots els esdeveniments entre les dues dates en ordre cronològic. Els esdeveniments recurrents apareixen un cop per cada dia que tenen lloc. Les dates es retornen com a text en format ISO 8601 i `astimezone()` les converteix a l’hora local.

Amb l’`id`, la notificació nova substitueix la d’ahir i només en queda una al centre de notificacions.

<a id="in-node"></a>

## L’script en Node

Desa’l com a `Scripts/agenda.mjs`.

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

## Executa’l una vegada a Cove

Obre el fitxer i toca Executa, o escriu al terminal:

```sh
python3 Scripts/agenda.py
```

Cove et demana accés als calendaris i, després, permís per mostrar notificacions. Toca Permet en tots dos casos. La notificació apareix de seguida, encara que Cove estigui obert.

També pots provar cada operació des del terminal:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

La primera vegada que un programa del terminal llegeix el calendari, Cove et demana si hi vols donar accés als programes del terminal.

## Executa’l cada matí

1. Obre l’app Dreceres i toca Automatització.
2. Toca el botó més, tria Hora del dia, posa-hi les 7:00, selecciona Cada dia i tria Executa immediatament.
3. Afegeix l’acció **Executa un script de Python** de Cove. Al camp Script, posa-hi `Scripts/agenda.py`.
4. Per a la versió en Node, fes servir l’acció **Executa una ordre de l’intèrpret d’ordres** amb l’ordre `node Scripts/agenda.mjs`.

L’acció executa l’script sense obrir Cove i retorna el text que ha imprès. Les crides al calendari i a les notificacions funcionen sense finestra. Els diàlegs requereixen una finestra. Consulta [Conceptes](../concepts.md).

## Què pot fallar

- `permission-denied`: l’accés al calendari o les notificacions estan desactivats. Activa’ls a Configuració › Apps › Cove.
- `needs-foreground`: encara no has respost a la petició de permís. Executa l’script una vegada a Cove.
- Si la notificació no apareix, revisa els modes de concentració i Configuració › Notificacions › Cove.

Per gestionar els errors a l’script:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Passos següents

- A la carpeta `cove-sdk` dels exemples de Cove tens `calendar_today.mjs` (els esdeveniments d’avui) i `notifications.py` (una notificació amb botons que executa un script).
- Afegeix-hi els recordatoris d’avui amb [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) i `due_before`.
- Afegeix-hi el temps amb [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (consulta [Ubicació i temps](location-weather.md)).
- També pots programar la notificació des de Cove. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` repeteix un text fix. L’automatització anterior genera un text nou cada dia.

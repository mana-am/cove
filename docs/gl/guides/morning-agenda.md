# O teu día nunha notificación pola mañá

Un script dunhas 20 liñas le os eventos de hoxe da app Calendario e envíaos nunha soa notificación. Unha automatización de Atallos execútao cada mañá sen abrir Cove.

## Que vas crear

Ás 7:00 aparece unha notificación que di «3 eventos hoxe», cunha liña por evento («09:30 Reunión de equipo», «13:00 Xantar con Sam»). Se non tes nada previsto, a notificación tamén cho indica.

## Que precisas

- Cove no iPhone ou no iPad, co seu cartafol na app Ficheiros (No meu iPhone › Cove).
- Acceso aos calendarios e permiso para amosar notificacións. Cove pídeos a primeira vez, así que executa o script unha vez na app antes de automatizalo.
- A app Atallos para executalo a diario.

<a id="in-python"></a>

## O script en Python

Gárdao como `Scripts/agenda.py` no cartafol de Cove.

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

`get_events` devolve todos os eventos entre as dúas datas, en orde cronolóxica. Os eventos recorrentes aparecen unha vez por cada día en que teñen lugar. As datas devólvense como texto en formato ISO 8601 e `astimezone()` convérteas á túa hora local.

Con `id`, a notificación nova substitúe a de onte, de xeito que no centro de notificacións só queda unha.

<a id="in-node"></a>

## O script en Node

Gárdao como `Scripts/agenda.mjs`.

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

## Execútao unha vez en Cove

Abre o ficheiro e toca Executar ou escribe no terminal o seguinte comando.

```sh
python3 Scripts/agenda.py
```

Cove pide acceso aos calendarios e despois permiso para amosar notificacións. Toca Permitir as dúas veces. A notificación aparece de inmediato, mesmo se Cove segue aberto.

Tamén podes probar cada parte por separado desde o terminal.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

A primeira vez que un programa do terminal le o teu calendario, Cove pregunta se lles permites aos programas do terminal acceder a el.

## Execútao cada mañá

1. Abre a app Atallos e toca Automatización.
2. Toca o botón máis, escolle Hora do día, indica as 7:00, marca A diario e escolle Executar de inmediato.
3. Engade a acción **Executar script de Python** de Cove. No campo Script, indica `Scripts/agenda.py`.
4. Para a versión de Node, escolle **Executar comando de shell** co comando `node Scripts/agenda.mjs`.

A acción executa o script sen abrir Cove e devolve o texto que imprimiu. As chamadas ao calendario e ás notificacións funcionan sen ventá. Os diálogos precisan unha ventá. Consulta [Conceptos](../concepts.md).

## Que pode fallar

- `permission-denied` indica que se desactivou o acceso ao calendario ou ás notificacións. Actívaos en Axustes › Apps › Cove.
- `needs-foreground` indica que aínda queda por responder a solicitude de permiso. Executa o script unha vez en Cove.
- Se a notificación non aparece, comproba os modos de Concentración e Axustes › Notificacións › Cove.

Podes xestionar os erros no propio script.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Próximos pasos

- No cartafol `cove-sdk` dos exemplos de Cove atoparás `calendar_today.mjs` (eventos de hoxe) e `notifications.py` (unha notificación con botóns que executa un script).
- Engade os recordatorios de hoxe con [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) e `due_before`.
- Engade o tempo con [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Consulta [Localización e tempo](location-weather.md).
- Tamén podes programar a notificación desde Cove. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` repite un texto fixo. A automatización crea un texto novo cada día.

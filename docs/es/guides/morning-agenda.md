# Tu agenda del día en una notificación matutina

Un script de unas 20 líneas lee los eventos de hoy en la app Calendario y los reúne en una notificación. Una automatización de Atajos lo ejecuta cada mañana sin abrir Cove.

## Qué vas a crear

A las 7:00 aparece una notificación que dice «3 eventos hoy», con una línea por evento («09:30 Reunión de equipo», «13:00 Comida con Sam»). Si no tienes nada previsto, también te avisa.

## Qué necesitas

- Cove en un iPhone o iPad, con su carpeta en la app Archivos (En mi iPhone › Cove).
- Acceso a tus calendarios y permiso para mostrar notificaciones. Ejecuta el script una vez en Cove antes de automatizarlo para que te pida ambos permisos.
- La app Atajos para ejecutarlo a diario.

<a id="in-python"></a>

## El script en Python

Guárdalo como `Scripts/agenda.py` en la carpeta de Cove.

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

`get_events` devuelve todos los eventos entre las dos fechas, en orden cronológico. Los eventos que se repiten aparecen una vez por cada día en que tienen lugar. Las fechas se devuelven como texto en formato ISO 8601. `astimezone()` las convierte a tu hora local.

El `id` hace que la notificación nueva sustituya a la de ayer, de modo que solo queda una en el centro de notificaciones.

<a id="in-node"></a>

## El script en Node

Guárdalo como `Scripts/agenda.mjs`.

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

## Ejecútalo una vez en Cove

Abre el archivo y toca Ejecutar, o escribe lo siguiente en la terminal.

```sh
python3 Scripts/agenda.py
```

Cove te pide primero acceso a tus calendarios y después permiso para mostrar notificaciones. Toca Permitir las dos veces. La notificación aparece enseguida, incluso con Cove abierto.

También puedes probar cada parte desde la terminal.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

La primera vez que un programa de la terminal lee tu calendario, Cove te pregunta si permites ese acceso a los programas de la terminal.

## Ejecútalo cada mañana

1. Abre Atajos y toca Automatización.
2. Toca el botón «+», elige Hora del día, configura las 7:00 y la frecuencia diaria, y selecciona Ejecutar inmediatamente.
3. Añade la acción **Ejecutar script de Python** de Cove. En Script, indica `Scripts/agenda.py`.
4. Para la versión de Node, añade en su lugar **Ejecutar comando de shell** con el comando `node Scripts/agenda.mjs`.

La acción ejecuta el script sin abrir Cove y devuelve lo que haya impreso. Las llamadas al calendario y a las notificaciones funcionan sin ventana. Para los cuadros de diálogo, consulta los requisitos en [Conceptos](../concepts.md).

## Si algo falla

- `permission-denied` indica que se desactivó el acceso al calendario o a las notificaciones. Actívalo en Ajustes › Apps › Cove.
- `needs-foreground` indica que aún queda una solicitud de permiso por responder. Ejecuta el script una vez en Cove.
- Si la notificación no aparece, revisa los modos de concentración y Ajustes › Notificaciones › Cove.

Puedes gestionar los errores en el propio script.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Siguientes pasos

- En la carpeta `cove-sdk` de los ejemplos de Cove tienes `calendar_today.mjs` (eventos de hoy) y `notifications.py` (una notificación con botones que ejecuta un script).
- Añade los recordatorios de hoy con [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) y `due_before`.
- Añade el tiempo con [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Consulta [Ubicación y tiempo](location-weather.md).
- También puedes programar la notificación desde Cove. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` repite un texto fijo. La automatización de arriba genera un texto nuevo cada día.

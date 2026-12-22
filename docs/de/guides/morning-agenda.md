# Deine Termine in einer Mitteilung am Morgen

Ein Skript mit rund 20 Zeilen liest die heutigen Termine aus der App „Kalender“ und fasst sie in einer Mitteilung zusammen. Eine Automation in „Kurzbefehle“ führt es jeden Morgen aus, ohne Cove zu öffnen.

## Was du erstellst

Um 7:00 Uhr erscheint eine Mitteilung mit „Heute 3 Termine“ und einer Zeile pro Termin, etwa „09:30 Stand-up“ oder „13:00 Mittagessen mit Sam“. An einem freien Tag steht dort, dass nichts geplant ist.

## Was du brauchst

- Cove auf dem iPhone oder iPad und den Cove-Ordner in der App „Dateien“ („Auf meinem iPhone › Cove“).
- Zugriff auf deine Kalender und die Erlaubnis, Mitteilungen anzuzeigen. Cove fragt beides beim ersten Start ab. Führe das Skript einmal in Cove aus, bevor du es automatisierst.
- Die App „Kurzbefehle“ für die tägliche Ausführung.

<a id="in-python"></a>

## Das Skript in Python

Speichere es als `Scripts/agenda.py` im Cove-Ordner.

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

`get_events` gibt alle Termine zwischen den beiden Datumsangaben chronologisch zurück. Wiederkehrende Termine erscheinen einmal pro Tag, an dem sie stattfinden. Datumsangaben kommen als Text im ISO-8601-Format zurück. `astimezone()` rechnet sie in deine Ortszeit um.

Dank `id` ersetzt die neue Mitteilung die gestrige. So bleibt in der Mitteilungszentrale immer nur eine.

<a id="in-node"></a>

## Das Skript in Node

Speichere es als `Scripts/agenda.mjs`.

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

## Einmal in Cove ausführen

Öffne die Datei und tippe auf „Ausführen“ oder gib im Terminal Folgendes ein.

```sh
python3 Scripts/agenda.py
```

Cove fragt zuerst nach dem Kalenderzugriff und dann nach der Erlaubnis, Mitteilungen anzuzeigen. Tippe beide Male auf „Erlauben“. Die Mitteilung erscheint sofort, auch wenn Cove geöffnet ist.

Du kannst beide Funktionen auch einzeln im Terminal ausprobieren.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Beim ersten Kalenderzugriff aus einem Terminalprogramm fragt Cove einmal, ob Terminalprogramme das dürfen.

## Jeden Morgen ausführen

1. Öffne die App „Kurzbefehle“ und tippe auf „Automation“.
2. Tippe auf die Plustaste und wähle „Tageszeit“. Stelle 7:00 Uhr und „Täglich“ ein und wähle „Sofort ausführen“.
3. Füge die Cove-Aktion **Python-Skript ausführen** hinzu. Gib als Skript `Scripts/agenda.py` an.
4. Verwende für die Node-Version die Aktion **Shell-Befehl ausführen** mit dem Befehl `node Scripts/agenda.mjs`.

Die Aktion führt das Skript aus, ohne Cove zu öffnen, und gibt seine Ausgabe zurück. Kalenderabfragen und Mitteilungen funktionieren dabei im Hintergrund. Dialoge brauchen ein Fenster. Mehr dazu unter [Grundlagen](../concepts.md).

## Mögliche Probleme

- `permission-denied` bedeutet, dass der Kalenderzugriff oder Mitteilungen deaktiviert sind. Aktiviere die Berechtigung unter „Einstellungen › Apps › Cove“.
- `needs-foreground` erscheint, wenn du die Berechtigungsabfrage noch nie beantwortet hast. Führe das Skript einmal in Cove aus.
- Wenn die Mitteilung ausbleibt, prüfe deine Fokus-Einstellungen und „Einstellungen › Mitteilungen › Cove“.

So kannst du Fehler selbst abfangen.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Nächste Schritte

- Probiere im Ordner `cove-sdk` der Cove-Beispiele `calendar_today.mjs` für die heutigen Termine und `notifications.py` für eine Mitteilung aus, deren Tasten ein Skript starten.
- Ergänze heutige Erinnerungen mit [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) und `due_before`.
- Ergänze das Wetter mit [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Mehr dazu unter [Standort und Wetter](location-weather.md).
- Plane die Mitteilung direkt in Cove. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` wiederholt einen festen Text. Die Automation oben erstellt täglich einen neuen Text.

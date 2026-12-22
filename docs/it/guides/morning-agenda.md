# La tua giornata in una notifica al mattino

Uno script di circa 20 righe legge gli eventi di oggi dall’app Calendario e li raccoglie in una notifica. Un’automazione di Comandi Rapidi lo esegue ogni mattina senza aprire Cove.

## Cosa realizzerai

Alle 7:00 compare una notifica come «3 eventi oggi», con una riga per evento («09:30 Riunione di aggiornamento», «13:00 Pranzo con Sam»). Se non hai impegni, la notifica te lo dice.

## Cosa ti serve

- Cove su iPhone o iPad, con la cartella di Cove nell’app File (Su iPhone › Cove).
- Il permesso di accedere ai calendari e di mostrare notifiche. Cove chiede entrambi al primo utilizzo, quindi esegui lo script una volta in Cove prima di automatizzarlo.
- L’app Comandi Rapidi per l’esecuzione quotidiana.

<a id="in-python"></a>

## Lo script in Python

Salvalo come `Scripts/agenda.py` nella cartella di Cove.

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

`get_events` restituisce tutti gli eventi tra le due date, in ordine cronologico. Gli eventi ricorrenti compaiono una volta per ogni giorno in cui si svolgono. Le date arrivano come stringhe ISO 8601 e `astimezone()` le converte nell’ora locale.

Grazie a `id`, la nuova notifica sostituisce quella di ieri, così nel Centro Notifiche ne rimane solo una.

<a id="in-node"></a>

## Lo script in Node

Salvalo come `Scripts/agenda.mjs`.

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

## Esegui lo script una volta in Cove

Apri il file e tocca Esegui oppure digita nel terminale:

```sh
python3 Scripts/agenda.py
```

Cove chiede di accedere ai calendari e poi di mostrare notifiche. Tocca Consenti entrambe le volte. La notifica appare subito, anche con Cove aperto.

Puoi anche provare le singole operazioni dal terminale.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

La prima volta che un programma del terminale legge il calendario, Cove chiede una sola volta se i programmi del terminale possono accedervi.

## Esegui lo script ogni mattina

1. Apri l’app Comandi Rapidi e tocca Automazione.
2. Tocca il pulsante più, scegli Ora del giorno, imposta le 7:00 e la frequenza Ogni giorno, quindi scegli Esegui immediatamente.
3. Aggiungi l’azione **Run Python Script** di Cove. Imposta il campo Script su `Scripts/agenda.py`.
4. Per la versione Node, usa l’azione **Run Shell Command** con il comando `node Scripts/agenda.mjs`.

L’azione esegue lo script senza aprire Cove e restituisce il testo stampato. Le chiamate al calendario e alle notifiche funzionano senza una finestra. Una finestra di dialogo richiederebbe Cove in primo piano. Vedi [Concetti di base](../concepts.md).

## Cosa può andare storto

- `permission-denied` indica che l’accesso al calendario o le notifiche sono stati disattivati. Attivali in Impostazioni › App › Cove.
- `needs-foreground` indica che devi ancora rispondere alla richiesta di autorizzazione. Esegui lo script una volta in Cove.
- Se la notifica non compare, controlla le full immersion e Impostazioni › Notifiche › Cove.

Puoi anche gestire gli errori nello script.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Passi successivi

- Nella cartella `cove-sdk` degli esempi di Cove trovi `calendar_today.mjs` (gli eventi del giorno) e `notifications.py` (una notifica con pulsanti che avvia uno script).
- Aggiungi i promemoria di oggi con [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) e `due_before`.
- Aggiungi il meteo con [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Vedi [Posizione e meteo](location-weather.md).
- Puoi anche programmare la notifica direttamente da Cove con `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")`. Il testo in questo caso è fisso. L’automazione descritta sopra ne genera uno nuovo ogni giorno.

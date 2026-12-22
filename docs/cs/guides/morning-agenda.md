# Váš den v jednom ranním oznámení

Skript o zhruba 20 řádcích načte z Kalendáře dnešní události a pošle je v jediném oznámení. Automatizace ve Zkratkách ho spustí každé ráno bez otevření Cove.

## Co vytvoříte

V 7:00 se zobrazí oznámení „Dnes máte 3 události“ a pod ním jeden řádek na událost, třeba „09:30 Týmová porada“ nebo „13:00 Oběd se Samem“. Pokud máte v kalendáři volno, oznámení vám to řekne.

## Co potřebujete

- Cove na iPhone nebo iPad a složku Cove v aplikaci Soubory (V mém iPhonu › Cove).
- Přístup ke kalendářům a povolená oznámení. Cove o obojí požádá při prvním spuštění, proto skript před nastavením automatizace spusťte přímo v Cove.
- Aplikaci Zkratky pro každodenní spouštění.

<a id="in-python"></a>

## Skript v jazyce Python

Uložte ho jako `Scripts/agenda.py` do složky Cove.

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

Metoda `get_events` vrátí všechny události mezi oběma daty, od nejčasnější. Opakované události se zobrazí jednou za každý den, kdy se konají. Data se vracejí jako text ve formátu ISO 8601 a `astimezone()` je převede na místní čas.

Díky parametru `id` nahradí nové oznámení to včerejší, takže v Oznamovacím centru zůstane jen jedno.

<a id="in-node"></a>

## Skript v Node

Uložte ho jako `Scripts/agenda.mjs`.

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

## První spuštění v Cove

Otevřete soubor a klepněte na Spustit nebo zadejte v terminálu:

```sh
python3 Scripts/agenda.py
```

Cove požádá nejprve o přístup ke kalendářům a potom o povolení oznámení. V obou případech klepněte na Povolit. Oznámení se objeví hned, i když je Cove otevřená.

Jednotlivé kroky si můžete vyzkoušet i v terminálu:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Když terminálový program poprvé čte váš kalendář, Cove se jednou zeptá, zda k němu smějí přistupovat terminálové programy.

## Spouštění každé ráno

1. Otevřete aplikaci Zkratky a klepněte na Automatizace.
2. Klepněte na tlačítko plus, zvolte Denní doba, nastavte 7:00 a opakování Denně a vyberte Spustit okamžitě.
3. Přidejte akci **Run Python Script** z Cove. Do pole Script zadejte `Scripts/agenda.py`.
4. Pro verzi v Node přidejte akci **Run Shell Command** s příkazem `node Scripts/agenda.mjs`.

Akce spustí skript bez otevření Cove a vrátí jeho výpis. Metody pro kalendář a oznámení fungují i bez okna. Dialogy vyžadují otevřenou aplikaci. Viz [Základní principy](../concepts.md).

## Co se může pokazit

- `permission-denied` znamená, že je vypnutý přístup ke kalendáři nebo jsou vypnutá oznámení. Zapněte je v Nastavení › Aplikace › Cove.
- `needs-foreground` znamená, že jste zatím neodpověděli na žádost o oprávnění. Spusťte skript jednou v Cove.
- Pokud se oznámení nezobrazí, zkontrolujte režimy soustředění a Nastavení › Oznámení › Cove.

Chyby můžete ošetřit přímo ve skriptu:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Co dál

- Ve složce `cove-sdk` mezi ukázkami Cove najdete `calendar_today.mjs` pro dnešní události a `notifications.py` pro oznámení s tlačítky, které spouští skript.
- Přidejte dnešní připomínky pomocí [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) a parametru `due_before`.
- Přidejte počasí pomocí [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Viz [Poloha a počasí](location-weather.md).
- Oznámení můžete naplánovat také přímo z Cove. Volání `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` opakuje stejný text. Automatizace výše sestavuje každý den nový text.

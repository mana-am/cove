# Vaš dan u jednoj jutarnjoj obavijesti

Skripta od dvadesetak redova čita današnje događaje iz aplikacije Calendar i šalje ih u jednoj obavijesti. Automatizacija u aplikaciji Shortcuts pokreće je svako jutro bez otvaranja aplikacije Cove.

## Šta ćete napraviti

U 7:00 pojavit će se obavijest „Danas imate 3 događaja“, sa zasebnim redom za svaki događaj („09:30 Jutarnji sastanak“, „13:00 Ručak sa Samom“). Kad nemate ništa u planu, pisat će i to.

## Šta vam treba

- Cove na uređaju iPhone ili iPad, s mapom Cove u aplikaciji Files (On My iPhone › Cove).
- Pristup kalendarima i dozvola za prikaz obavijesti. Cove traži obje dozvole pri prvom pokretanju, pa skriptu jednom pokrenite u aplikaciji prije automatizacije.
- Aplikacija Shortcuts za svakodnevno pokretanje.

<a id="in-python"></a>

## Skripta u jeziku Python

Sačuvajte je kao `Scripts/agenda.py` u mapi Cove.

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

Metoda `get_events` vraća sve događaje između dva datuma, od najranijeg. Događaji koji se ponavljaju pojavljuju se jednom za svaki dan kad se održavaju. Datumi stižu kao tekst formata ISO 8601, a `astimezone()` pretvara ih u lokalno vrijeme.

Zahvaljujući parametru `id`, nova obavijest zamjenjuje jučerašnju, pa u centru za obavijesti ostaje samo jedna.

<a id="in-node"></a>

## Skripta u okruženju Node

Sačuvajte je kao `Scripts/agenda.mjs`.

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

## Prvo pokretanje u aplikaciji Cove

Otvorite datoteku i dodirnite Run ili unesite sljedeću komandu u terminal.

```sh
python3 Scripts/agenda.py
```

Cove prvo traži pristup kalendarima, a zatim dozvolu za prikaz obavijesti. Oba puta dodirnite Allow. Obavijest se prikazuje odmah, čak i dok je Cove otvoren.

Pojedine dijelove skripte možete isprobati i u terminalu.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Kad program iz terminala prvi put čita vaš kalendar, Cove jednom pita smiju li programi iz terminala pristupati kalendaru.

## Pokretanje svakog jutra

1. Otvorite aplikaciju Shortcuts i dodirnite Automation.
2. Dodirnite dugme s plusom, odaberite Time of Day, postavite 7:00 i Daily pa odaberite Run Immediately.
3. Dodajte radnju **Run Python Script** iz aplikacije Cove. U polje Script unesite `Scripts/agenda.py`.
4. Za verziju u okruženju Node odaberite **Run Shell Command** i unesite komandu `node Scripts/agenda.mjs`.

Radnja pokreće skriptu bez otvaranja aplikacije Cove i vraća njen ispis. Pozivi kalendaru i obavijestima rade bez prozora. Za prikaz dijaloga aplikacija mora biti otvorena. Više o tome pročitajte u [Osnovnim pojmovima](../concepts.md).

## Moguće greške

- `permission-denied` znači da su pristup kalendaru ili obavijesti isključeni. Uključite ih u Settings › Apps › Cove.
- `needs-foreground` znači da još niste odgovorili na upit za dozvolu. Pokrenite skriptu jednom u aplikaciji Cove.
- Ako se obavijest ne pojavi, provjerite načine rada Focus i Settings › Notifications › Cove.

Greške možete obraditi u samoj skripti.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Šta dalje

- U mapi `cove-sdk` među primjerima aplikacije Cove nalaze se `calendar_today.mjs` (današnji događaji) i `notifications.py` (obavijest s dugmadima koja pokreće skriptu).
- Dodajte današnje podsjetnike metodom [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) i parametrom `due_before`.
- Dodajte prognozu metodom [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Pogledajte vodič [Lokacija i vremenska prognoza](location-weather.md).
- Obavijest možete zakazati i direktno iz aplikacije Cove. Poziv `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` ponavlja isti tekst. Gornja automatizacija svaki dan sastavlja novi tekst.

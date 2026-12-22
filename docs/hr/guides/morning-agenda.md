# Vaš dan u jednoj jutarnjoj obavijesti

Skripta od dvadesetak redaka čita današnje događaje iz aplikacije Kalendar i šalje ih u jednoj obavijesti. Automatizacija u aplikaciji Prečaci pokreće je svako jutro bez otvaranja aplikacije Cove.

## Što ćete izraditi

U 7:00 stiže obavijest „Danas: 3 događaja”, s jednim retkom po događaju, primjerice „09:30 Jutarnji sastanak” i „13:00 Ručak sa Samom”. Ako je raspored prazan, obavijest će vam to javiti.

## Što vam treba

- Cove na uređaju iPhone ili iPad, s mapom aplikacije u Datotekama (Na mojem iPhone uređaju › Cove).
- Pristup kalendarima i dozvola za prikaz obavijesti. Obje se traže pri prvom pokretanju pa jednom pokrenite skriptu u aplikaciji Cove prije nego što je automatizirate.
- Aplikacija Prečaci za svakodnevno pokretanje.

<a id="in-python"></a>

## Skripta u jeziku Python

Spremite je kao `Scripts/agenda.py` u mapu aplikacije Cove.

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

`get_events` vraća sve događaje između dvaju datuma, od najranijeg prema najkasnijem. Ponavljajući događaji pojavljuju se jednom za svaki dan kad se održavaju. Datumi se vraćaju kao tekst u formatu ISO 8601, a `astimezone()` ih pretvara u lokalno vrijeme.

Zahvaljujući parametru `id` nova obavijest zamjenjuje jučerašnju pa u Centru za obavijesti ostaje samo jedna.

<a id="in-node"></a>

## Skripta u Nodeu

Spremite je kao `Scripts/agenda.mjs`.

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

## Jednom pokrenite skriptu u aplikaciji Cove

Otvorite datoteku i dodirnite Pokreni ili upišite sljedeću naredbu u terminal.

```sh
python3 Scripts/agenda.py
```

Cove prvo traži pristup kalendarima, zatim dozvolu za prikaz obavijesti. Oba puta dodirnite Dopusti. Obavijest se pojavljuje odmah, i dok je Cove otvoren.

Pojedine korake možete isprobati i iz terminala.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Kad program u terminalu prvi put čita kalendar, Cove pita želite li programima iz terminala dopustiti taj pristup.

## Pokrećite skriptu svako jutro

1. Otvorite aplikaciju Prečaci i dodirnite Automatizacija.
2. Dodirnite gumb plus, odaberite Doba dana, postavite 7:00 i Svakodnevno te odaberite Pokreni odmah.
3. Dodajte radnju **Pokreni Python skriptu** iz aplikacije Cove. U polje Skripta unesite `Scripts/agenda.py`.
4. Za verziju u Nodeu dodajte radnju **Pokreni naredbu ljuske** i unesite naredbu `node Scripts/agenda.mjs`.

Radnja pokreće skriptu bez otvaranja aplikacije Cove i vraća ono što je skripta ispisala. Pozivi za kalendar i obavijesti rade bez prozora. Dijaloški okviri trebaju prozor. [Osnovni pojmovi](../concepts.md)

## Što može poći po zlu

- `permission-denied` znači da su pristup kalendaru ili obavijesti isključeni. Uključite ih u Postavke › Aplikacije › Cove.
- `needs-foreground` znači da na upit za dozvolu još niste odgovorili. Pokrenite skriptu jednom u aplikaciji Cove.
- Ako se obavijest ne pojavi, provjerite načine rada Fokus i Postavke › Obavijesti › Cove.

Pogreške možete obraditi u skripti.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Sljedeći koraci

- U mapi `cove-sdk` u primjerima aplikacije Cove nalaze se `calendar_today.mjs` (današnji događaji) i `notifications.py` (obavijest s gumbima koja pokreće skriptu).
- Dodajte današnje podsjetnike metodom [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) i parametrom `due_before`.
- Dodajte prognozu metodom [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). [Lokacija i prognoza](location-weather.md)
- Obavijest možete zakazati i iz aplikacije Cove. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` svaki dan šalje isti tekst, a gornja automatizacija svakog dana sastavlja novi.

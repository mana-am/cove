# Váš deň v jednom rannom hlásení

Skript s približne 20 riadkami načíta dnešné udalosti z apky Kalendár a pošle ich v jednom hlásení. Automatizácia v apke Skratky ho spustí každé ráno bez otvorenia Cove.

## Čo vytvoríte

O 7:00 sa zobrazí hlásenie „Dnes máte 3 udalosti“ s jedným riadkom na udalosť („09:30 Porada“, „13:00 Obed so Samom“). Ak na daný deň nič nemáte naplánované, hlásenie vám to oznámi.

## Čo potrebujete

- Cove na iPhone alebo iPade a priečinok Cove v apke Súbory (Na mojom iPhone › Cove).
- Prístup ku kalendárom a povolenie zobrazovať hlásenia. Cove si obe oprávnenia vyžiada pri prvom spustení. Pred nastavením automatizácie preto skript raz spustite priamo v Cove.
- Apku Skratky na každodenné spúšťanie.

<a id="in-python"></a>

## Skript v jazyku Python

Uložte ho ako `Scripts/agenda.py` do priečinka Cove.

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

Metóda `get_events` vráti všetky udalosti medzi dvoma dátumami od najskoršej po najneskoršiu. Opakujúce sa udalosti sa zobrazia raz za každý deň, na ktorý pripadajú. Dátumy sa vracajú ako text vo formáte ISO 8601. Metóda `astimezone()` ich prevedie na miestny čas.

Vďaka rovnakému `id` nové hlásenie nahradí včerajšie, takže v Centre hlásení zostane iba jedno.

<a id="in-node"></a>

## Skript v prostredí Node

Uložte ho ako `Scripts/agenda.mjs`.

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

## Prvé spustenie v Cove

Otvorte súbor a klepnite na Spustiť alebo zadajte príkaz v termináli.

```sh
python3 Scripts/agenda.py
```

Cove požiada o prístup ku kalendárom a potom o povolenie zobrazovať hlásenia. V oboch prípadoch klepnite na Povoliť. Hlásenie sa zobrazí hneď, aj keď je Cove otvorené.

Jednotlivé kroky si môžete vyskúšať aj v termináli.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Keď terminálový program prvýkrát číta kalendár, Cove sa raz opýta, či to môžu robiť aj terminálové programy.

## Spúšťanie každé ráno

1. Otvorte apku Skratky a klepnite na Automatizácia.
2. Klepnite na tlačidlo plus, vyberte Denná doba, nastavte 7:00 a Denne a vyberte Spustiť okamžite.
3. Pridajte akciu Cove **Spustiť skript v jazyku Python**. Do poľa Skript zadajte `Scripts/agenda.py`.
4. Pri verzii pre Node pridajte akciu **Spustiť príkaz shellu** s príkazom `node Scripts/agenda.mjs`.

Akcia spustí skript bez otvorenia Cove a vráti jeho výpis. Kalendár aj hlásenia fungujú bez okna. Dialógové okná vyžadujú otvorené Cove. Podrobnosti nájdete v časti [Základné pojmy](../concepts.md).

## Čo sa môže pokaziť

- `permission-denied` znamená, že prístup ku kalendáru alebo hlásenia sú vypnuté. Zapnite ich v Nastavenia › Apky › Cove.
- `needs-foreground` znamená, že ste ešte neodpovedali na žiadosť o povolenie. Spustite skript raz priamo v Cove.
- Ak sa hlásenie nezobrazuje, skontrolujte režimy Môj čas a Nastavenia › Hlásenia › Cove.

Chyby môžete ošetriť aj v skripte.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Ďalšie kroky

- V príkladoch Cove v priečinku `cove-sdk` nájdete hotové skripty `calendar_today.mjs` (dnešné udalosti) a `notifications.py` (hlásenie s tlačidlami, ktoré spúšťajú skript).
- Pridajte dnešné pripomienky pomocou [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) a `due_before`.
- Pridajte počasie pomocou [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (pozrite si návod [Poloha a počasie](location-weather.md)).
- Hlásenie môžete naplánovať aj priamo v Cove. Príkaz `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` opakuje rovnaký text. Automatizácia vyššie vytvára každý deň nový text.

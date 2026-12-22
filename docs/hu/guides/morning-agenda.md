# A napi program egyetlen reggeli értesítésben

Egy nagyjából 20 soros szkript kiolvassa a mai eseményeket a Naptár appból, és egyetlen értesítésbe gyűjti őket. A Parancsok automatizálása minden reggel lefuttatja a szkriptet a Cove megnyitása nélkül.

## Mit készítesz?

Reggel 7:00-kor megjelenik egy értesítés „Ma 3 esemény vár” címmel. Minden esemény külön sorba kerül („09:30 Napi egyeztetés”, „13:00 Ebéd Sammel”). Ha aznapra nincs program, az értesítés ezt is jelzi.

## Mire lesz szükséged?

- Cove iPhone-on vagy iPaden, a Cove mappájával a Fájlok appban (Saját iPhone-on › Cove).
- Hozzáférés a naptárakhoz és engedély az értesítések megjelenítéséhez. A Cove az első alkalommal mindkettőt kéri, ezért automatizálás előtt futtasd a szkriptet egyszer a Cove-ban.
- A Parancsok app a napi futtatáshoz.

<a id="in-python"></a>

## A szkript Pythonban

Mentsd el a Cove mappájába `Scripts/agenda.py` néven.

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

A `get_events` a két dátum közötti összes eseményt időrendben adja vissza, a legkorábbival kezdve. Az ismétlődő események minden érintett napon egyszer jelennek meg. A dátumok ISO 8601 formátumú szövegként érkeznek. Az `astimezone()` a helyi időzónádra váltja őket.

Az `id` gondoskodik arról, hogy az új értesítés a tegnapi helyére kerüljön, így az Értesítési központban mindig csak egy marad.

<a id="in-node"></a>

## A szkript Node-ban

Mentsd el `Scripts/agenda.mjs` néven.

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

## Első futtatás a Cove-ban

Nyisd meg a fájlt, és koppints a Futtatás gombra, vagy írd be a terminálba a következőt.

```sh
python3 Scripts/agenda.py
```

A Cove előbb a naptárakhoz kér hozzáférést, majd az értesítések megjelenítéséhez kér engedélyt. Mindkétszer koppints az Engedélyezés gombra. Az értesítés azonnal megjelenik, akkor is, ha a Cove nyitva van.

A két műveletet külön is kipróbálhatod a terminálban.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Amikor egy terminálprogram először olvassa a naptáradat, a Cove egyszer megkérdezi, hogy engedélyezed-e ezt a terminálprogramoknak.

## Futtatás minden reggel

1. Nyisd meg a Parancsok appot, és koppints az Automatizálás lapra.
2. Koppints a plusz gombra, válaszd a Napszak lehetőséget, állítsd be a 7:00 időpontot és a Naponta ismétlést, majd válaszd a Futtatás azonnal lehetőséget.
3. Add hozzá a Cove **Python-szkript futtatása** műveletét. A Szkript mezőbe írd be: `Scripts/agenda.py`.
4. A Node-változathoz a **Shellparancs futtatása** műveletet add hozzá a `node Scripts/agenda.mjs` paranccsal.

A művelet a Cove megnyitása nélkül futtatja a szkriptet, és visszaadja, amit az kiírt. A naptár és az értesítések műveletei ablak nélkül is működnek. A párbeszédablakokhoz nyitva kell lennie a Cove-nak. Lásd az [Alapfogalmakat](../concepts.md).

## Mi okozhat gondot?

- `permission-denied` – A naptárhozzáférés vagy az értesítések ki vannak kapcsolva. Kapcsold be őket a Beállítások › Appok › Cove alatt.
- `needs-foreground` – Az engedélykérésre még nem válaszoltál. Futtasd a szkriptet egyszer a Cove-ban.
- Ha az értesítés nem jelenik meg, ellenőrizd a Fókusz módokat és a Beállítások › Értesítések › Cove beállításait.

Így kezelheted a hibákat a szkriptben.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Következő lépések

- Futtatásra kész példák a Cove `cove-sdk` mappájában: `calendar_today.mjs` (mai események) és `notifications.py` (gombos értesítés, amely szkriptet futtat).
- Add hozzá a mai emlékeztetőket a [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) metódussal és a `due_before` paraméterrel.
- Add hozzá az időjárást a [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) metódussal. Lásd a [Helyzet és időjárás](location-weather.md) útmutatót.
- Az értesítést közvetlenül a Cove-ból is ütemezheted. A `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` naponta ugyanazt a szöveget küldi. A fenti automatizálás minden nap új szöveget állít össze.

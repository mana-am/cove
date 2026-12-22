# Vaš dan v enem jutranjem obvestilu

Skript s približno 20 vrsticami prebere današnje dogodke iz aplikacije Koledar in jih pošlje v enem obvestilu. Avtomatizacija v aplikaciji Bližnjice ga zažene vsako jutro brez odpiranja Cove.

## Kaj boste izdelali

Ob 7.00 se prikaže obvestilo »Danes imate 3 dogodke« z eno vrstico na dogodek (»09:30 Kratki sestanek«, »13:00 Kosilo s Samom«). Če za tisti dan nimate načrtov, obvestilo pove tudi to.

## Kaj potrebujete

- Cove na napravi iPhone ali iPad in mapo Cove v aplikaciji Datoteke (Na mojem iPhone › Cove).
- Dostop do koledarjev in dovoljenje za prikaz obvestil. Cove za obe dovoljenji vpraša ob prvi uporabi, zato pred avtomatizacijo enkrat zaženite skript v Cove.
- Aplikacijo Bližnjice za vsakodnevni zagon.

<a id="in-python"></a>

## Skript v jeziku Python

Shranite ga kot `Scripts/agenda.py` v mapi Cove.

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

`get_events` vrne vse dogodke med datumoma, od najzgodnejšega naprej. Ponavljajoči se dogodki so navedeni po enkrat za vsak dan, ko se zgodijo. Datumi so zapisani v obliki ISO 8601. `astimezone()` jih pretvori v lokalni čas.

Z istim `id` novo obvestilo nadomesti včerajšnje, zato je v središču za obvestila vedno samo eno.

<a id="in-node"></a>

## Skript v okolju Node

Shranite ga kot `Scripts/agenda.mjs`.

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

## Prvi zagon v Cove

Odprite datoteko in tapnite Zaženi ali v terminal vnesite ta ukaz.

```sh
python3 Scripts/agenda.py
```

Cove najprej vpraša za dostop do koledarjev, nato še za dovoljenje za prikaz obvestil. Obakrat tapnite Dovoli. Obvestilo se prikaže takoj, tudi ko je Cove odprt.

Posamezne korake lahko preizkusite tudi v terminalu.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Ko program v terminalu prvič bere koledar, Cove vpraša, ali smejo programi v terminalu dostopati do njega.

## Zagon vsako jutro

1. Odprite aplikacijo Bližnjice in tapnite Avtomatizacija.
2. Tapnite gumb plus, izberite Čas dneva, nastavite 7.00 in Dnevno ter izberite Takoj zaženi.
3. Dodajte dejanje Cove **Zaženi skript v jeziku Python**. V polju Skript nastavite `Scripts/agenda.py`.
4. Za različico v okolju Node dodajte **Zaženi ukaz lupine** z ukazom `node Scripts/agenda.mjs`.

Dejanje zažene skript brez odpiranja Cove in vrne njegov izpis. Klici za koledar in obvestila delujejo brez okna. Pogovorna okna potrebujejo odprt Cove. Glejte [Osnovni pojmi](../concepts.md).

## Možne težave

- `permission-denied` pomeni, da je dostop do koledarja ali prikaz obvestil izklopljen. Vklopite ga v Nastavitve › Aplikacije › Cove.
- `needs-foreground` pomeni, da še niste odgovorili na vprašanje za dovoljenje. Enkrat zaženite skript v Cove.
- Če se obvestilo ne prikaže, preverite načine Osredotočenost in Nastavitve › Obvestila › Cove.

Napake lahko obravnavate tudi v skriptu.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Naslednji koraki

- V mapi `cove-sdk` med primeri v Cove sta pripravljena skripta `calendar_today.mjs` (današnji dogodki) in `notifications.py` (obvestilo z gumbi, ki zažene skript).
- Dodajte današnje opomnike z metodo [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) in parametrom `due_before`.
- Dodajte vreme z metodo [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Glejte [Lokacija in vreme](location-weather.md).
- Obvestilo lahko načrtujete tudi v Cove. Z `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` se ponavlja isto besedilo. Zgornja avtomatizacija vsak dan sestavi novo besedilo.

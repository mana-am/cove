# Usuku lwakho ngesaziso esisodwa sasekuseni

Iskripthi esinemigqa engaba ngu-20 sifunda imicimbi yanamuhla ku-Calendar bese siyithumela ngesaziso esisodwa. I-Shortcuts isiqalisa ngokuzenzakalela njalo ekuseni, i-Cove ivaliwe.

## Ozokwakha

Ngo-7:00 kuvela isaziso esithi “Imicimbi emi-3 namuhla”, umcimbi ngamunye usemgqeni wawo (“09:30 Umhlangano omfushane”, “13:00 Isidlo sasemini no-Sam”). Uma kungekho okuhleliwe ngalolo suku, isaziso siyakusho.

## Okudingayo

- I-Cove ku-iPhone noma ku-iPad, nefolda ye-Cove ku-Files (On My iPhone › Cove).
- Imvume yokufunda amakhalenda akho neyokubonisa izaziso. Zombili zicelwa okokuqala, ngakho qalisa iskripthi kanye ku-Cove ngaphambi kokusihlelela ukuthi siziqalise.
- I-app ye-Shortcuts ukuze usiqalise nsuku zonke.

<a id="in-python"></a>

## Iskripthi se-Python

Sigcine njenge-`Scripts/agenda.py` kufolda ye-Cove.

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

I-`get_events` ibuyisa yonke imicimbi ephakathi kwezinsuku ezimbili, iqale ngaleyo eqala kuqala. Imicimbi ephindaphindayo ivela kanye ngosuku ngalunye eyenzeka ngalo. Izinsuku zibuya njengombhalo we-ISO 8601, bese i-`astimezone()` iziguqulela esikhathini sendawo okuyo.

I-`id` yenza isaziso esisha sithathe indawo esayizolo, ukuze kuhlale esisodwa kuphela ku-Notification Center.

<a id="in-node"></a>

## Iskripthi se-Node

Sigcine njenge-`Scripts/agenda.mjs`.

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

## Siqalise kanye ku-Cove

Vula ifayela bese uthepha u-Run noma ufake lo myalo kutheminali.

```sh
python3 Scripts/agenda.py
```

I-Cove icela imvume yokufunda amakhalenda akho, bese icela imvume yokubonisa izaziso. Thepha u-Allow kuzo zombili izikhathi. Isaziso sivela ngokushesha ngisho noma i-Cove ivuliwe.

Ungazama izingxenye zaso ngazinye kutheminali.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Uma uhlelo lwetheminali lufunda ikhalenda lakho okokuqala, i-Cove ibuza kanye ukuthi izinhlelo zetheminali zingalifunda yini.

## Siqalise njalo ekuseni

1. Vula i-Shortcuts bese uthepha u-Automation.
2. Thepha inkinobho yokwengeza, ukhethe u-Time of Day, usethe u-7:00 no-Daily, bese ukhetha u-Run Immediately.
3. Faka isenzo se-Cove esithi **Run Python Script**. Ku-Script, faka i-`Scripts/agenda.py`.
4. Uma usebenzisa inguqulo ye-Node, faka isenzo esithi **Run Shell Command** esinomyalo othi `node Scripts/agenda.mjs`.

Isenzo siqalisa iskripthi i-Cove ivaliwe bese sibuyisa umbhalo esiwukhiphile. Ukufunda ikhalenda nokuthumela izaziso akudingi iwindi. Ibhokisi lengxoxo lidinga iwindi. Funda [Imiqondo eyisisekelo](../concepts.md).

## Okungase kungahambi kahle

- `permission-denied` isho ukuthi imvume yekhalenda noma yezaziso ivaliwe. Yivule ku-Settings › Apps › Cove.
- `needs-foreground` isho ukuthi isicelo semvume asikaphendulwa. Qalisa iskripthi kanye ku-Cove.
- Uma isaziso singaveli, hlola amamodi e-Focus naku-Settings › Notifications › Cove.

Ungaphatha amaphutha kanje.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Ongakwenza ngokulandelayo

- Zama izikripthi ezikufolda ethi `cove-sdk` ku-Examples ye-Cove. I-`calendar_today.mjs` ibonisa imicimbi yanamuhla kanti i-`notifications.py` ithumela isaziso esinezinkinobho eziqalisa iskripthi.
- Faka izikhumbuzi zanamuhla nge-[pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) kanye ne-`due_before`.
- Faka isimo sezulu nge-[pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (bheka [Indawo nesimo sezulu](location-weather.md)).
- Ungahlela nesaziso ku-Cove. I-`cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` iphinda umbhalo ofanayo, kanti indlela engenhla yakha umbhalo omusha nsuku zonke.

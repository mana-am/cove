# Dagurinn þinn í einni morguntilkynningu

Um 20 lína skripta les viðburði dagsins úr Dagatali og sendir þá í einni tilkynningu. Sjálfvirkni í Flýtileiðum keyrir hana á hverjum morgni án þess að opna Cove.

## Það sem þú býrð til

Klukkan 7:00 birtist tilkynningin „3 viðburðir í dag“ með einni línu fyrir hvern viðburð („09:30 Stöðufundur“, „13:00 Hádegismatur með Sam“). Ef ekkert er á dagskrá kemur það fram.

## Það sem þú þarft

- Cove á iPhone eða iPad með Cove-möppuna í Skrám (On My iPhone › Cove).
- Aðgang að dagatölunum þínum og leyfi til að birta tilkynningar. Beðið er um bæði leyfin í fyrsta sinn, svo keyrðu skriptuna einu sinni í Cove áður en þú gerir keyrsluna sjálfvirka.
- Flýtileiðir til að keyra skriptuna daglega.

<a id="in-python"></a>

## Skriptan í Python

Vistaðu hana sem `Scripts/agenda.py` í Cove-möppunni.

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

`get_events` skilar öllum viðburðum á milli dagsetninganna tveggja í tímaröð. Endurteknir viðburðir birtast einu sinni á hverjum degi sem þeir eiga sér stað. Dagsetningar skila sér sem texti á ISO 8601-sniði og `astimezone()` færir þær yfir á staðartíma.

Með `id` kemur nýja tilkynningin í stað tilkynningarinnar frá í gær, svo aðeins ein sést í tilkynningamiðstöðinni.

<a id="in-node"></a>

## Skriptan í Node

Vistaðu hana sem `Scripts/agenda.mjs`.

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

## Keyrðu skriptuna einu sinni í Cove

Opnaðu skrána og pikkaðu á Run eða sláðu eftirfarandi inn í terminalinn.

```sh
python3 Scripts/agenda.py
```

Cove biður fyrst um aðgang að dagatölunum þínum og síðan um leyfi til að birta tilkynningar. Pikkaðu á Allow í bæði skiptin. Tilkynningin birtist strax, líka á meðan Cove er opið.

Þú getur líka prófað hvorn hluta fyrir sig í terminalnum.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Í fyrsta sinn sem terminalforrit les dagatalið þitt spyr Cove hvort terminalforrit megi gera það.

## Keyrðu skriptuna á hverjum morgni

1. Opnaðu Flýtileiðir og pikkaðu á Automation.
2. Pikkaðu á plúsinn, veldu Time of Day, stilltu tímann á 7:00 og tíðnina á Daily og veldu Run Immediately.
3. Bættu við aðgerðinni **Run Python Script** frá Cove. Veldu `Scripts/agenda.py` í Script.
4. Fyrir Node-útgáfuna skaltu bæta við **Run Shell Command** með skipuninni `node Scripts/agenda.mjs`.

Aðgerðin keyrir skriptuna án þess að opna Cove og skilar því sem skriptan skrifaði út. Aðgerðir fyrir dagatal og tilkynningar þurfa engan glugga og virka því hér. Svargluggi þarf Cove opið á skjánum. Sjá [Hugtök](../concepts.md).

## Ef eitthvað fer úrskeiðis

- `permission-denied` þýðir að slökkt hefur verið á aðgangi að dagatali eða tilkynningum. Kveiktu á viðkomandi leyfi í Settings › Apps › Cove.
- `needs-foreground` þýðir að beiðni um leyfi hefur ekki verið svarað. Keyrðu skriptuna einu sinni í Cove.
- Ef tilkynningin birtist ekki skaltu athuga einbeitingarstillingar og Settings › Notifications › Cove.

Þú getur séð um villumeðhöndlun í skriptunni.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Næstu skref

- Í möppunni `cove-sdk` í dæmasafni Cove eru `calendar_today.mjs` (viðburðir dagsins) og `notifications.py` (tilkynning með hnöppum sem keyra skriptu).
- Bættu við áminningum dagsins með [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) og `due_before`.
- Bættu við veðri með [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Sjá [Staðsetning og veður](location-weather.md).
- Tímasettu tilkynninguna beint úr Cove með `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` til að birta sama texta daglega. Sjálfvirknin hér að ofan býr til nýjan texta á hverjum degi.

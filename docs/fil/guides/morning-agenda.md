# Ang iskedyul mo sa isang notification tuwing umaga

Sa humigit-kumulang 20 linya, mababasa ng script ang mga event ngayong araw sa Calendar app at maipapadala ang mga ito sa isang notification. Mapapatakbo ito ng automation sa Shortcuts tuwing umaga habang sarado ang Cove.

## Ang gagawin mo

Sa 7:00, may lalabas na notification na “3 event ngayong araw”, na may isang linya bawat event (“09:30 Standup”, “13:00 Tanghalian kasama si Sam”). Sasabihin din nito kapag wala kang nakaiskedyul.

## Ang kailangan mo

- Cove sa iPhone o iPad, na may folder ng Cove sa Files app (On My iPhone › Cove).
- Access sa mga kalendaryo mo at pahintulot na magpakita ng mga notification. Parehong hihingin ang mga ito sa unang beses, kaya patakbuhin muna ang script sa Cove bago gumawa ng automation.
- Ang Shortcuts app para mapatakbo ang script araw-araw.

<a id="in-python"></a>

## Ang script sa Python

I-save ito bilang `Scripts/agenda.py` sa folder ng Cove.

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

Ibinabalik ng `get_events` ang lahat ng event sa pagitan ng dalawang petsa, simula sa pinakamaaga. Minsan lumalabas ang umuulit na event sa bawat araw na nakaiskedyul ito. Nasa format na ISO 8601 ang text ng mga petsa. Kino-convert ito ng `astimezone()` sa lokal mong oras.

Dahil sa `id`, pinapalitan ng bagong notification ang notification kahapon, kaya isa lang ang natitira sa Notification Center.

<a id="in-node"></a>

## Ang script sa Node

I-save ito bilang `Scripts/agenda.mjs`.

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

## Patakbuhin muna ito sa Cove

Buksan ang file at i-tap ang Run o i-type ito sa terminal:

```sh
python3 Scripts/agenda.py
```

Hihingi ang Cove ng access sa mga kalendaryo mo at ng pahintulot na magpakita ng mga notification. I-tap ang Allow sa parehong tanong. Lalabas agad ang notification, kahit bukas ang Cove.

Maaari mo ring subukan nang hiwalay ang mga ito sa terminal:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Sa unang beses na babasahin ng program sa terminal ang kalendaryo mo, tatanungin ka ng Cove kung papayagan mo itong gawin ng mga program sa terminal.

## Patakbuhin ito tuwing umaga

1. Buksan ang Shortcuts app at i-tap ang Automation.
2. I-tap ang button na plus, piliin ang Time of Day, itakda ang 7:00 at Daily, at piliin ang Run Immediately.
3. Idagdag ang action ng Cove na **Run Python Script**. Itakda ang Script sa `Scripts/agenda.py`.
4. Para sa bersyon ng Node, idagdag ang **Run Shell Command** gamit ang command na `node Scripts/agenda.mjs`.

Pinapatakbo ng action ang script habang sarado ang Cove at ibinabalik ang na-print nito. Gumagana rito ang mga tawag sa kalendaryo at notification dahil kaya nilang tumakbo nang walang window. Kailangan ng window para sa mga dialog. Tingnan ang [Mga konsepto](../concepts.md).

## Mga posibleng problema

- `permission-denied`. Naka-off ang access sa kalendaryo o ang mga notification. I-on ito sa Settings › Apps › Cove.
- `needs-foreground`. Wala pang sagot sa tanong tungkol sa pahintulot. Patakbuhin muna ang script sa Cove.
- Walang lumalabas na notification. Tingnan ang mga Focus mode at ang Settings › Notifications › Cove.

Ganito mo mismo mahahawakan ang mga error:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Mga susunod na hakbang

- Nasa folder na `cove-sdk` sa Examples ng Cove ang mga handa nang patakbuhing `calendar_today.mjs` (mga event ngayong araw) at `notifications.py` (notification na may mga button na nagpapatakbo ng script).
- Idagdag ang mga paalala ngayong araw gamit ang [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) at `due_before`.
- Idagdag ang lagay ng panahon gamit ang [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Tingnan ang [Lokasyon at lagay ng panahon](location-weather.md).
- Para direktang iiskedyul sa Cove ang notification, gamitin ang `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")`. Parehong text ang inuulit nito araw-araw. Gumagawa ng bagong text araw-araw ang automation sa itaas.

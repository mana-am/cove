# Dy ddiwrnod mewn un hysbysiad boreol

Mae sgript o ryw 20 llinell yn darllen digwyddiadau heddiw o'r ap Calendar ac yn eu hanfon mewn un hysbysiad. Mae awtomeiddiad yn Shortcuts yn rhedeg y sgript bob bore heb agor Cove.

## Beth fyddi di'n ei greu

Am 7:00 bydd hysbysiad yn ymddangos, er enghraifft “3 digwyddiad heddiw”, gydag un llinell i bob digwyddiad (“09:30 Cyfarfod tîm”, “13:00 Cinio gyda Sam”). Os nad oes dim ar y gweill, bydd yr hysbysiad yn dweud hynny.

## Beth sydd ei angen

- Cove ar iPhone neu iPad, gyda ffolder Cove yn yr ap Files (On My iPhone › Cove).
- Mynediad at dy galendrau a chaniatâd i ddangos hysbysiadau. Gofynnir am y ddau y tro cyntaf, felly rheda'r sgript unwaith yn Cove cyn ei hawtomeiddio.
- Yr ap Shortcuts i redeg y sgript bob dydd.

<a id="in-python"></a>

## Y sgript yn Python

Cadwa hi fel `Scripts/agenda.py` yn ffolder Cove.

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

Mae `get_events` yn dychwelyd pob digwyddiad rhwng y ddau ddyddiad, y cynharaf yn gyntaf. Mae digwyddiadau sy'n ailadrodd yn ymddangos unwaith am bob diwrnod y maen nhw'n digwydd. Daw'r dyddiadau ar ffurf testun ISO 8601 ac mae `astimezone()` yn eu trosi i dy amser lleol.

Mae `id` yn gwneud i'r hysbysiad newydd gymryd lle un ddoe, felly dim ond un sy'n aros yn y Ganolfan Hysbysiadau.

<a id="in-node"></a>

## Y sgript yn Node

Cadwa hi fel `Scripts/agenda.mjs`.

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

## Rhedeg y sgript unwaith yn Cove

Agora'r ffeil a thapio Run, neu deipia hyn yn y derfynell:

```sh
python3 Scripts/agenda.py
```

Mae Cove yn gofyn am fynediad at dy galendrau, yna am ganiatâd i ddangos hysbysiadau. Tapia Allow y ddau dro. Bydd yr hysbysiad yn ymddangos ar unwaith, hyd yn oed tra bo Cove ar agor.

Gelli di hefyd roi cynnig ar y rhannau unigol o'r derfynell:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Y tro cyntaf y bydd rhaglen derfynell yn darllen dy galendr, mae Cove yn gofyn unwaith a gaiff rhaglenni'r derfynell wneud hynny.

## Rhedeg y sgript bob bore

1. Agora'r ap Shortcuts a thapio Automation.
2. Tapia'r botwm plws, dewisa Time of Day, gosoda 7:00 a Daily, a dewisa Run Immediately.
3. Ychwanega weithred **Run Python Script** Cove. Gosoda Script i `Scripts/agenda.py`.
4. Ar gyfer y fersiwn Node, ychwanega **Run Shell Command** gyda'r gorchymyn `node Scripts/agenda.mjs`.

Mae'r weithred yn rhedeg y sgript heb agor Cove ac yn dychwelyd yr hyn a argraffwyd ganddi. Gall galwadau calendr a hysbysiadau weithio yma heb ffenestr. Mae angen ffenestr ar ddeialog. Gweler [Cysyniadau](../concepts.md).

## Beth all fynd o'i le

- `permission-denied`. Mae mynediad at y calendr neu hysbysiadau wedi'u diffodd. Troa nhw ymlaen yn Settings › Apps › Cove.
- `needs-foreground`. Does neb wedi ateb y cais am ganiatâd eto. Rheda'r sgript unwaith yn Cove.
- Os nad yw'r hysbysiad yn ymddangos, gwiria'r moddau Focus a Settings › Notifications › Cove.

I drin gwallau dy hun:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Camau nesaf

- Mae enghreifftiau parod i'w rhedeg yn ffolder `cove-sdk` yn Examples Cove, gan gynnwys `calendar_today.mjs` (digwyddiadau heddiw) a `notifications.py` (hysbysiad â botymau sy'n rhedeg sgript).
- Ychwanega nodiadau atgoffa heddiw gyda [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) a `due_before`.
- Ychwanega'r tywydd gyda [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Gweler [Lleoliad a'r tywydd](location-weather.md).
- I drefnu'r hysbysiad o Cove, defnyddia `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")`. Mae hyn yn ailadrodd testun penodol bob dydd, tra bo'r awtomeiddiad uchod yn llunio testun newydd bob dydd.

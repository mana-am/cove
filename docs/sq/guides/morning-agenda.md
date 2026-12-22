# Dita jote në një njoftim mëngjesi

Një skript me rreth 20 rreshta lexon ngjarjet e sotme nga aplikacioni Calendar dhe i dërgon në një njoftim të vetëm. Një automatizim në Shortcuts e ekzekuton çdo mëngjes pa hapur Cove.

## Çfarë do të krijosh

Në orën 7:00 shfaqet njoftimi «3 ngjarje sot», me nga një rresht për çdo ngjarje («09:30 Takim i ekipit», «13:00 Drekë me Samin»). Kur s’ke plane, njoftimi ta thotë.

## Çfarë të duhet

- Cove në iPhone ose iPad, me dosjen e Cove në aplikacionin Files (On My iPhone › Cove).
- Qasje te kalendarët dhe leje për të shfaqur njoftime. Të dyja kërkohen herën e parë, ndaj ekzekutoje skriptin një herë në Cove përpara se ta automatizosh.
- Aplikacioni Shortcuts për ekzekutimin e përditshëm.

<a id="in-python"></a>

## Skripti në Python

Ruaje si `Scripts/agenda.py` në dosjen e Cove.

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

`get_events` kthen të gjitha ngjarjet mes dy datave, duke nisur me më të hershmen. Ngjarjet e përsëritura shfaqen një herë për çdo ditë kur zhvillohen. Datat kthehen si tekst ISO 8601 dhe `astimezone()` i kthen në orën tënde lokale.

Me të njëjtën vlerë të `id`, njoftimi i ri zëvendëson atë të djeshmin, kështu që në qendrën e njoftimeve mbetet vetëm një.

<a id="in-node"></a>

## Skripti në Node

Ruaje si `Scripts/agenda.mjs`.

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

## Ekzekutoje një herë në Cove

Hap skedarin dhe prek Run ose shkruaj në terminal:

```sh
python3 Scripts/agenda.py
```

Cove të kërkon qasje te kalendarët dhe pastaj leje për të shfaqur njoftime. Prek Allow të dyja herët. Njoftimi shfaqet menjëherë, edhe kur Cove është hapur.

Mund t’i provosh veçmas edhe nga terminali:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Herën e parë që një program në terminal lexon kalendarin tënd, Cove të pyet një herë nëse programet në terminal lejohen ta bëjnë këtë.

## Ekzekutoje çdo mëngjes

1. Hap aplikacionin Shortcuts dhe prek Automation.
2. Prek butonin plus, zgjidh Time of Day, cakto orën 7:00 dhe Daily, pastaj zgjidh Run Immediately.
3. Shto veprimin **Run Python Script** të Cove. Te Script vendos `Scripts/agenda.py`.
4. Për variantin në Node, shto **Run Shell Command** me komandën `node Scripts/agenda.mjs`.

Veprimi e ekzekuton skriptin pa hapur Cove dhe kthen tekstin që skripti afishoi. Thirrjet për kalendarin dhe njoftimet funksionojnë pa dritare. Për të shfaqur një kuti dialogu duhet të hapësh Cove. Shih [Konceptet](../concepts.md).

## Çfarë mund të shkojë keq

- `permission-denied` — Qasja te kalendari ose njoftimet janë çaktivizuar. Aktivizoji te Settings › Apps › Cove.
- `needs-foreground` — Ende s’i je përgjigjur kërkesës për leje. Ekzekutoje skriptin një herë në Cove.
- Njoftimi nuk shfaqet. Kontrollo mënyrat Focus dhe Settings › Notifications › Cove.

Për t’i trajtuar vetë gabimet:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Hapat e radhës

- Në dosjen `cove-sdk` te shembujt e Cove gjen dy skripte gati për ekzekutim, `calendar_today.mjs` (ngjarjet e sotme) dhe `notifications.py` (një njoftim me butona që ekzekuton një skript).
- Shto kujtuesit e sotëm me [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) dhe `due_before`.
- Shto motin me [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (shih [Vendndodhja dhe moti](location-weather.md)).
- Mund ta planifikosh njoftimin edhe nga Cove. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` përsërit një tekst të pandryshueshëm. Automatizimi më sipër krijon tekst të ri çdo ditë.

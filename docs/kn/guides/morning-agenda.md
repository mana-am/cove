# ಒಂದೇ ಬೆಳಗಿನ ಅಧಿಸೂಚನೆಯಲ್ಲಿ ನಿಮ್ಮ ದಿನ

ಸುಮಾರು 20 ಸಾಲುಗಳ ಸ್ಕ್ರಿಪ್ಟ್ Calendar ಆ್ಯಪ್‌ನಿಂದ ಇಂದಿನ ಕಾರ್ಯಕ್ರಮಗಳನ್ನು ಓದಿ ಒಂದೇ ಅಧಿಸೂಚನೆಯಲ್ಲಿ ಕಳುಹಿಸುತ್ತದೆ. Shortcuts ಆಟೊಮೇಷನ್ ಅದನ್ನು ಪ್ರತಿದಿನ ಬೆಳಗ್ಗೆ Cove ತೆರೆಯದೆ ಚಲಾಯಿಸುತ್ತದೆ.

## ನೀವು ರಚಿಸುವುದು

ಬೆಳಗ್ಗೆ 7:00ಕ್ಕೆ “ಇಂದು 3 ಕಾರ್ಯಕ್ರಮಗಳು” ಎಂಬ ಅಧಿಸೂಚನೆ ಕಾಣಿಸುತ್ತದೆ. ಪ್ರತಿ ಕಾರ್ಯಕ್ರಮಕ್ಕೂ ಒಂದೊಂದು ಸಾಲು ಇರುತ್ತದೆ (“09:30 ತಂಡದ ಸಭೆ”, “13:00 ಸ್ಯಾಮ್ ಜೊತೆ ಊಟ”). ಯಾವುದೇ ಕಾರ್ಯಕ್ರಮವಿಲ್ಲದ ದಿನ ಅದನ್ನೂ ತಿಳಿಸುತ್ತದೆ.

## ಬೇಕಾಗಿರುವುದು

- iPhone ಅಥವಾ iPad‌ನಲ್ಲಿ Cove ಮತ್ತು ಫೈಲ್ಸ್ ಆ್ಯಪ್‌ನಲ್ಲಿ ಅದರ ಫೋಲ್ಡರ್ (ನನ್ನ iPhone‌ನಲ್ಲಿ › Cove).
- ಕ್ಯಾಲೆಂಡರ್‌ಗಳನ್ನು ಓದಲು ಮತ್ತು ಅಧಿಸೂಚನೆ ತೋರಿಸಲು ಅನುಮತಿ. ಎರಡನ್ನೂ ಮೊದಲ ಬಾರಿ ಕೇಳುವುದರಿಂದ ಆಟೊಮೇಷನ್ ಹೊಂದಿಸುವ ಮೊದಲು ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು Cove‌ನಲ್ಲಿ ಒಮ್ಮೆ ಚಲಾಯಿಸಿ.
- ಪ್ರತಿದಿನ ಚಲಾಯಿಸಲು Shortcuts ಆ್ಯಪ್.

<a id="in-python"></a>

## Python ಸ್ಕ್ರಿಪ್ಟ್

Cove ಫೋಲ್ಡರ್‌ನಲ್ಲಿ `Scripts/agenda.py` ಎಂದು ಉಳಿಸಿ.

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

`get_events` ಎರಡು ದಿನಾಂಕಗಳ ನಡುವಿನ ಎಲ್ಲ ಕಾರ್ಯಕ್ರಮಗಳನ್ನು ಕಾಲಕ್ರಮದಲ್ಲಿ ಹಿಂದಿರುಗಿಸುತ್ತದೆ. ಮರುಕಳಿಸುವ ಕಾರ್ಯಕ್ರಮಗಳು ನಡೆಯುವ ಪ್ರತಿದಿನ ಒಮ್ಮೆ ಕಾಣಿಸುತ್ತವೆ. ದಿನಾಂಕಗಳು ISO 8601 ಪಠ್ಯವಾಗಿ ಬರುತ್ತವೆ. `astimezone()` ಅವುಗಳನ್ನು ನಿಮ್ಮ ಸ್ಥಳೀಯ ಸಮಯಕ್ಕೆ ಪರಿವರ್ತಿಸುತ್ತದೆ.

`id` ಇರುವುದರಿಂದ ಹೊಸ ಅಧಿಸೂಚನೆ ನಿನ್ನೆಯ ಅಧಿಸೂಚನೆಯ ಜಾಗದಲ್ಲಿ ಬರುತ್ತದೆ. ಹೀಗೆ ಅಧಿಸೂಚನೆ ಕೇಂದ್ರದಲ್ಲಿ ಒಂದೇ ಅಧಿಸೂಚನೆ ಉಳಿಯುತ್ತದೆ.

<a id="in-node"></a>

## Node ಸ್ಕ್ರಿಪ್ಟ್

`Scripts/agenda.mjs` ಎಂದು ಉಳಿಸಿ.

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

## Cove‌ನಲ್ಲಿ ಒಮ್ಮೆ ಚಲಾಯಿಸಿ

ಫೈಲ್ ತೆರೆದು ಚಲಾಯಿಸಿ ಅನ್ನು ಟ್ಯಾಪ್ ಮಾಡಿ ಅಥವಾ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಈ ಕಮಾಂಡ್ ನಮೂದಿಸಿ.

```sh
python3 Scripts/agenda.py
```

Cove ಮೊದಲು ನಿಮ್ಮ ಕ್ಯಾಲೆಂಡರ್‌ಗಳನ್ನು ಓದಲು, ನಂತರ ಅಧಿಸೂಚನೆ ತೋರಿಸಲು ಅನುಮತಿ ಕೇಳುತ್ತದೆ. ಎರಡೂ ಬಾರಿ ಅನುಮತಿಸಿ ಅನ್ನು ಟ್ಯಾಪ್ ಮಾಡಿ. Cove ತೆರೆದಿದ್ದರೂ ಅಧಿಸೂಚನೆ ತಕ್ಷಣ ಕಾಣಿಸುತ್ತದೆ.

ಟರ್ಮಿನಲ್‌ನಿಂದ ಪ್ರತಿ ಭಾಗವನ್ನೂ ಪ್ರತ್ಯೇಕವಾಗಿ ಪ್ರಯತ್ನಿಸಬಹುದು.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

ಟರ್ಮಿನಲ್ ಪ್ರೋಗ್ರಾಂ ಮೊದಲ ಬಾರಿ ನಿಮ್ಮ ಕ್ಯಾಲೆಂಡರ್ ಓದಿದಾಗ, ಟರ್ಮಿನಲ್ ಪ್ರೋಗ್ರಾಂಗಳಿಗೆ ಅನುಮತಿ ನೀಡಬೇಕೇ ಎಂದು Cove ಒಮ್ಮೆ ಕೇಳುತ್ತದೆ.

## ಪ್ರತಿದಿನ ಬೆಳಗ್ಗೆ ಚಲಾಯಿಸಿ

1. Shortcuts ಆ್ಯಪ್ ತೆರೆದು ಆಟೊಮೇಷನ್ ಟ್ಯಾಪ್ ಮಾಡಿ.
2. ಪ್ಲಸ್ ಬಟನ್ ಟ್ಯಾಪ್ ಮಾಡಿ, ದಿನದ ಸಮಯವನ್ನು ಆಯ್ಕೆಮಾಡಿ, 7:00 ಮತ್ತು ಪ್ರತಿದಿನ ಎಂದು ಹೊಂದಿಸಿ. ನಂತರ ತಕ್ಷಣ ಚಲಾಯಿಸಿ ಆಯ್ಕೆಮಾಡಿ.
3. Cove‌ನ **Python ಸ್ಕ್ರಿಪ್ಟ್ ಚಲಾಯಿಸಿ** ಕ್ರಿಯೆಯನ್ನು ಸೇರಿಸಿ. ಸ್ಕ್ರಿಪ್ಟ್ ಆಗಿ `Scripts/agenda.py` ಹೊಂದಿಸಿ.
4. Node ಆವೃತ್ತಿಗೆ **ಶೆಲ್ ಕಮಾಂಡ್ ಚಲಾಯಿಸಿ** ಕ್ರಿಯೆಯನ್ನು ಸೇರಿಸಿ ಮತ್ತು `node Scripts/agenda.mjs` ಕಮಾಂಡ್ ಕೊಡಿ.

ಈ ಕ್ರಿಯೆ Cove ತೆರೆಯದೆ ಸ್ಕ್ರಿಪ್ಟ್ ಚಲಾಯಿಸಿ, ಅದು ಮುದ್ರಿಸಿದ ಪಠ್ಯವನ್ನು ಹಿಂದಿರುಗಿಸುತ್ತದೆ. ಕ್ಯಾಲೆಂಡರ್ ಮತ್ತು ಅಧಿಸೂಚನೆ ಕರೆಗಳಿಗೆ ವಿಂಡೋ ಬೇಕಿಲ್ಲವಾದ್ದರಿಂದ ಇಲ್ಲಿ ಕೆಲಸ ಮಾಡುತ್ತವೆ. ಸಂವಾದ ಪೆಟ್ಟಿಗೆ ತೋರಿಸಲು ವಿಂಡೋ ಬೇಕು. [ಪರಿಕಲ್ಪನೆಗಳು](../concepts.md).

## ಎದುರಾಗಬಹುದಾದ ಸಮಸ್ಯೆಗಳು

- `permission-denied` — ಕ್ಯಾಲೆಂಡರ್ ಪ್ರವೇಶ ಅಥವಾ ಅಧಿಸೂಚನೆಗಳನ್ನು ಆಫ್ ಮಾಡಲಾಗಿದೆ. ಸೆಟ್ಟಿಂಗ್‌ಗಳು › ಆ್ಯಪ್‌ಗಳು › Cove ನಲ್ಲಿ ಅವುಗಳನ್ನು ಆನ್ ಮಾಡಿ.
- `needs-foreground` — ಅನುಮತಿ ಕೇಳಿದ ಪ್ರಶ್ನೆಗೆ ಇನ್ನೂ ಉತ್ತರ ನೀಡಿಲ್ಲ. Cove‌ನಲ್ಲಿ ಸ್ಕ್ರಿಪ್ಟ್ ಅನ್ನು ಒಮ್ಮೆ ಚಲಾಯಿಸಿ.
- ಅಧಿಸೂಚನೆ ಕಾಣಿಸದಿದ್ದರೆ ಫೋಕಸ್ ಮೋಡ್‌ಗಳನ್ನು ಮತ್ತು ಸೆಟ್ಟಿಂಗ್‌ಗಳು › ಅಧಿಸೂಚನೆಗಳು › Cove ಅನ್ನು ಪರಿಶೀಲಿಸಿ.

ದೋಷಗಳನ್ನು ಸ್ಕ್ರಿಪ್ಟ್‌ನಲ್ಲೇ ನಿರ್ವಹಿಸಲು ಈ ರೀತಿ ಬರೆಯಿರಿ.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## ಮುಂದಿನ ಹೆಜ್ಜೆಗಳು

- Cove‌ನ ಉದಾಹರಣೆಗಳಲ್ಲಿರುವ `cove-sdk` ಫೋಲ್ಡರ್‌ನಲ್ಲಿ `calendar_today.mjs` (ಇಂದಿನ ಕಾರ್ಯಕ್ರಮಗಳು) ಮತ್ತು `notifications.py` (ಟ್ಯಾಪ್ ಮಾಡಿದಾಗ ಸ್ಕ್ರಿಪ್ಟ್ ಚಲಾಯಿಸುವ ಬಟನ್ ಇರುವ ಅಧಿಸೂಚನೆ) ನೇರವಾಗಿ ಚಲಾಯಿಸಬಹುದು.
- [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) ಮತ್ತು `due_before` ಬಳಸಿ ಇಂದಿನ ಜ್ಞಾಪನೆಗಳನ್ನು ಸೇರಿಸಿ.
- [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) ಮೂಲಕ ಹವಾಮಾನ ಸೇರಿಸಿ. [ಸ್ಥಳ ಮತ್ತು ಹವಾಮಾನ](location-weather.md).
- Cove‌ನಿಂದಲೇ ಅಧಿಸೂಚನೆ ನಿಗದಿಪಡಿಸಲು `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` ಬಳಸಿ. ಅದು ಪ್ರತಿದಿನ ಒಂದೇ ಪಠ್ಯ ಕಳುಹಿಸುತ್ತದೆ. ಮೇಲಿನ ಆಟೊಮೇಷನ್ ಪ್ರತಿದಿನ ಹೊಸ ಪಠ್ಯ ರಚಿಸುತ್ತದೆ.

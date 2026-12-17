# Your day in one morning notification

A script of about 20 lines reads today's events from the Calendar app and sends them as one notification; a Shortcuts automation runs it every morning without opening Cove.

## What you build

At 7:00 a notification appears: "3 events today", with one line per event ("09:30 Standup", "13:00 Lunch with Sam"). On a day with nothing planned it says so.

## What you need

- Cove on iPhone or iPad, with Cove's folder in the Files app (On My iPhone › Cove).
- Access to your calendars and permission to show notifications. Both are asked the first time, so run the script once in Cove before you automate it.
- The Shortcuts app, for the daily run.

<a id="in-python"></a>

## The script in Python

Save it as `Scripts/agenda.py` in Cove's folder.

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

`get_events` returns every event between the two dates, earliest first. Repeating events appear once per day they happen. Dates come back as ISO 8601 text; `astimezone()` turns them into your local time.

The `id` makes a new notification replace yesterday's, so the Notification Center keeps only one.

<a id="in-node"></a>

## The script in Node

Save it as `Scripts/agenda.mjs`.

```js
import { pim, extension } from 'cove';

const today = new Date();
const day = (d) => d.toISOString().slice(0, 10);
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

`toISOString()` gives the date in UTC. Close to midnight that can be a different day than yours; build the date from `getFullYear()`, `getMonth()` and `getDate()` if that matters to you.

## Run it once in Cove

Open the file and tap Run, or type in the terminal:

```sh
python3 Scripts/agenda.py
```

Cove asks for access to your calendars, then for permission to show notifications. Tap Allow both times. The notification appears at once, also while Cove is open.

You can also try the pieces from the terminal:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

The first time a terminal program reads your calendar, Cove asks once whether terminal programs may do that.

## Run it every morning

1. Open the Shortcuts app and tap Automation.
2. Tap the plus button, choose Time of Day, set 7:00 and Daily, and choose Run Immediately.
3. Add the action **Run Python Script** from Cove. Set Script to `Scripts/agenda.py`.
4. For the Node version, add **Run Shell Command** instead, with the command `node Scripts/agenda.mjs`.

The action runs the script without opening Cove and returns what it printed. Calendar and notification calls need no window, so they work here. A dialog would not: see [Concepts](../concepts.md).

## What can go wrong

- `permission-denied`: calendar access or notifications were turned off. Turn them on in Settings › Apps › Cove.
- `needs-foreground`: the permission question has never been answered. Run the script once in Cove.
- The notification does not appear: check Focus modes and Settings › Notifications › Cove.

To handle errors yourself:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Next steps

- Ready-to-run pieces in the `cove-sdk` folder of Cove's Examples: `calendar_today.mjs` (today's events) and `notifications.py` (a notification with buttons that runs a script).
- Add today's reminders with [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) and `due_before`.
- Add the weather with [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (see [Location and weather](location-weather.md)).
- Schedule the notification from Cove instead: `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` repeats a fixed text; the automation above builds a new text every day.

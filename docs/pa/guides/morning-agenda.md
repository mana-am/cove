# ਸਵੇਰ ਦੀ ਇੱਕ ਸੂਚਨਾ ਵਿੱਚ ਤੁਹਾਡਾ ਦਿਨ

ਲਗਭਗ 20 ਲਾਈਨਾਂ ਦੀ ਸਕ੍ਰਿਪਟ ਕੈਲੰਡਰ ਐਪ ਤੋਂ ਅੱਜ ਦੇ ਇਵੈਂਟ ਪੜ੍ਹ ਕੇ ਇੱਕੋ ਸੂਚਨਾ ਵਿੱਚ ਭੇਜਦੀ ਹੈ। Shortcuts ਦਾ ਆਟੋਮੇਸ਼ਨ ਇਸ ਨੂੰ ਹਰ ਸਵੇਰ Cove ਖੋਲ੍ਹੇ ਬਿਨਾਂ ਚਲਾਉਂਦਾ ਹੈ।

## ਤੁਸੀਂ ਕੀ ਬਣਾਓਗੇ

ਸਵੇਰੇ 7:00 ਵਜੇ «ਅੱਜ 3 ਇਵੈਂਟ» ਸੂਚਨਾ ਦਿਖਦੀ ਹੈ। ਹਰ ਇਵੈਂਟ ਦੀ ਆਪਣੀ ਲਾਈਨ ਹੁੰਦੀ ਹੈ, ਜਿਵੇਂ «09:30 ਟੀਮ ਦੀ ਮੀਟਿੰਗ» ਜਾਂ «13:00 ਸੈਮ ਨਾਲ ਦੁਪਹਿਰ ਦਾ ਖਾਣਾ»। ਜੇ ਉਸ ਦਿਨ ਕੋਈ ਯੋਜਨਾ ਨਹੀਂ, ਤਾਂ ਸੂਚਨਾ ਇਹ ਵੀ ਦੱਸਦੀ ਹੈ।

## ਤੁਹਾਨੂੰ ਕੀ ਚਾਹੀਦਾ ਹੈ

- iPhone ਜਾਂ iPad ’ਤੇ Cove ਅਤੇ Files ਐਪ ਵਿੱਚ Cove ਦਾ ਫੋਲਡਰ (ਮੇਰੇ iPhone ’ਤੇ › Cove)।
- ਕੈਲੰਡਰਾਂ ਦੀ ਪਹੁੰਚ ਅਤੇ ਸੂਚਨਾਵਾਂ ਦਿਖਾਉਣ ਦੀ ਇਜਾਜ਼ਤ। ਦੋਵੇਂ ਪਹਿਲੀ ਵਾਰ ਮੰਗੀਆਂ ਜਾਂਦੀਆਂ ਹਨ, ਇਸ ਲਈ ਆਟੋਮੇਸ਼ਨ ਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਸਕ੍ਰਿਪਟ ਇੱਕ ਵਾਰ Cove ਵਿੱਚ ਚਲਾਓ।
- ਹਰ ਰੋਜ਼ ਸਕ੍ਰਿਪਟ ਚਲਾਉਣ ਲਈ Shortcuts ਐਪ।

<a id="in-python"></a>

## Python ਵਿੱਚ ਸਕ੍ਰਿਪਟ

ਇਸ ਨੂੰ Cove ਦੇ ਫੋਲਡਰ ਵਿੱਚ `Scripts/agenda.py` ਵਜੋਂ ਸੇਵ ਕਰੋ।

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

`get_events` ਦੋ ਤਾਰੀਖਾਂ ਵਿਚਕਾਰ ਦੇ ਸਾਰੇ ਇਵੈਂਟ ਦਿੰਦਾ ਹੈ, ਸਭ ਤੋਂ ਪਹਿਲਾਂ ਸ਼ੁਰੂ ਹੋਣ ਵਾਲਾ ਇਵੈਂਟ ਸਭ ਤੋਂ ਉੱਪਰ। ਦੁਹਰਾਏ ਜਾਣ ਵਾਲੇ ਇਵੈਂਟ ਹਰ ਵਾਰ ਉਸ ਦਿਨ ਇੱਕ ਵਾਰ ਦਿਖਦੇ ਹਨ ਜਿਸ ਦਿਨ ਉਹ ਹੁੰਦੇ ਹਨ। ਤਾਰੀਖਾਂ ISO 8601 ਲਿਖਤ ਵਜੋਂ ਮਿਲਦੀਆਂ ਹਨ ਅਤੇ `astimezone()` ਉਨ੍ਹਾਂ ਨੂੰ ਤੁਹਾਡੇ ਸਥਾਨਕ ਸਮੇਂ ਵਿੱਚ ਬਦਲਦਾ ਹੈ।

`id` ਦੀ ਮਦਦ ਨਾਲ ਨਵੀਂ ਸੂਚਨਾ ਕੱਲ੍ਹ ਵਾਲੀ ਦੀ ਥਾਂ ਲੈਂਦੀ ਹੈ। ਇਸ ਲਈ ਸੂਚਨਾ ਕੇਂਦਰ ਵਿੱਚ ਸਿਰਫ਼ ਇੱਕ ਸੂਚਨਾ ਰਹਿੰਦੀ ਹੈ।

<a id="in-node"></a>

## Node ਵਿੱਚ ਸਕ੍ਰਿਪਟ

ਇਸ ਨੂੰ `Scripts/agenda.mjs` ਵਜੋਂ ਸੇਵ ਕਰੋ।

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

## Cove ਵਿੱਚ ਇੱਕ ਵਾਰ ਚਲਾਓ

ਫ਼ਾਈਲ ਖੋਲ੍ਹ ਕੇ ਚਲਾਓ ਦਬਾਓ ਜਾਂ ਟਰਮੀਨਲ ਵਿੱਚ ਲਿਖੋ।

```sh
python3 Scripts/agenda.py
```

Cove ਪਹਿਲਾਂ ਕੈਲੰਡਰਾਂ ਦੀ ਪਹੁੰਚ ਮੰਗਦਾ ਹੈ ਅਤੇ ਫਿਰ ਸੂਚਨਾਵਾਂ ਦਿਖਾਉਣ ਦੀ ਇਜਾਜ਼ਤ। ਦੋਵੇਂ ਵਾਰ ਇਜਾਜ਼ਤ ਦਿਓ। ਸੂਚਨਾ ਤੁਰੰਤ ਦਿਖਦੀ ਹੈ, Cove ਖੁੱਲ੍ਹਾ ਹੋਣ ਵੇਲੇ ਵੀ।

ਟਰਮੀਨਲ ਤੋਂ ਵੱਖ-ਵੱਖ ਹਿੱਸੇ ਵੀ ਅਜ਼ਮਾ ਸਕਦੇ ਹੋ।

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

ਪਹਿਲੀ ਵਾਰ ਜਦੋਂ ਕੋਈ ਟਰਮੀਨਲ ਪ੍ਰੋਗਰਾਮ ਤੁਹਾਡਾ ਕੈਲੰਡਰ ਪੜ੍ਹਦਾ ਹੈ, Cove ਇੱਕ ਵਾਰ ਪੁੱਛਦਾ ਹੈ ਕਿ ਕੀ ਟਰਮੀਨਲ ਪ੍ਰੋਗਰਾਮਾਂ ਨੂੰ ਇਸ ਦੀ ਇਜਾਜ਼ਤ ਹੈ।

## ਹਰ ਸਵੇਰ ਚਲਾਓ

1. Shortcuts ਐਪ ਖੋਲ੍ਹੋ ਅਤੇ ਆਟੋਮੇਸ਼ਨ ’ਤੇ ਟੈਪ ਕਰੋ।
2. ਪਲੱਸ ਬਟਨ ਦਬਾਓ, ਦਿਨ ਦਾ ਸਮਾਂ ਚੁਣੋ, 7:00 ਅਤੇ ਰੋਜ਼ਾਨਾ ਸੈੱਟ ਕਰੋ, ਫਿਰ ਤੁਰੰਤ ਚਲਾਉਣ ਦਾ ਵਿਕਲਪ ਚੁਣੋ।
3. Cove ਦੀ ਕਾਰਵਾਈ **Python ਸਕ੍ਰਿਪਟ ਚਲਾਓ** ਜੋੜੋ। ਸਕ੍ਰਿਪਟ ਲਈ `Scripts/agenda.py` ਚੁਣੋ।
4. Node ਵਾਲੇ ਵਰਜਨ ਲਈ **ਸ਼ੈੱਲ ਕਮਾਂਡ ਚਲਾਓ** ਜੋੜੋ ਅਤੇ ਕਮਾਂਡ `node Scripts/agenda.mjs` ਦਿਓ।

ਕਾਰਵਾਈ Cove ਖੋਲ੍ਹੇ ਬਿਨਾਂ ਸਕ੍ਰਿਪਟ ਚਲਾਉਂਦੀ ਹੈ ਅਤੇ ਉਸ ਦਾ ਪ੍ਰਿੰਟ ਕੀਤਾ ਨਤੀਜਾ ਦਿੰਦੀ ਹੈ। ਕੈਲੰਡਰ ਅਤੇ ਸੂਚਨਾ ਵਾਲੀਆਂ ਕਾਲਾਂ ਨੂੰ ਵਿੰਡੋ ਦੀ ਲੋੜ ਨਹੀਂ, ਇਸ ਲਈ ਉਹ ਇੱਥੇ ਚੱਲਦੀਆਂ ਹਨ। ਡਾਇਲਾਗ ਲਈ ਵਿੰਡੋ ਚਾਹੀਦੀ ਹੈ। [ਮੁੱਢਲੀਆਂ ਧਾਰਨਾਵਾਂ](../concepts.md)।

## ਕਿਹੜੀਆਂ ਦਿੱਕਤਾਂ ਆ ਸਕਦੀਆਂ ਹਨ

- `permission-denied` ਆਵੇ ਤਾਂ ਕੈਲੰਡਰ ਦੀ ਪਹੁੰਚ ਜਾਂ ਸੂਚਨਾਵਾਂ ਬੰਦ ਹਨ। ਸੈਟਿੰਗਾਂ › ਐਪਾਂ › Cove ਵਿੱਚ ਚਾਲੂ ਕਰੋ।
- `needs-foreground` ਆਵੇ ਤਾਂ ਇਜਾਜ਼ਤ ਦੀ ਬੇਨਤੀ ਦਾ ਜਵਾਬ ਹਾਲੇ ਨਹੀਂ ਦਿੱਤਾ ਗਿਆ। ਸਕ੍ਰਿਪਟ ਇੱਕ ਵਾਰ Cove ਵਿੱਚ ਚਲਾਓ।
- ਸੂਚਨਾ ਨਾ ਦਿਖੇ ਤਾਂ Focus ਮੋਡ ਅਤੇ ਸੈਟਿੰਗਾਂ › ਸੂਚਨਾਵਾਂ › Cove ਵੇਖੋ।

ਗਲਤੀਆਂ ਨੂੰ ਸਕ੍ਰਿਪਟ ਵਿੱਚ ਸੰਭਾਲਣ ਲਈ ਇਹ ਕੋਡ ਵਰਤੋ।

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## ਅਗਲੇ ਕਦਮ

- Cove ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਦੇ `cove-sdk` ਫੋਲਡਰ ਵਿੱਚ ਚਲਾਉਣ ਲਈ ਤਿਆਰ ਸਕ੍ਰਿਪਟਾਂ ਹਨ। `calendar_today.mjs` ਅੱਜ ਦੇ ਇਵੈਂਟ ਦਿਖਾਉਂਦੀ ਹੈ ਅਤੇ `notifications.py` ਬਟਨਾਂ ਵਾਲੀ ਸੂਚਨਾ ਭੇਜਦੀ ਹੈ ਜੋ ਸਕ੍ਰਿਪਟ ਚਲਾਉਂਦੀ ਹੈ।
- ਅੱਜ ਦੇ ਰਿਮਾਈਂਡਰ ਜੋੜਨ ਲਈ [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) ਅਤੇ `due_before` ਵਰਤੋ।
- ਮੌਸਮ ਜੋੜਨ ਲਈ [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) ਵਰਤੋ। [ਟਿਕਾਣਾ ਅਤੇ ਮੌਸਮ](location-weather.md)।
- ਸੂਚਨਾ Cove ਤੋਂ ਵੀ ਤੈਅ ਕਰ ਸਕਦੇ ਹੋ। `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` ਉਹੀ ਲਿਖਤ ਹਰ ਰੋਜ਼ ਭੇਜਦੀ ਹੈ। ਉੱਪਰ ਵਾਲਾ ਆਟੋਮੇਸ਼ਨ ਰੋਜ਼ ਨਵੀਂ ਲਿਖਤ ਬਣਾਉਂਦਾ ਹੈ।

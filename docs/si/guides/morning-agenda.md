# ඔබේ දවස එක උදෑසන දැනුම්දීමකින්

පේළි 20ක පමණ ස්ක්‍රිප්ට් එකක් Calendar යෙදුමෙන් අද සිදුවීම් කියවා එක දැනුම්දීමකින් යවයි. Shortcuts ස්වයංක්‍රියකරණයක් එය හැම උදෑසනකම Cove විවෘත නොකර ධාවනය කරයි.

## ඔබ සාදන දේ

7:00ට දැනුම්දීමක් දිස් වෙයි. එහි “අද සිදුවීම් 3ක්” යනුවෙන් ද, එක් සිදුවීමකට එක් පේළිය බැගින් (“09:30 කණ්ඩායම් රැස්වීම”, “13:00 Sam සමඟ දිවා ආහාරය”) ද දැක්වෙයි. එදින කිසිවක් සැලසුම් කර නැත්නම් ඒ බව දැක්වෙයි.

## අවශ්‍ය දේ

- iPhone හෝ iPad එකක Cove සහ Files යෙදුමේ Cove ෆෝල්ඩරය (On My iPhone › Cove).
- ඔබේ දින දර්ශනවලට ප්‍රවේශය සහ දැනුම්දීම් පෙන්වීමට අවසරය. පළමු වරට අවසර දෙකම ඉල්ලන නිසා ස්වයංක්‍රිය කිරීමට පෙර Cove තුළ ස්ක්‍රිප්ට් එක වරක් ධාවනය කරන්න.
- දිනපතා ධාවනය සඳහා Shortcuts යෙදුම.

<a id="in-python"></a>

## Python ස්ක්‍රිප්ට් එක

Cove ෆෝල්ඩරයේ `Scripts/agenda.py` ලෙස සුරකින්න.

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

`get_events` දින දෙක අතර සියලු සිදුවීම්, මුලින්ම සිදුවන ඒවා ඉදිරියෙන් තබා ලබා දෙයි. නැවත සිදුවන සිදුවීම් ඒවා යෙදෙන එක් එක් දිනයට එක් වරක් දිස් වෙයි. දින ලැබෙන්නේ ISO 8601 පාඨ ලෙසයි. `astimezone()` ඒවා ඔබේ දේශීය වේලාවට හරවයි.

`id` නිසා ඊයේ දැනුම්දීම වෙනුවට අලුත් එක පෙන්වයි. ඒ නිසා Notification Center හි ඉතිරි වන්නේ එක දැනුම්දීමක් පමණයි.

<a id="in-node"></a>

## Node ස්ක්‍රිප්ට් එක

`Scripts/agenda.mjs` ලෙස සුරකින්න.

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

## Cove තුළ වරක් ධාවනය කරන්න

ගොනුව විවෘත කර Run තට්ටු කරන්න. නැත්නම් ටර්මිනලයට පහත විධානය ඇතුළත් කරන්න.

```sh
python3 Scripts/agenda.py
```

Cove මුලින් දින දර්ශනවලට ප්‍රවේශයත්, ඊළඟට දැනුම්දීම් පෙන්වීමට අවසරයත් ඉල්ලයි. දෙවරම Allow තට්ටු කරන්න. Cove විවෘතව තිබුණත් දැනුම්දීම වහාම දිස් වෙයි.

ටර්මිනලයෙන් කොටස් වෙන වෙනම අත්හදා බලන්නත් පුළුවන්.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

ටර්මිනල් වැඩසටහනක් පළමු වරට ඔබේ දින දර්ශනය කියවන විට, ටර්මිනල් වැඩසටහන්වලට ඒ සඳහා අවසර දෙනවාදැයි Cove එක් වරක් අසයි.

## හැම උදෑසනකම ධාවනය කරන්න

1. Shortcuts යෙදුම විවෘත කර Automation තට්ටු කරන්න.
2. එකතු කිරීමේ බොත්තම තට්ටු කර Time of Day තෝරන්න. 7:00 සහ Daily සකසා Run Immediately තෝරන්න.
3. Cove හි **Run Python Script** ක්‍රියාව එක් කරන්න. Script සඳහා `Scripts/agenda.py` සකසන්න.
4. Node අනුවාදය සඳහා ඒ වෙනුවට **Run Shell Command** එක් කර `node Scripts/agenda.mjs` විධානය දෙන්න.

ක්‍රියාව Cove විවෘත නොකර ස්ක්‍රිප්ට් එක ධාවනය කර එය මුද්‍රණය කළ ප්‍රතිදානය ලබා දෙයි. දින දර්ශන සහ දැනුම්දීම් ඇමතුම්වලට කවුළුවක් අවශ්‍ය නැති නිසා ඒවා මෙහි ක්‍රියා කරයි. සංවාද කොටුවකට කවුළුවක් අවශ්‍යයි. [මූලික සංකල්ප](../concepts.md) බලන්න.

## ඇති විය හැකි ගැටලු

- `permission-denied` — දින දර්ශන ප්‍රවේශය හෝ දැනුම්දීම් අක්‍රිය කර තිබේ. Settings › Apps › Cove වෙතින් ඒවා සක්‍රිය කරන්න.
- `needs-foreground` — අවසර ඉල්ලීමට තවම පිළිතුරු දී නැහැ. Cove තුළ ස්ක්‍රිප්ට් එක වරක් ධාවනය කරන්න.
- දැනුම්දීම දිස් නොවෙයි නම් Focus ප්‍රකාර සහ Settings › Notifications › Cove පරීක්ෂා කරන්න.

දෝෂ ඔබම හසුරුවන්න මෙසේ පුළුවන්.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## ඊළඟ පියවර

- Cove හි Examples යටතේ `cove-sdk` ෆෝල්ඩරයේ ධාවනයට සූදානම් උදාහරණ තිබේ. `calendar_today.mjs` අද සිදුවීම් පෙන්වයි. `notifications.py` ස්ක්‍රිප්ට් එකක් ධාවනය කරන බොත්තම් සහිත දැනුම්දීමක් පෙන්වයි.
- [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) සහ `due_before` සමඟ අද සිහිකැඳවීම් එක් කරන්න.
- [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) සමඟ කාලගුණය එක් කරන්න ([ස්ථානය සහ කාලගුණය](location-weather.md) බලන්න).
- ඒ වෙනුවට Cove වෙතින් දැනුම්දීම උපලේඛනගත කරන්න. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` එකම පාඨය නැවත යවයි. ඉහත ස්වයංක්‍රියකරණය හැම දිනකම අලුත් පාඨයක් සාදයි.

# ଗୋଟିଏ ସକାଳ ନୋଟିଫିକେସନ୍‌ରେ ଆଜିର କାର୍ଯ୍ୟସୂଚୀ

ପ୍ରାୟ 20 ଧାଡ଼ିର ସ୍କ୍ରିପ୍ଟ Calendar ଆପ୍‌ରୁ ଆଜିର କାର୍ଯ୍ୟକ୍ରମ ପଢ଼ି ଗୋଟିଏ ନୋଟିଫିକେସନ୍‌ରେ ପଠାଏ। Shortcuts ଅଟୋମେସନ୍ ପ୍ରତି ସକାଳେ Cove ନ ଖୋଲି ଏହା ଚଲାଏ।

## ଆପଣ କ’ଣ ତିଆରି କରିବେ

ସକାଳ 7:00 ରେ “ଆଜି 3ଟି କାର୍ଯ୍ୟକ୍ରମ” ନୋଟିଫିକେସନ୍ ଆସିବ ଓ ପ୍ରତି କାର୍ଯ୍ୟକ୍ରମ ପାଇଁ ଗୋଟିଏ ଧାଡ଼ି ରହିବ (“09:30 ଟିମ୍ ବୈଠକ”, “13:00 ସାମ୍‌ଙ୍କ ସହ ମଧ୍ୟାହ୍ନ ଭୋଜନ”)। କିଛି ଯୋଜନା ନଥିବା ଦିନରେ ମଧ୍ୟ ଏହା ଜଣାଇବ।

## ଯାହା ଦରକାର

- iPhone ବା iPad ରେ Cove ଓ Files ଆପ୍‌ରେ Cove ଫୋଲ୍ଡର୍ (On My iPhone › Cove)।
- କ୍ୟାଲେଣ୍ଡର୍ ପଢ଼ିବା ଓ ନୋଟିଫିକେସନ୍ ଦେଖାଇବାର ଅନୁମତି। ପ୍ରଥମ ଥର ଦୁଇଟି ଅନୁମତି ମଗାଯାଏ, ତେଣୁ ଅଟୋମେସନ୍ ସେଟ୍ କରିବା ଆଗରୁ Cove ରେ ସ୍କ୍ରିପ୍ଟ ଥରେ ଚଲାନ୍ତୁ।
- ପ୍ରତିଦିନ ଚଲାଇବାକୁ Shortcuts ଆପ୍।

<a id="in-python"></a>

## Python ସ୍କ୍ରିପ୍ଟ

Cove ଫୋଲ୍ଡର୍‌ରେ `Scripts/agenda.py` ଭାବେ ସେଭ୍ କରନ୍ତୁ।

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

`get_events` ଦୁଇ ତାରିଖ ମଝିର ସବୁ କାର୍ଯ୍ୟକ୍ରମ ପ୍ରଥମରୁ ଶେଷ କ୍ରମରେ ଫେରାଏ। ପୁନରାବୃତ୍ତ କାର୍ଯ୍ୟକ୍ରମ ଯେଉଁ ଦିନ ହୁଏ, ସେହି ଦିନ ଥରେ ଦେଖାଯାଏ। ତାରିଖ ISO 8601 ଟେକ୍ସଟ୍‌ରେ ଫେରେ ଓ `astimezone()` ତାହାକୁ ଆପଣଙ୍କ ସ୍ଥାନୀୟ ସମୟକୁ ବଦଳାଏ।

`id` ଥିବାରୁ ନୂଆ ନୋଟିଫିକେସନ୍ ଗତକାଲିରଟିକୁ ବଦଳାଏ। ତେଣୁ Notification Center ରେ ଗୋଟିଏ ମାତ୍ର ରହେ।

<a id="in-node"></a>

## Node ସ୍କ୍ରିପ୍ଟ

`Scripts/agenda.mjs` ଭାବେ ସେଭ୍ କରନ୍ତୁ।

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

## Cove ରେ ଥରେ ଚଲାନ୍ତୁ

ଫାଇଲ୍ ଖୋଲି Run ଟ୍ୟାପ୍ କରନ୍ତୁ ବା ଟର୍ମିନାଲ୍‌ରେ ଏହି କମାଣ୍ଡ୍ ଟାଇପ୍ କରନ୍ତୁ।

```sh
python3 Scripts/agenda.py
```

Cove ପ୍ରଥମେ କ୍ୟାଲେଣ୍ଡର୍ ପଢ଼ିବାକୁ ଓ ତା’ପରେ ନୋଟିଫିକେସନ୍ ଦେଖାଇବାକୁ ଅନୁମତି ମାଗେ। ଦୁଇଥର ଯାକ Allow ଟ୍ୟାପ୍ କରନ୍ତୁ। Cove ଖୋଲା ଥିଲେ ବି ନୋଟିଫିକେସନ୍ ସାଙ୍ଗେ ସାଙ୍ଗେ ଦେଖାଯାଏ।

ଏହି କାମଗୁଡ଼ିକୁ ଟର୍ମିନାଲ୍‌ରୁ ଅଲଗା ଅଲଗା ଚଲାଇ ଦେଖିପାରିବେ।

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

ପ୍ରଥମ ଥର ଟର୍ମିନାଲ୍ ପ୍ରୋଗ୍ରାମ୍ କ୍ୟାଲେଣ୍ଡର୍ ପଢ଼ିବା ବେଳେ Cove ଟର୍ମିନାଲ୍ ପ୍ରୋଗ୍ରାମ୍‌ଗୁଡ଼ିକୁ ସେହି ଅନୁମତି ଦେବେ କି ନାହିଁ ଥରେ ପଚାରେ।

## ପ୍ରତି ସକାଳେ ଚଲାନ୍ତୁ

1. Shortcuts ଆପ୍ ଖୋଲି Automation ଟ୍ୟାପ୍ କରନ୍ତୁ।
2. ପ୍ଲସ୍ ବଟନ୍ ଟ୍ୟାପ୍ କରି Time of Day ବାଛନ୍ତୁ, 7:00 ଓ Daily ସେଟ୍ କରନ୍ତୁ ଏବଂ Run Immediately ବାଛନ୍ତୁ।
3. Cove ର **Run Python Script** ଆକ୍ସନ୍ ଯୋଡ଼ନ୍ତୁ। Script ରେ `Scripts/agenda.py` ଦିଅନ୍ତୁ।
4. Node ସ୍କ୍ରିପ୍ଟ ପାଇଁ **Run Shell Command** ଆକ୍ସନ୍ ଯୋଡ଼ି `node Scripts/agenda.mjs` କମାଣ୍ଡ୍ ଦିଅନ୍ତୁ।

ଆକ୍ସନ୍ Cove ନ ଖୋଲି ସ୍କ୍ରିପ୍ଟ ଚଲାଏ ଓ ସ୍କ୍ରିପ୍ଟ ଯାହା ପ୍ରିଣ୍ଟ କରିଛି ତାହା ଫେରାଏ। କ୍ୟାଲେଣ୍ଡର୍ ଓ ନୋଟିଫିକେସନ୍ କଲ୍ ୱିଣ୍ଡୋ ବିନା ଚାଲେ। ଡାଏଲଗ୍ ଦେଖାଇବା ପାଇଁ Cove ଖୋଲା ଥିବା ଦରକାର। [ମୂଳ କଥା](../concepts.md)

## କ’ଣ ଭୁଲ ହୋଇପାରେ

- `permission-denied` ଆସିଲେ କ୍ୟାଲେଣ୍ଡର୍ ଅନୁମତି ବା ନୋଟିଫିକେସନ୍ ବନ୍ଦ ଅଛି। Settings › Apps › Cove ରେ ଚାଲୁ କରନ୍ତୁ।
- `needs-foreground` ଆସିଲେ ଅନୁମତି ପ୍ରଶ୍ନର ଉତ୍ତର ଆଗରୁ ଦିଆଯାଇନି। Cove ରେ ସ୍କ୍ରିପ୍ଟ ଥରେ ଚଲାନ୍ତୁ।
- ନୋଟିଫିକେସନ୍ ଦେଖାଯାଉ ନଥିଲେ Focus ମୋଡ୍ ଓ Settings › Notifications › Cove ଯାଞ୍ଚ କରନ୍ତୁ।

ସ୍କ୍ରିପ୍ଟରେ ନିଜେ ତ୍ରୁଟି ସମ୍ଭାଳିବାର ଏକ ଉଦାହରଣ।

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## ଏହା ପରେ

- ସିଧା ଚଲାଇବାକୁ Cove ର Examples ଭିତରେ ଥିବା `cove-sdk` ଫୋଲ୍ଡର୍‌ରୁ `calendar_today.mjs` (ଆଜିର କାର୍ଯ୍ୟକ୍ରମ) ଓ `notifications.py` (ସ୍କ୍ରିପ୍ଟ ଚଲାଉଥିବା ବଟନ୍ ସହ ନୋଟିଫିକେସନ୍) ଦେଖନ୍ତୁ।
- [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) ଓ `due_before` ଦେଇ ଆଜିର ରିମାଇଣ୍ଡର୍ ଯୋଡ଼ନ୍ତୁ।
- [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) ଦେଇ ପାଣିପାଗ ଯୋଡ଼ନ୍ତୁ। [ଅବସ୍ଥାନ ଓ ପାଣିପାଗ](location-weather.md)
- Cove ରୁ ନୋଟିଫିକେସନ୍‌ର ସମୟ ଧାର୍ଯ୍ୟ କରିପାରିବେ। `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` ପ୍ରତିଦିନ ସମାନ ଲେଖା ପଠାଏ। ଉପର ଅଟୋମେସନ୍ ପ୍ରତିଦିନ ନୂଆ ଲେଖା ତିଆରି କରେ।

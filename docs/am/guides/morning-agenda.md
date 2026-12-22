# የዕለቱ ቀጠሮዎች በአንድ የጠዋት ማሳወቂያ

ወደ 20 መስመር የሚሆን ስክሪፕት ከCalendar መተግበሪያ የዛሬ ቀጠሮዎችን አንብቦ በአንድ ማሳወቂያ ይልካል። የShortcuts አውቶሜሽን Coveን ሳይከፍት በየጠዋቱ ያስኬደዋል።

## የሚሠሩት

በ7:00 «ዛሬ 3 ቀጠሮዎች» የሚል ማሳወቂያ ይታያል። እያንዳንዱ ቀጠሮ በየመስመሩ ይታያል («09:30 አጭር ስብሰባ»፣ «13:00 ምሳ ከሳም ጋር»)። ቀጠሮ በሌለበት ቀንም ማሳወቂያው ይህን ይነግርዎታል።

## የሚያስፈልግዎት

- Cove በiPhone ወይም iPad እና የCove አቃፊ በFiles መተግበሪያ (On My iPhone › Cove)።
- የቀን መቁጠሪያዎችዎን የማንበብና ማሳወቂያ የማሳየት ፈቃድ። ሁለቱንም ፈቃዶች መጀመሪያ ሲያስኬዱት ይጠየቃሉ። ስለዚህ አውቶሜሽኑን ከማዘጋጀትዎ በፊት ስክሪፕቱን አንዴ በCove ያስኪዱ።
- በየቀኑ ለማስኬድ የShortcuts መተግበሪያ።

<a id="in-python"></a>

## ስክሪፕቱ በPython

በCove አቃፊ ውስጥ በ`Scripts/agenda.py` ስም ያስቀምጡት።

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

`get_events` በሁለቱ ቀኖች መካከል ያሉትን ቀጠሮዎች በጊዜ ቅደም ተከተል ይመልሳል። ተደጋጋሚ ቀጠሮ በተያዘበት ቀን አንድ ጊዜ ይታያል። ቀኖቹ በISO 8601 የጽሑፍ ቅርጸት ይመለሳሉ። `astimezone()` ወደ አካባቢዎ ሰዓት ይቀይራቸዋል።

`id` የዛሬው ማሳወቂያ የትናንቱን እንዲተካ ያደርጋል። ስለዚህ በNotification Center ውስጥ አንድ ብቻ ይቀራል።

<a id="in-node"></a>

## ስክሪፕቱ በNode

በ`Scripts/agenda.mjs` ስም ያስቀምጡት።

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

## በCove ውስጥ አንዴ ያስኪዱት

ፋይሉን ከፍተው Runን ይንኩ፣ ወይም በተርሚናሉ ውስጥ የሚከተለውን ይጻፉ።

```sh
python3 Scripts/agenda.py
```

Cove መጀመሪያ የቀን መቁጠሪያዎችዎን ለማንበብ፣ ከዚያም ማሳወቂያዎችን ለማሳየት ፈቃድ ይጠይቃል። ሁለቱንም ጊዜ Allowን ይንኩ። Cove ክፍት ቢሆንም ማሳወቂያው ወዲያውኑ ይታያል።

እያንዳንዱን ክፍል በተርሚናሉ መሞከርም ይችላሉ።

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

የተርሚናል ፕሮግራም የቀን መቁጠሪያዎን ለመጀመሪያ ጊዜ ሲያነብ፣ Cove ለተርሚናል ፕሮግራሞች ይህን ፈቃድ መስጠት እንደሚፈልጉ አንዴ ይጠይቃል።

## በየጠዋቱ እንዲሠራ ያዘጋጁ

1. Shortcutsን ከፍተው Automationን ይንኩ።
2. የመደመር አዝራሩን ይንኩ፣ Time of Dayን ይምረጡ፣ ሰዓቱን 7:00 ላይ ያድርጉ፣ ከዚያ Daily እና Run Immediatelyን ይምረጡ።
3. ከCove የ**Run Python Script** እርምጃን ያክሉ። በScript መስኩ `Scripts/agenda.py` ያስገቡ።
4. ለNode ስሪት **Run Shell Command**ን ያክሉና `node Scripts/agenda.mjs` የሚለውን ትእዛዝ ያስገቡ።

እርምጃው Coveን ሳይከፍት ስክሪፕቱን ያስኬዳል፣ ስክሪፕቱ ያተመውንም ይመልሳል። ቀጠሮዎችን ለማንበብና ማሳወቂያ ለመላክ መስኮት ስለማያስፈልግ እዚህ ይሠራሉ። የንግግር ሳጥን ግን መስኮት ይፈልጋል። [መሠረታዊ ጽንሰ ሐሳቦችን](../concepts.md) ይመልከቱ።

## ሊያጋጥሙ የሚችሉ ችግሮች

- `permission-denied`፦ የቀን መቁጠሪያ መዳረሻ ወይም ማሳወቂያዎች ጠፍተዋል። በSettings › Apps › Cove ያብሯቸው።
- `needs-foreground`፦ የፈቃድ ጥያቄው ገና አልተመለሰም። ስክሪፕቱን በCove አንዴ ያስኪዱ።
- ማሳወቂያው ካልታየ የFocus ሁነታዎችንና Settings › Notifications › Coveን ያረጋግጡ።

ስህተቶቹን በስክሪፕቱ ለመቆጣጠር ይህን ይጠቀሙ።

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## ቀጣይ ደረጃዎች

- በCove የምሳሌዎች `cove-sdk` አቃፊ ውስጥ ዝግጁ ስክሪፕቶች አሉ። `calendar_today.mjs` የዛሬ ቀጠሮዎችን ያሳያል፣ `notifications.py` ደግሞ ስክሪፕት የሚያስኬዱ አዝራሮች ያሉት ማሳወቂያ ይልካል።
- የዛሬ አስታዋሾችን በ[pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) እና `due_before` ያክሉ።
- የአየር ሁኔታውን በ[pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) ያክሉ ([አካባቢና የአየር ሁኔታ](location-weather.md) ይመልከቱ)።
- ማሳወቂያውን በቀጥታ በCove ያቅዱ። `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` ተመሳሳይ ጽሑፍ ይደግማል። ከላይ ያለው አውቶሜሽን በየቀኑ አዲስ ጽሑፍ ያዘጋጃል።

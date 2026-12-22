# સવારની એક સૂચનામાં આખા દિવસનું આયોજન

લગભગ 20 લાઇનની સ્ક્રિપ્ટ Calendar ઍપમાંથી આજના કાર્યક્રમો વાંચીને એક જ સૂચનામાં મોકલે છે. Shortcutsનું ઑટોમેશન દર સવારે Cove ખોલ્યા વિના તેને ચલાવે છે.

## તમે શું બનાવશો

સવારે 7:00 વાગ્યે “આજે 3 કાર્યક્રમો” એવી સૂચના દેખાય છે. દરેક કાર્યક્રમ એક અલગ લાઇનમાં હોય છે, જેમ કે “09:30 ટીમ મીટિંગ” અને “13:00 સૅમ સાથે લંચ”. કોઈ કાર્યક્રમ ન હોય તો સૂચનામાં એ પણ જણાવે છે.

## શું જોઈએ

- iPhone કે iPad પર Cove અને Files ઍપમાં તેનું ફોલ્ડર (On My iPhone › Cove).
- કૅલેન્ડર વાંચવાની અને સૂચનાઓ બતાવવાની પરવાનગી. Cove બંને પરવાનગી પહેલી વાર માગે છે, એટલે ઑટોમેશન સેટ કરતાં પહેલાં સ્ક્રિપ્ટ Coveમાં એક વાર ચલાવો.
- રોજ સ્ક્રિપ્ટ ચલાવવા માટે Shortcuts ઍપ.

<a id="in-python"></a>

## Pythonમાં સ્ક્રિપ્ટ

તેને Coveના ફોલ્ડરમાં `Scripts/agenda.py` તરીકે સાચવો.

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

`get_events` બે તારીખ વચ્ચેના બધા કાર્યક્રમો આપે છે, જેમાં સૌથી વહેલો કાર્યક્રમ પહેલાં આવે છે. પુનરાવર્તિત કાર્યક્રમ જે જે દિવસે હોય એ દિવસે એક વાર દેખાય છે. તારીખો ISO 8601 ટેક્સ્ટ તરીકે મળે છે. `astimezone()` તેને તમારા સ્થાનિક સમયમાં ફેરવે છે.

સમાન `id`ને કારણે નવી સૂચના ગઈકાલની સૂચનાનું સ્થાન લે છે. તેથી સૂચના કેન્દ્રમાં એક જ સૂચના રહે છે.

<a id="in-node"></a>

## Nodeમાં સ્ક્રિપ્ટ

તેને `Scripts/agenda.mjs` તરીકે સાચવો.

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

## Coveમાં એક વાર ચલાવો

ફાઇલ ખોલીને Run પર ટૅપ કરો અથવા ટર્મિનલમાં લખો.

```sh
python3 Scripts/agenda.py
```

Cove પહેલાં તમારા કૅલેન્ડરનો ઍક્સેસ અને પછી સૂચનાઓ બતાવવાની પરવાનગી માગે છે. બંને વાર Allow પર ટૅપ કરો. Cove ખુલ્લી હોય ત્યારે પણ સૂચના તરત દેખાય છે.

ટર્મિનલમાંથી બંને કામ અલગથી પણ અજમાવી શકો છો.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

ટર્મિનલ પ્રોગ્રામ પહેલી વાર તમારું કૅલેન્ડર વાંચે ત્યારે Cove એક વાર પૂછે છે કે ટર્મિનલ પ્રોગ્રામને તેની પરવાનગી છે કે કેમ.

## દર સવારે ચલાવો

1. Shortcuts ઍપ ખોલીને Automation પર ટૅપ કરો.
2. પ્લસ બટન પર ટૅપ કરો, Time of Day પસંદ કરો, 7:00 અને Daily સેટ કરો અને Run Immediately પસંદ કરો.
3. Coveનું **Run Python Script** ઍક્શન ઉમેરો. Scriptમાં `Scripts/agenda.py` આપો.
4. Node માટે **Run Shell Command** ઉમેરો અને તેમાં `node Scripts/agenda.mjs` કમાન્ડ આપો.

ઍક્શન Cove ખોલ્યા વિના સ્ક્રિપ્ટ ચલાવે છે અને સ્ક્રિપ્ટે પ્રિન્ટ કર્યું હોય તે પાછું આપે છે. કૅલેન્ડર અને સૂચના કૉલને વિન્ડોની જરૂર નથી, એટલે અહીં તે કામ કરે છે. જેમાં વિન્ડો જોઈએ છે એવા ડાયલૉગ વિશે [મૂળભૂત બાબતો](../concepts.md) જુઓ.

## શક્ય સમસ્યાઓ

- `permission-denied` એટલે કૅલેન્ડરનો ઍક્સેસ કે સૂચનાઓ બંધ છે. Settings › Apps › Coveમાં તેને ચાલુ કરો.
- `needs-foreground` એટલે પરવાનગીના પ્રશ્નનો હજી જવાબ આપ્યો નથી. Coveમાં સ્ક્રિપ્ટ એક વાર ચલાવો.
- સૂચના દેખાતી ન હોય તો Focus મોડ અને Settings › Notifications › Cove તપાસો.

સ્ક્રિપ્ટમાં ભૂલો સંભાળવા માટે નીચેનો કોડ વાપરો.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## આગળ શું?

- Coveના Examplesમાં `cove-sdk` ફોલ્ડરમાં તરત ચલાવી શકાય એવી બે સ્ક્રિપ્ટ છે. `calendar_today.mjs` આજના કાર્યક્રમો બતાવે છે અને `notifications.py` સ્ક્રિપ્ટ ચલાવતાં બટનવાળી સૂચના મોકલે છે.
- [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) અને `due_before` વડે આજનાં રિમાઇન્ડર ઉમેરો.
- [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) વડે હવામાન ઉમેરો ([સ્થાન અને હવામાન](location-weather.md) જુઓ).
- Coveમાંથી જ સૂચના શેડ્યૂલ કરવા `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` વાપરો. તેમાં રોજ એ જ ટેક્સ્ટ આવે છે. ઉપરનું ઑટોમેશન દરરોજ નવું ટેક્સ્ટ બનાવે છે.

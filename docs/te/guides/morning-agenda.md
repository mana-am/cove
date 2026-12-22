# ఒకే ఉదయం నోటిఫికేషన్‌లో మీ రోజు

దాదాపు 20 లైన్ల స్క్రిప్ట్ క్యాలెండర్ యాప్ నుంచి నేటి ఈవెంట్‌లను చదివి, ఒకే నోటిఫికేషన్‌గా పంపుతుంది. షార్ట్‌కట్‌ల ఆటోమేషన్ Cove తెరవకుండానే దీన్ని రోజూ ఉదయం నడుపుతుంది.

## మీరు తయారు చేసేది

ఉదయం 7:00 గంటలకు “ఈ రోజు 3 ఈవెంట్‌లు” అంటూ నోటిఫికేషన్ వస్తుంది. ఒక్కో ఈవెంట్‌కు ఒక లైన్ ఉంటుంది. ఉదాహరణకు “09:30 స్టాండప్”, “13:00 సామ్‌తో భోజనం”. ఆ రోజు ఏమీ ప్లాన్ చేయకపోతే ఆ విషయాన్నీ చెబుతుంది.

## మీకు కావాల్సినవి

- iPhone లేదా iPadలో Cove, ఫైల్స్ యాప్‌లో Cove ఫోల్డర్ (On My iPhone › Cove).
- మీ క్యాలెండర్‌లను చదవడానికి, నోటిఫికేషన్‌లను చూపించడానికి అనుమతి. రెండింటికీ మొదటిసారి అనుమతి అడుగుతుంది. అందుకే ఆటోమేషన్ సెటప్ చేసే ముందు స్క్రిప్ట్‌ను Coveలో ఒకసారి నడపండి.
- రోజూ నడపడానికి షార్ట్‌కట్‌లు యాప్.

<a id="in-python"></a>

## Pythonలో స్క్రిప్ట్

దీన్ని Cove ఫోల్డర్‌లో `Scripts/agenda.py`గా సేవ్ చేయండి.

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

`get_events` రెండు తేదీల మధ్య ఉన్న అన్ని ఈవెంట్‌లను, ముందుగా మొదలయ్యేవి ముందుండే క్రమంలో ఇస్తుంది. పునరావృత ఈవెంట్‌లు అవి జరిగే ప్రతి రోజూ ఒక్కసారి కనిపిస్తాయి. తేదీలు ISO 8601 వచనంగా వస్తాయి. `astimezone()` వాటిని మీ స్థానిక సమయానికి మారుస్తుంది.

`id` వల్ల నిన్నటి నోటిఫికేషన్ స్థానంలో కొత్తది వస్తుంది. అందువల్ల నోటిఫికేషన్ సెంటర్‌లో ఒక్కటే ఉంటుంది.

<a id="in-node"></a>

## Nodeలో స్క్రిప్ట్

దీన్ని `Scripts/agenda.mjs`గా సేవ్ చేయండి.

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

## Coveలో ఒకసారి నడపండి

ఫైల్ తెరిచి Run నొక్కండి లేదా టెర్మినల్‌లో ఇలా టైప్ చేయండి.

```sh
python3 Scripts/agenda.py
```

Cove మొదట క్యాలెండర్‌లను చదవడానికి, తర్వాత నోటిఫికేషన్‌లు చూపించడానికి అనుమతి అడుగుతుంది. రెండుసార్లూ Allow నొక్కండి. Cove తెరిచి ఉన్నా నోటిఫికేషన్ వెంటనే కనిపిస్తుంది.

టెర్మినల్ నుంచి ఈ రెండు పనులను విడివిడిగానూ ప్రయత్నించవచ్చు.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

టెర్మినల్ ప్రోగ్రామ్ మొదటిసారి మీ క్యాలెండర్‌ను చదివేటప్పుడు, టెర్మినల్ ప్రోగ్రామ్‌లకు ఆ అనుమతి ఇవ్వాలా అని Cove ఒకసారి అడుగుతుంది.

## ప్రతి ఉదయం నడపండి

1. షార్ట్‌కట్‌లు యాప్ తెరిచి Automation నొక్కండి.
2. ప్లస్ బటన్ నొక్కి Time of Day ఎంచుకోండి. 7:00, Daily సెట్ చేసి Run Immediately ఎంచుకోండి.
3. Cove నుంచి **Run Python Script** చర్యను జోడించండి. Script విలువను `Scripts/agenda.py`గా సెట్ చేయండి.
4. Node వెర్షన్ కోసం **Run Shell Command** చర్యను జోడించి `node Scripts/agenda.mjs` కమాండ్ ఇవ్వండి.

ఈ చర్య Cove తెరవకుండానే స్క్రిప్ట్‌ను నడిపి, అది ముద్రించిన వచనాన్ని ఫలితంగా ఇస్తుంది. క్యాలెండర్, నోటిఫికేషన్ కాల్‌లకు విండో అవసరం లేదు కాబట్టి అవి ఇక్కడ పనిచేస్తాయి. డైలాగ్‌లు చూపించాలంటే Cove తెరపై ఉండాలి. [ప్రాథమిక అంశాలు](../concepts.md) చూడండి.

## ఏ సమస్యలు రావచ్చు?

- `permission-denied`: క్యాలెండర్ యాక్సెస్ లేదా నోటిఫికేషన్‌లు ఆఫ్‌లో ఉన్నాయి. Settings › Apps › Coveలో ఆన్ చేయండి.
- `needs-foreground`: అనుమతి ప్రశ్నకు ఇంకా సమాధానం ఇవ్వలేదు. స్క్రిప్ట్‌ను Coveలో ఒకసారి నడపండి.
- నోటిఫికేషన్ కనిపించకపోతే Focus మోడ్‌లను, Settings › Notifications › Coveను చూడండి.

స్క్రిప్ట్‌లోనే ఎర్రర్‌లను నిర్వహించడానికి ఇలా రాయండి.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## తర్వాతి దశలు

- Cove Examplesలోని `cove-sdk` ఫోల్డర్‌లో నేరుగా నడపగల `calendar_today.mjs` (నేటి ఈవెంట్‌లు), `notifications.py` (స్క్రిప్ట్ నడిపే బటన్‌లున్న నోటిఫికేషన్) ఉన్నాయి.
- [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders), `due_before`తో నేటి రిమైండర్‌లను జోడించండి.
- [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent)తో వాతావరణ సమాచారాన్ని జోడించండి ([లొకేషన్, వాతావరణం](location-weather.md) చూడండి).
- Cove నుంచే నోటిఫికేషన్‌కు సమయం సెట్ చేయవచ్చు. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` అదే వచనాన్ని ప్రతిరోజూ పంపుతుంది. పైన ఉన్న ఆటోమేషన్ రోజూ కొత్త వచనాన్ని తయారు చేస్తుంది.

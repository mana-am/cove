# Ratiba yako katika arifa moja ya asubuhi

Skripti yenye takriban mistari 20 husoma matukio ya leo kutoka kwenye programu ya Calendar na kuyatuma katika arifa moja. Shortcuts huiendesha kiotomatiki kila asubuhi bila kufungua Cove.

## Utakachotengeneza

Saa 7:00 arifa itatokea ikisema “Matukio 3 leo”, kila tukio likiwa kwenye mstari wake (“09:30 Kikao cha timu”, “13:00 Chakula cha mchana na Sam”). Siku ambayo huna mipango, arifa itasema hivyo.

## Unachohitaji

- Cove kwenye iPhone au iPad, pamoja na folda yake katika Files (On My iPhone › Cove).
- Ruhusa ya kusoma kalenda zako na kuonyesha arifa. Cove huomba ruhusa zote mbili mara ya kwanza. Endesha skripti mara moja katika Cove kabla ya kuipangia uendeshaji wa kiotomatiki.
- Programu ya Shortcuts ili kuendesha skripti kila siku.

<a id="in-python"></a>

## Skripti ya Python

Ihifadhi kama `Scripts/agenda.py` katika folda ya Cove.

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

`get_events` hurudisha matukio yote kati ya tarehe hizo mbili, yakianza na ya mapema zaidi. Matukio yanayorudiwa huonekana mara moja kwa kila siku yanapofanyika. Tarehe hurudishwa kama maandishi ya ISO 8601. `astimezone()` huyabadilisha kuwa saa za eneo lako.

`id` hufanya arifa mpya ichukue nafasi ya arifa ya jana ili Notification Center ibaki na arifa moja tu.

<a id="in-node"></a>

## Skripti ya Node

Ihifadhi kama `Scripts/agenda.mjs`.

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

## Iendeshe mara moja katika Cove

Fungua faili na uguse Run au andika amri hii kwenye terminal:

```sh
python3 Scripts/agenda.py
```

Cove huomba ruhusa ya kusoma kalenda zako, kisha ruhusa ya kuonyesha arifa. Gusa Allow mara zote mbili. Arifa itatokea papo hapo hata Cove ikiwa wazi.

Unaweza pia kujaribu sehemu za skripti kwenye terminal:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Mara ya kwanza programu ya terminal inaposoma kalenda yako, Cove hukuuliza mara moja kama unaziruhusu programu za terminal kufanya hivyo.

## Iendeshe kila asubuhi

1. Fungua programu ya Shortcuts na uguse Automation.
2. Gusa kitufe cha kuongeza, chagua Time of Day, weka 7:00 na Daily, kisha uchague Run Immediately.
3. Ongeza kitendo cha Cove cha **Run Python Script**. Katika Script, weka `Scripts/agenda.py`.
4. Kwa toleo la Node, ongeza **Run Shell Command** na uweke amri `node Scripts/agenda.mjs`.

Kitendo huendesha skripti bila kufungua Cove na hurudisha maandishi yaliyochapishwa. Miito ya kalenda na arifa hufanya kazi bila dirisha. Visanduku vya mazungumzo vinahitaji Cove iwe kwenye skrini. Soma [Dhana za msingi](../concepts.md).

## Hitilafu zinazoweza kutokea

- `permission-denied`: Ruhusa ya kutumia kalenda au kuonyesha arifa imezimwa. Iwashe katika Settings › Apps › Cove.
- `needs-foreground`: Ombi la ruhusa bado halijajibiwa. Endesha skripti mara moja katika Cove.
- Arifa haionekani. Kagua hali za Focus na Settings › Notifications › Cove.

Ili kushughulikia hitilafu mwenyewe:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Hatua zinazofuata

- Mifano iliyo tayari kuendeshwa katika folda ya `cove-sdk` ya Examples kwenye Cove ni `calendar_today.mjs` (matukio ya leo) na `notifications.py` (arifa yenye vitufe inayoendesha skripti).
- Ongeza vikumbusho vya leo kwa [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) na `due_before`.
- Ongeza hali ya hewa kwa [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (soma [Mahali ulipo na hali ya hewa](location-weather.md)).
- Unaweza kuratibu arifa moja kwa moja katika Cove kwa `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")`. Amri hiyo hurudia maandishi yaleyale. Uendeshaji wa kiotomatiki ulio hapo juu hutengeneza maandishi mapya kila siku.

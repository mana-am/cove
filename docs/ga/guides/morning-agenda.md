# Imeachtaí an lae in aon fhógra amháin ar maidin

Léann script timpeall 20 líne imeachtaí an lae ón aip Calendar agus seolann sí in aon fhógra amháin iad. Ritheann uathoibriú in Shortcuts an script gach maidin gan Cove a oscailt.

## An script a scríobhfaidh tú

Ag 7:00 feicfidh tú fógra dar teideal “3 imeacht inniu”, agus líne amháin ann do gach imeacht (“09:30 Cruinniú foirne”, “13:00 Lón le Sam”). Mura bhfuil aon rud beartaithe agat don lá, déarfaidh an fógra é sin.

## A bhfuil uait

- Cove ar iPhone nó iPad, agus fillteán Cove san aip Files (On My iPhone › Cove).
- Rochtain ar d’fhéilirí agus cead chun fógraí a thaispeáint. Iarrtar an dá chead an chéad uair, mar sin rith an script uair amháin in Cove sula socraíonn tú an t-uathoibriú.
- An aip Shortcuts chun an script a rith gach lá.

<a id="in-python"></a>

## An script in Python

Sábháil mar `Scripts/agenda.py` í i bhfillteán Cove.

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

Tugann `get_events` gach imeacht idir an dá dháta ar ais, an ceann is luaithe ar dtús. Taispeántar imeacht athfhillteach uair amháin gach lá a bhíonn sé ar siúl. Tugtar dátaí ar ais mar théacs ISO 8601 agus tiontaíonn `astimezone()` go dtí d’am áitiúil iad.

Le `id`, tagann an fógra nua in áit fhógra an lae inné. Mar sin ní choinnítear ach fógra amháin in Notification Center.

<a id="in-node"></a>

## An script in Node

Sábháil mar `Scripts/agenda.mjs` í.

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

## Rith uair amháin in Cove í

Oscail an comhad agus tapáil Run, nó clóscríobh an t-ordú seo sa teirminéal.

```sh
python3 Scripts/agenda.py
```

Iarrann Cove rochtain ar d’fhéilirí ar dtús agus ansin cead chun fógraí a thaispeáint. Tapáil Allow an dá uair. Feicfidh tú an fógra láithreach, fiú agus Cove fós oscailte.

Is féidir an dá chuid a thriail sa teirminéal freisin.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

An chéad uair a léann clár teirminéil d’fhéilire, fiafraíonn Cove díot uair amháin an bhfuil cead ag cláir teirminéil é sin a dhéanamh.

## Rith gach maidin í

1. Oscail Shortcuts agus tapáil Automation.
2. Tapáil an cnaipe móide, roghnaigh Time of Day, socraigh 7:00 agus Daily, agus roghnaigh Run Immediately.
3. Cuir gníomh **Run Python Script** de chuid Cove leis. Socraigh Script mar `Scripts/agenda.py`.
4. Don leagan Node, cuir **Run Shell Command** leis ina áit, leis an ordú `node Scripts/agenda.mjs`.

Ritheann an gníomh an script gan Cove a oscailt agus tugann sé ar ais an méid a phriontáil an script. Oibríonn glaonna féilire agus fógraí gan fhuinneog. Bheadh fuinneog ag teastáil do bhosca dialóige. Féach ar [Coincheapa](../concepts.md).

## Cad is féidir dul amú?

- `permission-denied` — Múchadh rochtain ar an bhféilire nó múchadh fógraí. Cuir ar siúl arís iad in Settings › Apps › Cove.
- `needs-foreground` — Níor freagraíodh an cheist faoi chead fós. Rith an script uair amháin in Cove.
- Mura bhfeiceann tú an fógra, seiceáil na móid Focus agus Settings › Notifications › Cove.

Is féidir déileáil leis na hearráidí sa script féin.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Na chéad chéimeanna eile

- Tá scripteanna réidh le rith san fhillteán `cove-sdk` i samplaí Cove. Léann `calendar_today.mjs` imeachtaí an lae agus seolann `notifications.py` fógra le cnaipí a ritheann script.
- Cuir meabhrúcháin an lae leis le [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) agus `due_before`.
- Cuir an aimsir leis le [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (féach [Suíomh agus aimsir](location-weather.md)).
- Sceideal an fógra ó Cove más mian leat an téacs céanna a sheoladh arís. Úsáid `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")`. Cruthaíonn an t-uathoibriú thuas téacs nua gach lá.

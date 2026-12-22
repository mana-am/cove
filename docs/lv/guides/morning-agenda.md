# Tava diena vienā rīta paziņojumā

Aptuveni 20 rindu skripts nolasa šodienas notikumus lietotnē Kalendārs un nosūta tos vienā paziņojumā. Lietotnes Saīsnes automatizācija to palaiž katru rītu, neatverot Cove.

## Ko izveidosi

Plkst. 7.00 parādās paziņojums “Šodien 3 notikumi”, kurā katram notikumam ir sava rinda, piemēram, “09:30 Rīta sapulce” vai “13:00 Pusdienas ar Semu”. Ja dienā nekas nav ieplānots, paziņojumā tas būs norādīts.

## Kas vajadzīgs

- Cove iPhone vai iPad ierīcē un Cove mape lietotnē Faili (Manā iPhone › Cove).
- Piekļuve kalendāriem un atļauja rādīt paziņojumus. Abas atļaujas tiek prasītas pirmajā reizē, tāpēc pirms automatizēšanas vienreiz palaid skriptu lietotnē Cove.
- Lietotne Saīsnes, lai skriptu palaistu katru dienu.

<a id="in-python"></a>

## Python skripts

Saglabā to Cove mapē kā `Scripts/agenda.py`.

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

`get_events` atgriež visus notikumus starp abiem datumiem, sākot ar agrākajiem. Atkārtoti notikumi parādās vienu reizi katrā dienā, kad tie notiek. Datumus saņem kā ISO 8601 tekstu. `astimezone()` tos pārvērš vietējā laikā.

Ar `id` jaunais paziņojums aizstāj vakardienas paziņojumu, tāpēc Paziņojumu centrā paliek tikai viens.

<a id="in-node"></a>

## Node skripts

Saglabā to kā `Scripts/agenda.mjs`.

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

## Vienreiz palaid skriptu lietotnē Cove

Atver failu un pieskaries Palaist vai terminālī ievadi šo komandu.

```sh
python3 Scripts/agenda.py
```

Cove vispirms lūgs piekļuvi kalendāriem un pēc tam atļauju rādīt paziņojumus. Abas reizes pieskaries Atļaut. Paziņojums parādīsies uzreiz, arī tad, ja Cove ir atvērta.

Atsevišķās darbības vari izmēģināt arī terminālī.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Kad termināļa programma pirmoreiz mēģina lasīt kalendāru, Cove vienreiz pajautā, vai termināļa programmas drīkst to darīt.

## Palaid skriptu katru rītu

1. Atver lietotni Saīsnes un pieskaries Automatizācija.
2. Pieskaries pluszīmei, izvēlies Diennakts laiks, iestati 7.00 un Katru dienu, pēc tam izvēlies Palaist nekavējoties.
3. Pievieno Cove darbību **Run Python Script**. Laukā Skripts norādi `Scripts/agenda.py`.
4. Node versijai pievieno darbību **Run Shell Command** ar komandu `node Scripts/agenda.mjs`.

Darbība palaiž skriptu, neatverot Cove, un atgriež skripta izvadi. Kalendāra un paziņojumu metodēm logs nav vajadzīgs, tāpēc tās šādi darbojas. Dialogiem ir vajadzīgs logs. [Pamatjēdzieni](../concepts.md).

## Iespējamās problēmas

- `permission-denied` nozīmē, ka ir izslēgta piekļuve kalendāram vai paziņojumiem. Ieslēdz to sadaļā Iestatījumi › Lietotnes › Cove.
- `needs-foreground` nozīmē, ka atļauja vēl nav prasīta vai atbilde nav sniegta. Vienreiz palaid skriptu lietotnē Cove.
- Ja paziņojums neparādās, pārbaudi režīmus Koncentrēšanās un sadaļu Iestatījumi › Paziņojumi › Cove.

Kļūdas vari apstrādāt arī skriptā.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Nākamie soļi

- Cove piemēru mapē `cove-sdk` ir palaišanai gatavi skripti. `calendar_today.mjs` rāda šodienas notikumus, un `notifications.py` rāda paziņojumu ar pogām, kas palaiž skriptu.
- Pievieno šodienas atgādinājumus ar [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) un `due_before`.
- Pievieno laikapstākļus ar [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). [Atrašanās vieta un laikapstākļi](location-weather.md).
- Ieplāno paziņojumu no Cove ar `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")`. Tas katru dienu atkārto vienu un to pašu tekstu. Iepriekš aprakstītā automatizācija katru dienu sagatavo jaunu tekstu.

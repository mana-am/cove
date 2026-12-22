# Zure eguna goizeko jakinarazpen bakarrean

Hogei bat lerroko script batek gaurko gertaerak irakurtzen ditu Calendar aplikaziotik eta jakinarazpen bakarrean bidaltzen ditu. Shortcuts-eko automatizazio batek goizero exekutatzen du, Cove ireki gabe.

## Zer egingo duzu?

07:00etan «3 gertaera gaur» dioen jakinarazpena agertuko da, gertaera bakoitzeko lerro batekin («09:30 Taldeko bilera», «13:00 Samekin bazkaldu»). Egun horretarako ezer aurreikusita ez badago, jakinarazpenak hala esango dizu.

## Zer behar duzu?

- Cove iPhone edo iPad gailuan, eta Cove-ren karpeta Files aplikazioan (On My iPhone › Cove).
- Egutegiak irakurtzeko eta jakinarazpenak erakusteko baimenak. Biak lehen aldian eskatzen dira. Automatizatu aurretik, exekutatu scripta behin Cove-n.
- Shortcuts aplikazioa, scripta egunero exekutatzeko.

<a id="in-python"></a>

## Scripta Pythonen

Gorde `Scripts/agenda.py` izenarekin Cove-ren karpetan.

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

`get_events` metodoak bi daten arteko gertaera guztiak itzultzen ditu, zaharrenetik berrienera. Gertaera errepikakorrak egiten diren egun bakoitzean behin agertzen dira. Datak ISO 8601 formatuko testu gisa jasotzen dira. `astimezone()` metodoak tokiko ordura bihurtzen ditu.

`id` berari esker, jakinarazpen berriak atzokoa ordezkatzen du, eta jakinarazpen-zentroan bakarra geratzen da.

<a id="in-node"></a>

## Scripta Node-n

Gorde `Scripts/agenda.mjs` izenarekin.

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

## Exekutatu behin Cove-n

Ireki fitxategia eta sakatu Run, edo idatzi terminalean:

```sh
python3 Scripts/agenda.py
```

Cove-k egutegiak irakurtzeko baimena eskatuko dizu lehenik, eta jakinarazpenak erakustekoa gero. Sakatu Allow bietan. Jakinarazpena berehala agertuko da, baita Cove irekita badago ere.

Terminaletik ere proba ditzakezu bi atalak:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Terminaleko programa batek zure egutegia irakurtzen duen lehen aldian, Cove-k terminaleko programei sarbidea eman nahi diezun galdetuko dizu.

## Exekutatu goizero

1. Ireki Shortcuts aplikazioa eta sakatu Automation.
2. Sakatu gehi ikurra, aukeratu Time of Day, ezarri 07:00 eta Daily, eta hautatu Run Immediately.
3. Gehitu Cove-ren **Run Python Script** ekintza. Ezarri `Scripts/agenda.py` Script eremuan.
4. Node bertsioa erabiltzeko, gehitu **Run Shell Command** ekintza eta eman `node Scripts/agenda.mjs` komandoa.

Ekintzak Cove ireki gabe exekutatzen du scripta eta hark inprimatutakoa itzultzen du. Egutegiko eta jakinarazpenetako deiek ez dute leihorik behar, eta automatizazioan funtzionatzen dute. Elkarrizketa-koadro bat erakusteko, Cove irekita egon behar da. Ikusi [Kontzeptuak](../concepts.md).

## Sor daitezkeen arazoak

- `permission-denied` jaso duzu egutegirako sarbidea edo jakinarazpenak desgaituta daudelako. Aktibatu Settings › Apps › Cove atalean.
- `needs-foreground` jaso duzu oraindik baimen-eskaerari erantzun ez diozulako. Exekutatu scripta behin Cove-n.
- Jakinarazpena agertzen ez bada, begiratu Focus moduak eta Settings › Notifications › Cove atala.

Erroreak scriptean bertan kudeatzeko:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Hurrengo urratsak

- Probatu Cove-ren adibideetako `cove-sdk` karpetan dauden `calendar_today.mjs` (gaurko gertaerak) eta `notifications.py` (script bat abiarazten duen botoidun jakinarazpena).
- Gehitu gaurko oroigarriak `due_before` eta [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) erabiliz.
- Gehitu eguraldia [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) erabiliz. Ikusi [Kokapena eta eguraldia](location-weather.md).
- Programatu jakinarazpena zuzenean Cove-tik. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` deiak testu bera errepikatzen du. Goiko automatizazioak testu berria sortzen du egunero.

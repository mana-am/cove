# Jūsų dienotvarkė viename rytiniame pranešime

Maždaug 20 eilučių scenarijus perskaito šiandienos įvykius iš programos „Kalendorius“ ir siunčia juos vienu pranešimu. Programos „Komandos“ automatizavimas scenarijų paleidžia kas rytą neatidarydamas Cove.

## Ką sukursite

7.00 val. pasirodo pranešimas „Šiandien 3 įvykiai“. Kiekvienam įvykiui skirta atskira eilutė („09:30 Komandos susitikimas“, „13:00 Pietūs su Samu“). Jei diena laisva, pranešime tai ir parašyta.

## Ko reikės

- Cove programos iPhone arba iPad įrenginyje ir Cove aplanko programoje „Failai“ („Mano iPhone“ › „Cove“).
- Prieigos prie kalendorių ir leidimo rodyti pranešimus. Abiejų leidimų prašoma pirmą kartą, todėl prieš automatizuodami vieną kartą paleiskite scenarijų Cove programoje.
- Programos „Komandos“, kuri kasdien paleis scenarijų.

<a id="in-python"></a>

## Scenarijus su Python

Išsaugokite kaip `Scripts/agenda.py` Cove aplanke.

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

`get_events` grąžina visus įvykius tarp dviejų datų, pradedant anksčiausiu. Pasikartojantys įvykiai rodomi po kartą kiekvieną dieną, kurią vyksta. Datos grąžinamos ISO 8601 formatu, o `astimezone()` jas perskaičiuoja pagal jūsų vietos laiką.

Dėl `id` naujas pranešimas pakeičia vakarykštį, todėl pranešimų centre lieka tik vienas.

<a id="in-node"></a>

## Scenarijus su Node

Išsaugokite kaip `Scripts/agenda.mjs`.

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

## Vieną kartą paleiskite Cove programoje

Atidarykite failą ir bakstelėkite „Vykdyti“ arba terminale įveskite šią komandą.

```sh
python3 Scripts/agenda.py
```

Cove paprašys prieigos prie kalendorių, o tada leidimo rodyti pranešimus. Abu kartus bakstelėkite „Leisti“. Pranešimas pasirodo iškart, net jei Cove atidaryta.

Atskiras dalis galite išbandyti terminale.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Kai terminalo programa pirmą kartą skaito kalendorių, Cove vieną kartą paklausia, ar terminalo programoms tai leidžiama.

## Paleiskite kas rytą

1. Atidarykite programą „Komandos“ ir bakstelėkite „Automatizavimas“.
2. Bakstelėkite pliusą, pasirinkite „Dienos laikas“, nustatykite 7.00 val. ir parinktį „Kasdien“, tada pasirinkite „Vykdyti iš karto“.
3. Pridėkite Cove veiksmą **Vykdyti Python scenarijų**. Lauke „Scenarijus“ nurodykite `Scripts/agenda.py`.
4. Jei naudojate Node versiją, pridėkite veiksmą **Vykdyti apvalkalo komandą** ir įveskite `node Scripts/agenda.mjs`.

Veiksmas paleidžia scenarijų neatidarydamas Cove ir grąžina scenarijaus išvestį. Kalendoriaus ir pranešimų metodams lango nereikia, todėl jie čia veikia. Dialogo langui reikia ekrane atidarytos Cove programos. Žr. [Pagrindinės sąvokos](../concepts.md).

## Kas gali nepavykti

- `permission-denied`. Išjungta prieiga prie kalendoriaus arba pranešimai. Įjunkite juos pasirinkę „Nustatymai“ › „Programos“ › „Cove“.
- `needs-foreground`. Į leidimo užklausą dar neatsakyta. Vieną kartą paleiskite scenarijų Cove programoje.
- Pranešimas nepasirodo. Patikrinkite susikaupimo režimus ir „Nustatymai“ › „Pranešimai“ › „Cove“.

Štai kaip scenarijuje apdoroti klaidas.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Kiti žingsniai

- Cove pavyzdžių aplanke `cove-sdk` rasite paruoštus scenarijus `calendar_today.mjs` (šiandienos įvykiai) ir `notifications.py` (pranešimas su mygtukais, paleidžiantis scenarijų).
- Įtraukite šiandienos priminimus naudodami [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) ir `due_before`.
- Pridėkite orus naudodami [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (žr. [Buvimo vieta ir orai](location-weather.md)).
- Galite suplanuoti pranešimą pačioje Cove programoje. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` kasdien siunčia tą patį tekstą. Anksčiau aprašytas automatizavimas kasdien parengia naują tekstą.

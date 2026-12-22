# Sinu päev ühes hommikuses teavituses

Umbes 20-realine skript loeb rakendusest Calendar tänased sündmused ja saadab need ühe teavitusena. Rakenduse Shortcuts automaatika käivitab skripti igal hommikul Cove avamata.

## Mida lood

Kell 7.00 ilmub teavitus „Täna on 3 sündmust“, kus iga sündmus on eraldi real (näiteks „09:30 Tiimikoosolek“, „13:00 Lõuna Samiga“). Kui päeval plaane pole, annab teavitus ka sellest teada.

## Mida vajad

- Cove iPhone’is või iPadis ja Cove kaust rakenduses Files (On My iPhone › Cove).
- Juurdepääs kalendritele ja teavituste kuvamise luba. Cove küsib mõlemat esimesel korral, nii et käivita skript enne automatiseerimist üks kord Coves.
- Rakendus Shortcuts igapäevaseks käivitamiseks.

<a id="in-python"></a>

## Skript Pythonis

Salvesta see Cove kausta failina `Scripts/agenda.py`.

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

`get_events` tagastab kõik kahe kuupäeva vahele jäävad sündmused, varasemad eespool. Korduvad sündmused kuvatakse üks kord iga päeva kohta, mil need toimuvad. Kuupäevad tagastatakse ISO 8601 vormingus tekstina. `astimezone()` teisendab need kohalikku aega.

Tänu parameetrile `id` asendab uus teavitus eilse ja teavituskeskusse jääb ainult üks.

<a id="in-node"></a>

## Skript Node’is

Salvesta see failina `Scripts/agenda.mjs`.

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

## Käivita skript üks kord Coves

Ava fail ja puuduta nuppu Käivita või sisesta terminalis järgmine käsk:

```sh
python3 Scripts/agenda.py
```

Cove küsib esmalt juurdepääsu kalendritele ja seejärel teavituste kuvamise luba. Puuduta mõlemal korral nuppu Luba. Teavitus ilmub kohe, ka siis, kui Cove on avatud.

Võid toiminguid ka eraldi terminalis proovida:

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Kui terminaliprogramm esimest korda kalendrit loeb, küsib Cove ühekordselt, kas terminaliprogrammid tohivad seda teha.

## Käivita skript igal hommikul

1. Ava Shortcuts ja puuduta vahekaarti Automation.
2. Puuduta plussnuppu, vali Time of Day, määra kellaajaks 7.00 ja sageduseks Daily ning vali Run Immediately.
3. Lisa Cove toiming **Käivita Pythoni skript**. Määra skriptiks `Scripts/agenda.py`.
4. Node’i versiooni jaoks lisa toiming **Käivita shellikäsk** käsuga `node Scripts/agenda.mjs`.

Toiming käivitab skripti Cove avamata ja tagastab skripti väljundi. Kalendri lugemine ja teavituste saatmine töötavad ka aknata. Dialoogid vajavad akent. Vaata lehte [Põhimõisted](../concepts.md).

## Kui midagi läheb valesti

- `permission-denied` tähendab, et juurdepääs kalendritele või teavitused on välja lülitatud. Lülita need sisse menüüs Seaded › Rakendused › Cove.
- `needs-foreground` tähendab, et loataotlusele pole veel vastatud. Käivita skript üks kord Coves.
- Kui teavitust ei ilmu, kontrolli keskendumisrežiime ja menüüd Seaded › Teavitused › Cove.

Vigu saad ise käsitleda nii:

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Järgmised sammud

- Cove näidete kaustas `cove-sdk` leiad käivitusvalmis failid `calendar_today.mjs` (tänased sündmused) ja `notifications.py` (nuppudega teavitus, mis käivitab skripti).
- Lisa tänased meeldetuletused meetodi [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) ja parameetri `due_before` abil.
- Lisa ilm meetodiga [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent). Vaata juhendit [Asukoht ja ilm](location-weather.md).
- Teavituse saab ajastada ka Coves. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` kordab sama teksti, ülal kirjeldatud automaatika aga koostab iga päev uue teksti.

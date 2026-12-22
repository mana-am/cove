# Päivän tapahtumat yhdessä aamuilmoituksessa

Noin 20 rivin skripti lukee päivän tapahtumat Kalenteri-apista ja lähettää ne yhdessä ilmoituksessa. Pikakomentojen automaatio ajaa skriptin joka aamu avaamatta Covea.

## Mitä teet

Kello 7.00 näet ilmoituksen ”3 tapahtumaa tänään”. Kukin tapahtuma näkyy omalla rivillään (”09:30 Tiimipalaveri”, ”13:00 Lounas Samin kanssa”). Jos päivälle ei ole suunnitelmia, ilmoitus kertoo senkin.

## Mitä tarvitset

- Cove iPhonessa tai iPadissa sekä Coven kansio Tiedostot-apissa (Omassa iPhonessa › Cove).
- Kalenterien käyttöoikeus ja lupa näyttää ilmoituksia. Cove pyytää molempia ensimmäisellä kerralla, joten aja skripti kerran Covessa ennen automatisointia.
- Pikakomennot-appi päivittäistä ajoa varten.

<a id="in-python"></a>

## Skripti Pythonilla

Tallenna skripti Coven kansioon nimellä `Scripts/agenda.py`.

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

`get_events` palauttaa kaikki tapahtumat kahden päivämäärän väliltä aikajärjestyksessä. Toistuva tapahtuma näkyy kerran kutakin tapahtumapäivää kohden. Päivämäärät palautetaan ISO 8601 -muodossa. `astimezone()` muuntaa ne paikalliseen aikaan.

Saman `id`-arvon ansiosta uusi ilmoitus korvaa eilisen, joten Ilmoituskeskukseen jää vain yksi.

<a id="in-node"></a>

## Skripti Nodella

Tallenna skripti nimellä `Scripts/agenda.mjs`.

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

## Aja skripti kerran Covessa

Avaa tiedosto ja napauta Suorita tai kirjoita päätteeseen seuraava komento.

```sh
python3 Scripts/agenda.py
```

Cove pyytää ensin lupaa käyttää kalentereita ja sitten lupaa näyttää ilmoituksia. Napauta molemmilla kerroilla Salli. Ilmoitus näkyy heti myös silloin, kun Cove on auki.

Voit kokeilla toimintoja erikseen päätteessä.

```sh
cove call pim.calendar.getEvents '{"startDate":"2026-12-15","endDate":"2026-12-16"}' | jq '.[].title'
cove notify "Test" "Notifications work"
```

Kun pääteohjelma lukee kalenteriasi ensimmäisen kerran, Cove kysyy kerran, saavatko pääteohjelmat käyttää kalenteria.

## Aja skripti joka aamu

1. Avaa Pikakomennot-appi ja napauta Automaatio.
2. Napauta pluspainiketta, valitse Kellonaika, aseta ajaksi 7.00 ja toistoksi Päivittäin ja valitse Suorita välittömästi.
3. Lisää Coven toiminto **Suorita Python-skripti**. Aseta Skripti-kenttään `Scripts/agenda.py`.
4. Valitse Node-versiolle toiminto **Suorita komentotulkin komento** ja anna komennoksi `node Scripts/agenda.mjs`.

Toiminto ajaa skriptin avaamatta Covea ja palauttaa skriptin tulosteen. Kalenteri- ja ilmoituskutsut toimivat ilman ikkunaa. Valintaikkunan näyttäminen vaatii ikkunan. Katso [Käsitteet](../concepts.md).

## Mahdolliset ongelmat

- `permission-denied` – kalenterin käyttöoikeus tai ilmoitukset on poistettu käytöstä. Ota ne käyttöön kohdassa Asetukset › Apit › Cove.
- `needs-foreground` – lupapyyntöön ei ole vielä vastattu. Aja skripti kerran Covessa.
- Jos ilmoitusta ei näy, tarkista Keskity-tilat sekä Asetukset › Ilmoitukset › Cove.

Voit käsitellä virheet myös itse.

```python
try:
    events = cove.pim.calendar.get_events(start_date=today.isoformat())
except cove.CoveError as e:
    if e.code == "permission-denied":
        cove.notify(title="Agenda", body="Cove may not read your calendar. Allow it in Settings.")
    raise
```

## Seuraavaksi

- Coven esimerkkien `cove-sdk`-kansiossa on valmiita skriptejä. `calendar_today.mjs` hakee päivän tapahtumat ja `notifications.py` näyttää ilmoituksen, jonka painikkeilla voi ajaa skriptin.
- Lisää päivän muistutukset metodilla [pim.reminders.getReminders](../reference/pim.md#pim.reminders.getReminders) ja parametrilla `due_before`.
- Lisää säätiedot metodilla [pim.weather.getCurrent](../reference/pim.md#pim.weather.getCurrent) (katso [Sijainti ja sää](location-weather.md)).
- Voit myös ajastaa ilmoituksen Covesta. `cove.notify(title="Agenda", date="2026-12-16T07:00", repeat="daily")` toistaa saman tekstin, kun taas yllä oleva automaatio muodostaa tekstin joka päivä uudelleen.

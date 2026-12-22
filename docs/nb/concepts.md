# Konsepter

Denne siden forklarer hvordan Cove SDK fungerer: hvordan et kall går, hva som kan gå galt, hvilke tillatelser det trenger, hva som fungerer i bakgrunnen, og hvor filer havner. Les den én gang; veiledningene og referansen bygger videre på den.

## Slik fungerer et kall

Hver metode har ett fullt navn, som `pim.calendar.getEvents`. Cove har én tabell over disse metodene. Python, Node og terminalen når den samme tabellen, så den samme metoden oppfører seg likt overalt.

- **Python** (Cove Python: `python3` i Coves terminal, Kjør-knappen, notatbøker, Snarveier-handlingene): `import cove`. Et kall venter til det er ferdig og returnerer resultatet. Navn bruker understreker (`cove.pim.calendar.get_events`) og alle parametere er navngitte (`start_date="2026-12-15"`). Mens et kall venter, fortsetter andre Python-tråder å kjøre.
- **Node** (Cove Node: `node` i Coves terminal og Kjør-knappen): `import { pim } from 'cove'` eller `const { pim } = require('cove')`. Et kall returnerer et Promise. Navn bruker camelCase og parameterne er ett objekt (`{ startDate: '2026-12-15' }`).
- **Terminalen**: `cove call <method> '<json>'` skriver ut resultatet som JSON, klart for `jq`; når resultatet er null (et avbrudd, ingenting funnet) skriver det ingenting, så `[ -z "$answer" ]` gir deg beskjed. Det fungerer fra alle språk og alle Linux-programmer. Det avslutter med 0 når kallet lyktes, 1 når det feilet, 2 når metodenavnet eller parameterne er feil, og 130 etter Ctrl+C. To korte kommandoer: `cove notify "Title" "Text"` og `cove methods`.

Parametere og resultater er JSON, en enkel måte å skrive data som tekst på: tekst, tall, true og false, lister og objekter. Datoer er ISO 8601-tekst, som `2026-12-15` eller `2026-12-15T09:30` (lokal tid uten tidssone).

De mest brukte metodene har korte navn i Python og Node: `cove.notify`, `cove.speak`, `cove.copy` og `cove.paste`.

Modulen `cove` følger med Cove og samsvarer alltid med appen. Ikke kjør `pip install` eller `npm install` på en pakke som heter `cove`; Coves egen blir funnet først uansett. Hvis Cove er nyere enn en metode du trenger i modulen, kan du kalle den ved navn: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` i Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` i Node.

Modulen fungerer bare inne i Cove på iPhone og iPad (`python3`, `python3-linux` og Cove `node`). På en datamaskin, eller i Linux-utgaven `node-linux`, gir den feilen `needs-app`. Andre Linux-programmer kan bruke `cove call`.

<a id="errors"></a>

## Feil

Et kall som ikke fungerer, utløser `cove.CoveError` i Python og `CoveError` i Node. I terminalen skriver `cove call` ut `cove: <code>: <message>`. Feilen har en `code`, en melding og `retryable`, som sier om det kan fungere å prøve igjen senere.

| Kode | Hva som skjedde | Kan prøves igjen |
| --- | --- | --- |
| `permission-denied` | Brukeren tillot det ikke (en systemtillatelse eller terminaltilgang). | nei |
| `needs-foreground` | Det krever at Cove er åpen på skjermen, og det er den ikke (en widget-knapp, en Snarveier-kjøring i bakgrunnen). | ja |
| `capability-unavailable` | Denne enheten eller systemet kan ikke gjøre det: ingen kamera, en eldre iOS, Apple Intelligence slått av, ikke nettverk. | nei |
| `invalid-input` | En parameter mangler, har feil type eller en verdi den ikke kan ta. | nei |
| `busy` | Noe annet bruker den akkurat nå. | ja |
| `timeout` | Det tok lengre tid enn metoden tillater. Cove stoppet det. | ja |
| `cancelled` | Programmet stoppet det: Ctrl+C, eller programmet avsluttet først. | nei |
| `unknown-method` | Ingen slik metode i denne Cove-versjonen. Oppdater Cove, eller sjekk navnet. | nei |
| `native-error` | iOS rapporterte en feil. Meldingen sier hva det var. | nei |
| `needs-app` | Modulen kjører utenfor Cove. | nei |

Hva du bør gjøre med hver enkelt, enkelt forklart: [Når noe går galt](troubleshooting.md).

At en bruker avbryter, er ikke en feil. Når noen trykker Avbryt i en dialogboks eller lukker en velger eller et delingsark, returnerer kallet `None` i Python og `null` i Node. Sjekk alltid for det.

```python
import cove

try:
    photo = cove.media.photo_picker.pick_single()
    if photo is None:
        print("No photo chosen.")
except cove.CoveError as error:
    if error.code == "needs-foreground":
        print("Open Cove and run this again.")
    else:
        raise
```

## Avbryte med Ctrl+C

Trykk Ctrl+C i terminalen mens et kall venter, så avbrytes kallet også: en åpen dialogboks lukkes, tale stopper, en nettside slutter å laste. I Python får du den vanlige `KeyboardInterrupt`. `cove call` avslutter med 130. Når et Node-program avsluttes, avbrytes uferdige kall.

Hver metode har også en tidsgrense. Når den løper ut, avbryter Cove kallet, og det feiler med `timeout`. Dialogbokser og velgere venter i opptil ti minutter; de fleste andre kall i 30 sekunder. Referansen oppgir tidsgrensen for hver metode.

## Tillatelser

Metoder som leser personlige data eller bruker maskinvare, trenger systemtillatelse første gang: Kalendere, Påminnelser, Kontakter, Sted, Bilder, Kamera, Mikrofon, Talegjenkjenning, Varsler, Bevegelse og trening, Bluetooth, Helse og Alarmer. Referansen sier hvilken tillatelse hver metode trenger.

- Det første kallet viser systemspørsmålet. Gjør det første kallet med Cove åpen på skjermen, for eksempel ved å kjøre skriptet én gang fra redigeringsprogrammet.
- Hvis brukeren sier nei, feiler kallene med `permission-denied`. Brukeren endrer dette i Innstillinger › Apper › Cove.
- Enkelte områder har en metode som bare spør, som `pim.calendar.requestAccess`. Du trenger den ikke: ethvert kall spør ved behov.

Skript i Cove er dine egne, så Cove spør ikke på nytt for hvert skript. iOS bestemmer én gang for hele Cove.

### Terminalens engangsgodkjenning

Ethvert Linux-program kan kjøre i Coves terminal, inkludert pakker du har installert. Derfor spør Cove deg første gang et terminalprogram (`cove call` eller et program som kjører det) leser én type personlige data, som kalenderen eller posisjonen din: «Allow terminal programs to use calendar?». Svaret ditt lagres for den typen data.

- Programmer i Cove Python og Cove Node (`python3`, `node`, Kjør-knappen) trenger ikke dette; bare andre terminalprogrammer gjør det.
- Se svarene dine med `cove call app.terminalAccess.list`. Glem dem med `cove call app.terminalAccess.reset`, slik at du blir spurt på nytt.
- Hvis du sa nei, feiler kallet med `permission-denied`. Spørsmålet krever Cove på skjermen; uten den feiler kallet med `needs-foreground`.

<a id="foreground-and-background"></a>

## Forgrunn og bakgrunn

Noen metoder viser noe på skjermen: dialogbokser, lister, velgere, delingsarket, kameraet, filforhåndsvisninger. Noen trenger Cove på skjermen av andre grunner, som gjeldende posisjon. De fungerer bare mens Cove er åpen på skjermen.

Skript kan også kjøre uten vindu: fra en Snarveier-handling som ikke åpner Cove, fra en knapp på en widget på hjemskjermen, eller fra en widgets oppdateringsskript. Der feiler disse metodene med `needs-foreground`. Alt annet fungerer: varsler, kalenderen (når den er tillatt), skriving til utklippstavlen, Nøkkelring, filer, nettsider utenfor syne, widgeter.

Sjekk før du kaller. `app.capabilities.get` returnerer, for hver metode, om den kan brukes her og nå og hvorfor ikke:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Årsaken er `device` (denne enheten har den ikke), `os` (den krever en nyere iOS), `needs-foreground` (Cove er ikke på skjermen) eller `entry` (denne måten å kjøre på kan ikke bruke den). Fra terminalen viser `cove methods` den samme listen.

<a id="files-and-paths"></a>

## Filer og baner

Filer som SDK-et lager for deg, havner i `~/Cove SDK/<kind>`: mappen Cove SDK i terminalens hjemmemappe (`~`), som Linux alltid har, uansett hvilken mappe redigeringsprogrammet har åpen. Den ligger inne i appen, så Filer-appen viser den ikke: for å beholde en fil, flytt den til Coves mappe eller et prosjekt, eller la brukeren lagre den med `data.fileExport.save`. For eksempel:

- `Photos`: bilder du har valgt, eller de nyeste fra biblioteket ditt.
- `Camera`: bilder og videoer du har tatt.
- `Scans`: skannede dokumentsider.
- `Imports`: filer du har valgt med systemets filvelger.
- `Clipboard`: bilder fra utklippstavlen.
- `Recordings`: lyd du har tatt opp.

Skjermbilder av nettsider (`web.screenshot`) får også en mappe der. Metoder returnerer den fullstendige banen til hver fil. Den samme banen fungerer i Cove Python, Cove Node og terminalen, uansett hvilken mappe du har åpen. Flytt eller slett disse filene når du ikke trenger dem lenger.

Når du gir en metode en filbane:

- Fullstendige baner er tryggest: `os.path.abspath("notes.txt")` i Python, `path.resolve('notes.txt')` i Node.
- Parametere med typen `path` i referansen tolker en relativ bane som relativ til programmets gjeldende mappe (terminalens gjeldende mappe for `cove call`).
- Andre filparametere leser en relativ bane som relativ til Coves mappe (Documents), for eksempel `Scripts/water.py`. Skript som navngis av en widget-knapp, et varsel eller en `cove://run`-lenke fungerer på samme måte.
- Fra terminalen må filen ligge i en mappe Cove har åpnet (som Coves egen mappe eller et prosjekt du åpnet), ikke bare inne i Linux (som `/tmp`). Hjemmemappen `~` fungerer også, og det er der filene ovenfor ligger.

## Hvor en kjøring kom fra

Skriptene dine kan starte utenfra redigeringsprogrammet: en lenke, knappen til en widget på hjemskjermen, et trykket varsel eller Snarveier. Skriptet finner ut hvordan det startet i `cove.context` (Python) eller `context` (Node). Det leses fra miljøvariabelen `COVE_CONTEXT`, så programmer i andre språk kan også lese det. Når du kjører et skript manuelt, er den tom.

| `source` | Startet av | Andre felter |
| --- | --- | --- |
| `link` | en `cove://run?script=...`-lenke | `url`, `input` |
| `x-callback-url` | en `cove://x-callback-url/run?script=...`-lenke fra en annen app | `url`, `input` |
| `notification` | trykk på et varsel sendt med `run` | `notification`: `{ id, action }` |
| `widget` | knappen til en widget, eller dens oppdateringsskript | `widget`, `action` (`button` eller `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Lenker:

- `cove://run?script=Scripts/report.py&arg=today` kjører skriptet i en ny terminal, slik at du ser utdataene. Gjenta `arg` for flere argumenter; de ankommer som `sys.argv[1:]` eller `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` kjører det uten vindu og åpner `x-success` med `result=<output>` (`x-error` med `errorMessage=` når det feiler). Apper som støtter x-callback-url kan bruke det.
- Første gang en lenke navngir et skript, spør Cove om det skal kjøres. «Always Allow» husker det skriptet.

Fra Snarveier starter Coves handlinger Run Shell Command, Run Python Code og Run Python Script skriptet ditt uten å åpne Cove. Skriptet leser snarveiens inndata med `shortcuts.getInput` og setter handlingens resultat med `shortcuts.setOutput`. Se [Snarveier-veiledningen](guides/shortcuts.md).

## Sjekke hva som fungerer

- `cove methods` i terminalen lister opp hver metode og om den kan brukes nå.
- `app.capabilities.get` gir det samme i et skript, med SDK-versjonen og systemversjonen.
- Hver metodes referanseoppføring sier hvor den fungerer, hvilken tillatelse den trenger, tidsgrensen og hvilken Cove-versjon som la den til.

For deg som jobber med selve Cove: SDK-et har en selvtest i `sdk/tests` i Coves kildekode. Den kjører hver metode den kan i Python, Node og terminalen, i en simulator, og lister opp kontrollene bare et menneske kan gjøre.

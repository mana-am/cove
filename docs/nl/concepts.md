# Concepten

Op deze pagina lees je hoe de Cove SDK werkt: hoe een aanroep verloopt, wat er mis kan gaan, welke rechten nodig zijn, wat er op de achtergrond werkt en waar bestanden terechtkomen. Lees dit een keer door; de handleidingen en de referentie bouwen hierop voort.

## Hoe een aanroep werkt

Elke methode heeft één volledige naam, zoals `pim.calendar.getEvents`. Cove houdt één tabel bij met al deze methoden. Python, Node en de terminal gebruiken allemaal dezelfde tabel, dus elke methode gedraagt zich overal hetzelfde.

- **Python** (Cove Python: `python3` in de terminal van Cove, de knop Uitvoeren, notebooks en de Opdrachten-taken): `import cove`. Een aanroep wacht tot hij klaar is en geeft het resultaat terug. Namen gebruiken underscores (`cove.pim.calendar.get_events`) en elke parameter krijgt een naam (`start_date="2026-12-15"`). Terwijl een aanroep wacht, blijven andere Python-threads gewoon doorlopen.
- **Node** (Cove Node: `node` in de terminal van Cove en de knop Uitvoeren): `import { pim } from 'cove'` of `const { pim } = require('cove')`. Een aanroep geeft een Promise terug. Namen gebruiken camelCase en de parameters zijn één object (`{ startDate: '2026-12-15' }`).
- **De terminal**: `cove call <method> '<json>'` print het resultaat als JSON, klaar voor `jq`; als het resultaat null is (bij Annuleer of als er niets is gevonden) print het niets, zodat `[ -z "$answer" ]` dat aangeeft. Het werkt vanuit elke taal en elk Linux-programma. Het sluit af met 0 als de aanroep slaagt, 1 als hij mislukt, 2 als de methodenaam of parameters niet kloppen, en 130 na Ctrl+C. Twee korte commando's: `cove notify "Title" "Text"` en `cove methods`.

Parameters en resultaten zijn JSON, een eenvoudige manier om gegevens als tekst te schrijven: tekst, getallen, true en false, lijsten en objecten. Datums zijn ISO 8601-tekst, zoals `2026-12-15` of `2026-12-15T09:30` (lokale tijd zonder tijdzone).

De meest gebruikte methoden hebben korte namen in Python en Node: `cove.notify`, `cove.speak`, `cove.copy` en `cove.paste`.

De module `cove` wordt meegeleverd met Cove en past altijd bij de app. Gebruik geen `pip install` of `npm install` voor een pakket dat `cove` heet; de eigen module van Cove wordt toch als eerste gevonden. Als jouw versie van Cove nieuwer is dan een methode die je in de module nodig hebt, roep hem dan op naam aan: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` in Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` in Node.

De module werkt alleen binnen Cove op iPhone en iPad (`python3`, `python3-linux` en Cove `node`). Op een computer, of in de Linux-versie `node-linux`, geeft hij de fout `needs-app`. Andere Linux-programma's kunnen `cove call` gebruiken.

<a id="errors"></a>

## Fouten

Een aanroep die mislukt geeft `cove.CoveError` in Python en `CoveError` in Node. In de terminal print `cove call` de melding `cove: <code>: <message>`. De fout heeft een `code`, een bericht en `retryable`, wat aangeeft of opnieuw proberen zin heeft.

| Code | Wat er gebeurde | Opnieuw te proberen |
| --- | --- | --- |
| `permission-denied` | De gebruiker heeft geen toestemming gegeven (een systeemrecht of terminaltoegang). | nee |
| `needs-foreground` | Cove moet zichtbaar op het scherm zijn, en dat is nu niet zo (een widgetknop, een Opdracht op de achtergrond). | ja |
| `capability-unavailable` | Dit apparaat of systeem kan dit niet: geen camera, een oudere iOS-versie, Apple Intelligence uit, geen netwerk. | nee |
| `invalid-input` | Een parameter ontbreekt, heeft het verkeerde type of een ongeldige waarde. | nee |
| `busy` | Iets anders gebruikt het op dit moment. | ja |
| `timeout` | Het duurde langer dan de methode toestaat. Cove heeft het gestopt. | ja |
| `cancelled` | Het programma heeft het gestopt: Ctrl+C, of het programma eindigde eerst. | nee |
| `unknown-method` | Deze methode bestaat niet in deze versie van Cove. Werk Cove bij of controleer de naam. | nee |
| `native-error` | iOS gaf een foutmelding. In het bericht staat wat er misging. | nee |
| `needs-app` | De module draait buiten Cove. | nee |

Wat je bij elke fout kunt doen, in gewone taal: [Als er iets misgaat](troubleshooting.md).

Een gebruiker die annuleert is geen fout. Als iemand op Annuleer tikt in een dialoogvenster, of een kiezer of deelvenster sluit, geeft de aanroep `None` terug in Python en `null` in Node. Controleer daar altijd op.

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

## Annuleren met Ctrl+C

Druk op Ctrl+C in de terminal terwijl een aanroep wacht, en de aanroep wordt ook geannuleerd: een open dialoogvenster sluit, spraak stopt, een webpagina stopt met laden. In Python krijg je de gebruikelijke `KeyboardInterrupt`. `cove call` sluit af met 130. Als een Node-programma eindigt, worden onvoltooide aanroepen geannuleerd.

Elke methode heeft ook een tijdslimiet. Als die verstrijkt, annuleert Cove de aanroep en mislukt deze met `timeout`. Dialoogvensters en kiezers wachten maximaal tien minuten; de meeste andere aanroepen 30 seconden. De referentie vermeldt de limiet per methode.

## Rechten

Methoden die persoonlijke gegevens lezen of hardware gebruiken, hebben de eerste keer systeemtoestemming nodig: Agenda's, Herinneringen, Contacten, Locatie, Foto's, Camera, Microfoon, Spraakherkenning, Meldingen, Beweging en conditie, Bluetooth, Gezondheid en Wekkers. De referentie geeft aan welk recht elke methode nodig heeft.

- De eerste aanroep toont het systeemvenster. Doe die eerste aanroep terwijl Cove op het scherm staat, bijvoorbeeld door het script een keer vanuit de editor uit te voeren.
- Als de gebruiker weigert, mislukken aanroepen met `permission-denied`. De gebruiker kan dit wijzigen in Instellingen › Apps › Cove.
- Sommige onderdelen hebben een methode die alleen toestemming vraagt, zoals `pim.calendar.requestAccess`. Je hebt die niet nodig: elke aanroep vraagt erom zodra het nodig is.

Scripts in Cove zijn van jou, dus Cove vraagt het niet voor elk script opnieuw. iOS beslist één keer voor heel Cove.

### Eenmalige goedkeuring voor de terminal

Elk Linux-programma kan in de terminal van Cove draaien, ook pakketten die je zelf hebt geïnstalleerd. Daarom vraagt Cove de eerste keer dat een terminalprogramma (`cove call` of een programma dat dit aanroept) een bepaald soort persoonlijke gegevens leest, zoals je agenda of locatie: "Sta je terminalprogramma's toe om agenda te gebruiken?". Je antwoord wordt voor dat type gegevens bewaard.

- Programma's in Cove Python en Cove Node (`python3`, `node`, de knop Uitvoeren) hebben dit niet nodig; alleen andere terminalprogramma's.
- Bekijk je antwoorden met `cove call app.terminalAccess.list`. Wis ze met `cove call app.terminalAccess.reset`, zodat je opnieuw wordt gevraagd.
- Als je nee hebt gezegd, mislukt de aanroep met `permission-denied`. Voor de vraag moet Cove op het scherm staan; anders mislukt de aanroep met `needs-foreground`.

<a id="foreground-and-background"></a>

## Voorgrond en achtergrond

Sommige methoden tonen iets op het scherm: dialoogvensters, lijsten, kiezers, het deelvenster, de camera, bestandsvoorbeelden. Andere hebben om een andere reden Cove op het scherm nodig, zoals voor de huidige locatie. Ze werken alleen zolang Cove geopend is op het scherm.

Scripts kunnen ook zonder venster draaien: vanuit een Opdrachten-taak die Cove niet opent, vanuit een knop op een beginschermwidget of vanuit het verversingsscript van een widget. Daar mislukken die methoden met `needs-foreground`. Al het andere werkt gewoon: meldingen, de agenda (zodra toegestaan), schrijven naar het klembord, de Sleutelhanger, bestanden, webpagina's buiten beeld en widgets.

Controleer voordat je aanroept. `app.capabilities.get` geeft voor elke methode terug of deze hier en nu gebruikt kan worden, en zo niet, waarom:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

De reden is `device` (dit apparaat heeft het niet), `os` (een nieuwere iOS-versie is nodig), `needs-foreground` (Cove staat niet op het scherm) of `entry` (deze manier van uitvoeren kan het niet gebruiken). Vanuit de terminal toont `cove methods` dezelfde lijst.

<a id="files-and-paths"></a>

## Bestanden en paden

Bestanden die de SDK voor je aanmaakt gaan naar `~/Cove SDK/<kind>`: de map Cove SDK in de thuismap (`~`) van de terminal, die Linux altijd heeft, ongeacht welke map de editor open heeft. Deze staat binnen de app, dus de app Bestanden toont hem niet: om een bestand te bewaren verplaats je het naar de map van Cove of een project, of laat je de gebruiker het opslaan met `data.fileExport.save`. Bijvoorbeeld:

- `Photos`: foto's die je hebt gekozen, of de nieuwste uit je bibliotheek.
- `Camera`: gemaakte foto's en video's.
- `Scans`: gescande documentpagina's.
- `Imports`: bestanden gekozen met de systeembestandskiezer.
- `Clipboard`: afbeeldingen van het klembord.
- `Recordings`: opgenomen geluid.

Schermafbeeldingen van webpagina's (`web.screenshot`) krijgen daar ook een map. Methoden geven het volledige pad van elk bestand terug. Datzelfde pad werkt in Cove Python, Cove Node en de terminal, ongeacht welke map je open hebt. Verplaats of verwijder deze bestanden als je ze niet meer nodig hebt.

Als je een bestandspad meegeeft aan een methode:

- Volledige paden zijn het veiligst: `os.path.abspath("notes.txt")` in Python, `path.resolve('notes.txt')` in Node.
- Parameters met het type `path` in de referentie zien een relatief pad als relatief ten opzichte van de huidige map van het programma (de huidige map van de terminal voor `cove call`).
- Andere bestandsparameters lezen een relatief pad als relatief ten opzichte van de map van Cove (Documents), zoals `Scripts/water.py`. Scripts die worden aangeroepen door een widgetknop, een melding of een `cove://run`-link werken op dezelfde manier.
- Vanuit de terminal moet het bestand in een map staan die Cove heeft geopend (zoals de eigen map van Cove of een geopend project), en niet alleen binnen Linux (zoals `/tmp`). De thuismap `~` werkt ook, en daar staan de bestanden hierboven.

## Waar een uitvoering vandaan kwam

Je scripts kunnen ook buiten de editor om starten: via een link, een knop op een beginschermwidget, een melding waarop is getikt of via Opdrachten. Het script ziet hoe het is gestart in `cove.context` (Python) of `context` (Node). Dit wordt gelezen uit de omgevingsvariabele `COVE_CONTEXT`, zodat programma's in andere talen het ook kunnen lezen. Als je een script handmatig uitvoert, is deze leeg.

| `source` | Gestart door | Overige velden |
| --- | --- | --- |
| `link` | een `cove://run?script=...`-link | `url`, `input` |
| `x-callback-url` | een `cove://x-callback-url/run?script=...`-link uit een andere app | `url`, `input` |
| `notification` | tikken op een melding verzonden met `run` | `notification`: `{ id, action }` |
| `widget` | een knop van een widget, of het verversingsscript ervan | `widget`, `action` (`button` of `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Links:

- `cove://run?script=Scripts/report.py&arg=today` voert het script uit in een nieuwe terminal, zodat je de uitvoer ziet. Herhaal `arg` voor meer argumenten; ze komen binnen als `sys.argv[1:]` of `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` voert het uit zonder venster en opent `x-success` met `result=<output>` (`x-error` met `errorMessage=` als het mislukt). Apps die x-callback-url ondersteunen kunnen dit gebruiken.
- De eerste keer dat een link een script noemt, vraagt Cove of het uitgevoerd mag worden. "Sta altijd toe" onthoudt dat script.

Vanuit Opdrachten starten de Cove-taken Voer shellcommando uit, Voer Python-code uit en Voer Python-script uit je script zonder Cove te openen. Het script leest de invoer van de opdracht met `shortcuts.getInput` en stelt het resultaat in met `shortcuts.setOutput`. Zie de [handleiding voor Opdrachten](guides/shortcuts.md).

## Controleren wat werkt

- `cove methods` in de terminal geeft een overzicht van elke methode en of deze nu gebruikt kan worden.
- `app.capabilities.get` geeft hetzelfde in een script, samen met de SDK-versie en de systeemversie.
- Elke vermelding in de referentie geeft aan waar de methode werkt, welk recht nodig is, wat de tijdslimiet is en welke versie van Cove de methode heeft toegevoegd.

Voor wie aan Cove zelf werkt: de SDK heeft een zelftest in `sdk/tests` van de broncode van Cove. Deze voert elke mogelijke methode uit in Python, Node en de terminal, in een simulator, en somt de controles op die alleen een mens kan doen.

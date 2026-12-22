# Koncepter

Denne side forklarer, hvordan Cove SDK fungerer: hvordan et kald sendes, hvad der kan gå galt, hvilke tilladelser det kræver, hvad der virker i baggrunden, og hvor filer gemmes. Læs den én gang; guiderne og referencen bygger videre på den.

## Sådan fungerer et kald

Hver metode har ét fuldt navn, såsom `pim.calendar.getEvents`. Cove gemmer én tabel over disse metoder. Python, Node og terminalen bruger alle den samme tabel, så den samme metode opfører sig ens overalt.

- **Python** (Cove Python: `python3` i Coves terminal, Kør-knappen, notesbøger, Genveje-handlingerne): `import cove`. Et kald venter, indtil det er færdigt, og returnerer resultatet. Navne bruger understregning (`cove.pim.calendar.get_events`), og hver parameter er navngivet (`start_date="2026-12-15"`). Mens et kald venter, fortsætter andre Python-tråde med at køre.
- **Node** (Cove Node: `node` i Coves terminal og Kør-knappen): `import { pim } from 'cove'` eller `const { pim } = require('cove')`. Et kald returnerer et Promise. Navne bruger camelCase, og parametrene er ét objekt (`{ startDate: '2026-12-15' }`).
- **Terminalen**: `cove call <method> '<json>'` udskriver resultatet som JSON, klar til `jq`; når resultatet er null (en annullering eller intet fundet), udskriver den intet, så `[ -z "$answer" ]` fortæller dig det. Det virker fra ethvert sprog og ethvert Linux-program. Den afslutter med 0, når kaldet lykkedes, 1 når det mislykkedes, 2 når metodenavnet eller parametrene er forkerte, og 130 efter Ctrl+C. To korte kommandoer: `cove notify "Title" "Text"` og `cove methods`.

Parametre og resultater er JSON, en enkel måde at skrive data som tekst: tekst, tal, sand og falsk, lister og objekter. Datoer er ISO 8601-tekst, såsom `2026-12-15` eller `2026-12-15T09:30` (lokal tid uden tidszone).

De mest brugte metoder har korte navne i Python og Node: `cove.notify`, `cove.speak`, `cove.copy` og `cove.paste`.

Modulet `cove` følger med Cove og passer altid til appen. Du skal ikke køre `pip install` eller `npm install` på en pakke kaldet `cove`; Coves egen findes først alligevel. Hvis din Cove er nyere end en metode, du har brug for i modulet, kan du kalde den ved navn: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` i Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` i Node.

Modulet virker kun inde i Cove på iPhone og iPad (`python3`, `python3-linux` og Cove `node`). På en computer eller i Linux-versionen `node-linux` udløser det fejlen `needs-app`. Andre Linux-programmer kan bruge `cove call`.

<a id="errors"></a>

## Fejl

Et kald, der ikke virker, udløser `cove.CoveError` i Python og `CoveError` i Node. I terminalen udskriver `cove call` `cove: <code>: <message>`. Fejlen har en `code`, en besked og `retryable`, som angiver, om det kan hjælpe at prøve igen senere.

| Kode | Hvad der skete | Kan prøves igen |
| --- | --- | --- |
| `permission-denied` | Brugeren tillod det ikke (en systemtilladelse eller terminaladgang). | nej |
| `needs-foreground` | Det kræver, at Cove er åben på skærmen, og det er Cove ikke (en widget-knap, en Genveje-kørsel i baggrunden). | ja |
| `capability-unavailable` | Denne enhed eller dette system kan ikke gøre det: intet kamera, en ældre iOS, Apple Intelligence slået fra, intet netværk. | nej |
| `invalid-input` | En parameter mangler, har den forkerte type eller en værdi, den ikke kan tage. | nej |
| `busy` | Noget andet bruger det lige nu. | ja |
| `timeout` | Det tog længere tid, end metoden tillader. Cove stoppede det. | ja |
| `cancelled` | Programmet stoppede det: Ctrl+C, eller programmet sluttede først. | nej |
| `unknown-method` | Ingen sådan metode i denne Cove. Opdater Cove, eller tjek navnet. | nej |
| `native-error` | iOS rapporterede en fejl. Beskeden fortæller, hvad det var. | nej |
| `needs-app` | Modulet kører uden for Cove. | nej |

Hvad du gør ved hver enkelt, i klart sprog: [Når noget går galt](troubleshooting.md).

En bruger, der annullerer, er ikke en fejl. Når nogen trykker på Annuller i en dialog, lukker en vælger eller et delingsark, returnerer kaldet `None` i Python og `null` i Node. Tjek altid for det.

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

## Annullering med Ctrl+C

Tryk på Ctrl+C i terminalen, mens et kald venter, og kaldet annulleres også: en åben dialog lukker, tale stopper, en webside stopper med at indlæse. I Python får du den sædvanlige `KeyboardInterrupt`. `cove call` afslutter med 130. Når et Node-program slutter, annulleres dets ufærdige kald.

Hver metode har også en tidsgrænse. Når den udløber, annullerer Cove kaldet, og det fejler med `timeout`. Dialoger og vælgere venter i op til ti minutter; de fleste andre kald i 30 sekunder. Referencen angiver hver metodes grænse.

## Tilladelser

Metoder, der læser personlige data eller bruger hardware, kræver systemtilladelse første gang: Kalendere, Påmindelser, Kontakter, Lokalitet, Fotos, Kamera, Mikrofon, Talegenkendelse, Notifikationer, Bevægelse og fitness, Bluetooth, Sundhed og Alarmer. Referencen fortæller, hvilken tilladelse hver metode kræver.

- Det første kald viser systemprompten. Kør det første kald med Cove åben på skærmen, f.eks. ved at køre scriptet én gang fra editoren.
- Hvis brugeren siger nej, fejler kald med `permission-denied`. Brugeren ændrer det i Indstillinger › Apps › Cove.
- Nogle områder har en metode, der kun spørger, såsom `pim.calendar.requestAccess`. Du behøver den ikke: ethvert kald spørger, når det er nødvendigt.

Scripts i Cove er dine, så Cove spørger ikke igen for hvert script. iOS beslutter én gang for hele Cove.

### Terminalens engangsgodkendelse

Ethvert Linux-program kan køre i Coves terminal, herunder pakker, du har installeret. Så første gang et terminalprogram (`cove call` eller et program, der kører det) læser én type personlige data, såsom din kalender eller din lokalitet, spørger Cove dig: "Allow terminal programs to use calendar?". Dit svar gemmes for den type data.

- Programmer i Cove Python og Cove Node (`python3`, `node`, Kør-knappen) behøver ikke dette; kun andre terminalprogrammer gør.
- Se dine svar med `cove call app.terminalAccess.list`. Glem dem med `cove call app.terminalAccess.reset`, så du bliver spurgt igen.
- Hvis du sagde nej, fejler kaldet med `permission-denied`. Spørgsmålet kræver Cove på skærmen; uden det fejler kaldet med `needs-foreground`.

<a id="foreground-and-background"></a>

## Forgrund og baggrund

Nogle metoder viser noget på skærmen: dialoger, lister, vælgere, delingsarket, kameraet, filforhåndsvisninger. Nogle kræver Cove på skærmen af andre grunde, såsom den aktuelle lokalitet. De virker kun, mens Cove er åben på skærmen.

Scripts kan også køre uden et vindue: fra en Genveje-handling, der ikke åbner Cove, fra en knap på en hjemmeskærm-widget eller fra en widgets opdateringsscript. Der fejler disse metoder med `needs-foreground`. Alt andet virker: notifikationer, kalenderen (når den er tilladt), skrivning til udklipsholderen, Nøglering, filer, websider ude af syne, widgets.

Tjek, før du kalder. `app.capabilities.get` returnerer for hver metode, om den kan bruges her og nu, og hvorfor ikke:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Årsagen er `device` (denne enhed har det ikke), `os` (det kræver en nyere iOS), `needs-foreground` (Cove er ikke på skærmen) eller `entry` (denne måde at køre på kan ikke bruge det). Fra terminalen viser `cove methods` den samme liste.

<a id="files-and-paths"></a>

## Filer og stier

Filer, som SDK'et opretter til dig, gemmes i `~/Cove SDK/<kind>`: mappen Cove SDK i terminalens hjemmemappe (`~`), som Linux altid har, uanset hvilken mappe editoren har åben. Den ligger inde i appen, så appen Arkiver viser den ikke: for at beholde en fil skal du flytte den til Coves mappe eller et projekt, eller lade brugeren gemme den med `data.fileExport.save`. For eksempel:

- `Photos`: fotos, du har valgt, eller de nyeste fra dit bibliotek.
- `Camera`: fotos og videoer, du har taget.
- `Scans`: scannede dokumentsider.
- `Imports`: filer, du har valgt med systemets filvælger.
- `Clipboard`: billeder fra udklipsholderen.
- `Recordings`: lyd, du har optaget.

Skærmbilleder af websider (`web.screenshot`) får også en mappe der. Metoder returnerer den fulde sti til hver fil. Den samme sti virker i Cove Python, Cove Node og terminalen, uanset hvilken mappe du har åben. Flyt eller slet disse filer, når du ikke længere har brug for dem.

Når du giver en metode en filsti:

- Fulde stier er sikrest: `os.path.abspath("notes.txt")` i Python, `path.resolve('notes.txt')` i Node.
- Parametre, hvis type er `path` i referencen, tager en relativ sti som relativ til programmets aktuelle mappe (terminalens aktuelle mappe for `cove call`).
- Andre filparametre læser en relativ sti som relativ til Coves mappe (Documents), såsom `Scripts/water.py`. Scripts, der er angivet af en widget-knap, en notifikation eller et `cove://run`-link, fungerer på samme måde.
- Fra terminalen skal filen ligge i en mappe, Cove har åbnet (såsom Coves egen mappe eller et projekt, du har åbnet), ikke kun inde i Linux (såsom `/tmp`). Hjemmemappen `~` virker også, hvilket er der, hvor filerne ovenfor ligger.

## Hvor en kørsel kom fra

Dine scripts kan starte uden for editoren: et link, en knap på en hjemmeskærm-widget, en trykket notifikation eller Genveje. Scriptet finder ud af, hvordan det startede, i `cove.context` (Python) eller `context` (Node). Det læses fra miljøvariablen `COVE_CONTEXT`, så programmer i andre sprog også kan læse det. Når du kører et script manuelt, er det tomt.

| `source` | Startet af | Andre felter |
| --- | --- | --- |
| `link` | et `cove://run?script=...`-link | `url`, `input` |
| `x-callback-url` | et `cove://x-callback-url/run?script=...`-link fra en anden app | `url`, `input` |
| `notification` | tryk på en notifikation sendt med `run` | `notification`: `{ id, action }` |
| `widget` | en widgets knap eller dens opdateringsscript | `widget`, `action` (`button` eller `refresh`) |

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

- `cove://run?script=Scripts/report.py&arg=today` kører scriptet i en ny terminal, så du ser dets output. Gentag `arg` for flere argumenter; de ankommer som `sys.argv[1:]` eller `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` kører det uden et vindue og åbner `x-success` med `result=<output>` (`x-error` med `errorMessage=`, når det fejler). Apps, der taler x-callback-url, kan bruge det.
- Første gang et link nævner et script, spørger Cove, om det skal køres. "Tillad altid" husker det script.

Fra Genveje starter Coves handlinger Kør shell-kommando, Kør Python-kode og Kør Python-script dit script uden at åbne Cove. Scriptet læser genvejens input med `shortcuts.getInput` og sætter handlingens resultat med `shortcuts.setOutput`. Se [Genveje-guiden](guides/shortcuts.md).

## Tjek, hvad der virker

- `cove methods` i terminalen viser hver metode, og om den kan bruges nu.
- `app.capabilities.get` giver det samme i et script, med SDK-versionen og systemversionen.
- Hver metodes referenceopslag fortæller, hvor den virker, hvilken tilladelse den kræver, dens tidsgrænse, og hvilken Cove-version der tilføjede den.

For folk, der arbejder på selve Cove: SDK'et har en selvtest i `sdk/tests` i Coves kildekode. Den kører hver metode, den kan, i Python, Node og terminalen, i en simulator, og lister de tjek, kun en person kan udføre.

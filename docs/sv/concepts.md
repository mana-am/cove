# Koncept

Den här sidan förklarar hur Cove SDK fungerar: hur ett anrop går till, vad som kan gå fel, vilka behörigheter det kräver, vad som fungerar i bakgrunden och var filer hamnar. Läs den en gång – guiderna och referensen bygger vidare på den.

## Hur ett anrop fungerar

Varje metod har ett fullständigt namn, till exempel `pim.calendar.getEvents`. Cove har en enda tabell över dessa metoder. Python, Node och terminalen når alla samma tabell, så samma metod beter sig likadant överallt.

- **Python** (Cove Python: `python3` i Coves terminal, knappen Kör, anteckningsböcker, Genvägar-åtgärder): `import cove`. Ett anrop väntar tills det är klart och returnerar resultatet. Namn använder understreck (`cove.pim.calendar.get_events`) och varje parameter är namngiven (`start_date="2026-12-15"`). Medan ett anrop väntar fortsätter andra Python-trådar att köra.
- **Node** (Cove Node: `node` i Coves terminal och knappen Kör): `import { pim } from 'cove'` eller `const { pim } = require('cove')`. Ett anrop returnerar en Promise. Namn använder camelCase och parametrarna är ett objekt (`{ startDate: '2026-12-15' }`).
- **Terminalen**: `cove call <method> '<json>'` skriver ut resultatet som JSON, redo för `jq`; när resultatet är null (Avbryt, inget hittades) skrivs ingenting ut, så `[ -z "$answer" ]` talar om det för dig. Det fungerar från vilket språk och vilket Linux-program som helst. Det avslutas med 0 när anropet lyckades, 1 när det misslyckades, 2 när metodnamnet eller parametrarna är fel och 130 efter Ctrl+C. Två korta kommandon: `cove notify "Title" "Text"` och `cove methods`.

Parametrar och resultat är JSON, ett enkelt sätt att skriva data som text: text, tal, sant och falskt, listor och objekt. Datum är ISO 8601-text, som `2026-12-15` eller `2026-12-15T09:30` (lokal tid utan tidszon).

De vanligaste metoderna har korta namn i Python och Node: `cove.notify`, `cove.speak`, `cove.copy` och `cove.paste`.

Modulen `cove` följer med Cove och matchar alltid appen. Kör inte `pip install` eller `npm install` på ett paket som heter `cove`; Coves eget hittas ändå först. Om din Cove är nyare än en metod du behöver i modulen kan du anropa den med namn: `cove.call("pim.calendar.getEvents", {"startDate": "2026-12-15"})` i Python, `call('pim.calendar.getEvents', { startDate: '2026-12-15' })` i Node.

Modulen fungerar bara inuti Cove på iPhone och iPad (`python3`, `python3-linux` och Cove `node`). På en dator, eller i Linux `node-linux`, ger den felet `needs-app`. Andra Linux-program kan använda `cove call`.

<a id="errors"></a>

## Fel

Ett anrop som inte fungerar ger `cove.CoveError` i Python och `CoveError` i Node. I terminalen skriver `cove call` ut `cove: <code>: <message>`. Felet har en `code`, ett meddelande och `retryable`, som anger om det kan fungera att försöka igen senare.

| Kod | Vad som hände | Kan försökas igen |
| --- | --- | --- |
| `permission-denied` | Användaren tillät det inte (en systembehörighet eller terminalåtkomst). | nej |
| `needs-foreground` | Det kräver att Cove är öppet på skärmen, och det är det inte (en widgetknapp, en Genvägar-körning i bakgrunden). | ja |
| `capability-unavailable` | Den här enheten eller systemet kan inte göra det: ingen kamera, en äldre iOS, Apple Intelligence avstängt, inget nätverk. | nej |
| `invalid-input` | En parameter saknas, har fel typ eller ett värde den inte kan ta. | nej |
| `busy` | Något annat använder den just nu. | ja |
| `timeout` | Det tog längre tid än metoden tillåter. Cove stoppade det. | ja |
| `cancelled` | Programmet stoppade det: Ctrl+C, eller så avslutades programmet först. | nej |
| `unknown-method` | Ingen sådan metod i denna Cove. Uppdatera Cove eller kontrollera namnet. | nej |
| `native-error` | iOS rapporterade ett fel. Meddelandet säger vad det var. | nej |
| `needs-app` | Modulen körs utanför Cove. | nej |

Vad du ska göra åt varje fel, i klartext: [När något går fel](troubleshooting.md).

Att en användare avbryter är inget fel. När någon trycker på Avbryt i en dialogruta, stänger en väljare eller ett delningsblad returnerar anropet `None` i Python och `null` i Node. Kontrollera alltid det.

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

## Avbryta med Ctrl+C

Tryck på Ctrl+C i terminalen medan ett anrop väntar så avbryts anropet också: en öppen dialogruta stängs, talet stoppas, en webbsida slutar laddas. I Python får du det vanliga `KeyboardInterrupt`. `cove call` avslutas med 130. När ett Node-program avslutas avbryts dess oavslutade anrop.

Varje metod har också en tidsgräns. När den löper ut avbryter Cove anropet och det misslyckas med `timeout`. Dialogrutor och väljare väntar upp till tio minuter; de flesta andra anrop 30 sekunder. Referensen listar varje metods gräns.

## Behörigheter

Metoder som läser personliga data eller använder hårdvara behöver systembehörighet första gången: Kalendrar, Påminnelser, Kontakter, Plats, Bilder, Kamera, Mikrofon, Röstigenkänning, Notiser, Rörelse och kondition, Bluetooth, Hälsa och Alarm. Referensen anger vilken behörighet varje metod behöver.

- Det första anropet visar systemets fråga. Gör det första anropet med Cove öppet på skärmen, till exempel genom att köra skriptet en gång från redigeraren.
- Om användaren säger nej misslyckas anropen med `permission-denied`. Användaren ändrar det i Inställningar › Appar › Cove.
- Vissa områden har en metod som bara frågar, som `pim.calendar.requestAccess`. Du behöver den inte: alla anrop frågar när det behövs.

Skript i Cove är dina, så Cove frågar inte igen för varje skript. iOS bestämmer en gång för hela Cove.

### Terminalens engångsgodkännande

Alla Linux-program kan köras i Coves terminal, inklusive paket du installerat. Så första gången ett terminalprogram (`cove call` eller ett program som kör det) läser en typ av personliga data, som din kalender eller din plats, frågar Cove dig: "Allow terminal programs to use calendar?". Ditt svar sparas för den typen av data.

- Program i Cove Python och Cove Node (`python3`, `node`, knappen Kör) behöver inte detta; bara andra terminalprogram gör det.
- Se dina svar med `cove call app.terminalAccess.list`. Glöm dem med `cove call app.terminalAccess.reset`, så att du får frågan igen.
- Om du sa nej misslyckas anropet med `permission-denied`. Frågan kräver att Cove är på skärmen; utan det misslyckas anropet med `needs-foreground`.

<a id="foreground-and-background"></a>

## Förgrund och bakgrund

Vissa metoder visar något på skärmen: dialogrutor, listor, väljare, delningsbladet, kameran, förhandsvisningar av filer. Vissa behöver Cove på skärmen av andra skäl, som aktuell plats. De fungerar bara medan Cove är öppet på skärmen.

Skript kan också köras utan fönster: från en Genvägar-åtgärd som inte öppnar Cove, från en knapp på en hemskärmswidget, från en widgets uppdateringsskript. Där misslyckas dessa metoder med `needs-foreground`. Allt annat fungerar: notiser, kalendern (när den väl är tillåten), urklippsskrivningar, Nyckelring, filer, webbsidor utom synhåll, widgets.

Kontrollera innan du anropar. `app.capabilities.get` returnerar, för varje metod, om den kan användas här och nu och varför inte:

```python
import cove

caps = cove.app.capabilities.get()
state = caps["methods"]["ui.alert"]
if not state["available"]:
    print("Not now:", state["reason"])
```

Orsaken är `device` (den här enheten har den inte), `os` (den kräver en nyare iOS), `needs-foreground` (Cove är inte på skärmen) eller `entry` (det här körsättet kan inte använda den). Från terminalen visar `cove methods` samma lista.

<a id="files-and-paths"></a>

## Filer och sökvägar

Filer som SDK:t skapar åt dig hamnar i `~/Cove SDK/<kind>`: mappen Cove SDK i terminalens hemmapp (`~`), som Linux alltid har, oavsett vilken mapp redigeraren har öppen. Den ligger inuti appen, så appen Filer visar den inte: för att behålla en fil flyttar du den till Coves mapp eller ett projekt, eller låter användaren spara den med `data.fileExport.save`. Till exempel:

- `Photos`: bilder du valt, eller de nyaste från ditt bibliotek.
- `Camera`: bilder och videor du tagit.
- `Scans`: skannade dokumentsidor.
- `Imports`: filer du valt med systemets filväljare.
- `Clipboard`: bilder från urklipp.
- `Recordings`: ljud du spelat in.

Skärmdumpar av webbsidor (`web.screenshot`) får också en mapp där. Metoder returnerar den fullständiga sökvägen för varje fil. Samma sökväg fungerar i Cove Python, Cove Node och terminalen, oavsett vilken mapp du har öppen. Flytta eller radera dessa filer när du inte längre behöver dem.

När du ger en metod en filsökväg:

- Fullständiga sökvägar är säkrast: `os.path.abspath("notes.txt")` i Python, `path.resolve('notes.txt')` i Node.
- Parametrar vars typ är `path` i referensen tar en relativ sökväg som relativ till programmets aktuella mapp (terminalens aktuella mapp för `cove call`).
- Andra filparametrar läser en relativ sökväg som relativ till Coves mapp (Documents), som `Scripts/water.py`. Skript som namnges av en widgetknapp, en notis eller en `cove://run`-länk fungerar på samma sätt.
- Från terminalen måste filen ligga i en mapp som Cove öppnat (som Coves egen mapp eller ett projekt du öppnat), inte bara inuti Linux (som `/tmp`). Hemmappen `~` fungerar också, vilket är där filerna ovan finns.

## Var en körning kom ifrån

Dina skript kan starta utanför redigeraren: en länk, en knapp på en hemskärmswidget, en tryckt notis eller Genvägar. Skriptet tar reda på hur det startade i `cove.context` (Python) eller `context` (Node). Det läses från miljövariabeln `COVE_CONTEXT`, så program i andra språk kan också läsa det. När du kör ett skript för hand är det tomt.

| `source` | Startad av | Andra fält |
| --- | --- | --- |
| `link` | en `cove://run?script=...`-länk | `url`, `input` |
| `x-callback-url` | en `cove://x-callback-url/run?script=...`-länk från en annan app | `url`, `input` |
| `notification` | tryck på en notis skickad med `run` | `notification`: `{ id, action }` |
| `widget` | en widgets knapp eller dess uppdateringsskript | `widget`, `action` (`button` eller `refresh`) |

```python
import cove

if cove.context.get("source") == "notification":
    print("Opened from notification", cove.context["notification"]["id"])
```

```js
import { context } from 'cove';

if (context.source === 'widget') console.log('Started by the widget', context.widget);
```

Länkar:

- `cove://run?script=Scripts/report.py&arg=today` kör skriptet i en ny terminal så att du ser dess utdata. Upprepa `arg` för fler argument; de kommer som `sys.argv[1:]` eller `process.argv.slice(2)`.
- `cove://x-callback-url/run?script=Scripts/report.py&x-success=...` kör det utan fönster och öppnar `x-success` med `result=<output>` (`x-error` med `errorMessage=` när det misslyckas). Appar som stöder x-callback-url kan använda det.
- Första gången en länk namnger ett skript frågar Cove om det ska köras. "Tillåt alltid" kommer ihåg det skriptet.

Från Genvägar startar Coves åtgärder Run Shell Command, Run Python Code och Run Python Script ditt skript utan att öppna Cove. Skriptet läser genvägens indata med `shortcuts.getInput` och anger åtgärdens resultat med `shortcuts.setOutput`. Se [guiden för Genvägar](guides/shortcuts.md).

## Kontrollera vad som fungerar

- `cove methods` i terminalen listar varje metod och om den kan användas nu.
- `app.capabilities.get` ger samma sak i ett skript, med SDK-versionen och systemversionen.
- Varje metods referenspost anger var den fungerar, vilken behörighet den behöver, dess tidsgräns och vilken Cove-version som lade till den.

För dig som arbetar med själva Cove: SDK:t har ett självtest i `sdk/tests` i Coves källkod. Det kör varje metod det kan i Python, Node och terminalen, i en simulator, och listar de kontroller som bara en människa kan göra.

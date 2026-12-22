# Aan de slag

Je eerste Cove SDK-script kost slechts een paar minuten: het stuurt een melding en zegt hardop hallo. Je hebt alleen Cove nodig en verder niets: de module `cove` (het onderdeel van Cove waarmee je scripts communiceren) is ingebouwd, dus je hoeft niets te installeren.

## Python

Maak een bestand met de naam `hello.py` in een willekeurige map die je in Cove hebt geopend:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Druk rechtsboven in de editor op ▶ (Uitvoeren) of typ `python3 hello.py` in de terminal van Cove. De eerste keer vraagt iOS of Cove meldingen mag sturen: tik op Sta toe. Vervolgens verschijnt de melding en zegt je apparaat "Hello from Cove".

In Python wacht elke aanroep tot deze klaar is en geeft het resultaat terug. Namen gebruiken underscores en elke parameter (een waarde die je aan de aanroep meegeeft) heeft een naam: `title="..."`.

### Cove Python en Linux Python

Cove bevat twee Python-omgevingen en de module `cove` werkt in beide:

- **Cove Python (`python3`, `pip`, de ▶-knop Uitvoeren, notebooks en Opdrachten)**: Python 3.14 die native in de app draait. Het start in milliseconden, werkt offline met NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` en `apple_fm_sdk` al ingebouwd, en laat je pure Python-pakketten installeren met `pip install`.
- **Linux Python (`python3-linux`, `pip-linux`, of `COVE_PYTHON_DISABLE=1`)**: de volledige Linux Python in de terminalomgeving van Cove. Gebruik dit wanneer een pakket native C/Rust-compilatie of Linux-systeembibliotheken nodig heeft, of wanneer je werkt met bestanden buiten de mappen van Cove.

## JavaScript en TypeScript

Maak een bestand met de naam `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Druk op ▶ (Uitvoeren) of typ `node hello.mjs` in de terminal. In Node geeft elke aanroep een Promise terug: de manier van JavaScript om te zeggen "het antwoord komt iets later". Zet `await` vóór de aanroep om erop te wachten. De parameters zijn één object, `{ title: '...' }`. Met de extensie `.mjs` kun je `await` bovenaan in het bestand gebruiken. Gebruik in een `.js`-bestand `const { notify } = require('cove')` binnen een `async`-functie. Liever TypeScript? Noem het bestand `hello.ts`: Cove voert het direct uit en de editor kent de types van elke methode.

## De terminal

Elk programma in de terminal van Cove kan de SDK gebruiken met `cove call`, dus het werkt ook vanuit Bash, PHP, Ruby en Linux-programma's:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` neemt de volledige naam van de methode en de parameters als JSON (gegevens geschreven als tekst, zoals `{"text":"Hi"}`), en drukt het resultaat af als JSON. Wanneer er geen resultaat is (`null`, bijvoorbeeld na Annuleer), drukt het niets af. `cove methods` geeft een overzicht van elke methode en of deze op dit moment kan worden gebruikt.

## Stel een vraag

Dialoogvensters werken op dezelfde manier. Dit script vraagt om je naam en begroet je:

```python
import cove

name = cove.ui.prompt(title="What's your name?")
if name is None:
    print("You cancelled.")
else:
    info = cove.device.device_info.get_info()
    cove.speak(text=f"Hello {name}. Your battery is at {round(info['batteryLevel'] * 100)} percent.")
```

```js
import { ui, device, speak } from 'cove';

const name = await ui.prompt({ title: "What's your name?" });
if (name === null) {
  console.log('You cancelled.');
} else {
  const info = await device.deviceInfo.getInfo();
  await speak({ text: `Hello ${name}. Your battery is at ${Math.round(info.batteryLevel * 100)} percent.` });
}
```

Wanneer je op Annuleer tikt, geeft de aanroep `None` terug in Python en `null` in Node. Dat is geen fout.

## Als er iets misgaat

Een aanroep die niet werkt, geeft een foutmelding met een code die aangeeft waarom:

```python
import cove

try:
    events = cove.pim.calendar.get_events()
except cove.CoveError as error:
    print(error.code, error)
```

```js
import { pim, CoveError } from 'cove';

try {
  const events = await pim.calendar.getEvents();
} catch (error) {
  if (error instanceof CoveError) console.log(error.code, error.message);
}
```

De meest voorkomende codes: `permission-denied` (je hebt een toestemming geweigerd; wijzig dit in Instellingen › Apps › Cove) en `needs-foreground` (de methode toont iets op het scherm, dus Cove moet geopend zijn). Elke code, in duidelijke taal en met wat je moet doen: [Als er iets misgaat](troubleshooting.md).

## Kant-en-klare voorbeelden

Cove wordt geleverd met korte voorbeeldscripts voor elk onderdeel van de SDK. Kies **File › Open Examples** in Cove (of houd het icoon van Cove ingedrukt en kies **Examples & Courses**), open de map `cove-sdk`, open een bestand en druk op ▶. [Voorbeelden](examples.md) geeft een overzicht van alle voorbeelden, met wat elk script doet en welke toestemming het mogelijk vraagt.

- `hello_device.py`: de bovenstaande scripts in één bestand: apparaatinformatie, een tikje dat je kunt voelen, een zin hardop uitgesproken.
- `dialogs.py`: tekstvelden, lijsten, datums, meldingen en banners.
- `notifications.py`: een melding met knoppen die het script opnieuw uitvoert wanneer je erop tikt.
- `device_status.sh`: hetzelfde vanuit bash, met `cove call` en `jq`.

Elk voorbeeld vangt een functie die het apparaat niet heeft (een simulator heeft geen camera) op met een kort bericht, zodat je ze allemaal kunt uitvoeren.

## Volgende stappen

- Maak een widget voor het beginscherm: [Water-widget](guides/water-widget.md).
- Haal elke ochtend de afspraken van vandaag op: [Ochtendagenda](guides/morning-agenda.md).
- Voer een script uit vanuit Opdrachten of Siri: [Opdrachten](guides/shortcuts.md).
- Praat met het on-device model van Apple met het eigen Python-pakket van Apple, dezelfde code als op een Mac: [Het Python-pakket van Apple (apple_fm_sdk)](apple-foundation-models.md).
- Laat een AI-assistent scripts voor je schrijven: voer **Cove SDK: Add Instructions for AI to This Project** uit vanuit het Command Palette, of bekijk [Gebruik met AI-assistenten](ai-assistants.md).
- Open deze documentatie vanuit Cove: voer **Cove SDK: Open Documentation** uit vanuit het Command Palette of het Help-menu. Dit opent de documentatie op de website in jouw taal, of de Engelse versie die in Cove is ingebouwd wanneer je offline bent.
- Bekijk elke methode: [Referentie](reference/index.md).

# Kom i gang

Ditt første Cove SDK-skript tar bare noen minutter: det sender et varsel og sier hei høyt. Du trenger bare Cove og ingenting annet: `cove`-modulen (den delen av Cove som skriptene dine snakker med) er innebygd, så det er ingenting å installere.

## Python

Lag en fil som heter `hello.py` i en hvilken som helst mappe du har åpen i Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Trykk på ▶ (Kjør) øverst til høyre i redigeringsprogrammet, eller skriv `python3 hello.py` i terminalen i Cove. Første gang spør iOS om Cove kan sende varsler: trykk på Tillat. Deretter vises varselet, og enheten din sier "Hello from Cove".

I Python venter hvert kall til det er ferdig og gir tilbake resultatet. Navn bruker understrek, og hver parameter (en verdi du gir til kallet) er navngitt: `title="..."`.

### Cove Python og Linux Python

Cove inneholder to Python-miljøer, og `cove`-modulen fungerer i begge:

- **Cove Python (`python3`, `pip`, ▶ Kjør-knappen, notatbøker og Snarveier)**: Python 3.14 som kjører direkte inne i appen. Det starter på millisekunder, fungerer uten nett med NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` og `apple_fm_sdk` allerede innebygd, og lar deg installere rene Python-pakker med `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` eller `COVE_PYTHON_DISABLE=1`)**: full Linux Python inne i terminalmiljøet til Cove. Bruk det når en pakke trenger innebygd C/Rust-kompilering eller Linux-systembiblioteker, eller når du jobber med filer utenfor mappene til Cove.

## JavaScript og TypeScript

Lag en fil som heter `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Trykk på ▶ (Kjør), eller skriv `node hello.mjs` i terminalen. I Node returnerer hvert kall et Promise: JavaScripts måte å si «svaret kommer litt senere» på. Skriv `await` foran kallet for å vente på det. Parametrene er ett objekt, `{ title: '...' }`. Filendelsen `.mjs` lar deg bruke `await` øverst i filen. I en `.js`-fil bruker du `const { notify } = require('cove')` inne i en `async`-funksjon. Foretrekker du TypeScript? Kall filen `hello.ts`: Cove kjører den som den er, og redigeringsprogrammet kjenner typene til hver metode.

## Terminalen

Ethvert program i terminalen til Cove kan bruke SDK-en med `cove call`, så det fungerer også fra Bash, PHP, Ruby og Linux-programmer:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` tar metodens fulle navn og parametrene som JSON (data skrevet som tekst, for eksempel `{"text":"Hi"}`), og skriver ut resultatet som JSON. Når det ikke er noe resultat (`null`, for eksempel etter Avbryt), skriver den ikke ut noe. `cove methods` lister opp alle metoder og om de kan brukes akkurat nå.

## Still et spørsmål

Dialogbokser fungerer på samme måte. Dette skriptet spør om navnet ditt og hilser på deg:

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

Når du trykker på Avbryt, returnerer kallet `None` i Python og `null` i Node. Det er ikke en feil.

## Når noe går galt

Et kall som ikke fungerer, utløser en feil med en kode som sier hvorfor:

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

De vanligste kodene: `permission-denied` (du sa nei til en tillatelse; endre det i Innstillinger › Apper › Cove) og `needs-foreground` (metoden viser noe på skjermen, så Cove må være åpen). Alle koder, enkelt forklart og med hva du skal gjøre: [Når noe går galt](troubleshooting.md).

## Klare eksempler

Cove kommer med korte eksempelskript for hver del av SDK-en. Velg **Fil › Åpne eksempler** i Cove (eller trykk og hold på ikonet til Cove og velg **Eksempler og kurs**), åpne mappen `cove-sdk`, åpne en fil og trykk på ▶. [Eksempler](examples.md) lister opp alle sammen, med hva hvert enkelt gjør og hvilken tillatelse det kan be om.

- `hello_device.py`: skriptene over i én fil: enhetsinformasjon, et trykk du kan kjenne, en setning høyt.
- `dialogs.py`: tekstfelt, lister, datoer, varsler og bannere.
- `notifications.py`: et varsel med knapper som kjører skriptet på nytt når du trykker på det.
- `device_status.sh`: det samme fra bash, med `cove call` og `jq`.

Hvert eksempel håndterer en funksjon enheten ikke har (en simulator har ikke kamera) med en kort melding, slik at du kan kjøre alle sammen.

## Neste steg

- Lag en hjemskjerm-widget: [Vann-widget](guides/water-widget.md).
- Få dagens hendelser hver morgen: [Morgenagenda](guides/morning-agenda.md).
- Kjør et skript fra Snarveier eller Siri: [Snarveier](guides/shortcuts.md).
- Snakk med Apples modell på enheten med Apples egen Python-pakke, den samme koden som på en Mac: [Apples Python-pakke (apple_fm_sdk)](apple-foundation-models.md).
- La en AI-assistent skrive skript for deg: kjør **Cove SDK: Add Instructions for AI to This Project** fra kommandopaletten, eller se [Bruk med AI-assistenter](ai-assistants.md).
- Åpne denne dokumentasjonen fra Cove: kjør **Cove SDK: Open Documentation** fra kommandopaletten eller Hjelp-menyen. Den åpnes på nettstedet på ditt språk, eller den engelske kopien som er innebygd i Cove når du er uten nett.
- Se alle metoder: [Referanse](reference/index.md).

# Kom godt i gang

Dit første Cove SDK-script tager kun et par minutter: det sender en notifikation og siger hej højt. Du behøver kun Cove og intet andet: `cove`-modulet (den del af Cove, dine scripts taler med) er indbygget, så der er intet at installere.

## Python

Opret en fil med navnet `hello.py` i en hvilken som helst mappe, du har åben i Cove:

```python
import cove

cove.notify(title="Hello from Cove", body="My first script")
cove.speak(text="Hello from Cove")
print("Done")
```

Tryk på ▶ (Kør) øverst til højre i editoren, eller skriv `python3 hello.py` i Coves terminal. Første gang spørger iOS, om Cove må sende notifikationer: tryk på Tillad. Derefter vises notifikationen, og din enhed siger "Hello from Cove".

I Python venter hvert kald, indtil det er færdigt, og giver resultatet tilbage. Navne bruger understregning, og hver parameter (en værdi, du giver kaldet) er navngivet: `title="..."`.

### Cove Python og Linux Python

Cove indeholder to Python-miljøer, og `cove`-modulet virker i begge:

- **Cove Python (`python3`, `pip`, ▶ Kør-knappen, notesbøger og Genveje)**: Python 3.14, der kører direkte i appen. Det starter på millisekunder, virker offline med NumPy, pandas, Matplotlib, SciPy, scikit-learn, Pillow, Plotly, SymPy, `scene`, `audio`, `photos`, `coreml`, `pygame` og `apple_fm_sdk` allerede indbygget, og lader dig installere rene Python-pakker med `pip install`.
- **Linux Python (`python3-linux`, `pip-linux` eller `COVE_PYTHON_DISABLE=1`)**: den fulde Linux Python inde i Coves terminalmiljø. Brug den, når en pakke kræver indbygget C/Rust-kompilering eller Linux-systembiblioteker, eller når du arbejder med filer uden for Coves mapper.

## JavaScript og TypeScript

Opret en fil med navnet `hello.mjs`:

```js
import { notify, speak } from 'cove';

await notify({ title: 'Hello from Cove', body: 'My first script' });
await speak({ text: 'Hello from Cove' });
console.log('Done');
```

Tryk på ▶ (Kør), eller skriv `node hello.mjs` i terminalen. I Node returnerer hvert kald et Promise: JavaScripts måde at sige "svaret kommer lidt senere". Skriv `await` foran kaldet for at vente på det. Parametrene er ét objekt, `{ title: '...' }`. Filendelsen `.mjs` lader dig bruge `await` øverst i filen. I en `.js`-fil skal du bruge `const { notify } = require('cove')` inde i en `async`-funktion. Foretrækker du TypeScript? Kald filen `hello.ts`: Cove kører den, som den er, og editoren kender hver metodes typer.

## Terminalen

Ethvert program i Coves terminal kan bruge SDK'et med `cove call`, så det virker også fra Bash, PHP, Ruby og Linux-programmer:

```sh
cove notify "Hello from Cove" "My first script"
cove call media.tts.speak '{"text":"Hello from Cove"}'
cove call device.deviceInfo.getInfo | jq .model
cove methods
```

`cove call` tager metodens fulde navn og dens parametre som JSON (data skrevet som tekst, såsom `{"text":"Hi"}`), og udskriver resultatet som JSON. Når der ikke er noget resultat (`null`, for eksempel efter Annuller), udskriver den ingenting. `cove methods` viser alle metoder, og om de kan bruges lige nu.

## Stil et spørgsmål

Dialogbokse fungerer på samme måde. Dette script spørger om dit navn og hilser på dig:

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

Når du trykker på Annuller, returnerer kaldet `None` i Python og `null` i Node. Det er ikke en fejl.

## Når noget går galt

Et kald, der ikke virker, udløser en fejl med en kode, der fortæller hvorfor:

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

De mest almindelige koder: `permission-denied` (du sagde nej til en tilladelse; skift den i Indstillinger › Apps › Cove) og `needs-foreground` (metoden viser noget på skærmen, så Cove skal være åben). Alle koder, i klart sprog og med hvad du skal gøre: [Når noget går galt](troubleshooting.md).

## Eksempler klar til brug

Cove kommer med korte eksempelscripts til hver del af SDK'et. Vælg **Arkiv › Åbn eksempler** i Cove (eller tryk og hold på Coves ikon og vælg **Eksempler og kurser**), åbn mappen `cove-sdk`, åbn en fil og tryk på ▶. [Eksempler](examples.md) viser dem alle, med hvad hvert enkelt gør, og hvilken tilladelse det eventuelt beder om.

- `hello_device.py`: ovenstående scripts i én fil: enhedsoplysninger, et tryk du kan mærke, en sætning højt.
- `dialogs.py`: tekstfelter, lister, datoer, advarsler og bannere.
- `notifications.py`: en notifikation med knapper, der kører scriptet igen, når du trykker på den.
- `device_status.sh`: det samme fra bash, med `cove call` og `jq`.

Hvert eksempel håndterer en funktion, enheden ikke har (en simulator har intet kamera), med en kort besked, så du kan køre dem alle.

## Næste skridt

- Lav en widget til hjemmeskærmen: [Vand-widget](guides/water-widget.md).
- Få dagens begivenheder hver morgen: [Morgenoversigt](guides/morning-agenda.md).
- Kør et script fra Genveje eller Siri: [Genveje](guides/shortcuts.md).
- Tal med Apples model på enheden med Apples egen Python-pakke, samme kode som på en Mac: [Apples Python-pakke (apple_fm_sdk)](apple-foundation-models.md).
- Lad en AI-assistent skrive scripts for dig: kør **Cove SDK: Add Instructions for AI to This Project** fra kommandopaletten, eller se [Brug med AI-assistenter](ai-assistants.md).
- Åbn denne dokumentation fra Cove: kør **Cove SDK: Open Documentation** fra kommandopaletten eller menuen Hjælp. Den åbner dem på hjemmesiden på dit sprog, eller den engelske kopi indbygget i Cove, når du er offline.
- Se alle metoder: [Reference](reference/index.md).
